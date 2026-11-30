# High-Scale AI Infrastructure System Design Playbooks (45–60 Minute Whiteboard Guide)

> **Target Roles & Organizations:** Mid-to-Senior AI Platform / AI Infrastructure Engineer interviews at **Agoda, SCBX / SCB DataX, KBTG, Sertis, LINE MAN Wongnai, True Digital, KTB/TTB, Amity, Grab, Shopee**, and **Remote Cloud-Native AI Teams**.  
> **Companion Artifacts:** [`README.en.md`](../README.en.md) | [`PATHWAY_24_WEEKS.md`](../PATHWAY_24_WEEKS.md) | [`labs/m6-capstone-siamshield/examples/design-doc-sample.md`](../labs/m6-capstone-siamshield/examples/design-doc-sample.md)

---

## Part 0: 45-Minute Blank-Whiteboard Estimation Framework

When handed a blank whiteboard and a prompt such as *"Design a multi-region LLM serving platform for 5,000 QPS"* or *"Design a PDPA-compliant enterprise RAG & agent platform"*, structure your 45 minutes into **five disciplined phases**:

| Time Window | Phase | Concrete Deliverables on the Whiteboard |
| :---: | :--- | :--- |
| **0–5 min** | **1. Requirements & SLOs** | Clarify QPS (peak vs avg), input/output token distribution, `TTFT p95`, `ITL p95`, availability SLA (`99.9%`–`99.95%`), data residency / PDPA constraints, and cost ceiling (`$/1M tokens`). |
| **5–15 min** | **2. Back-of-the-Envelope Math** | Compute total tokens/sec, Prefill FLOPs vs Decode memory-bandwidth saturation, KV-Cache bytes/token, GPU count + `N+1` failover headroom, and break-even utilization. |
| **15–30 min** | **3. High-Level Architecture** | Draw Data Plane vs Control Plane: Edge/Anycast, AI Gateway (`LiteLLM` + `InferencePool` EPP), Exact/Semantic Cache, Serving Pool (`vLLM` V1), and Observability/Autoscaling (`DCGM` + `KEDA` / `Kueue`). |
| **30–40 min** | **4. Deep-Dive Bottlenecks & Failure Modes** | Address KV-Cache preemption thrashing, head-of-line blocking, retry storms (`num_retries: 0`), Spot preemption, NVIDIA XID errors, and cross-region failover. |
| **40–45 min** | **5. Trade-offs, FinOps & Observability** | Defend model compression (`AWQ`/`FP8`), Reserved + Spot + API spillover layering, and SLO multi-window burn-rate alerts. |

### Hardware & Capacity Cheat-Sheet (Memorize for Whiteboard Math)
| Accelerator / Interconnect | Memory & Bandwidth | Compute (FP8 / BF16) | Typical Whiteboard Role |
| :--- | :--- | :--- | :--- |
| **NVIDIA L4 (24GB)** | `24 GB GDDR6` / `300 GB/s` | `242 TFLOPS` FP8 / `121` BF16 | Cost-efficient 7B–8B AWQ/FP8 serving (`~\$0.60–\$0.85/hr`) |
| **NVIDIA H100 SXM (80GB)** | `80 GB HBM3` / `3.35 TB/s` | `1,979 TFLOPS` FP8 / `989` BF16 | High-QPS 70B–405B serving & distributed training |
| **NVLink (4th Gen, H100)** | `900 GB/s` bidirectional | Intra-node (`8× GPU`) | Tensor Parallelism (`TP=2..8`) AllReduce |
| **InfiniBand / RoCEv2 (400GbE)** | `50 GB/s` per NIC | Inter-node fabric | Pipeline Parallelism (`PP`), Disaggregated KV transfer, RDMA |

---

## Case 1: Multi-Region High-QPS LLM Gateway & Hybrid FinOps (5,000+ QPS)

### 1.1 Requirements & SLOs
- **Traffic Profile:** `5,000 QPS` peak (`3,500 QPS` `tier-realtime` chat/copilot + `1,500 QPS` `tier-batch` summarization).
- **Token Distribution:** Average `800` input tokens, `200` output tokens per request (total `1,000` tokens/req).
- **Latency & Availability SLOs:** `TTFT p95 < 800 ms`, `ITL p95 < 30 ms`, `99.95%` availability across 2 regions (`ap-southeast-1` + `ap-southeast-2`).
- **Compliance & Budget:** Thai PDPA PII masking (`<THAI_ID_REDACTED>`, `<THAI_PHONE_REDACTED>`) before caching or external spillover; blended unit cost `< \$0.40 / 1M output tokens`.

