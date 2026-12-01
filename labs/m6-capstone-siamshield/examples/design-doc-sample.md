# Architecture Design Document (Sample Reference): `Project SiamShield AI` — Multi-Tier Enterprise AI Inference Platform

- **รหัสเอกสาร (Document ID):** `CAPSTONE-DOD-001-SAMPLE`
- **สถานะ (Status):** Worked Reference Sample (เปรียบเทียบหลังทำ `docs/design-doc.md` ด้วยตนเอง)
- **ผู้รับผิดชอบ (Author):** Reference Solution — Senior AI Infrastructure Engineering Track
- **คลัสเตอร์และเนมสเปซมาตรฐาน:** `ai-platform-local` (Namespace: `ai-platform`, `monitoring`, `keda`)

---

## 1. Executive Summary & System Requirements

**`Project SiamShield AI`** คือแพลตฟอร์มกลางสำหรับให้บริการโมเดลภาษาขนาดใหญ่ (`Qwen/Qwen2.5-7B-Instruct-AWQ`) แก่ระบบงาน 2 ระดับความสำคัญของสถาบันการเงินไทย:
1. **`tier-realtime` (`sk-realtime-team`, GAIE `InferenceObjective` `priority: 100`, `Criticality: Critical`):** ระบบผู้ช่วยวิเคราะห์ความเสี่ยงและแชตบอตบริการลูกค้าสด
   - **SLO:** `TTFT p95 < 800 ms`, `ITL p95 < 30 ms`, `Availability >= 99.9%`
2. **`tier-batch` (`sk-batch-team`, GAIE `InferenceObjective` `priority: -10`, `Criticality: Sheddable`):** ระบบสรุปเอกสารกรมธรรม์และสัญญาจำนวนมากหลังบ้าน
   - **SLO:** `TTFT p95 < 10,000 ms`, `Throughput >= 1,000 tokens/sec`, ยอมรับการถูกจำกัดอัตรา (`HTTP 429`) เมื่อคลัสเตอร์ตึงมือ
3. **ข้อบังคับด้านกฎหมายและงบประมาณ (Hard Constraints):**
   - **PDPA Defense-in-Depth Compliance:** บังคับใช้ **Layer-1 Fast Regex Pre-Filter** คัดกรองเลขประจำตัวประชาชนไทย 13 หลัก (`<THAI_ID_REDACTED>`) และเบอร์โทรศัพท์มือถือไทย (`<THAI_PHONE_REDACTED>`) ที่ชั้น Pre-call + Output Hook ก่อนลง Redis Cache (และเสริมด้วย NER + Audit Log ใน Production)
   - **Hardware Envelope:** งบประมาณฮาร์ดแวร์ 1–2× NVIDIA L4 GPUs (`24.00 GiB` raw / `22.50 GiB` ECC-usable GDDR6 VRAM, `300 GB/s` Memory Bandwidth, `\$0.85/hr` ต่อใบ หรือ `\$1.70/hr` สำหรับ 2× L4 Warm-Standby HA) และรองรับการรันจำลองครบวงจรบนเครื่องวิศวกร RAM 16GB (`\$0` Local Path)

---

## 2. การคำนวณความจุหน่วยความจำการ์ดจอและเศรษฐศาสตร์ต่อหน่วย (Pure Binary `GiB` VRAM Sizing & Unit Economics Math)

### 2.1 การคำนวณพื้นที่ VRAM บนการ์ด NVIDIA L4 (`22.50 GiB` ECC-Usable) สำหรับ `Qwen/Qwen2.5-7B-Instruct-AWQ`

พารามิเตอร์สถาปัตยกรรมของโมเดล `Qwen2.5-7B`:
- จำนวนพารามิเตอร์ ($P$) = $7.62 \times 10^9$ (Untied `embed_tokens` + `lm_head` ขนาด `1.09B` คงความละเอียด `FP16`)
- จำนวนเลเยอร์ ($L$) = $28$, จำนวน KV Heads ($H_{kv}$) = $4$ (Grouped-Query Attention), มิติต่อหัว ($D_h$) = $128$

1. **ขนาด KV-Cache ต่อ 1 โทเคน (เก็บใน `fp16/bf16` = 2 ไบต์):**
   $$\text{KV}_{\text{bytes/token}} = 2 \times L \times H_{kv} \times D_h \times 2 = 2 \times 28 \times 4 \times 128 \times 2 = 57,344\text{ Bytes} = \mathbf{56\text{ KiB/token}}$$

