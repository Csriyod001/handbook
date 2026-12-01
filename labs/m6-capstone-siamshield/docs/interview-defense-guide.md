# คู่มือการสอบป้องกันสถาปัตยกรรมระดับ Mid-Level: `Project SiamShield AI` (`CAPSTONE-DOD-005`)

เอกสารฉบับนี้รวบรวมแนวทางการตอบคำถามเชิงลึกสำหรับการสอบป้องกันโปรเจกต์จบ (**Capstone Architecture Defense**) ต่อคณะกรรมการวิศวกรอาวุโส (Principal AI Infrastructure Panel) โดยครอบคลุมทั้ง 5 มิติของระบบ

---

## 1. การป้องกันการตัดสินใจเรื่อง VRAM Sizing, Quantization และ `--max-model-len`

- **ประเด็นสำคัญที่ต้องอธิบายให้ชัดเจน (Pure Binary `GiB` บน `22.50 GiB` ECC-Usable NVIDIA L4):**
  - บนการ์ด NVIDIA L4 (`24.00 GiB` raw / **`22.50 GiB` ECC-usable**, `300 GB/s`) การรัน `Qwen/Qwen2.5-7B-Instruct` แบบ `bfloat16` กินพื้นที่น้ำหนักโมเดล **`14.19 GiB`** (`15.24 GB`, Decode floor `50.8 ms/tok`) ที่ `U=0.85` และ Overhead `1.80 GiB` ทำให้เหลือพื้นที่ KV-Cache Pool เพียง **`3.135 GiB` (`58,700 tokens` / `3,668` blocks)** ซึ่งเกิด Preemption Thrashing ทันทีที่ Concurrency = 32 (`77,824 > 58,700` tokens)
  - การเปลี่ยนมาใช้ **`Qwen/Qwen2.5-7B-Instruct-AWQ` (`--quantization awq_marlin`)** ร่วมกับการเพิ่ม **`--gpu-memory-utilization 0.92`** ลดขนาดน้ำหนักโมเดลเหลือ **`5.22 GiB`** (`~5.60 GB` รวม untied FP16 `embed_tokens` + `lm_head`, Decode floor `18.67 ms/tok`) และขยาย KV-Cache Pool แบบ Modeled เป็น **`13.82 GiB` (`258,773 tokens` หรือเพิ่มขึ้น `4.41×`)** *(หมายเหตุ: บนเครื่องจริง GPU driver overhead อาจต่างกันเล็กน้อย หากปิด CUDAGraphs ด้วย `--enforce-eager` จะช่วยประหยัด VRAM เพิ่มได้อีกราว `0.5–1.5 GiB`)*
  - ส่วนการตั้งค่า `--max-model-len 4096` ไม่ได้ทำให้ขนาดรวมของ KV-Cache Pool ใหญ่ขึ้น แต่ทำหน้าที่เป็น Admission Guardrail ป้องกันไม่ให้คำขอเดียวที่ยาวผิดปกติเข้ามาผูกขาดบล็อกใน Pool

---

## 2. การป้องกันการตัดสินใจเรื่อง Two-Tier Isolation (`tier-realtime` vs `tier-batch`)

