# ตัวอย่างเฉลย: รายงานผลการปรับจูน `vLLM` V1 Engine และการวิเคราะห์ Unit Economics (M3 Sample Solution)

> **Reference Sample Solution (`examples/`):** ใช้ตรวจสอบคณิตศาสตร์และความสมบูรณ์เปรียบเทียบกับรายงานที่ผู้เรียนกรอกเองใน `labs/m3-vllm/optimization-report-template.md`  
> **หมายเหตุตัวเลขจำลอง vs จริง (Modeled / Simulated Reference):** ตัวเลขชุด `--simulate` ด้านล่างอ้างอิงขีดจำกัดฟิสิกส์หน่วยความจำของ NVIDIA L4 (`300 GB/s` GDDR6, Pure Binary `22.50 GiB` ECC-Usable จาก `24.00 GiB` Raw Hardware); ค่าจาก `--live` จริงบน Cloud VM จะแปรผันเล็กน้อยตามเคอร์เนล ไดรเวอร์ และสัดส่วน Shared Prompt

---

## 1. ข้อมูลสภาพแวดล้อมและเวิร์กโหลดที่ใช้ทดสอบ (Test Environment & Workload Profile)

- **ฮาร์ดแวร์เป้าหมาย (Cloud GPU Path):** NVIDIA L4 GPU (`24,576 MiB` = `24.00 GiB` raw hardware, ECC-Usable CUDA VRAM **`22.50 GiB`**, Memory Bandwidth `300 GB/s` GDDR6), 8 vCPU, 32 GB Host RAM (`$0.85/hour` สำหรับ 1× L4; `$1.70/hour` สำหรับ 2× L4 Warm-Standby HA)
- **ฮาร์ดแวร์จำลอง (Local CPU Path):** `Qwen/Qwen2.5-0.5B-Instruct` (`VLLM_CPU_KVCACHE_SPACE=1`, `--max-model-len 2048`, `HF_HOME=/tmp/ai-infra-hf-cache`)
- **โมเดลที่ใช้ทดสอบบน GPU (Canonical Path: `HF_HOME=/cache/huggingface`):**
  - Baseline (Config A & B): `Qwen/Qwen2.5-7B-Instruct` (`--dtype bfloat16`, น้ำหนักพารามิเตอร์ `15.24 GB` = **`14.19 GiB`**, ขีดจำกัด Decode Roofline `15.24 / 300 = 50.8 ms/tok`)
  - Optimized (Config C): `Qwen/Qwen2.5-7B-Instruct-AWQ` (`--quantization awq_marlin`, `--dtype float16`, น้ำหนัก Safetensors จริงบน Hugging Face `~5.60 GB` = **`5.22 GiB`** เพราะเลเยอร์ `embed_tokens` และ `lm_head` ขนาด ~1.09B พารามิเตอร์แบบ Untied คงความละเอียด `FP16`; ขีดจำกัด Decode Roofline `5.60 / 300 = 18.67 ms/tok`)
  - Ada Native FP8 (Config D): `Qwen/Qwen2.5-7B-Instruct` (`--quantization fp8 --kv-cache-dtype fp8`, น้ำหนักจริง `~8.11 GiB`, KV-Cache `28 KiB/token`, ขีดจำกัด Decode Roofline `~27.0 ms/tok`)
- **ลักษณะเวิร์กโหลด (RAG / Enterprise Agent Profile):**
  - Shared System Prompt Prefix: `2,048` โทเคน
  - Unique User Suffix: `128` โทเคน
  - Output Generation Length: `256` โทเคน
  - จำนวนคำขอทดสอบขั้นต่ำต่อระดับ Concurrency: `max(20, conc * 4)` (เพื่อให้คำนวณ `p95` ได้มีนัยสำคัญ)
  - เกณฑ์ SLA ที่ต้องผ่าน: **TTFT p95 < 800 ms** และ **ITL p95 < 30 ms** ที่ระดับ **Concurrency = 32**

---