2. **การจัดสรรพื้นที่ VRAM ในมาตรฐาน Pure Binary `GiB` ($1024^3$ ไบต์) เมื่อตั้ง `--gpu-memory-utilization 0.92` บน ECC-Usable L4 (`22.50 GiB` จาก `24.00 GiB` Raw):**
   - งบประมาณ VRAM ที่อนุญาตให้ `vLLM` ใช้งาน: $22.50\text{ GiB} \times 0.92 = \mathbf{20.70\text{ GiB}}$
   - ขนาด Model Weights จริงของ **AWQ 4-bit (`awq_marlin`)**: $\mathbf{5.22\text{ GiB}}$ (`~5.60 GB` รวม Untied FP16 embeddings ลดลงจาก `14.19 GiB` ในรูปแบบ BF16)
   - พื้นที่ CUDA Context + Activation Buffer + CUDAGraphs (`profile_run`): $\mathbf{1.66\text{ GiB}}$
   - **พื้นที่สุทธิสำหรับ KV-Cache Block Pool ($V_{\text{KV\_Pool}}$):**
     $$V_{\text{KV\_Pool}} = 20.70 - 5.22 - 1.66 = \mathbf{13.82\text{ GiB}}\text{ (เพิ่มขึ้น }\mathbf{4.41\times}\text{ เมื่อเทียบกับ }3.135\text{ GiB / }58,700\text{ tokens ใน BF16 ที่ }U=0.85\text{)}$$
   - **ความจุโทเคนสูงสุดใน KV-Cache Pool พร้อมกัน:**
     $$N_{\text{max\_tokens}} = \frac{13.82\text{ GiB} \times 1024^3\text{ Bytes/GiB}}{57,344\text{ Bytes/token}} \approx \mathbf{258,773\text{ tokens}}\text{ (หรือ }\mathbf{16,173\text{ บล็อก}}\text{ บล็อกละ 16 โทเคน)}$$

### 2.2 การคำนวณจุดคุ้มทุน (1× L4 vs 2× L4 Warm-Standby HA Break-Even Analysis)

กำหนดให้ต้นทุนเครื่อง Cloud L4 GPU $C_{\text{hour, 1x}} = \$0.85/\text{hr}$ และแบบ Production HA 2 ใบ $C_{\text{hour, HA}} = \$1.70/\text{hr}$, อัตราการผลิตโทเคนที่ผ่านเกณฑ์ SLA ของโครงแบบ AWQ + APC คือ $T_{\text{peak}} = 1,450\text{ effective tokens/sec}$ (`~1,320` decode output + `~130` uncached suffix prefill = $5.22\text{M tokens/hr}$), และราคาอ้างอิงของ Enterprise Managed API ภายนอกคือ $P_{\text{API}} = \$0.60 / 1\text{M tokens}$:

$$\text{Cost}_{1\text{M}}(u) = \frac{C_{\text{hour}} \times 1,000,000}{1,450 \times 3,600 \times u}$$

- **1× L4 (`\$0.85/hr`, Single Node):** จุดคุ้มทุน $u_{\text{break-even, 1x}} = \frac{0.1628}{0.60} = \mathbf{27.1\%}$ ที่ระดับการใช้งานเฉลี่ย $u = 50\%$ ต้นทุนอยู่ที่ **`\$0.326 ≈ \$0.33 / 1M tokens`** (ประหยัดกว่า Managed API **`45.7%`**)
- **2× L4 Warm-Standby HA (`\$1.70/hr`, Primary + Secondary):** จุดคุ้มทุน $u_{\text{break-even, HA}} = \mathbf{54.3\%}$ ที่ $u = 50\%$ ต้นทุนอยู่ที่ `\$0.65 / 1M` และที่ $u = 80\%$ ต้นทุนลดเหลือ **`\$0.41 / 1M`** (ประหยัด **`32.2%`**)
- **Platform TCO & 2026 Market Nuance:** เมื่อบวก Platform TCO (`+15–25%` สำหรับ K8s Control Plane, Monitoring, Egress) จุดคุ้มทุน HA ขยับเป็น `~62–68%` และแม้ Serverless 7B API ในปี 2026 จะราคา `\$0.05–\$0.20/1M` แต่ `SiamShield AI` เลือก Self-hosted บน 2× L4 HA เพื่อบังคับ **PDPA Data Sovereignty**, **Deterministic Tail Latency**, และควบคุมโหลดแบบ Two-Tier ได้สมบูรณ์

---

## 3. ตารางเปรียบเทียบทางเลือกเชิงวิศวกรรมใน 3 การตัดสินใจหลัก (3 Core Architectural Decisions)

### Decision 1: กลยุทธ์การบีบอัดโมเดลและการจัดการแคช (`vLLM` V1 Engine Configuration)