- **ทำไมไม่แยกการ์ดจอ L4 ใบละ Tier แบบตายตัว (Hard Physical Split)?**
  - หากแยกขาดจากกัน เมื่อการ์ดของ `tier-realtime` ล่มหรือต้องอัปเดต ระบบหน้าบ้านจะล่มทันที (ไม่มี HA) และในเวลากลางคืนที่ลูกค้าใช้น้อย การ์ดใบนั้นจะว่างเปล่าทำให้ Fleet Utilization ต่ำกว่าจุดคุ้มทุน (`27.1%` สำหรับ 1× L4 หรือ `54.3%` สำหรับ 2× L4 HA)
  - สถาปัตยกรรม **Priority-Shaped Shared Pool + Warm Standby Failover** ใช้กลไกควบคุม 3 ชั้น:
    1. `LiteLLM Proxy` จำกัดโควตา RPM/TPM ของ `sk-batch-team` (`10 RPM`) และแนบ Header `x-gateway-inference-objective` แยกตาม Tier
    2. `K8s Gateway API Inference Extension (EPP v1.0.0)` กำหนด `InferencePool` (`inference.networking.k8s.io/v1`) และ `InferenceObjective` (`inference.networking.x-k8s.io/v1alpha2` ด้วย `spec.poolRef`) โดยให้ Realtime เป็น `priority: 100` (Critical) และ Batch เป็น `priority: -10` (Sheddable) สั่งตัดโหลด Batch ทันทีเมื่อ `vllm:kv_cache_usage_perc > 0.85`
    3. `vLLM` V1 Unified Chunked Prefill — สำหรับ Mixed Realtime + Batch บน L4 (`121 TFLOPS`) การจูน `--max-num-batched-tokens 256–512` (หรือแยก Dedicated/Disaggregated Prefill Replica) ช่วยป้องกัน Prefill Step (`T_step(2048) ≈ 260–380 ms`) ไม่ให้ละเมิด `ITL p95 < 30 ms` ของงาน Realtime

---

## 3. การป้องกันการตัดสินใจเรื่อง Layer-1 PDPA PII Masking & Cache Synergy

- **ทำไมต้องวาง `PDPAPIIMasker` ไว้ที่ชั้น Pre-call ก่อน Cache Lookup และบทบาทใน Defense-in-Depth?**
  1. ทำหน้าที่เป็น **Layer-1 Fast Regex Pre-Filter** (รัน NFKC normalization, ลบ Zero-width chars `\u200b`, แปลงเลขไทย `๐-๙` → `0-9`, และใช้ `(?<!\d)...(?!\d)` แทน `\b` เพื่อจับเลขบัตร 13 หลักที่ติดกับอักษรไทย เช่น `"เลขบัตร1100701234561ครับ"`) เพื่อสกัดกั้นไม่ให้เลขบัตรประชาชนไทยและเบอร์โทรศัพท์หลุดลงใน Redis (`redis-svc:6379`) หรือ PostgreSQL (`postgres-svc:5432`) ตามมาตรฐาน **OWASP LLM02:2025 Sensitive Information Disclosure** พร้อม `async_post_call_success_hook` กรองฝั่ง Output
  2. ช่วยทำ **Prompt Normalization**: คำถามเดียวกันของลูกค้าคนละราย (ต่างกันแค่เลขบัตรประชาชน 13 หลัก) จะถูกแปลงเป็น `<THAI_ID_REDACTED>` เหมือนกันทุกตัวอักษร ทำให้เกิด **Redis Exact Cache Hit (`< 5 ms`)** และ **`vLLM` Automatic Prefix Cache Hit (`89.4%`)** สูงขึ้นอย่างมีนัยสำคัญ
  3. **ความซื่อสัตย์ระดับ Production (Defense-in-Depth):** Regex อย่างเดียวไม่เท่ากับ "100% PDPA Compliance" เพราะจับชื่อ-นามสกุล/ที่อยู่แบบอิสระไม่ได้ จึงต้องวางคู่กับ **Layer-2 ML/NER Classifier** (เช่น Presidio + Thai NER), **Layer-3 Streaming Window Output Buffer**, และ Immutable Audit Logging

---

## 4. การป้องกันการตัดสินใจเรื่อง KEDA Autoscaling & Zero-Downtime Pod Lifecycle