### 1.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Raw Token Throughput:**
   $$\text{Total Output Throughput} = 5,000\text{ QPS} \times 200\text{ tokens/req} = \mathbf{1,000,000\text{ output tokens/sec}}$$
   $$\text{Total Input Throughput} = 5,000\text{ QPS} \times 800\text{ tokens/req} = \mathbf{4,000,000\text{ input tokens/sec}}$$
2. **Cache Offload (Exact Redis + Semantic Cache = 25% Hit Rate):**
   $$\text{Origin Output Throughput} = 1,000,000 \times (1 - 0.25) = \mathbf{750,000\text{ output tokens/sec}}$$
3. **GPU Fleet Sizing (using H100 80GB serving `Qwen2.5-72B-Instruct-FP8` or `Llama-3.1-70B-FP8` at `TP=2`, yielding ~`3,000 output tokens/sec` per 2-GPU replica within ITL `< 30 ms`):**
   $$\text{Replicas Needed} = \frac{750,000}{3,000} = 250\text{ replicas} = \mathbf{500\text{ H100 GPUs}}$$
   Adding `15%` N+1 / regional failover headroom: $500 \times 1.15 = \mathbf{575\text{ H100 GPUs}}$ across two regions.
4. **Hybrid FinOps Capacity Layering & Blended Cost:**
   - **60% Reserved/Committed GPUs** (345 GPUs at `\$2.10/hr`): steady baseline load (`450k tok/s`).
   - **25% Spot GPUs** (144 GPUs at `\$1.15/hr`): daytime burst (`187.5k tok/s`), protected by Checkpoint/Drain.
   - **15% Commercial API Spillover** (`112.5k tok/s` at `\$0.60/1M` tokens): absorbs sudden 10× spikes without over-provisioning GPUs.
   - At `3,000 tok/s` per 2×H100 (`\$4.20/hr` reserved): $\text{Cost}_{1\text{M}} = \frac{4.20 \times 10^6}{3,000 \times 3,600 \times 0.75} = \mathbf{\$0.52/1\text{M}}$ (or `\$0.29/1M` blended on smaller 7B–8B AWQ models on L4).

### 1.3 Architecture Diagram

```mermaid
flowchart LR
    Clients["Global Clients (5,000+ QPS)"] -->|"Anycast + GeoDNS"| Edge["Regional Ingress & WAF (TLS Termination)"]
    Edge -->|"Pre-Call PDPA Masking"| GW["LiteLLM + K8s InferencePool EPP (2 Regions)"]
    GW -->|"Lookup (Hash / Vector)"| Cache["Redis Exact Cache + Qdrant Semantic Cache (25% Hit)"]
    Cache -->|"Cache Miss (75%)"| Router["Hybrid Capacity Router (Priority + Spillover)"]
    Router -->|"60% Baseline"| ResPool["Reserved GPU Pool (vLLM V1 + APC)"]
    Router -->|"25% Burst"| SpotPool["Spot GPU Pool (KEDA Scaled)"]
    Router -->|"15% Peak Spillover"| ExtAPI["Commercial LLM API Fallback (Redacted Only)"]
```

### 1.4 Bottlenecks, Trade-offs & Interview Follow-up Questions
- **Exact Cache vs Semantic Cache:** Exact cache (`Redis`, `< 5 ms`) has zero false positives once PDPA normalization is applied; Semantic Cache (`cosine >= 0.96`) risks returning wrong answers on subtle entity changes (e.g., different dates/amounts). **Mitigation:** Restrict Semantic Cache to FAQ/static intents and bypass it for transactional/SQL prompts.
- **Retry Storm Amplification:** Retrying failed streams across 5,000 QPS multiplies traffic by $1 + r$. **Rule:** Set `num_retries: 0` at the gateway for streaming requests and fail over once on `stream_timeout` (`3.0s`) to the secondary pool or regional standby.
- **Graceful Degradation Ladder:** (1) Shed `tier-batch` (`HTTP 429`) via EPP priority (`-10`) → (2) Route `tier-realtime` overflow to quantized 7B–8B model → (3) Spillover anonymized prompts to Commercial API.

---

## Case 2: Large Model Serving (70B–405B+) & Disaggregated Prefill/Decode

