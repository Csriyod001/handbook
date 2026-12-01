# ADR-003: การเลือกใช้ `LiteLLM Proxy` ร่วมกับ Kubernetes Gateway API Inference Extension สำหรับระบบ AI Gateway หลายผู้เช่า

- **สถานะ (Status):** Accepted
- **วันที่ (Date):** 2026-11-30
- **ผู้รับผิดชอบ (Owners):** AI Platform & Governance Engineering Team
- **โมดูลที่เกี่ยวข้อง:** M4 (AI Gateway & Governance), เชื่อมต่อจาก M3 (`vLLM` V1 Engine) และส่งมอบสู่ M5 (Observability & KEDA Autoscaling)

---

## 1. บริบทและปัญหา (Context & Problem Statement)

ในการนำคลัสเตอร์ `vLLM` V1 (`vllm-primary-svc:8000` และ `vllm-secondary-svc:8000`) ขึ้นให้บริการแก่ผู้ใช้งานหลายแผนกในองค์กร ได้แก่:
1. **`realtime-team`:** แอปพลิเคชันแชตบอตบริการลูกค้าที่ต้องการเวลาตอบสนองเร็ว (`TTFT p95 < 800 ms`) และความพร้อมใช้งานสูง
2. **`batch-team`:** ไปป์ไลน์สรุปเอกสารหลังบ้านที่ส่งคำขอจำนวนมากพร้อมกัน

เราพบว่าการใช้ Kubernetes `Service` มาตรฐาน (Round-Robin) หรือ Ingress ทั่วไปทำให้เกิดปัญหาคอขวดและความเสี่ยงด้านความปลอดภัย 4 ประการ:
- **KV-Cache Blindness:** Load Balancer แบบดั้งเดิมไม่ทราบว่า Pod ใดมี `vllm:kv_cache_usage_perc` เกือบเต็มหรือมี Prefix Cache ของ System Prompt ชุดนั้นอยู่แล้ว
- **Noisy Neighbor Starvation:** งาน Batch สามารถแย่งโควตาโทเคนและคิว `vllm:num_requests_waiting` จนทำให้ลูกค้าฝั่ง Realtime ค้าง
- **PDPA PII Compliance Risk:** ผู้ใช้ในประเทศไทยอาจส่งเลขประจำตัวประชาชน 13 หลัก (รวมถึงการพิมพ์ติดกับอักษรไทย เช่น `เลขบัตร1100701234561ครับ`, เลขไทย `๑-๑๐๐๗-...`, หรืออักขระซ่อน Zero-width) หรือเบอร์โทรศัพท์เข้ามาใน Prompt ซึ่งต้องถูกคัดกรองตั้งแต่อยู่ในขั้น Pre-call และตรวจสอบผลลัพธ์ก่อนส่งกลับตามแนวทาง **OWASP LLM Top 10 (2025: LLM02)**
- **Single Point of Failure & State Fragility:** เมื่อเรพลิกาหลักค้างเกินกว่า 3 วินาที ต้องมีระบบตัดการเชื่อมต่อ (`stream_timeout: 3.0s`) และสลับไปใช้ `vllm-secondary-svc:8000` โดยไม่ก่อให้เกิดพายุการลองซ้ำ (Retry Storm) ขณะเดียวกัน Redis Cache ต้องจำกัดหน่วยความจำ (`--maxmemory 96mb`) และ Fail-open ได้ ส่วน PostgreSQL ต้องไม่ติด RWO multi-attach deadlock ระหว่าง Rolling Update

---

## 2. ทางเลือกที่พิจารณา (Considered Options)