- **ทำไมใช้ KEDA แทน CPU/Memory HPA และ Shared PVC ช่วยลดเวลา Scale-Out ได้อย่างไร?**
  - CPU/Memory HPA ใช้ไม่ได้กับ `vLLM` เพราะ VRAM ถูกจองคงที่ 92% ตั้งแต่ตอนบูต และงานคำนวณรันบน GPU
  - เราจึงใช้ KEDA อ่านค่า `sum(vllm:num_requests_waiting{namespace="ai-platform",pod=~"vllm-primary-.*"}) > 5` และ `avg(vllm:kv_cache_usage_perc{namespace="ai-platform",pod=~"vllm-primary-.*"}) > 0.80` จาก Prometheus ทุก 15 วินาที พร้อมตั้ง HPA **`scaleDown.stabilizationWindowSeconds: 300`** เพื่อกัน Flapping ช่วง `3→1` (ต่างจาก `cooldownPeriod` ที่คุมเฉพาะ Scale-to-Zero `1→0`) และตั้ง `num_retries: 0` เพื่อ Failover ไป `vllm-secondary-svc` ทันทีภายใน `stream_timeout: 3.0s` (Transient failover TTFT `~3.1–3.6s`)
  - พอดใหม่เมานต์โวลุ่มกลาง `hf-model-cache-pvc` เข้าที่พาธไม่ใช้สิทธิ์ root **`HF_HOME=/cache/huggingface`** (`VLLM_CACHE_ROOT=/tmp/vllm-cache`, UID 10001) ทำให้ไม่ต้องดาวน์โหลดโมเดล `~5.22 GiB` (`5.6 GB`) ซ้ำจาก Hugging Face Hub (ลดเวลาบูตจาก `180–240+ วินาที` เหลือ `< 10 วินาที` บน Mock Pod ใน Local `kind` และเหลือประมาณ **`~35–75 วินาที`** สำหรับการ Load Weights + PyTorch Warmup บน Cloud L4 GPU จริง เมื่ออิมเมจ `vllm/vllm-openai` ~10 GB ถูก pre-pull บนโหนดแล้ว) และตอน Scale-in มี `preStop: sleep 5` คู่กับ `terminationGracePeriodSeconds: 60` เพื่อรอให้สตรีมที่ค้างอยู่จบสมบูรณ์ 100%

---

## 5. การป้องกันการตัดสินใจเชิงเศรษฐศาสตร์ (Unit Economics & Break-Even Defense)

- ด้วยสมการ $\text{Cost}_{1\text{M}}(u) = \frac{C_{\text{hour}} \times 1,000,000}{T_{\text{peak}} \times 3,600 \times u}$ ที่ $C_{\text{hour}} = \$0.85/\text{hr}$ (1× L4) และ Effective Blended Throughput $T_{\text{peak}} = 1,450\text{ tokens/sec}$:
  - ต้นทุนที่ Utilization 100% คือ **`$0.16 / 1M tokens`**
  - ต้นทุนที่ Utilization 50% คือ **`$0.33 / 1M tokens`** (`$0.326/1M` — ประหยัดกว่า Managed API ที่คิด `$0.60 / 1M tokens` ถึง **`45.7%`**)
  - จุดคุ้มทุน (**Break-even Utilization**): **`27.1%`** สำหรับ 1× L4 และ **`54.3%`** สำหรับ **2× L4 Warm-Standby HA (`$1.70/hr`, `$0.65 / 1M` ที่ `u=50%`)** โดยต้องบวก Platform TCO (`+15–25%` ค่า Control Plane/Gateway/Storage/Ops) และเทียบกับราคา Serverless 7B ปี 2026 (`$0.05–$0.20/1M`) — เหตุผลหลักที่ยัง Self-Host คือ PDPA Data Residency, Deterministic SLA และ Traffic Utilization ที่สม่ำเสมอ

---

## 6. Bar-Raiser Rapid-Fire Follow-ups

1. **Redis Failure (`redis-svc:6379` ล่มหรือ Unreachable):**
   - **ผลกระทบ:** Exact Cache (`~25%` Hit Rate) และ Distributed RPM/TPM Rate-Limiting กลางจะใช้งานไม่ได้ชั่วคราว
   - **การรับมือ (Fail-Open + Local Fallback):** ตั้งค่า LiteLLM Proxy (`socket_timeout: 2.0`, `redis_startup_check: false`) ให้ **Fail-Open** สำหรับ Exact Cache (ส่งคำขอทะลุไป `vLLM` Origin โดยตรง) และสลับไปใช้ Per-Pod In-Memory Rate Limiter ชั่วคราว โหลดที่ Origin จะเพิ่มขึ้น ~25% ซึ่ง `KEDA` (`num_requests_waiting > 5`) และ `EPP` (`priority: -10` Batch Shedding) จะดูดซับได้โดยไม่กระทบ `tier-realtime` และ **`PDPAPIIMasker` ยังทำงานที่ชั้น Pre-call ของ LiteLLM เหมือนเดิม** จึงไม่เกิด Deterministic PDPA Pattern Leakage แม้ไม่มี Redis