### 2.1 Requirements & SLOs
- **Models:** `Llama-3.1-70B-Instruct (FP8)` and `Llama-3.1-405B-Instruct (FP8)` with `32k–128k` context windows.
- **Core Problem:** Long-prompt Prefill (`32k` tokens) is **Compute-Bound** and monopolizes GPU SMs for hundreds of milliseconds, causing severe **ITL spikes (`> 100 ms`)** for concurrent Decode users in a co-located engine.
- **SLOs:** `TTFT p95 < 1.5 s` (at 16k prompt), `ITL p95 < 35 ms` (strictly isolated from prefill bursts).

### 2.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Model Weights & Parallelism Sizing (FP8 = 1 Byte/param):**
   - **70B FP8:** Weights = `70 GB`. A single H100 (`80 GB`) leaves only `~8 GB` for KV-Cache. Using **`TP=2`** on `2× H100` gives `160 GB` total VRAM → `160 - 70 - 6 (CUDA/Act) = 84 GB` KV-Cache pool.
   - **405B FP8:** Weights = `405 GB`. Using **`TP=8`** on `1× 8-H100` node (`640 GB` total VRAM) leaves `640 - 405 - 25 = 210 GB` KV-Cache pool. (For `BF16` at `810 GB`, use `TP=8 × PP=2` across 2 nodes).
2. **Why TP Stays Intra-Node (NVLink vs InfiniBand/RoCEv2):**
   - Each Transformer layer in TP executes 2 `AllReduce` collectives on hidden state $H = 8,192$ (FP16 = 2B) for batch $B = 32$ tokens:
     $$\text{Data per AllReduce} = 2 \cdot \frac{\text{TP}-1}{\text{TP}} \cdot (B \cdot H \cdot 2\text{B}) \approx 2 \times 0.875 \times (32 \times 8,192 \times 2) \approx 0.92\text{ MB}$$
   - Across `80` layers (`160` AllReduces/step): `147 MB/step`. Over **NVLink (`900 GB/s`)**, transfer takes `~0.16 ms` (plus small kernel launch latency); over **400GbE RoCEv2 (`50 GB/s`)**, it takes `~3.0 ms` + network jitter, blowing up `ITL < 35 ms`. Therefore, **keep TP inside NVLink** and use **PP or DP across nodes**.
3. **Disaggregated Prefill → Decode KV-Cache Transfer Budget:**
   - For `Llama-3.1-70B` (GQA: $L=80, H_{kv}=8, D_h=128$, FP8 KV = 1B):
     $$\text{KV}_{\text{bytes/token}} = 2 \times 80 \times 8 \times 128 \times 1\text{ B} = \mathbf{160\text{ KiB/token}}$$
   - A `16,384`-token prompt produces $16,384 \times 160\text{ KiB} = \mathbf{2.5\text{ GiB}}$ of KV-Cache.
   - Over `400GbE InfiniBand/RDMA` (`50 GB/s` = `46.5 GiB/s`): $\text{Transfer Time} = \frac{2.5}{46.5} \approx \mathbf{54\text{ ms}}$ (pipelined layer-by-layer via NIXL/RDMA, well within `TTFT < 1.5 s`, while Decode nodes never experience Prefill stalls).

### 2.3 Architecture Diagram

```mermaid
flowchart LR
    Client["Long-Context Client (32k Prompt)"] -->|"HTTP/gRPC"| EPP["K8s InferencePool EPP + llm-d Router"]
    EPP -->|"1. Prefix-Aware Route"| Prefill["Prefill Pool (Compute-Bound H100s)"]
    Prefill -->|"2. Layer-wise KV-Cache RDMA (NIXL / 400GbE)"| Decode["Decode Pool (Bandwidth-Bound H100s)"]
    EPP -->|"3. Stream Assignment"| Decode
    Decode -->|"4. Token Stream (ITL < 35ms)"| Client
```

### 2.4 Bottlenecks, Trade-offs & Interview Follow-up Questions
- **When NOT to Disaggregate:** For short prompts (`< 1,000` tokens), co-located `vLLM` V1 **Unified Chunked Prefill** (`--max-num-batched-tokens 2048`) is simpler and avoids RDMA transfer overhead and idle Prefill/Decode pool imbalances.
- **TP vs PP Trade-off:** `TP` minimizes single-request latency (great for `tier-realtime`) but requires NVLink; `PP` works over slower Ethernet/IB between nodes but introduces pipeline bubbles (`(PP - 1) / (M + PP - 1)`) unless micro-batching $M$ is large.
- **Prefix Cache Affinity:** `llm-d` EPP (`inference.networking.k8s.io/v1`) routes requests sharing system prompts to the same Prefill worker to maximize APC hit rate before transferring only the delta KV blocks.