## 2. ตารางเปรียบเทียบขนาด KV-Cache Pool (Pure Binary `GiB` VRAM Allocation Breakdown)

*(มาตรฐาน Pure Binary `GiB` = $1024^3$ ไบต์ บน ECC-Usable VRAM **`22.50 GiB`** ของการ์ด NVIDIA L4 และขนาด KV-Cache `56 KiB/token` = `57,344 Bytes/token`)*

| รายการหน่วยความจำบน NVIDIA L4 (`22.50 GiB` ECC-Usable / `24.00 GiB` Raw) | Config A & B (`bfloat16`, util `0.85`) | Config C (`awq_marlin`, util `0.92`) | ผลต่างเชิงวิศวกรรม |
| :--- | :---: | :---: | :--- |
| **Total Usable VRAM Budget (`22.50 GiB × util`)** | `19.125 GiB` | `20.70 GiB` | เพิ่มพื้นที่ใช้งานจริง `+1.575 GiB` |
| **Model Weights ($V_{\text{weights}}$ จริงแบบ Untied FP16)** | `14.19 GiB` *(15.24 GB)* | `5.22 GiB` *(~5.60 GB)* | ประหยัด VRAM จากน้ำหนักโมเดล `8.97 GiB` |
| **CUDA Context + Activations + CUDAGraphs (`profile_run`)** | `1.80 GiB` | `1.66 GiB` | ลดขนาด Activation Buffer ลง `-0.14 GiB` |
| **Available KV-Cache Block Pool ($V_{\text{KV\_Pool}}$)** | **`3.135 GiB`** | **`13.82 GiB`** | **ขยายพื้นที่ KV-Cache Pool เพิ่มขึ้น `4.41×`** |
| **Max Concurrent KV Tokens (`56 KiB/token`, 16-tok blocks)** | **`58,700 tokens`** *(3,668 บล็อก)* | **`258,773 tokens`** *(16,173 บล็อก)* | ที่ C=32 No-APC (`77,824 tok`) Config A ล้นแน่นอน |

---

## 3. ตารางผลการทดสอบ Benchmark ที่ระดับ Concurrency 1, 8, 16, 32 (L4 `300 GB/s` Roofline)

> **หมายเหตุ Effective/Blended Throughput (`Config C @ C=32`):** ค่า `1,450.0 tok/s` คือ **Effective/Blended Throughput** (`~1,320 tok/s` decode output + `~130 tok/s` uncached suffix prefill) ซึ่งอยู่ภายใต้เพดาน L4 `300 GB/s` Cascade-KV Roof (`1,551 tok/s`) ที่ `p95 ITL = 23.8 ms`

| โครงแบบ (Configuration) | Concurrency | TTFT p95 (ms) | ITL p95 (ms) | Throughput (tok/s) | Peak `vllm:kv_cache_usage_perc` | Prefix Cache Hit Rate (%) | `vllm:num_preemptions_total` | สถานะ SLA |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **Config A (BF16, No APC)** | 1 | 310.0 | 55.5 | 17.8 | 4.1% | 0.0% | 0 | **FAIL (ITL > 30 ms SLA)** |
| **Config A (BF16, No APC)** | 8 | 980.0 | 60.0 | 130.0 | 33.1% | 0.0% | 0 | FAIL (TTFT/ITL) |
| **Config A (BF16, No APC)** | 16 | 2,450.0 | 68.5 | 225.0 | 66.3% | 0.0% | 0 | FAIL (TTFT/ITL) |
| **Config A (BF16, No APC)** | 32 | 6,120.0 | 96.0 | 315.0 | 100.0% | 0.0% | 47 | **FAIL (Preemption Thrashing)** |
| **Config B (BF16 + APC)** | 16 | 520.0 | 61.0 | 252.0 | 14.0% | 88.5% | 0 | FAIL (ITL > 30 ms — L4 BF16 Floor) |
| **Config B (BF16 + APC)** | 32 | 1,420.0 | 65.5 | 475.0 | 24.4% | 89.1% | 0 | FAIL (TTFT/ITL) |
| **Config C (AWQ + APC + Tune)** | 1 | 195.0 | 22.0 | 44.5 | 0.9% | 89.4% | 0 | PASS |
| **Config C (AWQ + APC + Tune)** | 8 | 280.0 | 22.8 | 342.0 | 2.0% | 88.2% | 0 | PASS |
| **Config C (AWQ + APC + Tune)** | 16 | 390.0 | 24.0 | 650.0 | 3.2% | 88.9% | 0 | PASS |
| **Config C (AWQ + APC + Tune)** | 32 | **640.0** | **23.8** | **1,450.0** *(eff)* | **5.5%** | **89.4%** | **0** | **PASS SLA 100%** |
| **Config D: FP8+FP8KV** | 32 | **680.0** | **29.2** | **1,040.0** | **3.3%** | **89.4%** | **0** | **PASS SLA (Ada Native FP8 + 2× KV)** |