| เกณฑ์การประเมิน | Option 1: NGINX / Envoy Ingress มาตรฐาน | Option 2: พัฒนา Custom Gateway เองทั้งหมด | Option 3 (ที่เลือก): `LiteLLM Proxy` + K8s GAIE `v1.0.0` (`EPP`) |
| :--- | :---: | :---: | :---: |
| **Multi-tenant Virtual Keys & RPM/TPM Limits** | ไม่รองรับ (นับโทเคนไม่ได้) | ต้องเขียนโค้ดและดูแลฐานข้อมูลเอง | **รองรับในตัว (ผ่าน PostgreSQL + Redis)** |
| **PDPA Layer-1 Pre-Filter & Output Redaction** | ไม่รองรับในระดับ Payload JSON | รองรับแต่ต้องเขียนไปป์ไลน์เองทั้งหมด | **รองรับผ่าน `async_pre_call_hook` + `async_post_call_success_hook`** |
| **KV-Cache & Prefix-Cache Aware Routing** | ไม่รองรับ (Round-Robin/Least-Conn) | ซับซ้อนมากในการดึง Metrics เอง | **รองรับผ่าน `InferencePool` (`v1`), `InferenceObjective` (`v1alpha2`), และ `EPP v1.0.0`** |
| **Automated Stream Timeout & Failover** | จับได้เฉพาะ TCP/HTTP Timeout รวม | ต้องเขียน SSE Stream Wrapper เอง | **รองรับ `stream_timeout: 3.0s` + Fallback Group** |

---

## 3. การตัดสินใจ (Decision)

เราตัดสินใจเลือก **Option 3** โดยมีรายละเอียดสถาปัตยกรรมและโหมดการทำงานที่ชัดเจนดังนี้:

1. **Multi-Tenant Control Plane (`LiteLLM Proxy` + Bounded State):**
   - ติดตั้ง **`LiteLLM Proxy`** ที่ `litellm-gateway-svc.ai-platform.svc.cluster.local:4000` เชื่อมต่อกับ `redis-svc:6379` (บังคับใช้ `--maxmemory 96mb --maxmemory-policy allkeys-lru` พร้อม `socket_timeout: 2.0` และ `redis_startup_check: false` เพื่อ Fail-open หาก Redis รีสตาร์ตชั่วคราว) และ `postgres-svc:5432` ที่ปรับเป็น **`StatefulSet`** (`podManagementPolicy: OrderedReady`) เพื่อป้องกัน RWO PVC multi-attach deadlock (ใน Production HA แนะนำให้ย้ายไปใช้ `CloudNativePG` หรือ Managed RDS ร่วมกับ `PgBouncer`).
2. **PDPA Defense-in-Depth (Layer-1 Fast Regex Pre-Filter):**
   - บังคับใช้ **`PDPAPIIMasker`** เป็น **Layer-1 Fast Regex Pre-Filter & Non-Streaming Output Redactor** ที่ทำ Unicode NFKC normalization, ตัดอักขระ Zero-width (`\u200b\u200c\u200d\ufeff`), แปลงเลขไทย (`๐-๙` → `0-9`), ปรับ en/em-dashes (`–—−` → `-`), และใช้ขอบเขตตัวเลข `(?<!\d)...(?!\d)` แทน `\b` เพื่อจับเลขบัตรประชาชนที่พิมพ์ติดกับภาษาไทยได้แม่นยำทั้งขาเข้า (`async_pre_call_hook`) และขาออกแบบ Non-streaming (`async_post_call_success_hook`)
   - ระบุขอบเขตอย่างตรงไปตรงมาว่า Layer-1 Regex **ไม่ใช่** การันตี PDPA 100% เพียงลำพัง — ระบบองค์กรจริงต้องซ้อน **Layer-2** (Multilingual NER เช่น Presidio/WangchanBERTa สำหรับชื่อ-นามสกุลและที่อยู่) และ **Layer-3** (Sliding-window SSE chunk buffer ขนาด ~24 ตัวอักษรสำหรับ Streaming output + Immutable Audit Log)