---

## Case 3: PDPA-Compliant Enterprise RAG & Secure Agent Platform

### 3.1 Requirements & SLOs
- **Corpus:** `10M` enterprise documents (Thai + English PDFs, policies, contracts), updated incrementally.
- **Security & Compliance:** Strict **Row-Level ACL** (user only retrieves chunks they have RBAC/ABAC permission for), **zero PDPA PII leakage** (13-digit Thai National ID & phone masked before LLM/logs), and **isolated execution** for untrusted Agent-generated Python/SQL code.
- **SLO:** End-to-end RAG first-token latency `p95 < 1.5 s`.

### 3.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Vector Index & RAM Sizing:**
   - `10M` docs × `5` chunks/doc = `50M` chunks.
   - `1,024`-dim embeddings in `FP16` (`2 Bytes/dim`) = $1,024 \times 2 = 2\text{ KB/chunk}$.
   - Raw vector size = $50\text{M} \times 2\text{ KB} = \mathbf{100\text{ GB}}$.
   - With **HNSW** graph metadata (`~1.5×` overhead) + BM25 inverted index (`~30 GB`): Total RAM = $\mathbf{180\text{ GB}}$ → deploy **3 Vector DB shards × 64 GB RAM** (or `128 GB` each with replica HA).
2. **End-to-End `1,500 ms` Latency Budget Breakdown:**
   - Pre-call PDPA Masking (`PDPAPIIMasker` regex/NER): `5 ms`
   - Query Embedding (batched BGE-M3 / multilingual): `25 ms`
   - Hybrid Search (Dense HNSW + Sparse BM25 + **Pre-filter ACL**): `80 ms`
   - Cross-Encoder Reranker (top-50 → top-5): `120 ms`
   - Prompt Assembly + `vLLM` TTFT (with APC): `350 ms`
   - **Total TTFT:** `580 ms` (leaves `> 900 ms` headroom inside `1.5 s` SLO).
3. **Agent Tool Sandbox Density (`500` concurrent Python/SQL sandboxes):**
   - **Firecracker MicroVM:** `~5 MB` VMM overhead + `128 MB` guest RAM = `133 MB/VM` → `500 × 133 MB = 66.5 GB RAM`, boot time `~125 ms` (hardware-virtualized KVM isolation).
   - **gVisor (`runsc`):** `~15 MB` overhead + `64 MB` app RAM = `79 MB/pod` → `39.5 GB RAM` (user-space kernel syscall interception, native Kubernetes `runtimeClassName: gvisor`).

### 3.3 Architecture Diagram

```mermaid
flowchart TD
    Docs["Enterprise Docs (10M Thai/EN)"] -->|"Async Ingestion"| Ingest["OCR + Semantic Chunker + ACL Tagger"]
    Ingest -->|"Dense + Sparse + ACL Metadata"| VDB["Sharded Hybrid Vector DB (HNSW + BM25)"]
    User["Employee Query + JWT Claims"] -->|"Pre-Call Filter"| Masker["PDPA PII Masker (Thai ID / Phone Redacted)"]
    Masker -->|"Embed + Pre-Filter ACL"| VDB
    VDB -->|"Top-50 Chunks"| Rerank["Cross-Encoder Reranker (Top-5)"]
    Rerank -->|"Grounded Prompt"| LLM["vLLM V1 Serving Pool"]
    LLM -->|"Tool Call (Python / SQL)"| Sandbox["Firecracker MicroVM / gVisor Sandbox (No Egress)"]
```

### 3.4 Bottlenecks, Trade-offs & Interview Follow-up Questions
- **Pre-Filtering vs Post-Filtering ACL:** Never use **Post-filtering** (fetch top-10, then drop unauthorized docs) because if a user lacks access to the top-10 matches, they get `0` results (recall collapse) and timing side-channels leak existence. Always use **Pre-filtering** (bitmap/inverted-index ACL filter evaluated during HNSW traversal).
- **Firecracker vs gVisor:** Choose **Firecracker MicroVM** when running arbitrary untrusted LLM-generated Python/bash code (strongest hypervisor boundary); choose **gVisor** when you need fast, native Kubernetes Pod semantics (`runtimeClassName: gvisor`) with minimal operational friction.
- **Prompt Injection Defense:** Separate system instructions from retrieved chunks, disable internet egress (`NetworkPolicy` default-deny) inside the Agent Sandbox, and enforce read-only DB credentials with row limits.