| เกณฑ์การประเมิน | ทางเลือก 1A: `Qwen2.5-7B` BF16 (Baseline) | ทางเลือก 1B: External Managed LLM API | ทางเลือก 1C (ที่เลือก): **`Qwen2.5-7B-Instruct-AWQ` (`awq_marlin`) + APC + Chunked Prefill (`2048`)** |
| :--- | :---: | :---: | :---: |
| **ขนาด KV-Cache Pool บน L4 (`22.50 GiB`)** | `3.135 GiB` (`58,700` tokens) | ไม่สามารถควบคุมได้ | **`13.82 GiB` (`258,773` tokens — ใหญ่ขึ้น `4.41×`)** |
| **TTFT p95 / ITL p95 ที่ Concurrency 32** | `6,120 ms` / `96.0 ms` (เกิด Preemption) | `750–1,200 ms` (ขึ้นกับเครือข่ายภายนอก) | **`640 ms` / `23.8 ms` (ผ่านเกณฑ์ SLA 100%)** |
| **ต้นทุนที่ Utilization 50% (`\$/1M tok`)** | `\$1.50 / 1M` (C=32, 315 tok/s) / `\$2.10` (C=16, 225 tok/s; BE `174.9%`) | `\$0.60 / 1M` *(Serverless 7B: `\$0.05–\$0.20`)* | **`\$0.33 / 1M` (1× L4, `-45.7%`, BE `27.1%`) / `\$0.65` (2× HA, BE `54.3%`)** |
| **อธิปไตยข้อมูล (Data Sovereignty / PDPA)** | ข้อมูลอยู่ภายในคลัสเตอร์องค์กร 100% | ข้อมูลต้องส่งออกนอกเครือข่ายองค์กร | **ข้อมูลอยู่ภายในคลัสเตอร์องค์กร 100%** |

---

### Decision 2: สถาปัตยกรรมการแยกโหลด `tier-realtime` vs `tier-batch` และการคุ้มครองข้อมูล PDPA

| เกณฑ์การประเมิน | ทางเลือก 2A: แยกการ์ดจอขาดจากกัน (1 L4 Realtime + 1 L4 Batch) | ทางเลือก 2B: แชร์พูลเดียวกันผ่าน K8s Service Round-Robin | ทางเลือก 2C (ที่เลือก): **`LiteLLM Proxy` Tier Shaper + Layer-1 PDPA Pre-Filter + GAIE `InferenceObjective` (`priority: 100` vs `-10`)** |
| :--- | :---: | :---: | :---: |
| **ความพร้อมใช้งานเมื่อพอดหลักล่ม (HA)** | ไม่มี HA สำหรับ Realtime (ล่มทันที) | กระจายโหลดไปพอดที่ค้าง 50% | **สลับเส้นทางทันที (`num_retries: 0`) ใน `< 3.0s` (`stream_timeout`) ไปยัง `vllm-secondary-svc`** |
| **การป้องกัน Noisy Neighbor จากงาน Batch** | แยกขาดแต่ใช้ GPU ไม่คุ้มตอนกลางคืน | งาน Batch แย่งคิวจน Realtime ค้าง | **จำกัด RPM/TPM (`10 RPM`) ของ Batch + GAIE EPP ตัดโหลด `priority: -10` (`Sheddable`) ทันทีเมื่อ KV-Cache `> 85%` เพื่อปกป้อง `priority: 100`** |
| **การป้องกันเลขบัตรประชาชนไทย 13 หลักรั่วไหล** | ไม่มีในตัว ต้องให้แอปจัดการเอง | ไม่มีในตัว | **Layer-1 Fast Regex Pre-Filter (NFKC + Thai digits + contiguous ID) แปลงเป็น `<THAI_ID_REDACTED>` ก่อนลง Redis Cache + Output Hook** |

---

### Decision 3: กลยุทธ์การขยายขนาดอัตโนมัติและการจัดการวงจรชีวิตพอด (Autoscaling & Pod Lifecycle)

| เกณฑ์การประเมิน | ทางเลือก 3A: Kubernetes CPU/Memory HPA + โหลดโมเดลจากอินเทอร์เน็ต | ทางเลือก 3B: Bake โมเดล 5.6 GB ลงใน Docker Image เดียว | ทางเลือก 3C (ที่เลือก): **`KEDA` (`num_requests_waiting` + `kv_cache_usage_perc` + `stabilizationWindowSeconds: 300`) + Shared `hf-model-cache-pvc` + 60s Graceful Drain** |
| :--- | :---: | :---: | :---: |
| **ความแม่นยำในการตรวจจับคอขวด LLM** | ล้มเหลว (CPU อยู่ที่ ~40% แม้คิวรอเต็ม) | ล้มเหลวถ้าใช้ CPU HPA | **แม่นยำ 100% (สเกลทันทีเมื่อคิวรอ `> 5` หรือ KV-Cache `> 0.80` และหน่วง Scale-down 300s กัน Flapping)** |
| **เวลาบูตพอดใหม่ตอน Scale-Out** | `180–240+ วินาที` (ดาวน์โหลดซ้ำทุกครั้ง) | อิมเมจใหญ่ ~16 GB ดึงข้ามโหนดช้า | **`< 10 วินาที` (Mock Pod) / `~35–75 วินาที` (Cloud L4 GPU) จาก `/cache/huggingface`** |
| **คำขอสตรีมมิ่งหลุดตอน Scale-In** | หลุดทันทีเมื่อถูกส่ง `SIGKILL` | หลุดหากไม่ตั้งค่า Drain | **`0 คำขอหลุด` (`preStop: sleep 5` + `terminationGracePeriodSeconds: 60`)** |
