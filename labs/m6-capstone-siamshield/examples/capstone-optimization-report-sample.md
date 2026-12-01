# รายงานผลการปรับจูนประสิทธิภาพแบบ 2 ระดับ (Sample Reference) ของ `Project SiamShield AI` (`CAPSTONE-DOD-003-SAMPLE`)

- **รหัสเอกสาร:** `CAPSTONE-DOD-003-SAMPLE`
- **สถานะ:** Worked Reference Sample (เปรียบเทียบหลังกรอก `reports/capstone-optimization-report.md` ด้วยตนเอง)
- **คลัสเตอร์และเนมสเปซ:** `ai-platform-local` (`ai-platform`)
- **โมเดลและฮาร์ดแวร์เป้าหมาย:** `Qwen/Qwen2.5-7B-Instruct-AWQ` บน 1–2× NVIDIA L4 GPUs (24GB VRAM, `300 GB/s`)

---

## 1. โจทย์และสมมติฐานการทดลอง (Baseline vs Hypothesis)

### 1.1 สภาพแวดล้อมตั้งต้น (Baseline: Unisolated BF16 Stack)
- รันโมเดล `Qwen/Qwen2.5-7B-Instruct` (`bfloat16`, `--gpu-memory-utilization 0.85`, `--no-enable-prefix-caching`)
- ทั้งทราฟฟิก `tier-realtime` (Concurrency 16) และ `tier-batch` (Concurrency 32) ยิงเข้า `vllm-primary-svc:8000` โดยตรงผ่าน Kubernetes Service แบบ Round-Robin ไร้ชั้นกรองโควตา ไร้ Redis Cache และใช้ CPU HPA

### 1.2 สมมติฐานการปรับจูน (Two-Tier Optimization Hypothesis)
- การเปลี่ยนเป็น **`Qwen/Qwen2.5-7B-Instruct-AWQ` (`--quantization awq_marlin`, `--gpu-memory-utilization 0.92`, `--enable-prefix-caching`, `--max-num-batched-tokens 2048`)** ร่วมกับการตั้งค่า **`LiteLLM Proxy`** (กำหนดโควตา Model Pool `120 RPM` และแยก Virtual Key `realtime-team` `100 RPM` vs `batch-team` `10 RPM`, เปิด Pre-call PDPA Redaction, เปิด Redis Exact Cache, ตั้ง `num_retries: 0` + `stream_timeout: 3.0s` Failover) และ **`K8s EPP` + `KEDA`** จะสามารถรักษาค่า `TTFT p95 < 800 ms` และ `ITL p95 < 30 ms` ของ `tier-realtime` ได้ 100% แม้เกิดพายุคำขอจาก `tier-batch`

---

## 2. ตารางผลการวัดค่าเปรียบเทียบ (Before vs After Measurement Table)

> [!NOTE]
> **Modeled / Simulated Reference (Rule 10 Transparency):** ตัวเลขในตารางด้านล่างเป็นค่าอ้างอิงจากแบบจำลอง Pure Binary `GiB` บนการ์ด NVIDIA L4 (`22.50 GiB` ECC-usable / `300 GB/s`) และ `siamshield_simulator.py` เพื่อใช้เป็นตัวอย่างเปรียบเทียบก่อนผู้เรียนรันวัดค่าจริงบน Local Mock/GPU หรือ Cloud L4 (`--live`) ด้วยตนเอง