---

## Case 4: Multi-Tenant GPU Cluster for Mixed Training & Inference

### 4.1 Requirements & SLOs
- **Cluster:** `128× GPU` shared fleet serving daytime **Online Inference** (`tier-realtime`) and 24/7 **Distributed Training / Eval Sweeps** (`training-team`, `research-team`).
- **Targets:** Fleet GPU utilization `> 80%` (avoiding daytime-only idle waste), zero starvation for `tier-realtime`, and automated recovery from hardware faults (`NVIDIA XID` errors).

### 4.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Kueue Cohort Quota & Borrowing Allocation (`128` GPUs):**
   - Daytime peak: `80` GPUs pinned to `tier-realtime` (`vLLM` + `KEDA`), `48` GPUs in `gpu-shared-cohort` (`training-team-cq` nominal `32` + `research-team-cq` nominal `16`).
   - Nighttime off-peak: `tier-realtime` scales down from `80` → `32` GPUs, lending `48` idle GPUs to `gpu-shared-cohort` (`96` GPUs active for Training). When morning traffic rises, `Kueue` `reclaimWithinCohort: Any` preempts low-priority research jobs (`priority: 100`) within `60 s`.
2. **Checkpoint I/O & Young-Daly Optimal Interval ($T_{\text{opt}}$):**
   - Training a `70B` model with AdamW (`FP32` master weights + momentum + variance + grads = `16 Bytes/param`):
     $$\text{Checkpoint Size} = 70 \times 10^9 \times 16\text{ B} = \mathbf{1.12\text{ TB}}$$
   - Writing to **Parallel Lustre / S3 Express One Zone** at `20 GB/s`:
     $$T_{\text{ckpt}} = \frac{1,120\text{ GB}}{20\text{ GB/s}} = \mathbf{56\text{ seconds}}$$
   - With a 128-GPU cluster $\text{MTBF} = 12\text{ hours} = 43,200\text{ seconds}$:
     $$T_{\text{opt}} = \sqrt{2 \cdot T_{\text{ckpt}} \cdot \text{MTBF}} = \sqrt{2 \times 56 \times 43,200} = \sqrt{4,838,400} \approx \mathbf{2,200\text{ s} \approx 37\text{ minutes}}$$
   - Resulting **Effective Training Goodput ($\eta$):**
     $$\eta = \frac{2,200}{2,200 + 56 + \frac{2,200^2}{2 \times 43,200}} = \frac{2,200}{2,200 + 56 + 56} = \frac{2,200}{2,312} \approx \mathbf{95.16\%}$$

### 4.3 Architecture Diagram

```mermaid
flowchart TD
    InfReq["Daytime Online Inference"] -->|"KEDA Autoscaler"| InfPool["vLLM Inference Pool (32-80 GPUs)"]
    TrainReq["Training & Eval Jobs"] -->|"Kueue Cohort + DRA"| TrainPool["Training Pool (48-96 GPUs)"]
    InfPool --> Fleet["128x GPU Shared Cluster (NVLink + IB)"]
    TrainPool --> Fleet
    Fleet -->|"Async Checkpoints (20 GB/s)"| Storage["Lustre / S3 Express One Zone"]
    Fleet -->|"DCGM + Kernel Logs"| NPD["Node Problem Detector (XID 48 / 79 / 94)"]
    NPD -->|"Fatal XID Detected"| Drain["Auto Cordon & Drain -> Resume from Checkpoint"]
```

### 4.4 Bottlenecks, Trade-offs & Interview Follow-up Questions
- **Handling NVIDIA XID Errors:**
  - **Fatal XIDs** (`Xid 48`: Double-bit uncorrectable ECC error, `Xid 79`: GPU fallen off the bus, `Xid 94`: Contained ECC): trigger **Node Problem Detector** → `kubectl cordon` + `kubectl drain` (or Slurm `scontrol update NodeName=... State=DRAIN`) → reset/replace GPU node → auto-resume job from last checkpoint.
  - **Silent Data Corruption (SDC):** Run periodic quick matrix-multiply checksums (DCGM diagnostic level 2/3) before admitting reclaimed nodes back to the pool.
- **Kueue + DRA vs Slurm:** Use **Kubernetes + Kueue + DRA** (`resource.k8s.io/v1beta1`) when sharing GPUs dynamically between Online Serving and Batch Training on one control plane; use **Slurm** when running dedicated multi-thousand-GPU pre-training clusters where HPC gang scheduling and `slurmdbd` accounting dominate.