3. **Dual Routing Mode (Zero-CRD Local Direct vs. GAIE `v1.0.0` EPP Overlay):**
   - **Local Direct Default (`litellm_config.yaml`):** ชี้ `api_base` ไปยัง `vllm-primary-svc:8000/v1` โดยตรงพร้อมแนบ `extra_headers: {"x-gateway-inference-objective": "qwen-tier-realtime" | "qwen-tier-batch"}` เพื่อให้คลัสเตอร์ Kind ขนาด 16 GB RAM รันได้โดยไม่ต้องติดตั้ง Envoy Gateway CRDs
   - **GAIE `v1.0.0` EPP Overlay (`k8s/litellm-gaie-epp-overlay.yaml`):** สลับ `api_base` ของ `qwen2.5-7b` และ `qwen2.5-7b-batch` ไปที่ `http://ai-inference-gateway.ai-platform.svc.cluster.local:8080/v1` เพื่อส่งผ่าน Envoy Gateway + **Upstream Kubernetes SIGs GAIE `v1.0.0`** (`registry.k8s.io/gateway-api-inference-extension/epp:v1.0.0`, `InferencePool` `inference.networking.k8s.io/v1`, และ `InferenceObjective` `inference.networking.x-k8s.io/v1alpha2` ที่ใช้ `spec.poolRef` เอกพจน์ พร้อม `priority: 100` สำหรับ `qwen-tier-realtime` และ `priority: -10` สำหรับ `qwen-tier-batch`; หมายเหตุ: หากใช้คลัสเตอร์ `llm-d` จะใช้ `llm-d.ai/v1` + `spec.poolRefs` พหูพจน์แทน) ขณะที่ `vllm-secondary-svc:8000` แยก Label ออกเป็น `vllm-qwen-pool-secondary` สำหรับ DR Fallback โดยเฉพาะ
4. **Failover & Secrets Hygiene:**
   - ตั้งค่า `stream_timeout: 3.0s`, `num_retries: 0`, และ `fallbacks` เพื่อสลับไปยัง `vllm-secondary-svc:8000` ภายใน `< 3.5 วินาที` โดยไม่เกิด Retry Storm
   - จัดการ Secret นอก Git ผ่าน `labs/m4-gateway/.env.example` → `kubectl create secret` และใช้ Init Job (`litellm-init-virtual-keys`) ออก Virtual Keys อัตโนมัติ

---

## 4. ผลกระทบและข้อควรแลกเปลี่ยน (Consequences, Double-Proxy Trade-off & M4 → M5 Handoff)

- **ข้อดี:** แยกความรับผิดชอบชัดเจนระหว่าง Tenant Governance (LiteLLM) กับ KV-Cache/Priority Scheduling (Envoy + GAIE EPP), มี Layer-1 PDPA Pre-Filter ที่ทนต่อการพิมพ์ติดภาษาไทยและเลขไทย, และ Failover ภายใน `< 3.5 วินาที`
- **Double-Proxy Latency & Throughput Trade-off:** เมื่อเปิดใช้ `litellm-gaie-epp-overlay.yaml` เส้นทางทราฟฟิก `Client → LiteLLM (Python) → Envoy Gateway → EPP (gRPC) → vLLM` จะเพิ่ม hop latency ประมาณ **1–2 ms ที่ p95** (น้อยมากเมื่อเทียบกับ TTFT 490–800 ms) แต่ LiteLLM ที่เขียนด้วย Python/FastAPI รองรับประมาณ ~150–400 RPS/replica — หากทราฟฟิกองค์กรสูงเกิน **1,000–5,000 QPS** ควรขยาย LiteLLM ในแนวนอนร่วมกับ HPA หรือย้าย Auth/Rate-Limit บน Hot-Path ไปทำที่ Envoy `ext_authz` / Rust Data Plane โดยตรง แล้วคง LiteLLM ไว้สำหรับ Control Plane และ Spend Accounting
- **การส่งมอบสู่ M5:** LiteLLM และ vLLM เปิดเผย Prometheus metrics ที่ `/metrics` (ผ่าน `ServiceMonitor` `release: monitoring`) เพื่อใช้สร้าง Alert Rules และขับเคลื่อน KEDA Autoscaling ในโมดูลถัดไป