| ตัวชี้วัด (End-to-End Metric under Mixed Realtime + Batch Load) | Baseline: Unisolated BF16 Stack | Optimized: `SiamShield AI` Two-Tier Stack | เกณฑ์เป้าหมาย (Target SLO) | ผลการประเมิน |
| :--- | :---: | :---: | :---: | :---: |
| **KV-Cache Pool Capacity per L4 GPU (Modeled, Pure Binary `GiB`)** | `3.135 GiB` (~58,700 tok) | **`13.82 GiB` (`258,773 tokens`)** | `> 12.0 GiB` | **PASS (`4.41×` / `+341%`)** |
| **`tier-realtime` TTFT p95 (ms, Steady-State)** | `6,420 ms` | **`640.0 ms`** | `< 800 ms` | **PASS (-90.0%)** |
| **`tier-realtime` ITL p95 (ms)** | `96.0 ms` | **`23.8 ms`** | `< 30 ms` | **PASS (-75.2%)** |
| **`tier-realtime` Availability under Primary Hang** | `84.2%` | **`100.0%` (Failover transient `~3.1–3.6s`)** | `>= 99.9%` | **PASS** |
| **Automatic Prefix Cache (APC) Hit Rate (%)** | `0.0%` | **`89.4%`** | `>= 70.0%` | **PASS** |
| **Gateway Redis Exact Cache Hit Rate (%)** | `0.0%` | **`25.0%` (`4.2 ms` latency)** | `>= 15.0%` | **PASS** |
| **Preemptions (`vllm:num_preemptions_total`)** | `52` (Thrashing) | **`0`** | `0` | **PASS** |
| **Layer-1 PDPA Regex Pre-Filter (Thai 13-Digit ID)** | `0%` masked (Raw PII) | **`100%` masked (`<THAI_ID_REDACTED>`)** *(Layer-1 Defense-in-Depth)* | `0.0%` regex-pattern leak | **PASS** |
| **KEDA Scale-Out Ready Time (Warm `HF_HOME=/cache/huggingface` PVC)** | `195.0 s` (Cold Hub) | **`8.5 s`** *(Mock Pod; Cloud L4 GPU ~45–75 s)* | `< 30.0 s (Mock) / < 90.0 s (GPU)` | **PASS** |
| **Unit Cost @ 50% Utilization (`$0.85/hr` 1× L4; 2× L4 HA = `54.3%` BE)** | `$1.21 / 1M tok` | **`$0.33 / 1M tok` (`-45.7%` vs `$0.60/1M`, 1× BE `27.1%`)** | `< $0.60 / 1M tok` | **PASS (-72.7% vs Baseline)** |

---

## 3. คำอธิบายกลไกเชิงวิศวกรรม (Engineering Mechanics Explanation)

1. **การขยาย KV-Cache Pool `4.41×` ด้วย AWQ 4-bit + `0.92` Memory Utilization (Pure Binary `GiB` บน `22.50 GiB` ECC-Usable L4):** ลดขนาดน้ำหนักโมเดลจาก `14.19 GiB` (`15.24 GB` BF16) ลงเหลือ `5.22 GiB` (`~5.60 GB` รวม untied FP16 `embed_tokens` + `lm_head`) คืนพื้นที่ให้ PagedAttention จัดสรรบล็อก KV-Cache เพิ่มจาก `3.135 GiB` (`58,700 tokens`) เป็น **`13.82 GiB` (`258,773 tokens`)** กำจัดอาการ Preemption Thrashing (`vllm:num_preemptions_total = 0`)
2. **การปกป้อง `tier-realtime` 3 ชั้น (Defense-in-Depth Traffic Shaping):**
   - ชั้นที่ 1: `LiteLLM Proxy` บล็อกคำขอส่วนเกินของ `batch-team` (`10 RPM`) ด้วย `HTTP 429` และกรองข้อมูลส่วนบุคคลระดับ **Layer-1 Fast Regex Pre-Filter** (`PDPAPIIMasker` ที่ Normalize NFKC/เลขไทย/Zero-width ก่อนแทนด้วย `<THAI_ID_REDACTED>` คู่กับ Defense-in-Depth NER + Output Redaction + Audit Log)
   - ชั้นที่ 2: `Endpoint Picker (EPP)` สั่งตัดโหลด `Sheddable` (`tier-batch`, `priority: -10`) เมื่อ `vllm:kv_cache_usage_perc > 0.85`
   - ชั้นที่ 3: `vLLM` V1 Unified Chunked Prefill (ตั้ง `--max-num-batched-tokens 256–512` เมื่อรัน Mixed Batch บน L4 `121 TFLOPS` หรือแยก Dedicated/Disaggregated Prefill Replica เพื่อให้ `ITL p95 < 30 ms` เสมอ)
3. **เศรษฐศาสตร์หน่วยผลิตแบบซื่อสัตย์ (Single-Node vs 2× L4 HA):** ที่ `u=50%` บน 1× L4 (`$0.85/hr`, Effective Blended Throughput `1,450 tok/s`) ต้นทุนอยู่ที่ `$0.326/1M ≈ $0.33 / 1M` (ประหยัด **`45.7%`** เทียบกับ Managed API `$0.60/1M`, Break-even `27.1%`) ส่วนการรัน **2× L4 Warm-Standby HA (`$1.70/hr`)** มีจุดคุ้มทุนที่ **`54.3%`** (`$0.65/1M` ที่ `u=50%` ก่อนหัก Platform TCO `+15–25%`) ซึ่งต้องประเมินเทียบกับราคา Serverless 7B ปี 2026 (`$0.05–$0.20/1M`) ในงานที่ไม่มีข้อกำหนด PDPA/Data Residency