---

## 4. การวิเคราะห์เศรษฐศาสตร์ต่อหน่วย (Unit Economics, HA Multiplier & 2026 Market Nuance)

### สูตรการคำนวณ
$$\text{Cost}_{1\text{M}}(u) = \frac{C_{\text{hour}} \times 1,000,000}{T_{\text{peak}} \times 3,600 \times u}$$

โดยที่:
- $C_{\text{hour}} = \$0.85/\text{hour}$ (1× Cloud L4 GPU Instance) และ $C_{\text{hour, HA}} = \$1.70/\text{hour}$ (2× L4 Warm-Standby HA สำหรับ Production 99.9% SLA)
- ราคาอ้างอิงของ Enterprise Managed Commercial API ($P_{\text{API}}$) = $\$0.60 / 1\text{M tokens}$
- อัตราการผลิตโทเคนเปรียบเทียบ:
  - $T_{\text{peak, A}} = 225\text{ tokens/sec}$ (Config A ที่ C=16 ก่อนเกิด Preemption; Break-even `174.9%` — ไม่คุ้มทุนในทุกกรณี)
  - $T_{\text{peak, B}} = 475\text{ tokens/sec}$ (Config B ที่ C=32; Break-even `82.8%`)
  - $T_{\text{peak, D}} = 1,040\text{ tokens/sec}$ (Config D FP8+FP8KV ที่ C=32; Break-even `37.8%`)
  - $T_{\text{peak, C}} = 1,450\text{ effective tokens/sec}$ (Config C ที่ C=32 ผ่านทุกเกณฑ์ SLA; 1× L4 Break-even **`27.1%`**, 2× L4 HA Break-even **`54.3%`**)

### ตารางต้นทุนต่อ 1 ล้านโทเคนตามระดับการใช้งานจริง (1× L4 vs 2× L4 Warm-Standby HA)

| ระดับการใช้งานเฉลี่ย ($u$) | ปริมาณโทเคนต่อชั่วโมง (Config C) | 1× L4 Config C (\$/1M tok) | 2× L4 HA Config C (\$/1M tok) | Managed API (\$/1M tok) | ส่วนประหยัดสุทธิเทียบกับ API (`$0.60/1M`) |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **10%** | `0.52M tok/hr` | `$1.63` | `$3.26` | **`$0.60`** | แพงกว่า API (ควรใช้ Serverless/API หรือ Scale-to-Zero) |
| **27.1% (1× L4 Break-even)** | `1.42M tok/hr` | **`$0.60`** | `$1.20` | **`$0.60`** | คุ้มทุนพอดีสำหรับ 1× L4 (`2× L4 HA` ยังแพงกว่า API) |
| **50%** | `2.61M tok/hr` | **`$0.33`** *(`$0.326`)* | `$0.65` | `$0.60` | 1× L4 ประหยัด **`45.7%`** (`-$0.274/1M`); 2× HA แพงกว่า `8.6%` |
| **54.3% (2× HA Break-even)** | `2.83M tok/hr` | `$0.30` | **`$0.60`** | **`$0.60`** | จุดคุ้มทุนของ **2× L4 Warm-Standby HA (`$1.70/hr`)** |
| **80%** | `4.18M tok/hr` | **`$0.20`** *(`$0.204`)* | **`$0.41`** *(`$0.407`)* | `$0.60` | 1× L4 ประหยัด **`66.1%`**; 2× L4 HA ประหยัด **`32.2%`** |
| **100%** | `5.22M tok/hr` | **`$0.16`** *(`$0.163`)* | **`$0.33`** *(`$0.326`)* | `$0.60` | 1× L4 ประหยัด **`72.9%`**; 2× L4 HA ประหยัด **`45.7%`** |