2. **Both 2× L4 GPUs OOM Simultaneously (`vllm-primary` และ `vllm-secondary` เกิด CUDA OOM พร้อมกัน):**
   - **สาเหตุที่เป็นไปได้:** Activation/CUDA Graph Memory Spike จากการยิง Long-Context Batch พร้อมกันหลายตัว หรือค่า `--gpu-memory-utilization 0.92` เหลือ Headroom น้อยเกินไปเมื่อไดรเวอร์/PyTorch จอง Buffer เพิ่ม
   - **การรับมือทันที:** (1) บังคับ Admission Guardrail `--max-model-len 4096` และลด `--max-num-batched-tokens` ลงเป็น `256–512`, (2) เปิด `--enforce-eager` ชั่วคราวเพื่อคืน VRAM ของ CUDAGraphs กลับมา `~0.5–1.5 GiB` หรือปรับ `--gpu-memory-utilization` ลงเป็น `0.88`, และ (3) ให้ `EPP` ตัดโหลด `Sheddable` (`tier-batch`) ทันทีเมื่อ `vllm:kv_cache_usage_perc > 0.85` พร้อมคืนทราฟฟิก `tier-realtime` ทีละส่วน
3. **AWQ Thai Quality Drift (ความแม่นยำภาษาไทยตกลงหลังทำ 4-bit Quantization):**
   - **สาเหตุ:** Calibration Dataset ของ AWQ ส่วนใหญ่เน้นภาษาอังกฤษ/โค้ด ทำให้ Activation Scaling ของ Token ภาษาไทยหรือศัพท์เฉพาะทางการเงินคลาดเคลื่อนได้
   - **การตรวจจับและแก้ไข:** รัน Offline Eval Benchmark (`eval_thai_quality.py`) บนชุดข้อสอบภาษาไทยทางการเงิน/PDPA (เทียบ Perplexity, Exact Match และ LLM-as-a-Judge กับ `BF16` Baseline) หากพบ Quality Drift เกินเกณฑ์ ให้ (1) Re-calibrate AWQ ด้วยชุดข้อมูลภาษาไทยขององค์กร (`128–512` samples) หรือคงเลเยอร์สำคัญ/`lm_head` ไว้ที่ `FP16`, (2) เปลี่ยนไปใช้ **`FP8`** (รองรับ Native บน NVIDIA L4 Ada Lovelace) เพื่อลด Error ของ Quantization, หรือ (3) Route เฉพาะงาน Legal/Compliance ความเสี่ยงสูงไป Pool `BF16` สำรอง
4. **Spot GPU Preemption Mid-Stream (Cloud Spot L4 ถูกเรียกคืนกลางคำขอ Streaming):**
   - **อาการ:** Cloud Provider ส่ง Interruption Notice ล่วงหน้า `30s–120s` (เช่น AWS EC2 IMDS / GCP Preemption Event) หากไม่จัดการ สตรีมที่กำลังส่งให้ลูกค้าจะขาดกลางคันเป็น `HTTP 502` หรือ Incomplete SSE Stream
   - **การรับมือ:** ติดตั้ง **Node Termination Handler (NTH)** เพื่อ `cordon` + `drain` โหนดทันทีที่ได้ Notice, ใช้ `preStop: sleep 5` + `terminationGracePeriodSeconds: 60` ให้สตรีมที่กำลังรันจบลงอย่างเรียบร้อย, ให้ `LiteLLM` ส่งคำขอใหม่ไป Warm-Standby On-Demand Secondary (`vllm-secondary-svc`) ทันที, และกำหนด Karpenter/Cluster Autoscaler Fallback ไปยัง On-Demand หรือ Alternate Instance Family (`g6.xlarge` → `g5.xlarge`) เมื่อ Spot Capacity ขาดแคลน
