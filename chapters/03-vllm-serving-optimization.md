# บทที่ 3: การเพิ่มประสิทธิภาพเอ็นจินเสิร์ฟโมเดลด้วย `vLLM` (Model Serving & `vLLM` Optimization)

> **Milestone M3 (สัปดาห์ที่ 5–6):** เปลี่ยนจากการรันโมเดลแบบพื้นฐานที่กินหน่วยความจำสูงและรองรับผู้ใช้พร้อมกันได้น้อย ไปสู่การปรับจูน **`vLLM` V1 Engine** เชิงลึก (PagedAttention, Continuous Batching, Unified Chunked Prefill, Automatic Prefix Caching, และ Quantization AWQ/FP8) พร้อมวิเคราะห์ **เศรษฐศาสตร์ต่อหน่วย (Unit Economics: Cost per 1M Tokens)** และจุดคุ้มทุนระหว่างการเช่า Cloud GPU กับการเรียก Managed API

---

## สารบัญ (Table of Contents)

1. [Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives)
2. [Architecture Overview](#2-architecture-overview)
3. [Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math)
4. [Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution)
5. [Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills)
6. [Optimization Exercise](#6-optimization-exercise)
7. [Architecture Decision Record (ADR) & Cost/Handoff Documentation](#7-architecture-decision-record-adr--costhandoff-documentation)
8. [Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers)
9. [ตรวจสอบความสำเร็จของบทที่ 3 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-3-verification-command)

---

## 1. Executive Summary & Learning Objectives

ในบทที่ 2 เราได้สร้าง Helm Chart (`charts/ai-inference-service/`) ที่ผูก `HF_HOME=/cache/huggingface` เข้ากับ PersistentVolumeClaim (`hf-model-cache-pvc`) และตั้งค่า Startup Probe เพื่อรองรับเวลาโหลดน้ำหนักโมเดลเข้าสู่ VRAM เรียบร้อยแล้ว อย่างไรก็ตาม การนำโมเดลระดับ `Qwen/Qwen2.5-7B-Instruct` ขึ้นเสิร์ฟด้วยค่าพารามิเตอร์แบบไม่เข้าใจกลไกภายในของ `vLLM` มักนำไปสู่ปัญหาคอขวด 3 ประการในระบบ Production จริง:

1. **KV-Cache Exhaustion & Preemption Thrashing:** เมื่อโหลดโมเดลในความละเอียด `bfloat16` (ใช้ VRAM `14.19 GiB` / `15.24 GB` บนการ์ด NVIDIA L4 ที่มี ECC-Usable VRAM `22.50 GiB` จาก `24.00 GiB` Raw Hardware) พื้นที่ว่างสำหรับเก็บ KV-Cache จะเหลือเพียง `3.135 GiB` (`58,700 tokens` ที่ `--gpu-memory-utilization 0.85`) เมื่อมีผู้ใช้ส่งคำขอพร้อมกัน (Concurrency = 32 โดยไม่เปิด APC ต้องใช้ `77,824 tokens`) พื้นที่ KV-Cache จะล้นทันที (`vllm:kv_cache_usage_perc` พุ่งแตะ `1.0`) ทำให้เอ็นจินต้องสั่งยกเลิกและคำนวณซ้ำ (Recompute Preemption) ส่งผลให้หางเวลาแฝง (p99 Latency) พุ่งทะลุ SLA
2. **Prefill-Decode Interference (Head-of-Line Blocking):** คำขอที่มี Prompt ยาว (เช่น RAG Context 4,096 โทเคน) จะแย่งหน่วยประมวลผล Compute ของ GPU ในช่วง Prefill จนทำให้คำขออื่นๆ ที่กำลังสร้างคำตอบทีละโทเคน (Decode phase) เกิดอาการกระตุก (Inter-Token Latency หรือ ITL พุ่งสูง)
3. **ความเข้าใจคลาดเคลื่อนเรื่อง `--max-model-len` vs ขนาด KV-Cache Pool:** วิศวกรจำนวนมากเข้าใจผิดว่าการลดค่า `--max-model-len` จาก `32768` ลงเหลือ `4096` จะทำให้มีพื้นที่ VRAM สำหรับ KV-Cache เพิ่มขึ้น ทั้งที่ในความเป็นจริง ขนาดของ KV-Cache Pool ถูกกำหนดตายตัวตั้งแต่ตอนบูตด้วยค่า `--gpu-memory-utilization` และขนาดของ Model Weights (ซึ่งลดลงได้ด้วย Quantization เช่น AWQ/FP8) ส่วน `--max-model-len` มีหน้าที่ให้ผ่านการตรวจสอบตอนเริ่มต้น (Startup Validation) และป้องกันไม่ให้คำขอเดียวที่ยาวผิดปกติผูกขาดบล็อกทั้งหมดใน Pool

### วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)

เมื่อจบบทเรียนนี้ คุณจะสามารถ:
- อธิบายสถาปัตยกรรมภายในของ **`vLLM` V1 Engine** (การแยกโปรเซส API Server, EngineCore, และ GPU Worker) รวมถึงพฤติกรรมค่าเริ่มต้นของ V1 ที่เปิดใช้ **Automatic Prefix Caching (APC)** และ **Unified Chunked Prefill** มาให้ตั้งแต่ต้น
- คำนวณขนาดบล็อกของ **PagedAttention** และพิสูจน์เชิงตัวเลขว่าทำไมการใช้ **Quantization (AWQ 4-bit / FP8)** ร่วมกับการขยับ `--gpu-memory-utilization` จาก `0.85` เป็น `0.92` จึงขยายความจุ KV-Cache Pool ได้มากกว่า **3 เท่า**
- ปรับจูนความสมดุลระหว่าง **TTFT (Time-To-First-Token)** และ **ITL (Inter-Token Latency)** ด้วยพารามิเตอร์ `--max-num-batched-tokens` และ `--max-num-seqs`
- รันชุดทดสอบโหลดมาตรฐานด้วย `vllm bench serve` (และสคริปต์จำลองในโหมด Local CPU) เพื่อวัดผลเปรียบเทียบระหว่าง **Config A (Baseline BF16)**, **Config B (APC Enabled)**, และ **Config C (AWQ + Tuned Token Budget)**
- คำนวณ **เศรษฐศาสตร์ต่อหน่วย (Unit Economics: Cost per 1M Tokens)** และหาจุดคุ้มทุน (**Break-even Utilization %**) เพื่อตัดสินใจทางสถาปัตยกรรมว่าเมื่อใดควรโฮสต์ `vLLM` เองบน Kubernetes และเมื่อใดควรใช้ Managed API

---

## 2. Architecture Overview

### 2.1 สถาปัตยกรรมภายในของ `vLLM` V1 Engine (Multiprocessing & Unified Scheduler)

ใน `vLLM` สถาปัตยกรรม V1 (มาตรฐานตั้งแต่รุ่น `v0.8+`) ได้รื้อโครงสร้างเดิมของ V0 ออกทั้งหมด เพื่อแก้ปัญหาคอขวดของ Python Global Interpreter Lock (GIL) โดยแยกการทำงานออกเป็น 3 โปรเซสหลักที่สื่อสารกันผ่าน ZeroMQ (IPC) และใช้ **Unified Scheduler** ที่มองทุกคำขอเป็นเพียง "ลำดับของโทเคนที่ต้องประมวลผลในรอบนี้ (Token Budget)" โดยไม่แยกเฟส Prefill และ Decode ออกจากกันอย่างแข็งทื่ออีกต่อไป

```mermaid
flowchart TB
    subgraph ClientLayer["Client & Gateway Layer"]
        Client["OpenAI-Compatible Client / vllm bench serve"]
    end

    subgraph vLLMPod["Kubernetes Pod: vllm-primary (Service Port: 8000)"]
        subgraph APIServerProc["Process 1: Async API Server (FastAPI / Uvicorn)"]
            HTTP["HTTP /v1/chat/completions & /metrics"]
            Tokenizer["Async Tokenizer & Detokenizer Pool"]
        end

        subgraph EngineCoreProc["Process 2: EngineCore (CPU Isolated Loop)"]
            UniSched["Unified V1 Scheduler\n(Token Budget = max_num_batched_tokens)"]
            BlockMgr["PagedAttention Block Manager\n+ SHA-256 Prefix Hash Table (APC)"]
            WaitQ["Waiting Queue\n(vllm:num_requests_waiting)"]
            RunQ["Running Batch\n(vllm:num_requests_running)"]
        end

        subgraph GPUWorkerProc["Process 3: GPU Worker (CUDA Execution & VRAM)"]
            ModelRunner["CUDAGraph Model Runner\n(BF16 / AWQ-Marlin / FP8 Kernels)"]
            VRAMWeights["Model Weights VRAM\n(BF16: 14.19 GiB vs AWQ: 5.22 GiB)"]
            VRAMKVCache["Pre-allocated KV-Cache Block Pool\n(vllm:kv_cache_usage_perc)"]
        end

        subgraph StorageVol["Persistent Volume (hf-model-cache-pvc)"]
            HFCache["HF_HOME=/cache/huggingface\n(Pre-downloaded Safetensors)"]
        end
    end

    Client -->|"POST /v1/chat/completions (SSE)"| HTTP
    HTTP --> Tokenizer
    Tokenizer <-->|"ZeroMQ IPC (Token IDs)"| UniSched
    UniSched --> WaitQ
    WaitQ -->|"Allocate Blocks"| BlockMgr
    BlockMgr --> RunQ
    RunQ -->|"Schedule Batch Metadata"| ModelRunner
    HFCache -.->|"Startup Load"| VRAMWeights
    ModelRunner --> VRAMWeights
    ModelRunner <-->|"Read/Write 16-Token Blocks"| VRAMKVCache
```

### 2.2 การเชื่อมต่อไร้รอยต่อจาก Helm Chart ในบทที่ 2 สู่การเสิร์ฟจริงในบทที่ 3

เพื่อให้การตั้งค่าในบทที่ 3 ต่อยอดจาก `labs/m2-k8s-gpu/charts/ai-inference-service/` ได้โดยตรง เราสามารถสรุปจุดเชื่อมต่อสำคัญระหว่างไฟล์ `values.yaml` ของบทที่ 2 กับพารามิเตอร์ของ `vLLM` ในบทที่ 3 ได้ดังนี้:

| องค์ประกอบใน Helm Chart (`values.yaml` บทที่ 2) | ค่ามาตรฐาน (SSOT) | บทบาทในการปรับจูน `vLLM` (บทที่ 3) |
| :--- | :--- | :--- |
| `service.name` & `service.port` | `vllm-primary-svc` พอร์ต `8000` | ชื่อ Kubernetes Service และพอร์ตมาตรฐานที่ `vllm serve` เปิดให้บริการ `/v1/chat/completions` (`http://vllm-primary-svc.ai-platform.svc.cluster.local:8000/v1`) และ `/metrics` |
| `modelCache.mountPath` & `modelCache.pvcName` | `/cache/huggingface` (`hf-model-cache-pvc`) | ผูกเข้ากับตัวแปร `HF_HOME` เพื่อเก็บไฟล์โมเดล `Qwen/Qwen2.5-7B-Instruct` และ `Qwen/Qwen2.5-7B-Instruct-AWQ` โดยไม่ต้องดาวน์โหลดใหม่เมื่อรีสตาร์ท Pod |
| `probes.startup` | `failureThreshold: 36`, `periodSeconds: 5` (180s) | ป้องกัน `kubelet` สั่งฆ่า Pod ระหว่างที่ `vLLM` กำลังโหลด Safetensors, รัน `profile_run` เพื่อวัดขนาด KV-Cache, และคอมไพล์ `CUDAGraph` |
| `model.*` & `vllmArgs` (ใน `values-cloud-gpu-7b-awq.yaml`) | อาร์กิวเมนต์ส่งเข้าคอนเทนเนอร์ `vLLM` | จุดที่เราจะปรับจูน `model.id`, `model.gpuMemoryUtilization`, `model.maxModelLen`, และแฟล็กเสริมใน `vllmArgs` (`--quantization=awq_marlin`, `--enable-prefix-caching`, `--max-num-batched-tokens=2048`) |

---

## 3. Core Theory & Deep-Dive Engineering Math

### 3.1 PagedAttention และการกำจัด Memory Fragmentation

ในระบบเสิร์ฟโมเดลยุคแรก (เช่น HuggingFace Text Generation Inference รุ่นดั้งเดิม หรือ PyTorch มาตรฐาน) เมื่อคำขอเข้ามาพร้อมค่า `max_model_len = 8192` ระบบจะต้องจองพื้นที่หน่วยความจำใน VRAM แบบต่อเนื่องกัน (Contiguous Memory Tensor) ขนาด $8,192$ โทเคนล่วงหน้าทันที แม้ว่าผู้ใช้จะถามคำถามสั้นๆ เพียง $100$ โทเคนและได้คำตอบ $200$ โทเคนก็ตาม

สิ่งนี้ทำให้เกิดปัญหาความสูญเสียหน่วยความจำ 2 รูปแบบ:
1. **Internal Fragmentation:** พื้นที่อีก $8,192 - 300 = 7,892$ โทเคนที่จองไว้ถูกปล่อยว่างโดยที่คำขออื่นไม่สามารถเข้ามาใช้ร่วมได้
2. **External Fragmentation:** เมื่อมีคำขอเข้า-ออกด้วยขนาดต่างกัน พื้นที่ว่างใน VRAM จะถูกซอยย่อยจนไม่สามารถจอง Tensor ก้อนใหญ่แบบต่อเนื่องได้ แม้จะมี VRAM รวมกันเพียงพอก็ตาม (ทำให้สูญเสียพื้นที่ VRAM ไปถึง 60%–80%)

**PagedAttention** ใน `vLLM` นำแนวคิด **Virtual Memory & Paging** ของระบบปฏิบัติการ (OS) มาใช้กับ KV-Cache:
- แบ่งพื้นที่ KV-Cache Pool ทั้งหมดออกเป็น **Physical KV Blocks** ขนาดคงที่ โดยค่าเริ่มต้นคือ **$B = 16$ โทเคนต่อบล็อก**
- เมื่อคำขอเข้ามา `EngineCore` จะจัดสรรบล็อกให้ **เฉพาะเท่าจำนวนโทเคนที่มีอยู่จริง** และเมื่อสร้างโทเคนใหม่จนเต็มบล็อกที่ 16 จึงค่อยขอจัดสรรบล็อกถัดไปจาก Free Block List โดยที่บล็อกเหล่านั้นไม่จำเป็นต้องเรียงติดกันใน Physical VRAM
- **ผลลัพธ์ทางคณิตศาสตร์:** ความสูญเสียแบบ Internal Fragmentation จะเกิดขึ้นเฉพาะในบล็อกสุดท้ายของแต่ละคำขอเท่านั้น ซึ่งมีค่าไม่เกิน $B - 1 = 15$ โทเคนต่อคำขอ (น้อยกว่า 4% ของหน่วยความจำทั้งหมด)

```mermaid
flowchart LR
    subgraph LogicalView["Logical Token Sequence (Request A: Shared System Prompt + User Query)"]
        L0["Logical Block 0\nTokens 0..15 (System)"]
        L1["Logical Block 1\nTokens 16..31 (System)"]
        L2["Logical Block 2\nTokens 32..40 (User + Gen)"]
    end

    subgraph BlockTable["Page Table & Prefix Hash Cache"]
        PT0["Hash(B0) -> Physical Block #42 (Ref=2)"]
        PT1["Hash(B0+B1) -> Physical Block #07 (Ref=2)"]
        PT2["Unsealed -> Physical Block #91 (Ref=1)"]
    end

    subgraph PhysicalVRAM["Physical GPU VRAM (Non-Contiguous KV-Cache Block Pool)"]
        P07["Physical Block #07\n(Shared Prefix)"]
        P12["Physical Block #12\n(Free)"]
        P42["Physical Block #42\n(Shared Prefix)"]
        P91["Physical Block #91\n(Req A Decode)"]
    end

    L0 --> PT0 --> P42
    L1 --> PT1 --> P07
    L2 --> PT2 --> P91
```

### 3.2 พฤติกรรมเริ่มต้นของ `vLLM` V1 Engine (V1 Default Behaviors & Preemption)

การทำความเข้าใจความแตกต่างระหว่าง `vLLM` V0 และ **V1 Engine** เป็นหัวใจสำคัญในการปรับจูนและตอบคำถามสัมภาษณ์ระดับ Production:

1. **Automatic Prefix Caching (APC) เปิดเป็นค่าเริ่มต้น (`--enable-prefix-caching` is ON by default):**
   - ใน V1 ทุกๆ บล็อกที่เต็ม 16 โทเคนจะถูกคำนวณค่าแฮชแบบลูกโซ่:
     $$\text{BlockHash}_i = \text{SHA256}(\text{BlockHash}_{i-1} \parallel \text{TokenIDs}_{16i \dots 16i+15})$$
   - หากคำขอใหม่มี System Prompt หรือเอกสาร RAG ตอนต้นตรงกับบล็อกที่มีอยู่ใน VRAM แล้ว (แม้จะมี Reference Count เป็น 0 แต่ยังไม่ถูก Evict ออกตามนโยบาย LRU) `vLLM` จะชี้ Page Table ไปยัง Physical Block เดิมทันทีโดยไม่ต้องคำนวณ Prefill ซ้ำ!
   - **ข้อควรระวังในการทำ Benchmark:** หากต้องการวัดประสิทธิภาพ Baseline แบบไม่มี Prefix Cache บน `vLLM` V1 คุณ **ต้อง** ส่งแฟล็ก `--no-enable-prefix-caching` อย่างชัดเจน มิฉะนั้นการรันซ้ำจะมี APC ทำงานอยู่เบื้องหลังเสมอ
   - **การวัดผล Prometheus Metrics (V1):** ใน V1 อัตราการเกิด Cache Hit จะไม่ใช้เกจสำเร็จรูป แต่ต้องคำนวณจากอัตราส่วนของ Counter สองตัวที่มีหน่วยเป็น **จำนวนโทเคน (Tokens)**:
     $$\text{Prefix Cache Hit Rate} = \frac{\Delta \texttt{vllm:prefix\_cache\_hits\_total}}{\Delta \texttt{vllm:prefix\_cache\_queries\_total}}$$

2. **Unified Chunked Prefill เปิดเป็นค่าเริ่มต้น:**
   - แทนที่จะประมวลผล Prompt ยาว 4,096 โทเคนรวดเดียวจนบล็อกคำขออื่น `vLLM` V1 จะหั่น (Chunk) Prompt ยาวออกเป็นส่วนย่อยตามงบประมาณโทเคน (`--max-num-batched-tokens`) แล้วนำโทเคนช่วง Decode ของคำขออื่นๆ มารวมใน Batch เดียวกัน (Piggybacking)
   - ผลลัพธ์คือ **ITL (Inter-Token Latency)** ของผู้ใช้ที่กำลังอ่านข้อความสตรีมมิ่งจะนิ่งสนิท ไม่เกิดอาการค้างเมื่อมีคำขอใหม่ที่มี Prompt ยาวเข้ามาแทรก

3. **การยกเลิกโหมด `SWAP` และใช้ `RECOMPUTE` เป็นหลักเมื่อเกิด Preemption:**
   - ในยุค V0 เมื่อ KV-Cache เต็ม (`vllm:kv_cache_usage_perc` = `1.0`) เอ็นจินมีตัวเลือกในการย้ายบล็อก KV-Cache ออกไปยัง CPU RAM ผ่านบัส PCIe (`SWAP` mode)
   - ใน **V1 Engine** โหมด `SWAP` แบบดั้งเดิมถูกยกเลิกจากการเป็นกลไกหลักและใช้ **`RECOMPUTE`** แทน เหตุผลทางวิศวกรรมคือ: บัส PCIe Gen4 x16 มีแบนด์วิดท์จริงเพียง ~24–28 GB/s การคัดลอก KV-Cache ไป-กลับระหว่าง VRAM กับ CPU RAM สำหรับหลายคำขอพร้อมกันใช้เวลานานกว่าการโยนบล็อก KV-Cache ของคำขอลำดับท้ายสุดทิ้ง (Evict) แล้วนำ Token IDs ทั้งหมดของคำขอนั้นกลับไปคำนวณ Prefill ใหม่ด้วย FlashAttention บน Tensor Cores (ซึ่งมี Memory Bandwidth บนการ์ด 300–2,000+ GB/s) เมื่อมีพื้นที่ว่าง
   - อย่างไรก็ตาม หากเกิด Preemption ถี่เกินไป (`rate(vllm:num_preemptions_total[1m]) > 0`) ระบบจะเข้าสู่วงจรอุบาทว์ที่เรียกว่า **Preemption Thrashing** (เสียเวลา GPU คำนวณซ้ำไปมาไม่รู้จบ) ซึ่งต้องแก้ด้วยการขยาย KV-Cache Pool หรือจำกัดจำนวนคำขอที่รับเข้า

#### ตารางอ้างอิงชื่อ Prometheus Metrics มาตรฐานของ `vLLM` V1 Engine (Canonical V1 Metrics)

เพื่อให้การมอนิเตอร์ในบทที่ 3, การทำ KV-Cache-Aware Routing ในบทที่ 4 (`mock_vllm_server`), และการทำ KEDA Autoscaling ในบทที่ 5 ใช้ชื่อเมทริกซ์ตรงกัน 100% ทุกตัวอักษร ให้ยึดตารางนี้เป็นมาตรฐานกลาง:

| ชื่อ Prometheus Metric (`vLLM` V1) | ประเภท (Type) | ความหมายและการนำไปใช้งานใน Production |
| :--- | :---: | :--- |
| `vllm:kv_cache_usage_perc` | `Gauge` (`0.0`–`1.0`) | สัดส่วนบล็อก KV-Cache ที่ถูกใช้งานอยู่ (`1.0` = เต็ม 100%) ใช้เป็นสัญญาณหลักของ Endpoint Picker (EPP) และ KEDA |
| `vllm:num_requests_running` | `Gauge` | จำนวนคำขอที่กำลังประมวลผลอยู่ใน Running Batch ปัจจุบัน |
| `vllm:num_requests_waiting` | `Gauge` | จำนวนคำขอที่ติดคิวรออยู่ใน Waiting Queue (ใช้ตั้งกฎ KEDA Scale-out เมื่อเฉลี่ย `> 5` ต่อ Pod หรือรวมทั้งคลัสเตอร์ `> 10`) |
| `vllm:prefix_cache_hits_total` | `Counter` (Tokens) | จำนวนโทเคนสะสมที่พบใน Automatic Prefix Cache (APC) โดยไม่ต้องคำนวณ Prefill ซ้ำ |
| `vllm:prefix_cache_queries_total` | `Counter` (Tokens) | จำนวนโทเคนสะสมทั้งหมดที่ถูกตรวจสอบกับ Automatic Prefix Cache |
| `vllm:num_preemptions_total` | `Counter` | จำนวนครั้งสะสมที่คำขอถูกสั่ง Preempt (`RECOMPUTE`) เนื่องจากพื้นที่ KV-Cache เต็ม |
| `vllm:time_to_first_token_seconds_bucket` | `Histogram` | ฮิสโตแกรมของเวลาแฝงจนถึงโทเคนแรก (TTFT) ใช้คำนวณ `histogram_quantile(0.95, ...)` |
| `vllm:inter_token_latency_seconds_bucket` *(หรือ fallback `vllm:time_per_output_token_seconds_bucket`)* | `Histogram` | ฮิสโตแกรมเวลาแฝงระหว่างโทเคนในเฟส Decode (ITL / TPOT; `vLLM` V1 รุ่นใหม่ใช้ชื่อ `vllm:inter_token_latency_seconds_bucket` เป็นหลัก และเขียน PromQL แบบ fallback `or` เสมอในบทที่ 5) |
| `vllm:generation_tokens_total` | `Counter` (Tokens) | จำนวนโทเคนขาออก (Output Tokens) สะสมที่เอ็นจินสร้างเสร็จสมบูรณ์ |

### 3.3 คณิตศาสตร์การขยายขนาด KV-Cache Pool (Pure Binary `GiB`): ทำไม Quantization + `--gpu-memory-utilization` จึงเป็นตัวจริง (ไม่ใช่ `--max-model-len`)

ให้เราพิสูจน์ด้วยตัวเลขจริงในมาตรฐาน **Pure Binary `GiB` ($1\text{ GiB} = 1024^3 = 1,073,741,824\text{ Bytes}$)** เพื่อไม่ให้เกิดความคลาดเคลื่อนจากการนำหน่วยทศนิยม `GB` ($10^9$) มาลบกับหน่วยไบนารี `GiB` ($1024^3$) สำหรับโมเดล **`Qwen/Qwen2.5-7B-Instruct`** บนการ์ด **NVIDIA L4 GPU** ที่มีสเปกดิบ `24.00 GiB` (`24,576 MiB`) และ **ECC-Usable CUDA VRAM จริง $V_{\text{usable}} = 22.50\text{ GiB}$** (หลังหัก ECC & CUDA Driver Reserve ~`1.50 GiB`):

สถาปัตยกรรมของ `Qwen/Qwen2.5-7B-Instruct`:
- จำนวนพารามิเตอร์ ($P$): $7.62 \times 10^9$ พารามิเตอร์ (โดยมี Untied `embed_tokens` + `lm_head` ขนาด $2 \times 152,064 \times 3,584 \approx 1.09\text{B}$ พารามิเตอร์ที่คงไว้เป็น `FP16` แม้ในเวอร์ชัน AWQ)
- จำนวนเลเยอร์ ($L$): $28$ เลเยอร์
- จำนวน KV Heads ($H_{kv}$): $4$ หัว (ใช้ Grouped-Query Attention โดยที่มี Query Heads $H_q = 28$ หัว)
- มิติของแต่ละ Head ($D_h$): $128$

#### ขั้นที่ 1: คำนวณขนาด KV-Cache ต่อ 1 โทเคน
$$\text{KV}_{\text{bytes/token}} = 2 \times L \times H_{kv} \times D_h \times \text{Bytes}_{\text{dtype}}$$
เมื่อเก็บ KV-Cache ในความละเอียด `bfloat16/float16` ($2$ ไบต์):
$$\text{KV}_{\text{bytes/token}} = 2 \times 28 \times 4 \times 128 \times 2 = 57,344\text{ Bytes} = \mathbf{56\text{ KiB/token}}$$
*(สังเกตว่าด้วยสถาปัตยกรรม GQA ที่มี $H_{kv}=4$ ทำให้ `Qwen2.5-7B` ใช้ KV-Cache ต่อโทเคนเพียง $56\text{ KiB}$ หรือ $0.0547\text{ MiB/token}$ และเมื่อใช้ `--kv-cache-dtype fp8` จะลดลงอีกครึ่งหนึ่งเหลือ $28\text{ KiB/token} = 28,672\text{ Bytes/token}$)*

#### ขั้นที่ 2: เปรียบเทียบพื้นที่ KV-Cache Pool ระหว่าง Baseline (BF16) กับ Optimized (AWQ 4-bit จริง)

สมการการจัดสรรพื้นที่ KV-Cache Pool ตอนที่ `vLLM` เริ่มทำงาน (`profile_run`) ในหน่วย Pure Binary `GiB`:
$$V_{\text{KV\_Pool}} = (V_{\text{usable}} \times U_{\text{gpu}}) - V_{\text{weights}} - V_{\text{activations\_cuda\_overhead}}$$

1. **Config A & B (Baseline BF16, `--gpu-memory-utilization 0.85`):**
   - งบประมาณ VRAM ที่อนุญาตให้ `vLLM` ใช้: $22.50\text{ GiB} \times 0.85 = \mathbf{19.125\text{ GiB}}$
   - ขนาด Model Weights (BF16, $2\text{ B/param}$): $\frac{7.62 \times 10^9 \times 2}{1024^3} = \frac{15.24\text{ GB}}{1.07374} = \mathbf{14.19\text{ GiB}}$
   - พื้นที่ PyTorch/CUDA Context, Activation Peak (ตอนรัน `profile_run`), และ CUDAGraphs: $\approx \mathbf{1.80\text{ GiB}}$
   - **พื้นที่ที่เหลือสำหรับ KV-Cache Pool ($V_{\text{KV\_Pool}}$):**
     $$V_{\text{KV\_Pool, BF16}} = 19.125 - 14.19 - 1.80 = \mathbf{3.135\text{ GiB}}$$
   - **จำนวนโทเคนสูงสุดที่เก็บใน KV-Cache Pool ได้พร้อมกัน:**
     $$N_{\text{tokens, BF16}} = \frac{3.135 \times 1024^3\text{ Bytes}}{57,344\text{ Bytes/token}} \approx \mathbf{58,700\text{ tokens}}\text{ (หรือ } \mathbf{3,668\text{ บล็อก}}\text{ บล็อกละ 16 โทเคน)}$$

2. **Config C (Optimized AWQ 4-bit `Qwen/Qwen2.5-7B-Instruct-AWQ`, `--gpu-memory-utilization 0.92`):**
   - งบประมาณ VRAM ที่อนุญาตให้ `vLLM` ใช้: $22.50\text{ GiB} \times 0.92 = \mathbf{20.70\text{ GiB}}$
   - ขนาด Model Weights จริงบน Hugging Face Safetensors (Untied `embed_tokens` + `lm_head` `1.09B` เป็น `FP16` = `2.18 GB` + Transformer Blocks `6.53B` เป็น `INT4-AWQ` `0.525 B/param` = `3.43 GB` รวม `~5.60 GB`):
     $$V_{\text{weights, AWQ}} = \frac{5.60 \times 10^9}{1024^3} \approx \mathbf{5.22\text{ GiB}}$$
   - พื้นที่ PyTorch/CUDA Context, Activation Peak, และ CUDAGraphs (`profile_run`): $\approx \mathbf{1.66\text{ GiB}}$
   - **พื้นที่ที่เหลือสำหรับ KV-Cache Pool ($V_{\text{KV\_Pool}}$):**
     $$V_{\text{KV\_Pool, AWQ}} = 20.70 - 5.22 - 1.66 = \mathbf{13.82\text{ GiB}}$$
   - **จำนวนโทเคนสูงสุดที่เก็บใน KV-Cache Pool ได้พร้อมกัน:**
     $$N_{\text{tokens, AWQ}} = \frac{13.82 \times 1024^3\text{ Bytes}}{57,344\text{ Bytes/token}} \approx \mathbf{258,773\text{ tokens}}\text{ (หรือ } \mathbf{16,173\text{ บล็อก}}\text{)}$$

> [!IMPORTANT]
> **ข้อสรุปทางวิศวกรรม (Pure Binary `GiB` Audit & Hardware Alignment):**
> 1. **เหตุผลที่ Config A เกิด Preemption Thrashing แน่นอนที่ C=32:** บน ECC-Usable L4 (`22.50 GiB`) โครงแบบ BF16 (`U=0.85`) มีพื้นที่ KV Pool เพียง **`3.135 GiB` (`58,700 tokens`)** แต่ที่ Concurrency = 32 แบบปิด APC (`2,048 + 128 + 256 = 2,432 tokens/req`) ระบบต้องการพื้นที่รวม $32 \times 2,432 = \mathbf{77,824\text{ tokens}}$ ซึ่งเกินความจุ `58,700` โทเคนอย่างชัดเจน (`132.6%`) ทำให้ `vLLM` ต้องสั่ง `RECOMPUTE` Preemption ซ้ำๆ จนค้าง!
> 2. **ขยายความจุ `4.41×` ด้วยตัวเลข Safetensors จริง:** เมื่อเปลี่ยนเป็น **AWQ 4-bit** (`5.22 GiB` น้ำหนักจริงรวม Untied FP16 embeddings) ร่วมกับ `--gpu-memory-utilization 0.92` พื้นที่ KV-Cache Pool ขยายจาก **`3.135 GiB` (`58,700 tokens`)** เป็น **`13.82 GiB` (`258,773 tokens`)** — เพิ่มขึ้น **`4.41×`** (`+341%`) โดยใช้หน่วยฐานสอง `1 GiB = 1024^3 Bytes` ตลอดทั้งสมการไม่มีการผสมหน่วย `GB` กับ `GiB`
> 3. **เทียบกับ `vram_calculator.py` (บทที่ 2):** เครื่องมือคำนวณ Sizing ในบทที่ 2 ใช้ฐาน `22.50 GiB` และน้ำหนัก AWQ `5.22 GiB` ตรงกัน 100% แต่ตั้ง Runtime Overhead แบบ **Conservative Pre-deploy Margin** ที่ **`2.50 GiB`** (`1 replica`) / **`2.20 GiB`** (`multi-replica`, ตรงกับบทที่ 2) / **`0.70 GiB`** (`--enforce-eager`) เพื่อกัน OOM ก่อน Deploy จริง (ได้ `12.98 GiB` KV Headroom / `Max C=59` ที่ `S=4096`) ส่วน `1.80 GiB` / `1.66 GiB` ในหัวข้อนี้คือ Runtime Overhead หลัง `vLLM` V1 จูนผ่าน `profile_run` แล้ว
> 4. ในทางกลับกัน การปรับ `--max-model-len` จาก `8192` ลงเหลือ `4096` **ไม่ได้เพิ่มจำนวนบล็อกใน KV-Cache Pool** เพราะ `vLLM` จองพื้นที่ว่างทั้งหมดที่เหลือไปทำ Pool ตั้งแต่ตอนบูตแล้ว หน้าที่ที่แท้จริงของ `--max-model-len 4096` คือ:
>    - ช่วยให้ผ่านการตรวจสอบตอนเริ่มต้น (Startup Check) ในกรณีที่ KV-Cache Pool มีขนาดเล็กกว่าความยาว Context สูงสุดตามทฤษฎีของโมเดล (เช่น 32,768 หรือ 131,072 โทเคน)
>    - ทำหน้าที่เป็น Admission Guardrail ป้องกันไม่ให้คำขอเดียวที่ส่ง Prompt ยาว 32,768 โทเคนเข้ามาแย่งบล็อกใน Pool ไปคนเดียวเกินครึ่ง

### 3.4 คณิตศาสตร์เศรษฐศาสตร์ต่อหน่วย (Unit Economics: 1× L4 vs 2× L4 HA, Platform TCO & 2026 Market Nuance)

ในฐานะวิศวกร AI Infrastructure คุณต้องสามารถแปลงตัวเลข Throughput (Tokens/sec) จากการทำ Benchmark ให้เป็นต้นทุนทางการเงิน (USD per 1 Million Tokens) พร้อมคำนึงถึง **High Availability (2× L4 Warm-Standby)**, **Platform TCO**, และราคาตลาด Serverless ปี 2026 เพื่อตอบคำถามผู้บริหารได้อย่างสมจริง

#### สูตรคำนวณต้นทุนต่อ 1 ล้านโทเคน (Effective Cost per 1M Tokens)

กำหนดให้:
- $C_{\text{hour}}$ = ต้นทุนค่าเช่าเครื่อง GPU Server ต่อชั่วโมง:
  - **1× Cloud L4 GPU VM:** $C_{\text{hour, 1x}} = \$0.85/\text{hour}$ (ไม่มี HA — หากเครื่องล่มระบบหยุดทันที)
  - **2× Cloud L4 Warm-Standby HA (Primary + Secondary):** $C_{\text{hour, HA}} = \$1.70/\text{hour}$ (รองรับ SLA Availability `>= 99.9%` ตามแบบสถาปัตยกรรม Capstone บทที่ 6)
- $T_{\text{peak}}$ = อัตราการผลิตโทเคนที่ผ่านเกณฑ์ SLA (**Effective/Blended Throughput** ในหน่วย $\text{tokens/sec}$):
  - **Config A (BF16, No APC @ C=16):** $T_{\text{peak, A}} = 225\text{ tok/s}$ (ติดเพดานแบนด์วิดท์ L4 `300 GB/s` และไม่ผ่านเกณฑ์ `ITL < 30 ms`)
  - **Config B (BF16 + APC @ C=32):** $T_{\text{peak, B}} = 475\text{ tok/s}$ (ยังคงไม่ผ่านเกณฑ์ `ITL < 30 ms` เพราะ `15.24 GB / 300 GB/s = 50.8 ms` floor)
  - **Config D (FP8 + FP8 KV @ C=32):** $T_{\text{peak, D}} = 1,040\text{ tok/s}$ (ผ่าน SLA `ITL 29.2 ms`)
  - **Config C (AWQ + APC + Tune @ C=32):** $T_{\text{peak, C}} = \mathbf{1,450\text{ eff tok/s}}$ (ประกอบด้วย `~1,320 tok/s` decode output + `~130 tok/s` uncached suffix prefill อยู่ภายใต้เพดาน L4 `300 GB/s` Cascade-KV Roof ที่ `1,551 tok/s` และผ่าน SLA `TTFT 640 ms` / `ITL 23.8 ms`)
- $u$ = อัตราการใช้งานจริงเฉลี่ยตลอด 24 ชั่วโมง (Average Fleet Utilization Ratio, โดยที่ $0 < u \le 1.0$)

จำนวนโทเคนที่ระบบผลิตได้จริงใน 1 ชั่วโมง ($3,600$ วินาที) ที่ระดับการใช้งาน $u$ คือ:
$$\text{Tokens}_{\text{hour}}(u) = T_{\text{peak}} \times 3,600 \times u$$

ดังนั้น **ต้นทุนต่อ 1 ล้านโทเคน ($\text{Cost}_{1\text{M}}$)** คือ:
$$\text{Cost}_{1\text{M}}(u) = \frac{C_{\text{hour}}}{\left(\frac{T_{\text{peak}} \times 3,600 \times u}{1,000,000}\right)} = \frac{C_{\text{hour}} \times 1,000,000}{T_{\text{peak}} \times 3,600 \times u} = \frac{277.78 \times C_{\text{hour}}}{T_{\text{peak}} \times u}$$

#### การคำนวณจุดคุ้มทุน (Break-even Utilization %) เทียบกับ Enterprise Managed API ($P_{\text{API}} = \$0.60 / 1\text{M tokens}$)

$$u_{\text{break-even}} = \frac{C_{\text{hour}} \times 1,000,000}{T_{\text{peak}} \times 3,600 \times P_{\text{API}}}$$

- **Config A (BF16 No-APC @ 225 tok/s, 1× L4):**
  $$u_{\text{break-even, A}} = \frac{0.85 \times 1,000,000}{225 \times 3,600 \times 0.60} = \mathbf{174.9\%}\text{ (ไม่มีวันคุ้มทุนบน 1× L4!)}$$
- **Config B (BF16 + APC @ 475 tok/s, 1× L4):**
  $$u_{\text{break-even, B}} = \frac{0.85 \times 1,000,000}{475 \times 3,600 \times 0.60} = \mathbf{82.8\%}$$
- **Config C (AWQ + APC @ 1,450 eff tok/s, 1× L4 @ `\$0.85/hr`):**
  $$u_{\text{break-even, C (1x)}} = \frac{0.85 \times 1,000,000}{1,450 \times 3,600 \times 0.60} = \frac{850,000}{3,132,000} = 0.2714 \approx \mathbf{27.1\%}$$
  ที่ระดับ $u = 50\%$: $\text{Cost}_{1\text{M}}(0.50) = \$0.3257 \approx \mathbf{\$0.33 / 1\text{M}}$ ซึ่งประหยัดกว่า API `\$0.60` เท่ากับ $\frac{0.60 - 0.3257}{0.60} = \mathbf{45.7\%}$
- **Config C (AWQ + APC @ 1,450 eff tok/s, 2× L4 Warm-Standby HA @ `\$1.70/hr`):**
  $$u_{\text{break-even, C (2x HA)}} = \frac{1.70 \times 1,000,000}{1,450 \times 3,600 \times 0.60} = 0.5428 \approx \mathbf{54.3\%}$$
  *(สำหรับระบบ Production ที่ต้องมีเครื่องสำรอง HA ต้นทุนที่ $u = 50\%$ จะอยู่ที่ `\$0.65/1M` ซึ่งยังสูงกว่า API เล็กน้อย และจะเริ่มประหยัดจริงเมื่อทราฟฟิกเฉลี่ยเกิน `54.3%` เช่น ที่ $u = 80\%$ ต้นทุนลดเหลือ `\$0.407 ≈ \$0.41/1M` ประหยัด **`32.2%`**)*

#### ตารางเปรียบเทียบเศรษฐศาสตร์ต่อหน่วย (1× L4 vs 2× L4 Warm-Standby HA)

| ระดับ Utilization เฉลี่ย ($u$) | 1× L4 Config C (`\$0.85/hr`) | 2× L4 HA Config C (`\$1.70/hr`) | Managed API ($P_{\text{API}} = \$0.60 / 1\text{M}$) | คำแนะนำทางสถาปัตยกรรม (เทียบ `\$0.60/1M`) |
| :---: | :---: | :---: | :---: | :--- |
| **10%** (ทราฟฟิกเบาบาง) | $\$1.63 / 1\text{M}$ | $\$3.26 / 1\text{M}$ | **$\$0.60 / 1\text{M}$** | ใช้ Managed API หรือ Scale-to-Zero ด้วย KEDA |
| **27.1%** (1× L4 Break-even) | **$\$0.60 / 1\text{M}$** | $\$1.20 / 1\text{M}$ | **$\$0.60 / 1\text{M}$** | จุดคุ้มทุนของ 1× L4 (ยังไม่มี HA) |
| **50%** (ทราฟฟิกปกติ) | **$\$0.33 / 1\text{M}$** *(`\$0.326`)* | $\$0.65 / 1\text{M}$ | $\$0.60 / 1\text{M}$ | 1× L4 ประหยัด **`45.7%`**; 2× HA แพงกว่า API `8.6%` |
| **54.3%** (2× HA Break-even) | $\$0.30 / 1\text{M}$ | **$\$0.60 / 1\text{M}$** | **$\$0.60 / 1\text{M}$** | จุดคุ้มทุนของ **2× L4 Warm-Standby HA** |
| **80%** (ทราฟฟิกหนาแน่น) | **$\$0.20 / 1\text{M}$** *(`\$0.204`)* | **$\$0.41 / 1\text{M}$** *(`\$0.407`)* | $\$0.60 / 1\text{M}$ | 1× L4 ประหยัด **`66.1%`**; 2× L4 HA ประหยัด **`32.2%`** |
| **100%** (Batch Processing) | **$\$0.16 / 1\text{M}$** *(`\$0.163`)* | **$\$0.33 / 1\text{M}$** *(`\$0.326`)* | $\$0.60 / 1\text{M}$ | 1× L4 ประหยัด **`72.9%`**; 2× L4 HA ประหยัด **`45.7%`** |

> [!NOTE]
> **ข้อพิจารณา FinOps ระดับ Staff Engineer (Platform TCO & ราคา Serverless 7B ปี 2026):**
> 1. **Platform TCO (`+15–25%`):** ตัวเลขข้างต้นคิดเฉพาะค่าเช่า GPU Instance ดิบ ในองค์กรจริงต้องบวกค่า Kubernetes Control Plane, โหนด Monitoring/Gateway, Storage PVC และ Network Egress อีกประมาณ **`+15–25%`** (ขยับ Break-even ของ 1× L4 เป็น `~31–34%` และ 2× L4 HA เป็น `~62–68%`)
> 2. **2026 Serverless Open-Weight 7B Pricing (`\$0.05–\$0.20 / 1M tokens`):** ตลาด Serverless API สำหรับโมเดลขนาด 7B–8B ในปี 2026 มีราคาถูกมาก (`\$0.05–\$0.20/1M`) เพราะผู้ให้บริการทำ Multi-tenant Batching บนคลัสเตอร์ H100/B200 ดังนั้นหากวัดเฉพาะต้นทุนดิบ การเช่า 1–2× L4 เองจะแข่งราคากับ Serverless 7B ได้ยาก — เหตุผลหลักที่องค์กรการเงิน/สุขภาพยังต้องโฮสต์ `vLLM` เองคือ **PDPA / Data Sovereignty**, **Deterministic Tail Latency (ไม่ติด Rate Limit / Noisy Neighbor ของผู้ให้บริการ)**, **Private Fine-tuned LoRA/Weights**, และ **Predictable Capacity** เมื่อทราฟฟิกคงที่เกินจุดคุ้มทุน HA (`> 54.3%`)!

---

### 3.5 สถาปัตยกรรม Inference ยุค 2026: Native FP8, Disaggregated PD, Multi-GPU TP/MoE & Agentic Serving
เมื่อก้าวข้ามระดับ Single-GPU 7B ไปสู่ระบบ Production ขนาดใหญ่ตามแนวทางใน *AI Systems Performance Engineering* (Chris Fregly) และ *How to Scale Your Model* (Google DeepMind) มี 4 แนวคิดที่วิศวกร AI Platform ต้องเชี่ยวชาญ:
1. **Native FP8 (Weights + KV-Cache) บน Ada Lovelace / Hopper:** การ์ด NVIDIA L4 และ RTX 4050 (Ada Lovelace) มี FP8 Tensor Cores ในตัว การรัน `--quantization fp8 --kv-cache-dtype fp8` ลดขนาด KV-Cache ต่อโทเคนลงอีก **50%** (จาก `56 KiB` เหลือ `28 KiB/token` สำหรับ Qwen2.5-7B) และช่วยรักษาความแม่นยำภาษาไทยและ JSON ได้ดีกว่า INT4 เมื่อเทียบกับ BF16
2. **Disaggregated Prefill–Decode (PD) (`llm-d`, NVIDIA Dynamo, LMCache):** ในเวิร์กโหลดที่มี Prompt ยาว (8k–64k tokens) การประมวลผล Prefill จะกิน Compute นานและดึง **ITL** ของผู้ใช้อื่นที่กำลัง Decode อยู่ใน Batch เดียวกันให้กระตุก (**Prefill Interference**) วิธีแก้ระดับ Scale ใหญ่คือแยกพูลของพอด **Prefill Workers** ออกจาก **Decode Workers** แล้วส่งต่อ KV-Cache ผ่าน RDMA/NIXL หรือ LMCache
3. **Multi-GPU Tensor Parallelism (TP) & Mixture-of-Experts (MoE):** สำหรับโมเดล 70B+ หรือ MoE (เช่น DeepSeek / Qwen-MoE) ที่เกิน 1 การ์ด เราแบ่งเลเยอร์ตามแนวกว้างด้วย `--tensor-parallel-size N` (ต้องการ NVLink เพราะทุก Decode step ต้องทำ `AllReduce`) หรือแยก Expert Parallelism (EP) เมื่อมีโหนดหลายเครื่อง
4. **Agentic / Reasoning Serving & Quantization Eval Gate:** โมเดลยุค Reasoning / Tool-Calling สร้าง Output ยาวกว่าปกติ 5–10 เท่า ทำให้ Decode Memory Bandwidth และ KV-Cache Capacity กลายเป็นคอขวดหลัก และการเปลี่ยน Quantization ทุกครั้งต้องผ่าน **Eval Gate** ([`eval_thai_quality.py`](../labs/m3-vllm/eval_thai_quality.py)) ตามแนวทาง *AI Engineering* (Chip Huyen) เพื่อยืนยันว่าภาษาไทยและ Structured JSON ไม่เพี้ยน

---

## 4. Hands-on Lab (Dual-Path Execution)

แล็บในบทที่ 3 ออกแบบให้ทำงานเชื่อมต่อกับโครงสร้างแคช `HF_HOME=/cache/huggingface` (บนโฮสต์คือ `/tmp/ai-infra-hf-cache`) และพอร์ต `8000` ของ `vllm-primary-svc` ที่วางรากฐานไว้ในบทที่ 1 และ 2 โดยโค้ดทั้งหมดของแล็บนี้อยู่ในโฟลเดอร์ `labs/m3-vllm/`

### 4.1 โครงสร้างไฟล์ใน `labs/m3-vllm/`

```text
labs/m3-vllm/
├── start_vllm_baseline.sh                  # สคริปต์รัน vLLM โหมด Baseline (--local-cpu / --cloud-gpu)
├── start_vllm_optimized.sh                 # สคริปต์รัน vLLM โหมด Optimized (AWQ + APC + Token Budget)
├── run_benchmark_suite.sh                  # สคริปต์รัน vllm bench serve / Simulation & Unit Economics
├── optimization-report-template.md         # แบบฟอร์มว่างสำหรับผู้เรียนกรอกผล (DoD #3)
├── examples/optimization-report-sample.md  # ตัวอย่างรายงานที่กรอกและคำนวณครบแล้ว (ใช้อ้างอิง)
└── verify_m3.sh                            # สคริปต์ตรวจวัดผลอัตโนมัติประจำบทที่ 3
```

---

### Path A: No-GPU Local Path (\$0 — รันบนเครื่อง Local 16GB RAM)

> [!CAUTION]
> **กฎความปลอดภัยของหน่วยความจำ (16GB RAM Protection Rule):**
> บนเครื่อง Local ที่ไม่มีการ์ดจอ (No-GPU Path) เราจะรัน `vLLM` จริงด้วยโหมด CPU **ไม่เกิน 1 Pod** โดยใช้โมเดลขนาดเล็ก `Qwen/Qwen2.5-0.5B-Instruct` และตั้งค่าตัวแปรสภาพแวดล้อม `VLLM_CPU_KVCACHE_SPACE=1` (จำกัดขนาด KV-Cache บน CPU RAM ไว้ที่ 1 GB) เพื่อป้องกันไม่ให้เครื่องเกิดอาการค้าง (OOM Freeze)

#### ขั้นตอนที่ 1: ตรวจสอบสคริปต์และรัน `vLLM` โหมด Baseline บน Local CPU (`--no-enable-prefix-caching`)

เปิดเทอร์มินัลในรากโปรเจกต์ `ai-infra-handbook/` แล้วรันคำสั่งต่อไปนี้เพื่อดูการทำงานของสคริปต์ `start_vllm_baseline.sh` ในโหมด `--local-cpu`:

```bash
bash labs/m3-vllm/start_vllm_baseline.sh --local-cpu --dry-run
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
[M3-BASELINE] Mode: local-cpu
[M3-BASELINE] HF_HOME=/tmp/ai-infra-hf-cache (Host cache: /tmp/ai-infra-hf-cache)
[M3-BASELINE] VLLM_CPU_KVCACHE_SPACE=1
[M3-BASELINE] Command: vllm serve Qwen/Qwen2.5-0.5B-Instruct --host 0.0.0.0 --port 8000 --dtype bfloat16 --max-model-len 2048 --no-enable-prefix-caching
```

หากคุณติดตั้ง `vllm` (CPU build) หรือรันผ่าน Docker container บนเครื่อง Local คุณสามารถตัด `--dry-run` ออกเพื่อสตาร์ทเซิร์ฟเวอร์จริงบนพอร์ต `8000` ได้ทันที

#### ขั้นตอนที่ 2: ทดสอบการเปิดใช้ Automatic Prefix Caching (APC) และ Chunked Prefill ในโหมด Optimized

รันคำสั่งตรวจสอบพารามิเตอร์ของ `start_vllm_optimized.sh` ในโหมด `--local-cpu`:

```bash
bash labs/m3-vllm/start_vllm_optimized.sh --local-cpu --dry-run
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
[M3-OPTIMIZED] Mode: local-cpu
[M3-OPTIMIZED] HF_HOME=/tmp/ai-infra-hf-cache (Host cache: /tmp/ai-infra-hf-cache)
[M3-OPTIMIZED] VLLM_CPU_KVCACHE_SPACE=1
[M3-OPTIMIZED] Command: vllm serve Qwen/Qwen2.5-0.5B-Instruct --host 0.0.0.0 --port 8000 --dtype bfloat16 --max-model-len 2048 --enable-prefix-caching --max-num-batched-tokens 1024 --max-num-seqs 16
```

#### ขั้นตอนที่ 3: รันชุดทดสอบ Benchmark และการคำนวณ Unit Economics (`run_benchmark_suite.sh`)

สคริปต์ `run_benchmark_suite.sh` รองรับทั้งการยิงโหลดจริงผ่าน `vllm bench serve` ไปยังเซิร์ฟเวอร์ที่รันอยู่ และโหมด `--simulate` สำหรับเครื่อง Local ที่ต้องการทดสอบไปป์ไลน์การประมวลผลกราฟความหน่วงและคำนวณ Unit Economics ทันที:

```bash
bash labs/m3-vllm/run_benchmark_suite.sh --simulate
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
================================================================================
 vLLM V1 Serving Benchmark Suite & Unit Economics Calculator
 Shared System Prompt Prefix: 2048 tokens | Suffix: 128 tokens | Output: 256 tokens
================================================================================
[SIMULATE MODE] Modeled L4 GPU projections anchored to 300 GB/s GDDR6 bandwidth & 22.50 GiB ECC-usable VRAM.
[SIMULATE MODE] Real Cloud GPU numbers vary slightly by kernel & PCIe; run --live on L4 VM to measure.
Config          | Conc | TTFT p95 (ms) | ITL p95 (ms) | Throughput (tok/s) | KV Usage | Prefix Hit % | Cost/1M ($0.85/h @ 50% util)
------------------------------------------------------------------------------------------------------------------------------------------------
A: BF16-NoAPC   |    1 |         310.0 |         55.5 |               17.8 |     4.1% |         0.0% | $26.53 (FAIL ITL >30ms)
A: BF16-NoAPC   |    8 |         980.0 |         60.0 |              130.0 |    33.1% |         0.0% | $3.63
A: BF16-NoAPC   |   16 |        2450.0 |         68.5 |              225.0 |    66.3% |         0.0% | $2.10
A: BF16-NoAPC   |   32 |        6120.0 |         96.0 |              315.0 |   100.0% |         0.0% | $1.50 (SLA BREACH: Preemption!)
------------------------------------------------------------------------------------------------------------------------------------------------
B: BF16+APC     |   16 |         520.0 |         61.0 |              252.0 |    14.0% |        88.5% | $1.87
B: BF16+APC     |   32 |        1420.0 |         65.5 |              475.0 |    24.4% |        89.1% | $0.99
------------------------------------------------------------------------------------------------------------------------------------------------
C: AWQ+APC+Tune |    1 |         195.0 |         22.0 |               44.5 |     0.9% |        89.4% | $10.61
C: AWQ+APC+Tune |    8 |         280.0 |         22.8 |              342.0 |     2.0% |        88.2% | $1.38
C: AWQ+APC+Tune |   16 |         390.0 |         24.0 |              650.0 |     3.2% |        88.9% | $0.73
C: AWQ+APC+Tune |   32 |         640.0 |         23.8 |             1450.0 |     5.5% |        89.4% | $0.33 (PASS SLA; ~1320 dec + ~130 pref eff)
------------------------------------------------------------------------------------------------------------------------------------------------
D: FP8+FP8KV    |   32 |         680.0 |         29.2 |             1040.0 |     3.3% |        89.4% | $0.45 (Ada FP8 + 2x KV Capacity)
================================================================================================
Break-even Utilization vs Managed API ($0.60 / 1M tokens):
  - Config A (225 tok/s @ C=16, 1x L4):          174.9% utilization required (non-viable)
  - Config B (475 tok/s @ C=32, 1x L4):          82.8% utilization required
  - Config D (1040 tok/s @ C=32, 1x L4):         37.8% utilization required
  - Config C (1450 eff tok/s, 1x L4 $0.85/hr):   27.1% utilization required (@ 50% util = $0.326 ~ $0.33/1M, -45.7%)
  - Config C (1450 eff tok/s, 2x L4 HA $1.70/hr): 54.3% utilization required (@ 50% util = $0.65/1M; @ 80% util = $0.41/1M, -32.2%)
  Note: Add +15-25% Platform TCO (K8s control plane, egress, observability); 2026 serverless 7B APIs
        range $0.05-$0.20/1M, making self-hosted L4 primarily a PDPA/sovereignty + sustained-volume win.
```

---

### Path A2: Local RTX 4050 6GB CUDA Path (\$0 — สำหรับเครื่อง HP Victus / WSL2)

หากเครื่องของคุณมี GPU 6GB VRAM (เช่น NVIDIA RTX 4050 Ada Lovelace บน WSL2) คุณสามารถรัน `vLLM` V1 บน CUDA จริงได้โดยไม่ต้องรอเช่าคลาวด์ เพื่อฝึกจับอาการ BF16 เทียบกับ AWQ + FP8 KV-Cache และรัน Eval Gate ภาษาไทย:

```bash
# 1. Baseline Local CUDA (Qwen2.5-1.5B BF16, No APC)
bash labs/m3-vllm/start_vllm_baseline.sh --local-rtx4050 --dry-run

# 2. Optimized Local CUDA (Qwen2.5-3B-Instruct-AWQ + FP8 KV-Cache + APC + Eager)
bash labs/m3-vllm/start_vllm_optimized.sh --local-rtx4050 --dry-run
# (ตัด --dry-run ออกเพื่อสตาร์ทจริงบน Docker GPU)

# 3. รัน Quantization Quality Eval Gate ภาษาไทย & JSON
python3 labs/m3-vllm/eval_thai_quality.py --simulate
# หรือยิงเข้าเครื่องจริง: python3 labs/m3-vllm/eval_thai_quality.py --live --url http://localhost:8000 --model Qwen/Qwen2.5-3B-Instruct-AWQ
```

---

### Path B: Cloud L4 GPU Path (รันจริงบนการ์ด NVIDIA L4 24GB VRAM)

หากคุณเปิดใช้งานเครื่อง Cloud GPU VM (เช่น GCP `g2-standard-8` หรือ AWS `g6.xlarge` ที่มีการ์ด NVIDIA L4 24GB) ให้ดำเนินการทดสอบเปรียบเทียบทั้ง 3 โครงแบบดังนี้:

#### ขั้นตอนที่ 1: รัน Config A (Baseline BF16 ปิด Prefix Caching)

```bash
# รันโมเดล Qwen/Qwen2.5-7B-Instruct แบบ BF16 โดยบังคับปิด Prefix Caching เพื่อวัด Baseline
bash labs/m3-vllm/start_vllm_baseline.sh --cloud-gpu
```

ภายในสคริปต์จะรันคำสั่ง:
```bash
export HF_HOME=/cache/huggingface
vllm serve Qwen/Qwen2.5-7B-Instruct \
  --host 0.0.0.0 \
  --port 8000 \
  --dtype bfloat16 \
  --gpu-memory-utilization 0.85 \
  --max-model-len 8192 \
  --no-enable-prefix-caching
```

เมื่อเซิร์ฟเวอร์พร้อมใช้งาน (`Application startup complete`) ให้เปิดอีกเทอร์มินัลหนึ่งเพื่อตรวจสอบ Prometheus metrics เริ่มต้น:
```bash
curl -s http://localhost:8000/metrics | grep -E "vllm:(kv_cache_usage_perc|num_preemptions_total|prefix_cache)"
```

#### ขั้นตอนที่ 2: รัน Config B (เปิด Automatic Prefix Caching บน BF16) และ Config C (AWQ 4-bit + Tuned Token Budget)

หยุดโปรเซสเดิม แล้วรัน `start_vllm_optimized.sh` ในโหมด `--cloud-gpu`:

```bash
bash labs/m3-vllm/start_vllm_optimized.sh --cloud-gpu
```

ภายในสคริปต์จะรันคำสั่งที่ปรับจูนครบทุกมิติ:
```bash
export HF_HOME=/cache/huggingface
vllm serve Qwen/Qwen2.5-7B-Instruct-AWQ \
  --host 0.0.0.0 \
  --port 8000 \
  --quantization awq_marlin \
  --dtype float16 \
  --gpu-memory-utilization 0.92 \
  --max-model-len 4096 \
  --enable-prefix-caching \
  --max-num-batched-tokens 2048 \
  --max-num-seqs 64
```

> [!TIP]
> **ทำไมเราจึงระบุ `--quantization awq_marlin`?**
> เคอร์เนล **Marlin** เป็นเคอร์เนล CUDA ที่เขียนขึ้นเป็นพิเศษสำหรับการคูณเมทริกซ์แบบ Mixed-Precision (น้ำหนัก INT4 คูณกับ Activation FP16/BF16) บนสถาปัตยกรรม NVIDIA Ampere (A100) และ Ada Lovelace (L4) โดยใช้คำสั่ง `mma.sync` และการดึงข้อมูลแบบ Asynchronous Pipeline (`cp.async`) จาก Global Memory เข้าสู่ Shared Memory ทำให้ความเร็วในเฟส Decode และ Prefill เร็วกว่าเคอร์เนล AWQ มาตรฐานถึง 1.5–2.2 เท่า!

#### ขั้นตอนที่ 3: ยิงโหลดจริงด้วย `vllm bench serve` ที่ระดับ Concurrency 1, 8, 16, 32

เมื่อ `vLLM` โหมด Optimized ทำงานอยู่ ให้รันสคริปต์ Benchmark ในโหมดยิงโหลดจริง (`--live`):

```bash
bash labs/m3-vllm/run_benchmark_suite.sh --live --url http://localhost:8000
```

สคริปต์จะเรียก `vllm bench serve` โดยจำลองเวิร์กโหลด RAG / Agentic ที่มี **Shared System Prompt ยาว 2,048 โทเคน** ตามด้วยคำถามเฉพาะของผู้ใช้แต่ละคน 128 โทเคน และสร้างคำตอบ 256 โทเคน ที่ระดับ `--max-concurrency` เท่ากับ `1`, `8`, `16`, และ `32` ตามลำดับ พร้อมดึงค่า `vllm:prefix_cache_hits_total` และ `vllm:prefix_cache_queries_total` จาก `/metrics` มาคำนวณอัตรา Prefix Cache Hit Rate อัตโนมัติ

---

## 5. Chaos & Troubleshooting Drills

### สถานการณ์จำลอง: KV-Cache Starvation & Preemption Thrashing Storm

#### อาการที่พบในระบบ Production (Symptoms)
1. ผู้ใช้ร้องเรียนว่าแชตบอตตอบช้าเป็นช่วงๆ โดยบางคำขอใช้เวลารอข้อความแรก (TTFT) นานกว่า 6 วินาที ทั้งที่ค่าเฉลี่ย CPU และ GPU Compute Utilization ไม่ได้สูงผิดปกติ
2. เมื่อตรวจสอบที่ `/metrics` ของพอร์ต `8000` พบสัญญาณเตือนภัย 3 ตัวพร้อมกัน:
   - `vllm:kv_cache_usage_perc` พุ่งขึ้นไปแช่อยู่ที่ `0.99` – `1.00`
   - `vllm:num_requests_waiting` ค้างอยู่ในคิวมากกว่า `15` คำขอ
   - `vllm:num_preemptions_total` เพิ่มขึ้นอย่างต่อเนื่องทุกวินาที
3. ใน Log ของ Pod `vllm-primary` ปรากฏข้อความแจ้งเตือนซ้ำๆ:
   ```text
   WARNING 11-11 10:15:22 [scheduler.py:...] Sequence group cmpl-9f82a... is preempted by RECOMPUTE mode because there is not enough KV cache space.
   ```

#### ขั้นตอนการวินิจฉัยและแก้ไขอย่างเป็นระบบ (Diagnostic & Remediation Playbook)

1. **ตรวจสอบสาเหตุรากเหง้า (Root Cause Analysis):**
   - คำขอแต่ละรายการใช้โทเคนรวม (Prompt 2,048 + Suffix 128 + Generated 256) เท่ากับ `2,432` โทเคน เมื่อมีคำขอเข้ามาพร้อมกัน 32 รายการแบบไม่ได้เปิด APC จะต้องใช้พื้นที่ KV-Cache สูงถึง $32 \times 2,432 = \mathbf{77,824}$ โทเคน
   - แต่เนื่องจากรันโมเดลแบบ BF16 (`14.19 GiB` บน ECC-usable L4 `22.50 GiB`, `--gpu-memory-utilization 0.85`) พื้นที่ KV-Cache Pool (`3.135 GiB`) จึงรับได้สูงสุดเพียง **`58,700` โทเคน** (`3,668` บล็อก) เมื่อคำขอทั้ง 32 รายการทยอยสร้างโทเคนใหม่ในเฟส Decode จนพื้นที่เต็ม 100% (`77,824 > 58,700`) เอ็นจินจึงต้องสั่ง Evict คำขอท้ายๆ ทิ้งแล้วนำกลับเข้าคิว Waiting เพื่อคำนวณ Prefill ใหม่ซ้ำแล้วซ้ำเล่า (Preemption Thrashing)

2. **การแก้ไขระยะสั้นและระยะยาว (Remediation):**
   - **ขั้นที่ 1 (เปิด APC และจำกัด Admission Queue ต่อเรพลิกา):** ตรวจสอบให้แน่ใจว่าไม่ได้เผลอใส่ `--no-enable-prefix-caching` และตั้งค่า `--max-num-seqs 32` เพื่อไม่ให้ Scheduler รับคำขอเข้ามาอยู่ใน Running Batch เกินกว่าที่ KV-Cache Pool จะรองรับจนจบเฟส Decode ได้
   - **ขั้นที่ 2 (ขยายขนาด KV-Cache Pool ด้วย Quantization):** เปลี่ยนอิมเมจโมเดลเป็น `Qwen/Qwen2.5-7B-Instruct-AWQ` (`--quantization awq_marlin`, น้ำหนักจริง `5.22 GiB`) และเพิ่ม `--gpu-memory-utilization 0.92` เพื่อขยายความจุ KV-Cache Pool จาก **`58,700` โทเคน (`3.135 GiB`)** เป็น **`258,773` โทเคน (`13.82 GiB` — `4.41×`)** ซึ่งจะทำให้ค่า `vllm:num_preemptions_total` ลดลงเหลือ `0` ทันที

---

## 6. Optimization Exercise

ในโจทย์ข้อนี้ คุณจะต้องดำเนินการปรับจูน `vLLM` ตามกระบวนการทางวิศวกรรม 5 ขั้นตอน (**Baseline → Hypothesis → Fix → Measure → Explain**) และบันทึกผลลงในไฟล์รายงาน `labs/m3-vllm/optimization-report-template.md`

### 1. Baseline (การวัดค่าตั้งต้น — Config A)
- **การตั้งค่า:** โมเดล `Qwen/Qwen2.5-7B-Instruct` (`bfloat16`), `--gpu-memory-utilization 0.85`, `--max-model-len 8192`, `--no-enable-prefix-caching`
- **เวิร์กโหลด:** Concurrency = 32, Shared System Prompt = 2,048 โทเคน, User Query = 128 โทเคน, Output = 256 โทเคน
- **ผลลัพธ์ตั้งต้น:**
  - TTFT p95 = `6,120 ms` (ทะลุเกณฑ์ SLA ที่กำหนดไว้ต้อง `< 800 ms`)
  - ITL p95 = `96.0 ms` (ทะลุเกณฑ์ SLA ที่กำหนดไว้ต้อง `< 30 ms` เพราะติด L4 BF16 decode floor `50.8 ms` + Preemption overhead)
  - Throughput = `315 tokens/sec`
  - `vllm:kv_cache_usage_perc` = `100.0%` (`77,824 > 58,700` โทเคน) และเกิด Preemption ซ้ำๆ

### 2. Hypothesis (การตั้งสมมติฐาน)
- **สมมติฐานที่ 1 (แก้คอขวด TTFT และลดการใช้ KV-Cache ซ้ำซ้อน):** เนื่องจากทุกคำขอมี System Prompt ขนาด 2,048 โทเคนเหมือนกัน (คิดเป็น 94% ของ Input Prompt) การเปิดใช้งาน **Automatic Prefix Caching (Config B)** จะทำให้คำขอที่ 2 เป็นต้นไปข้ามการคำนวณ Prefill ของ 2,048 โทเคนแรกได้ทั้งหมด และแชร์ Physical KV Blocks ชุดเดียวกัน (ใช้เพียง $2048 / 16 = 128$ บล็อกร่วมกันทั้ง 32 คำขอ แทนที่จะใช้ $128 \times 32 = 4,096$ บล็อก ลดการใช้ KV-Cache เหลือ `24.4%` และกำจัด Preemption)
- **สมมติฐานที่ 2 (ขยาย KV-Cache Pool และทะลุ L4 BF16 Bandwidth Roofline):** การเปลี่ยนไปใช้โมเดล **AWQ 4-bit (`awq_marlin`, น้ำหนักจริง `5.22 GiB`)** ร่วมกับ `--gpu-memory-utilization 0.92` และกำหนดงบประมาณโทเคนต่อรอบ `--max-num-batched-tokens 2048` (**Config C**) จะขยาย KV-Cache Pool **`4.41×`** (`58,700` → `258,773` โทเคน), ลดน้ำหนักที่ต้องอ่านจาก VRAM ในทุก Decode step ลง `2.72×` (ลด L4 decode floor จาก `50.8 ms` เหลือ `18.67 ms`), และคุม ITL ให้อยู่ใต้ `30 ms` ได้สำเร็จ (หรือใช้ **Config D: Native FP8 W+KV** หากต้องการคุณภาพภาษาไทยสูงสุดภายใต้ SLA `ITL 29.2 ms`)

### 3. Fix (การลงมือปรับจูน)
อัปเดตพารามิเตอร์ในสคริปต์ `labs/m3-vllm/start_vllm_optimized.sh` (และสำหรับ Deployment ด้วย Helm Chart ของบทที่ 2 ให้ใช้โปรไฟล์ `labs/m2-k8s-gpu/charts/ai-inference-service/values-cloud-gpu-7b-awq.yaml` ที่แยกออกมาเฉพาะสำหรับการ์ด L4 เดี่ยว):
```yaml
model:
  id: "Qwen/Qwen2.5-7B-Instruct-AWQ"
  maxModelLen: 4096
  gpuMemoryUtilization: "0.92"
  enforceEager: false
  passVllmCliArgs: true

vllmArgs:
  - "--quantization=awq_marlin"
  - "--dtype=float16"
  - "--enable-prefix-caching"
  - "--max-num-batched-tokens=2048"
  - "--max-num-seqs=64"
```

### 4. Measure (ตารางเปรียบเทียบผลการวัดค่า Config A vs B vs C vs D ที่ Concurrency = 32)

> [!NOTE]
> **Modeled / Simulated Reference (NVIDIA L4 `300 GB/s` Roofline & Pure Binary `22.50 GiB` ECC-Usable VRAM):** ตัวเลขในตารางด้านล่างเป็นค่าอ้างอิงจากแบบจำลองฟิสิกส์หน่วยความจำบนการ์ด NVIDIA L4 (`22.50 GiB` usable จาก `24.00 GiB` raw, คำนวณบนฐาน `1024^3`) โดยค่า `1,450 tok/s` ของ Config C คือ **Effective/Blended Throughput** (`~1,320` decode output + `~130` uncached suffix prefill ภายใต้ Cascade-KV Roof `1,551 tok/s`) ผู้เรียนสามารถรันวัดค่าจริงบน Cloud L4 GPU ด้วย `run_benchmark_suite.sh --live`

| ตัวชี้วัด (Metric @ Concurrency 32) | Config A: Baseline (BF16, No APC) | Config B: APC Only (BF16 + APC) | Config C: Full Tuned (AWQ + APC + Budget) | Config D: Ada Native (FP8 + FP8 KV) | การเปลี่ยนแปลง (Config A → C) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **KV-Cache Pool (`GiB` / Tokens)** | `3.135 GiB` (`58,700` tok) | `3.135 GiB` (`58,700` tok) | **`13.82 GiB` (`258,773` tok)** | `~10.9 GiB` (`~409k` FP8 tok) | **`+341%` (`4.41×` Capacity)** |
| **Prefix Cache Hit Rate (%)** | `0.0%` | `89.1%` | **`89.4%`** | `89.4%` | **`+89.4%` Cache Hit** |
| **Peak `vllm:kv_cache_usage_perc`** | `100.0%` (Saturated) | `24.4%` | **`5.5%`** | `3.3%` | **ลดแรงกดดัน VRAM `18×`** |
| **Preemptions (`vllm:num_preemptions_total`)** | `47` (Thrashing) | `0` | **`0`** | `0` | **กำจัด Preemption 100%** |
| **TTFT p95 (ms)** *(SLA < 800 ms)* | `6,120 ms` (FAIL) | `1,420 ms` (FAIL) | **`640 ms` (PASS)** | `680 ms` (PASS) | **เร็วขึ้น `9.56×` (`-89.5%`)** |
| **ITL p95 (ms)** *(SLA < 30 ms)* | `96.0 ms` (FAIL) | `65.5 ms` (FAIL) | **`23.8 ms` (PASS)** | `29.2 ms` (PASS) | **เร็วขึ้น `4.03×` (`-75.2%`)** |
| **Throughput (tokens/sec)** | `315 tok/s` | `475 tok/s` | **`1,450 eff tok/s`** | `1,040 tok/s` | **เพิ่มขึ้น `4.60×` (`+360%`)** |
| **Unit Cost @ 50% Util (`1× L4 \$0.85/hr`)** | `\$1.50 / 1M tok` | `\$0.99 / 1M tok` | **`\$0.33 / 1M tok`** *(`-45.7%` vs API)* | `\$0.45 / 1M tok` | **ลดต้นทุนต่อหน่วยลง `78.0%`** |

### 5. Explain (การอธิบายผลลัพธ์เชิงกลไกฮาร์ดแวร์)
1. **ทำไม Config B จึงลด TTFT จาก `6,120 ms` เหลือ `1,420 ms` และลด KV Usage จาก `100%` เหลือ `24.4%` แต่ยังไม่ผ่าน `ITL < 30 ms`?** เพราะการเปิด APC ทำให้คำขอทั้ง 32 รายการแชร์ Physical KV Blocks ของ System Prompt (`2,048` โทเคนแรก) ร่วมกัน ลดโทเคนที่ต้องเก็บใน KV Pool จาก `77,824` เหลือเพียง `2,048 + 32 × 384 = 14,336` โทเคน (`24.4%` ของ `58,700` โทเคน) จึงไม่เกิด Preemption อีกต่อไป อย่างไรก็ตาม น้ำหนัก BF16 มีขนาด `15.24 GB` (`14.19 GiB`) ซึ่งเมื่อหารด้วย Memory Bandwidth ของการ์ด L4 (`300 GB/s`) จะติดเพดานฟิสิกส์ (Decode Roofline Floor) ที่ **`50.8 ms/token`** ทำให้ไม่มีทางทำ `ITL < 30 ms` ได้ในความละเอียด BF16!
2. **ทำไม Config C (`AWQ`) และ Config D (`FP8`) จึงผ่านเกณฑ์ `ITL < 30 ms`?** เพราะเฟส Decode เป็น **Memory-Bandwidth Bound** (ทุกๆ 1 Decode Step GPU ต้องอ่าน Model Weights ทั้งก้อนจาก GDDR6 VRAM เข้าสู่ SRAM) การบีบอัดน้ำหนักจาก BF16 (`15.24 GB` / `14.19 GiB`) เป็น AWQ 4-bit (`~5.60 GB` / `5.22 GiB` รวม Untied FP16 embeddings) ลดข้อมูลที่ต้องดึงผ่านบัสหน่วยความจำลง **`2.72×`** ลด Decode Floor เหลือ **`18.67 ms/token`** ทำให้อัตรา `ITL p95` ลดจาก `65.5 ms` เหลือ **`23.8 ms`** และดัน Effective Throughput ถึง **`1,450 tok/s`** ส่วน Config D (`FP8 + FP8 KV`, น้ำหนัก `~8.11 GiB`, Decode Floor `~27.0 ms`) ทำ `ITL p95 = 29.2 ms` และลดขนาด KV-Cache เหลือ `28 KiB/tok` (ใช้งานเพียง `3.3%`) จึงเป็นตัวเลือกสำรองที่รักษาคุณภาพภาษาไทยและ JSON ได้สูงสุด!

---

## 7. Architecture Decision Record (ADR) & Cost/Handoff Documentation

ด้านล่างนี้คือสรุปการตัดสินใจทางสถาปัตยกรรมสำหรับการปรับจูนเอ็นจิน `vLLM` (ซึ่งเชื่อมโยงโดยตรงกับ **`ADR-001`** ด้านการผูกแคช `HF_HOME=/cache/huggingface`, **`ADR-002`** ด้านการจัดสรร GPU สำหรับ Production `Qwen/Qwen2.5-7B-Instruct-AWQ` ผ่าน `values-cloud-gpu-7b-awq.yaml`, และส่งต่อพารามิเตอร์ความจุให้ **`ADR-003`** ในบทที่ 4 โดยมีแบบฟอร์มให้ผู้เรียนบันทึกเองที่ `labs/m3-vllm/optimization-report-template.md` และตัวอย่างอ้างอิงที่ `labs/m3-vllm/examples/optimization-report-sample.md`):

### สรุปเกณฑ์การส่งมอบงานจากทีม Model Serving สู่ทีม AI Gateway (M3 → M4 Handoff Contract)

1. **มาตรฐาน Endpoint และพอร์ตภายในคลัสเตอร์:**
   - เซิร์ฟเวอร์ `vLLM` เปิดให้บริการที่ `http://vllm-primary-svc.ai-platform.svc.cluster.local:8000/v1` (และเรพลิกาสำรองที่ `http://vllm-secondary-svc.ai-platform.svc.cluster.local:8000/v1`) ซึ่งตรงกับค่า `api_base` ในไฟล์ `labs/m4-gateway/litellm_config.yaml` ของบทที่ 4 ทุกตัวอักษร
   - รองรับ OpenAI-compatible API (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) และเปิดพอร์ต `/metrics` สำหรับ Prometheus และ Endpoint Picker (EPP)
2. **ขีดจำกัดความจุต่อ 1 เรพลิกา (Single-Replica Capacity Envelope บน L4 GPU):**
   - โมเดลมาตรฐานสำหรับ Production: `Qwen/Qwen2.5-7B-Instruct-AWQ` (`--quantization awq_marlin`, `--gpu-memory-utilization 0.92`, `--max-model-len 4096`)
   - รองรับ Concurrency สูงสุดที่ยังรักษา SLA (`TTFT p95 < 800 ms`, `ITL p95 < 30 ms`) ได้ที่ **32 คำขอพร้อมกันต่อ 1 Pod**
   - เมื่อ `vllm:kv_cache_usage_perc > 0.80` หรือ `vllm:num_requests_waiting > 5` ต่อ Replica (หรือผลรวมทั้งคลัสเตอร์ `> 10` ใน Alert Rule) ระบบ Gateway (ในบทที่ 4) และ KEDA Autoscaler (ในบทที่ 5) จะต้องทำการกระจายโหลดหรือขยายจำนวน Pod ทันที

---

## 8. Mid-Level Interview Trade-off Questions & Model Answers

คำถามสัมภาษณ์ทั้ง 6 ข้อต่อไปนี้ใช้ทดสอบความเข้าใจเชิงลึกระดับ Mid-to-Senior AI Infrastructure Engineer พร้อมแนวทางการตอบที่ถูกต้องตามสถาปัตยกรรม `vLLM` V1:

---

### คำถามข้อที่ 1: PagedAttention & Memory Fragmentation
> **"ทำไมการเสิร์ฟ LLM แบบดั้งเดิมถึงสูญเสียพื้นที่ VRAM ไปกับ KV-Cache มากกว่า 60% ทั้งที่คำขอจริงไม่ได้ยาวเต็ม `max_model_len` และ PagedAttention ใน `vLLM` แก้ปัญหานี้อย่างไร? การตั้งค่า `block_size` (เช่น 16 vs 64 โทเคน) มีผลดีผลเสียต่างกันอย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ปัญหาของระบบดั้งเดิม:** เฟรมเวิร์กยุคก่อนจองพื้นที่ KV-Cache เป็น Contiguous Tensor ตามขนาดสูงสุดที่เป็นไปได้ (`max_model_len`) ตั้งแต่วินาทีแรกที่รับคำขอ เพราะไม่ทราบว่าผู้ใช้จะสั่งสร้างคำตอบยาวเท่าใด ทำให้เกิด **Internal Fragmentation** (จองไว้ 8,192 โทเคน แต่ใช้จริง 500 โทเคน ที่เหลือไม่มีใครใช้ได้) และ **External Fragmentation** (ช่องว่างใน VRAM กระจัดกระจายจนจองก้อนใหญ่ไม่ได้)
- **กลไกของ PagedAttention:** แยก Logical KV Blocks ออกจาก Physical KV Blocks ใน VRAM โดยมีตาราง Page Table คอยแปลงตำแหน่ง เอ็นจินจะจัดสรรบล็อกขนาดคงที่ (เช่น 16 โทเคน) แบบ On-demand เฉพาะเมื่อสร้างโทเคนใหม่จนเต็มบล็อกเดิมเท่านั้น ทำให้ Internal Fragmentation จำกัดอยู่แค่ในบล็อกสุดท้ายของแต่ละคำขอ (เสียพื้นที่ไม่เกิน 15 โทเคนต่อคำขอ)
- **Trade-off ของขนาด `block_size` (16 vs 64 โทเคน):**
  - **หากตั้ง `block_size` เล็ก (เช่น 16 โทเคน - ค่าเริ่มต้น):** ลด Internal Fragmentation ในบล็อกสุดท้ายได้สูงสุด และเพิ่มโอกาสเกิด Prefix Cache Hit ในระดับละเอียด (Granular Prefix Sharing) แต่มี Overhead ในการจัดการตาราง Page Table ที่ใหญ่ขึ้นเมื่อ Context ยาวมาก
  - **หากตั้ง `block_size` ใหญ่ (เช่น 64 หรือ 128 โทเคน):** ช่วยให้ CUDA Kernel อ่านข้อมูลต่อเนื่องกันได้ดีขึ้นในบางฮาร์ดแวร์และลดขนาดตาราง Page Table แต่จะสูญเสียพื้นที่ว่างในบล็อกสุดท้ายมากขึ้น (สูงสุด 63 โทเคนต่อคำขอ) และหากข้อความต่างกันแม้แต่โทเคนเดียวในบล็อกขนาด 64 โทเคน ทั้งบล็อกนั้นจะไม่สามารถแชร์ผ่าน Automatic Prefix Caching ได้เลย

---

### คำถามข้อที่ 2: พฤติกรรมเริ่มต้นของ `vLLM` V1 Engine และการจัดการ Preemption (`RECOMPUTE` vs `SWAP`)
> **"เมื่อ `vllm:kv_cache_usage_perc` พุ่งแตะ 100% เอ็นจิน `vLLM` V1 จัดการกับคำขอที่กำลังรันอยู่อย่างไร? ทำไม `vLLM` V1 จึงยกเลิกการใช้โหมด `SWAP` (ย้าย KV-Cache ลง CPU RAM) ที่เคยมีใน V0 แล้วหันมาใช้ `RECOMPUTE` เป็นหลัก?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **กลไกเมื่อ KV-Cache เต็ม 100%:** เมื่อบล็อกว่างใน Pool หมดลงและคำขอที่กำลังอยู่ในเฟส Decode ต้องการบล็อกใหม่เพื่อเขียนโทเคนถัดไป Unified Scheduler ของ `vLLM` จะทำการ **Preemption** โดยเลือกหยุดคำขอที่มีลำดับความสำคัญต่ำสุดหรือเข้ามาหลังสุด (FCFS) เพื่อยึด Physical KV Blocks คืนมาให้คำขอก่อนหน้าวิ่งจนจบ
- **ทำไม V1 จึงทิ้ง `SWAP` แล้วใช้ `RECOMPUTE`:**
  1. **คอขวดแบนด์วิดท์ PCIe (PCIe Bandwidth Bottleneck):** การย้าย KV-Cache ไป-กลับระหว่าง GPU VRAM กับ Host CPU RAM ต้องวิ่งผ่านบัส PCIe Gen4 x16 ซึ่งมีแบนด์วิดท์ใช้งานจริงเพียง ~24–28 GB/s และยังมี Overhead ในการจัดการ CPU Swap Space และการซิงโครไนซ์ CUDA Stream
  2. **ความเร็วของ Tensor Cores + FlashAttention + APC:** ใน `vLLM` V1 การโยนบล็อก KV-Cache ที่ยังไม่ถูกปิดผนึกทิ้ง (Evict) แล้วเก็บเฉพาะอาร์เรย์ของ Token IDs (ซึ่งมีขนาดเล็กมากระดับไม่กี่กิโลไบต์) ไว้ในคิว เมื่อมีพื้นที่ว่างก็นำ Token IDs เหล่านั้นกลับมาคำนวณ Prefill ใหม่ด้วยเคอร์เนล FlashAttention บน GPU (ซึ่งมีแบนด์วิดท์ภายใน VRAM สูงถึง 300–2,000 GB/s) ประกอบกับการที่ V1 เปิด **Automatic Prefix Caching (APC)** เป็นค่าเริ่มต้น ทำให้บล็อกส่วนหน้าของคำขอมักยังอยู่ในแคชหรือคำนวณซ้ำได้เร็วกว่าการรอคัดลอกข้อมูลผ่านบัส PCIe อย่างมาก

---

### คำถามข้อที่ 3: ความเข้าใจที่ถูกต้องเรื่อง `--max-model-len`, `--gpu-memory-utilization`, และ Quantization
> **"ในทีมมีวิศวกรเสนอให้ลดค่า `--max-model-len` จาก `16384` ลงเหลือ `4096` เพื่อเพิ่มพื้นที่ KV-Cache Pool ให้รับผู้ใช้พร้อมกันได้มากขึ้น 4 เท่า คำกล่าวนี้ถูกต้องหรือไม่? หากต้องการขยายขนาด KV-Cache Pool จริงๆ บนการ์ด L4 24GB ต้องปรับอะไรบ้าง?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **คำกล่าวนี้ไม่ถูกต้องในแง่ขนาดของ KV-Cache Pool:** ใน `vLLM` ขนาดของ KV-Cache Block Pool ทั้งหมดถูกคำนวณและจองไว้ล่วงหน้าตั้งแต่ตอนสตาร์ทเซิร์ฟเวอร์ (`profile_run`) ตามสมการ:
  $$V_{\text{KV\_Pool}} = (V_{\text{total}} \times \texttt{--gpu-memory-utilization}) - V_{\text{weights}} - V_{\text{activations}}$$
  การลด `--max-model-len` **ไม่ได้ทำให้ `V_KV_Pool` มีจำนวนบล็อกเพิ่มขึ้น** (เว้นแต่ช่วยลด Activation Peak ตอน `profile_run` ลงเพียงเล็กน้อย)
- **หน้าที่ที่แท้จริงของ `--max-model-len 4096`:**
  1. ช่วยให้เซิร์ฟเวอร์สตาร์ทผ่าน (Startup Validation) หากพื้นที่ KV-Cache ที่เหลือมีขนาดน้อยกว่า `max_position_embeddings` ดั้งเดิมของโมเดล (เช่น 32k หรือ 128k โทเคน)
  2. ป้องกันไม่ให้คำขอเดียวที่ส่ง Prompt ยาว 16,384 โทเคนเข้ามาผูกขาดบล็อกใน Pool ไปคนเดียวจนคำขออื่นเข้าไม่ได้
- **วิธีขยายขนาด KV-Cache Pool จริงให้เพิ่มขึ้นมากกว่า 3–4 เท่า:**
  1. **ลด $V_{\text{weights}}$ ด้วย Quantization:** เปลี่ยนจากโมเดล BF16 (`14.19 GiB` / `15.24 GB` สำหรับโมเดล 7B) ไปเป็น **AWQ 4-bit (`--quantization awq_marlin`, น้ำหนักจริง `5.22 GiB` รวม Untied FP16 embeddings)** หรือ **FP8 (`--quantization fp8`, `~8.11 GiB`)** ซึ่งคืนพื้นที่ VRAM กว่า `6.1–9.0 GiB` เข้าสู่ KV-Cache Pool โดยตรง
  2. **เพิ่ม `--gpu-memory-utilization`:** ขยับจากค่าอนุรักษนิยม `0.85` ขึ้นเป็น `0.90`–`0.92` เพื่อดึง VRAM ส่วนที่ปล่อยว่างอีก `~1.575 GiB` (บน `22.50 GiB` ECC-usable L4) มาสร้าง Physical KV Blocks เพิ่ม (ขยายรวม `4.41×` จาก `58,700` เป็น `258,773` โทเคน)

---

### คำถามข้อที่ 4: การจูน Unified Chunked Prefill (`--max-num-batched-tokens`) เพื่อแลกเปลี่ยนระหว่าง TTFT กับ ITL
> **"ในการตั้งค่า Unified Chunked Prefill ของ `vLLM` V1 พารามิเตอร์ `--max-num-batched-tokens` ส่งผลต่อค่า TTFT (Time-To-First-Token) และ ITL (Inter-Token Latency) อย่างไร? คุณจะเลือกตั้งค่านี้อย่างไรระหว่างระบบ Real-time Interactive Chat กับระบบ Offline Document Summarization?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **กลไกของ `--max-num-batched-tokens`:** พารามิเตอร์นี้กำหนด "งบประมาณจำนวนโทเคนรวมสูงสุด" ที่ Unified Scheduler จะส่งเข้า GPU Model Runner ใน 1 รอบการทำงาน (Forward Pass Step) โดยรวมทั้งโทเคนจากเฟส Decode (คำขอละ 1 โทเคน) และชิ้นส่วนโทเคนจากเฟส Prefill (Chunked Prefill tokens)
- **ผลกระทบเชิง Trade-off:**
  - **ถ้าตั้งค่าต่ำ (เช่น `512` หรือ `1024`):** แต่ละรอบของ Forward Pass จะใช้เวลาสั้นมาก ทำให้คำขอที่กำลังอยู่ในเฟส Decode ได้รับการอัปเดตโทเคนใหม่ถี่ขึ้น ส่งผลให้ **ITL ต่ำและสม่ำเสมอมาก (Streaming ลื่นไหล)** แต่คำขอที่มี Prompt ยาว 4,096 โทเคนจะต้องถูกหั่นและรอประมวลผลหลายรอบกว่าจะจบ Prefill ทำให้ **TTFT สูงขึ้น** และใช้ Compute ของ GPU ได้ไม่เต็มอิ่ม
  - **ถ้าตั้งค่าสูง (เช่น `4096` หรือ `8192`):** GPU สามารถประมวลผล Prompt ยาวให้เสร็จภายใน 1–2 รอบด้วยความอิ่มตัวของหน่วยประมวลผล (Compute-bound saturation) ทำให้ **TTFT เร็วขึ้นและมี Total Throughput สูงขึ้น** แต่เวลาต่อ 1 รอบ Forward Pass จะนานขึ้น ส่งผลให้คำขออื่นๆ ที่พ่วงอยู่ใน Batch เดียวกันต้องรอจบรอบนานขึ้น (**ITL พุ่งสูงขึ้น**)
- **การเลือกค่าตามประเภทระบบ:**
  - **Real-time Interactive Chat:** เน้นคุม ITL p95 ไม่ให้เกิน `25–30 ms` เพื่อให้อ่านทันตา จึงควรตั้ง `--max-num-batched-tokens` ไว้ที่ระดับปานกลาง เช่น **`1024` ถึง `2048`**
  - **Offline Document Summarization / Batch Pipeline:** ไม่แคร์ความลื่นไหลของการสตรีมทีละคำ แต่ต้องการ Throughput รวมสูงสุดและลดต้นทุนต่อ 1 ล้านโทเคน จึงควรตั้ง `--max-num-batched-tokens` ให้สูง เช่น **`4096` ถึง `8192`**

---

### คำถามข้อที่ 5: การวิเคราะห์ Unit Economics และการตัดสินใจทางสถาปัตยกรรม (Build vs Buy)
> **"ผู้บริหารถามว่า 'ทำไมเราต้องดูแลคลัสเตอร์ `vLLM` บนการ์ด L4 เอง ในเมื่อเรียกใช้ Commercial API จ่ายตามจริงแค่ \$0.60 ต่อ 1 ล้านโทเคน?' คุณจะใช้ตัวเลขจากผลการทดสอบและสมการ Unit Economics ตอบคำถามนี้อย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **การแปลง Throughput เป็นต้นทุนทางการเงิน:** เราไม่ตัดสินใจด้วยความรู้สึก แต่ใช้สมการต้นทุนต่อ 1 ล้านโทเคน:
  $$\text{Cost}_{1\text{M}}(u) = \frac{C_{\text{hour}} \times 1,000,000}{T_{\text{peak}} \times 3,600 \times u}$$
  โดยที่ $C_{\text{hour}} = \$0.85/\text{hr}$ สำหรับเครื่อง Cloud L4 GPU และจากการปรับจูน `vLLM` V1 ด้วย AWQ 4-bit + Automatic Prefix Caching (Config C) เราทำ Goodput ที่ผ่านเกณฑ์ SLA ได้ $T_{\text{peak}} = 1,450\text{ tokens/sec}$ (หรือผลิตได้สูงสุด $5.22\text{ ล้านโทเคนต่อชั่วโมง}$)
- **การชี้จุดคุ้มทุน (Break-even Utilization — 1× L4 vs 2× L4 HA):**
  - ที่ระดับการใช้งานเต็มความจุ ($u = 100\%$) ต้นทุนของการรันเองบน 1× L4 อยู่ที่ `\$0.85 / 5.22 = \$0.163 / 1M tokens` (ถูกกว่า API `\$0.60` ถึง `72.9%`) และที่ $u = 50\%$ อยู่ที่ `\$0.326 ≈ \$0.33 / 1M` (ประหยัด **`45.7%`**) โดยมีจุดคุ้มทุนที่ **$u_{\text{break-even}} = 27.1\%$**
  - **ความจริงระดับ Production HA (`2× L4 Warm-Standby = \$1.70/hr`):** ระบบ Production ที่ต้องการ 99.9% Availability ต้องมีเครื่องสำรอง ทำให้จุดคุ้มทุนขยับเป็น **`54.3%`** (`\$0.65/1M` ที่ $u=50\%$ และประหยัด **`32.2%`** ที่ $u=80\%$) เมื่อบวก **Platform TCO (`+15–25%`)** จุดคุ้มทุนจริงอยู่ที่ `~62–68%`
- **ข้อเสนอแนะเชิงกลยุทธ์ (Hybrid Architecture & 2026 Market Nuance):**
  1. แม้ตลาด Serverless 7B API ในปี 2026 จะราคาต่ำมาก (`\$0.05–\$0.20/1M`) แต่หากองค์กรมีข้อบังคับ **PDPA / Data Sovereignty**, ต้องการ **Deterministic Tail Latency** (ไม่ติด Rate Limit ภายนอก), หรือมีทราฟฟิกสม่ำเสมอเกินจุดคุ้มทุน HA (`> 54.3%`) การโฮสต์ `vLLM` เองบน 2× L4 จะให้ทั้งความปลอดภัยและต้นทุนที่คาดการณ์ได้ (ประหยัด **`45.7%–72.9%`** บน 1× L4 หรือ **`32.2%–45.7%`** บน 2× L4 HA เทียบกับ Enterprise Managed API `\$0.60/1M`)
  2. สำหรับช่วงเวลาที่ทราฟฟิกต่ำกว่าจุดคุ้มทุน หรือเกิด Spike กระทันหันเกินความจุของคลัสเตอร์ เราจะใช้สถาปัตยกรรม **AI Gateway (บทที่ 4)** ร่วมกับ **KEDA Autoscaling (บทที่ 5)** เพื่อลดจำนวน Pod ลงในเวลากลางคืน และทำ Automated Fallback ไปยัง Managed API เฉพาะส่วนที่ล้นความจุ (Burst Traffic) เพื่อให้ได้ทั้งต้นทุนต่ำสุดและความเสถียร 99.9%+

---

### คำถามข้อที่ 6 (2026 Extension): Disaggregated Prefill–Decode (PD) และการตรวจ Eval Gate หลัง Quantization
> **"หากบริษัทเริ่มให้บริการ Long-Context RAG (Prompt ยาว 32k tokens) จนทำให้ ITL ของแชตบอตกระตุกแม้ตั้ง `--max-num-batched-tokens` แล้ว และลูกค้าบ่นว่าโมเดล AWQ ตอบภาษาไทยเพี้ยนบางกรณี คุณจะออกแบบสถาปัตยกรรมและกระบวนการตรวจสอบอย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **แก้ปัญหา Prefill Interference ด้วย Disaggregated Prefill–Decode (PD) พร้อมพิสูจน์แบนด์วิดท์เครือข่าย:**
  - แยก Cluster Pool ออกเป็น **Prefill Pool** (จูนเพื่อ Compute-bound Throughput สำหรับ Prompt ยาว) และ **Decode Pool** (จูนเพื่อ Memory-Bandwidth-bound `ITL < 25 ms` โดยไม่ถูกงาน Prefill ยาวแทรกคิว) แล้วส่งต่อ KV-Cache ระหว่างสอง Pool ผ่าน **RDMA / NIXL** หรือ **LMCache** (`llm-d`)
  - **คณิตศาสตร์แบนด์วิดท์ส่งถ่าย KV-Cache (`32k` Prompt บน `Qwen2.5-7B` ที่ `56 KiB/token`):**
    $$\text{KV Size}_{32\text{k}} = 32,768 \times 56\text{ KiB} = \mathbf{1.75\text{ GiB}}\text{ (}\approx 1.88\text{ GB)}$$
    - บนเครือข่าย **10GbE ทั่วไป (`1.25 GB/s`):** ใช้เวลาส่งถ่าย $\frac{1.88}{1.25} \approx \mathbf{1.4\text{–}1.5\text{ วินาที}}$ ต่อคำขอ ซึ่งทำลาย `TTFT < 800 ms` ทันที (จึง **ห้าม** ทำ Disaggregated PD บน 10GbE!)
    - บนเครือข่าย **400GbE RDMA / InfiniBand (`50 GB/s`):** ใช้เวลาส่งถ่ายเพียง $\frac{1.88}{50} \approx \mathbf{35\text{–}38\text{ ms}}$ (และซ่อนเวลาแฝงได้อีกด้วยการทำ Layer-wise Pipelined Transfer ผ่าน NIXL) ทำให้ยังคงรักษาทั้ง `TTFT < 800 ms` และ `ITL < 30 ms` ได้พร้อมกัน
- **แก้ปัญหาคุณภาพภาษาไทยด้วย Quantization Eval Gate และเปรียบเทียบ Trade-off ระหว่าง AWQ กับ FP8:**
  - ปฏิบัติตามหลักใน *AI Engineering* (Chip Huyen): ห้ามดูแค่ TTFT/TPS แต่ต้องรัน Automated Eval Gate (`eval_thai_quality.py`) วัด **JSON Schema Validity** และ **Thai Domain Accuracy** ก่อน Promote Model Artifact ทุกครั้ง
  - **AWQ INT4 vs Native FP8 Calibration Trade-off:**
    - **INT4-AWQ (`5.22 GiB`, `ITL 23.8 ms`):** อาศัย Activation-Aware Calibration Dataset เพื่อคำนวณ Scaling Factors ของน้ำหนักสำคัญ (Salient Weights) หาก Calibration Set เป็นภาษาอังกฤษล้วน อาจเกิด Salience Drift กับ Subword ภาษาไทยหรือคีย์ JSON ซับซ้อน (แก้ไขเบื้องต้นได้ด้วยการ Re-calibrate AWQ ด้วยชุดข้อมูลภาษาไทยขององค์กร)
    - **Native FP8 (`--quantization fp8 --kv-cache-dtype fp8`, `~8.11 GiB`, `ITL 29.2 ms`):** บนการ์ด Ada Lovelace (L4) / Hopper (H100) ใช้ Dynamic Per-tensor / Per-token FP8 `E4M3` Scaling จึงไวต่อชุดข้อมูล Calibration น้อยกว่ามาก รักษาความแม่นยำภาษาไทยและ JSON ได้ใกล้เคียง BF16 (`>= 99%`) พร้อมลด KV-Cache ลงครึ่งหนึ่ง (`28 KiB/token`) โดยแลกกับ Decode ITL ที่สูงขึ้นเล็กน้อย (`29.2 ms` เทียบกับ `23.8 ms`) และ Throughput ต่ำกว่า AWQ (`1,040` vs `1,450 eff tok/s`)

---

## 9. ตรวจสอบความสำเร็จของบทที่ 3 (Verification Command)

ก่อนเข้าสู่บทที่ 4 ให้รันสคริปต์ตรวจสอบความสมบูรณ์ของบทที่ 3 ด้วยคำสั่งต่อไปนี้:

```bash
bash labs/m3-vllm/verify_m3.sh
```

### 9.1 รายการไฟล์ส่งมอบใน [`labs/m3-vllm/`](../labs/m3-vllm/) (Deliverables)
- `start_vllm_baseline.sh` — สคริปต์รัน `vLLM` V1 โหมด Baseline (ปิด APC: `--no-enable-prefix-caching`; รองรับ `--local-cpu`, `--local-rtx4050` และ `--cloud-gpu`)
- `start_vllm_optimized.sh` — สคริปต์รัน `vLLM` V1 โหมด Optimized (รองรับ `--local-cpu`, `--local-rtx4050`, `--cloud-gpu` AWQ, และ `--cloud-gpu-fp8` FP8 W+KV)
- `eval_thai_quality.py` — Mini-Lab Quantization Quality Eval Gate สำหรับตรวจภาษาไทยและ Structured JSON (`--simulate` / `--live`)
- `run_benchmark_suite.sh` — ชุดทดสอบ Benchmark (TTFT p95, ITL p95, TPS, KV-Cache %, Prefix Hit %, และ Unit Economics ต่อ 1M Tokens รองรับ `--backend`)
- `optimization-report-template.md` — แบบฟอร์มรายงานผลการปรับจูนสำหรับให้ผู้เรียนกรอกผลจริง (พร้อมตัวอย่างเฉลยที่ `examples/optimization-report-sample.md`)
- `verify_m3.sh` — สคริปต์ตรวจสอบความถูกต้องอัตโนมัติของ Module 3 (`--target examples|workspace`)

### 9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] คำนวณ KV-Cache pool ในหน่วย Pure Binary `GiB` บน ECC-usable L4 `22.50 GiB` (`13.82 GiB` / `258,773 tokens` vs `3.135 GiB` / `58,700 tokens` หรือขยายขึ้น **`4.41×`** ด้วยน้ำหนัก AWQ จริง `5.22 GiB`) และรัน `--local-cpu --dry-run` ตรงตามมาตรฐาน `HF_HOME`
- [ ] รัน `bash labs/m3-vllm/run_benchmark_suite.sh --simulate` ได้ผลลัพธ์ L4 `300 GB/s` Roofline (`Config C C=1`: `44.5 tok/s` @ `22.0 ms` ITL, `Config D FP8+FP8KV`: `1,040.0 tok/s` @ `29.2 ms` ITL) และ Unit Economics (`1× L4` Break-even `27.1%`, `-45.7%` @ `u=50%`; `2× L4 HA` Break-even `54.3%`, `-32.2%` @ `u=80%`)
- [ ] กรอกรายงานลงใน `optimization-report-template.md` แล้วตรวจผ่านด้วย `bash labs/m3-vllm/verify_m3.sh --target workspace` (หรือตรวจโครงสร้างและตัวอย่างด้วย `bash labs/m3-vllm/verify_m3.sh`)

### 9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 3 (Curated Verified Resources)
1. **[แหล่งหลัก 3.1]** **`vLLM` Official Documentation — V1 Engine Architecture & Performance Tuning**  
   - URL: https://docs.vllm.ai/en/latest/design/v1/ และ https://docs.vllm.ai/en/latest/configuration/optimization.html  
   - ส่วนที่ควรอ่าน: *Automatic Prefix Caching*, *Chunked Prefill*, *Optimization & Tuning* (ใช้เวลาอ่าน ~3 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 3.2]** **PagedAttention Paper (SOSP '23) — Efficient Memory Management for Large Language Model Serving**  
   - URL: https://arxiv.org/abs/2309.06180  
   - ส่วนที่ควรอ่าน: *Section 3 Memory Waste & Section 4 PagedAttention* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **Anyscale / vLLM Blog — Prefix Caching & Chunked Prefill Tuning**  
   - URL: https://docs.vllm.ai/en/latest/features/automatic_prefix_caching.html  
   - ส่วนที่ควรอ่าน: *How APC Works & Metrics (`prefix_cache_hits_total`)* (ใช้เวลาอ่าน ~1 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ 2025–2026]** **AI Systems Performance Engineering** *(Chris Fregly, O'Reilly 2025)*, **AI Engineering** *(Chip Huyen, O'Reilly 2025 — Eval Gates & Latency/Cost)*, และ **How to Scale Your Model** *(Google DeepMind, 2025 — Roofline & Parallelism Math)*

### Paired Free External Labs & Unseen Drills
สำหรับผู้เรียนตามเส้นทาง [24-Week Hybrid Pathway](../PATHWAY_24_WEEKS.md) (Block 3: W7–W9) แนะนำให้เจาะลึกทฤษฎีและแบบฝึกหัดด้าน Quantization และ LLM Inference Optimization เพิ่มเติมจาก:
- **MIT 6.5940 EfficientML.ai:** https://hanlab.mit.edu/course และ https://efficientml.ai — ศึกษาเชิงลึกเรื่อง **Quantization & LLM Deployment** (AWQ, Weight/Activation Quantization, KV-Cache Compression และ Memory-Bandwidth Optimization) เพื่อเสริมความเข้าใจก่อนทำ Benchmark ใน `labs/m3-vllm/`