> **ข้อพิจารณา Platform TCO และราคาตลาดปี 2026:**
> 1. **Platform TCO Overhead (`+15–25%`):** ต้นทุนจริงใน Production ต้องบวกค่า Kubernetes Control Plane, Nat/Egress, Prometheus/Grafana และวิศวกรรมดูแลระบบเพิ่มอีก `~15–25%` (ทำให้จุดคุ้มทุนจริงของ 1× L4 ขยับจาก `27.1%` เป็น `~31–34%` และ 2× L4 HA เป็น `~62–68%`)
> 2. **2026 Serverless 7B API Pricing Nuance:** ผู้ให้บริการ Serverless Open-Weight 7B ในปี 2026 (เช่น Fireworks, Together, DeepInfra, Groq) เสนอราคาอยู่ที่ **`$0.05–$0.20 / 1M tokens`** ซึ่งต่ำกว่าการเช่า L4 เองเมื่อวัดเฉพาะราคาโทเคนดิบ ดังนั้นการโฮสต์ `vLLM` เองบน L4 ในองค์กรไทยจึงต้องให้เหตุผลร่วมกันระหว่าง **PDPA / Data Sovereignty**, **Deterministic Tail Latency (ไม่มี Noisy Neighbor ภายนอก)** และ **Sustained High Utilization (`> 54.3%` บน 2× L4 HA)**

---

## 5. ข้อสรุปและคำแนะนำสำหรับการนำไปใช้งานจริง (Production Recommendation)

1. **บังคับใช้ Config C (`Qwen/Qwen2.5-7B-Instruct-AWQ` + `--quantization awq_marlin` + `--gpu-memory-utilization 0.92` + `--enable-prefix-caching` + `--max-num-batched-tokens 2048` ผ่าน `values-cloud-gpu-7b-awq.yaml`) เป็นมาตรฐาน Production** เนื่องจากขยาย KV-Cache Pool ขึ้น **`4.41×`** (`58,700` → **`258,773 tokens`** บน `22.50 GiB` ECC-usable L4), กำจัด Preemption เหลือ `0`, คุม `ITL p95 = 23.8 ms`, และประหยัดต้นทุน **`45.7%`** (`$0.326 ≈ $0.33/1M`) ที่ `u=50%` (1× L4) หรือ **`32.2%`** ที่ `u=80%` บน **2× L4 HA**
2. **มีทางเลือก Config D (`--quantization fp8 --kv-cache-dtype fp8`) เป็น Quality Fallback** หาก `eval_thai_quality.py` พบว่า AWQ INT4 ทำให้คุณภาพภาษาไทยหรือ JSON Schema ลดลงเกินเกณฑ์ โดยยังคงผ่าน SLA (`TTFT 680.0 ms`, `ITL 29.2 ms`, `1,040.0 tok/s`, KV Usage เพียง `3.3%`)
3. **ตั้งค่าขีดจำกัดการรับโหลดต่อ Pod ที่ Concurrency = 32** และส่งสัญญาณ `vllm:kv_cache_usage_perc` (`> 0.80`) และ `vllm:num_requests_waiting` (`> 5` ต่อ Pod หรือ `> 10` รวมทั้งคลัสเตอร์) ให้แก่ AI Gateway (บทที่ 4) และ KEDA Autoscaler (บทที่ 5)