5. **Layer-1 PDPA Regex vs Defense-in-Depth & Streaming Output Redaction:**
   - **คำถามเจาะลึก:** *"ทำไม Regex ใน LiteLLM ถึงไม่พอสำหรับ PDPA จริง และถ้า LLM พ่นเลขบัตรประชาชนแยกข้าม 2 Streaming Chunks จะทำอย่างไร?"*
   - **คำตอบ:** (1) Regex (`PDPAPIIMasker`) เป็นเพียง **Layer-1 Fast Pre-Filter** (`< 1 ms`) สำหรับรูปแบบคงที่ (เลขบัตร 13 หลัก/เบอร์โทร) หลัง NFKC/Thai-digit/Zero-width normalization ไม่สามารถจับชื่อ-นามสกุล, เลขบัญชี, หรือโรคประจำตัวแบบอิสระได้ จึงต้องมี **Layer-2 NER/ML PII Classifier** (Async หรือ Sidecar) และ **Layer-3 Audit + Retention Policy**; (2) สำหรับ Streaming Output ที่มีเลขบัตรขาดครึ่งข้าม Chunk ต้องใช้ **Sliding-Window Token/Character Buffer (`~20–30 chars`)** หน่วงการ Flush เฉพาะท้ายหน้าต่างก่อนส่ง SSE ไปยัง Client (แลกกับ ITL เพิ่ม ~1–2 tokens เพื่อไม่ให้ PII หลุดข้ามขอบ Chunk)
6. **Double-Proxy Trade-off (`LiteLLM Proxy` + `Envoy/GAIE EPP`):**
   - **ประเด็น:** การต่อ `Client → LiteLLM (Python) → Envoy Gateway + GAIE EPP → vLLM` เพิ่ม Network Hop (`+3–10 ms` overhead) และที่ทราฟฟิกสูงมาก (`> 2,000–5,000 QPS`) ตัว LiteLLM ที่เป็น Python/uvicorn จะติดคอขวด CPU/GIL ก่อน Envoy
   - **ทางเลือกเชิงสถาปัตยกรรม:** ใน Local 16GB Kind เราใช้ **Zero-CRD Local Direct Mode** (`LiteLLM → vllm-primary-svc:8000`) และแยก **`litellm-gaie-epp-overlay.yaml`** สำหรับคลัสเตอร์ที่ติดตั้ง Envoy/GAIE EPP; เมื่อขยายสู่ Production High-QPS (`5,000+ QPS`) ให้ย้าย Auth/Rate-Limit/PDPA Regex เข้าสู่ **Envoy ExtProc / Rust Data Plane (หรือ Envoy AI Gateway)** เพื่อลดเหลือ Single High-Performance Data Plane Hop เดียว
7. **2× L4 HA Unit Economics (`54.3%` Break-Even) และความต่างของ KEDA `stabilizationWindowSeconds` vs `cooldownPeriod`:**
   - **FinOps HA:** การเพิ่ม Warm-Standby L4 ใบที่ 2 เพื่อ HA (`$1.70/hr`) ดัน Break-even จาก **`27.1%` เป็น `54.3%`** — แนวทางลดต้นทุนคือใช้ใบที่ 2 รัน `tier-batch` (Preemptible/Sheddable via EPP `priority: -10`) ในภาวะปกติเพื่อเพิ่ม Fleet Utilization ให้เกิน `60%` แทนการปล่อยว่างรอ Failover
   - **KEDA Anti-Flapping:** ใน KEDA `ScaledObject` ค่า **`cooldownPeriod`** ควบคุมเฉพาะการลดจาก **`1 → 0`** (Scale-to-Zero) เท่านั้น **ไม่ได้ควบคุม `3 → 1`**! การป้องกันการเด้งขึ้น-ลง (Replica Thrashing) ระหว่าง `minReplicaCount: 1` ถึง `maxReplicaCount: 3` ต้องตั้ง **`advanced.horizontalPodAutoscalerConfig.behavior.scaleDown.stabilizationWindowSeconds: 300`** บน HPA Behavior โดยตรง
