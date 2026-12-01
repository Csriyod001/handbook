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
| **NVIDIA L4 (24GB)** | `24 GB GDDR6` / `300 GB/s` | `242 TFLOPS` FP8 / `121` BF16 | Cost-efficient 7B–8B AWQ/FP8 serving (`~$0.60–$0.85/hr`) |
| **NVIDIA H100 SXM (80GB)** | `80 GB HBM3` / `3.35 TB/s` | `1,979 TFLOPS` FP8 / `989` BF16 | High-QPS 70B–405B serving & distributed training |
| **NVLink (4th Gen, H100)** | `900 GB/s` bidirectional | Intra-node (`8× GPU`) | Tensor Parallelism (`TP=2..8`) AllReduce |
| **InfiniBand / RoCEv2 (400GbE)** | `50 GB/s` per NIC | Inter-node fabric | Pipeline Parallelism (`PP`), Disaggregated KV transfer, RDMA |

---

## Case 1: Multi-Region High-QPS LLM Gateway & Hybrid FinOps (5,000+ QPS)

### 1.1 Requirements & SLOs
- **Traffic Profile:** `5,000 QPS` peak (`3,500 QPS` `tier-realtime` chat/copilot + `1,500 QPS` `tier-batch` summarization).
- **Token Distribution:** Average `800` input tokens, `200` output tokens per request (total `1,000` tokens/req).
- **Latency & Availability SLOs:** `TTFT p95 < 800 ms`, `ITL p95 < 30 ms`, `99.95%` availability across 2 regions (`ap-southeast-1` + `ap-southeast-2`).
- **Compliance & Budget:** Thai PDPA PII masking (`<THAI_ID_REDACTED>`, `<THAI_PHONE_REDACTED>`) before caching or external spillover; blended unit cost `< $0.40 / 1M output tokens`.

### 1.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Raw Token Throughput:**
   $$\text{Total Output Throughput} = 5,000\text{ QPS} \times 200\text{ tokens/req} = \mathbf{1,000,000\text{ output tokens/sec}}$$
   $$\text{Total Input Throughput} = 5,000\text{ QPS} \times 800\text{ tokens/req} = \mathbf{4,000,000\text{ input tokens/sec}}$$
2. **Cache Offload (Exact Redis + Semantic Cache = 25% Hit Rate):**
   $$\text{Origin Output Throughput} = 1,000,000 \times (1 - 0.25) = \mathbf{750,000\text{ output tokens/sec}}$$
3. **GPU Fleet Sizing (using H100 80GB serving `Qwen2.5-72B-Instruct-FP8` or `Llama-3.1-70B-FP8` at `TP=2`, yielding ~`3,000 output tokens/sec` per 2-GPU replica within ITL `< 30 ms`):**
   $$\text{Replicas Needed} = \frac{750,000}{3,000} = 250\text{ replicas} = \mathbf{500\text{ H100 GPUs}}$$
   Adding `15%` N+1 headroom and rounding up to an **even GPU count per region** (required for `TP=2`): $500 \times 1.15 = 575 \rightarrow \mathbf{576\text{ H100 GPUs}}$ total (**`288` GPUs / `144` replicas per region** across 2 regions).
4. **50% Regional Failover Proof (Surviving Full Loss of 1 Region):**
   - Total origin demand (`750k` output tok/s) splits into `525,000` output tok/s `tier-realtime` (`3,500 QPS × 200 × 0.75`) and `225,000` output tok/s `tier-batch` (`1,500 QPS × 200 × 0.75`).
   - If 1 region fails completely, the surviving region supplies $144 \times 3,000 = \mathbf{432,000\text{ output tok/s}}$.
   - **Mitigation Math:** EPP (`priority: -10`) sheds `225,000` output tok/s of `tier-batch` (`HTTP 429`), leaving a `tier-realtime` deficit of $525,000 - 432,000 = \mathbf{93,000\text{ output tok/s}}$, which is absorbed by **Commercial API spillover + Spot autoscaling** (`93k` fits inside the `112.5k` spillover budget) with zero `tier-realtime` downtime!
5. **Hybrid FinOps Capacity Layering & Blended Cost (`4:1` Input:Output API Billing):**
   - **60% Reserved/Committed GPUs** (**`346` even GPUs** = `173` `TP=2` replicas at `\$2.10/hr/GPU` = `\$4.20/hr/replica`): steady baseline load. At `u=75%`: $\text{Cost}_{1\text{M, res}} = \frac{4.20 \times 10^6}{3,000 \times 3,600 \times 0.75} = \mathbf{\$0.519/1\text{M output}}$.
   - **25% Spot GPUs** (**`144` GPUs** = `72` `TP=2` replicas at `\$1.15/hr/GPU` = `\$2.30/hr/replica`): daytime burst, protected by Checkpoint/Drain. At `u=75%`: $\text{Cost}_{1\text{M, spot}} = \mathbf{\$0.284/1\text{M output}}$.
   - **15% Commercial API Spillover (`4:1` input:output ratio):** With `800` input + `200` output tokens per request (`4` input tokens per `1` output token), an API priced at `\$0.10/1M input` + `\$0.40/1M output` costs $4 \times \$0.10 + 1 \times \$0.40 = \mathbf{\$0.80 / 1\text{M output-equivalent}}$ (not just output-only!).
   - **Blended Served Cost (after 25% Cache Offload):** Origin mix = `0.60 × $0.519 + 0.25 × $0.284 + 0.15 × $0.80 = $0.502/1M` origin output-equivalent; after `25%` cache offload, effective served cost = `0.75 × $0.502` = **`$0.377/1M` (`< $0.40/1M` SLO)**.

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
- **Hot-Path Data Plane at `5,000 QPS` (Rust/Envoy vs Python LiteLLM):** Python-based `LiteLLM` proxies are ideal for low-to-medium QPS governance (`< 500–1,000 QPS`) and rapid virtual-key/guardrail prototyping, but become CPU/GIL-bound at `5,000 QPS` SSE streaming (requiring 20–30+ proxy pods and adding `5–15 ms` jitter). At `5,000+ QPS`, put **Envoy Gateway + Rust/Go `InferencePool` EPP** (e.g., Envoy AI Gateway / Rust proxy) directly on the hot data plane and keep Python services off the token-streaming path.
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
2. **Why TP Stays Intra-Node (Unidirectional `450 GB/s` NVLink vs `50 GB/s` 400GbE RoCEv2):**
   - Each Transformer layer in TP executes 2 Ring-`AllReduce` collectives (Attention + MLP) on FP16 (`2 B`) activations for batch $B = 32$ tokens, transferring $2 \cdot \frac{\text{TP}-1}{\text{TP}} \cdot (B \cdot H \cdot 2\text{ B})$ bytes per GPU over **unidirectional** link bandwidth (`450 GB/s` TX / `450 GB/s` RX on H100 NVLink — *never* double-count `900 GB/s` bidirectional):
   - **`Llama-3.1-70B` at `TP=2` ($H = 8,192, L = 80$, `160` AllReduces/step):**
     $$\text{Per AllReduce} = 2 \times \frac{1}{2} \times (32 \times 8,192 \times 2) = 0.524\text{ MB} \implies \mathbf{83.89\text{ MB/step}}$$
     Over `450 GB/s` uni NVLink: **`0.19 ms`** (vs `1.68 ms` over `50 GB/s` 400GbE). *(At `70B TP=8`: `0.918 MB/AR` → `146.80 MB/step` → **`0.33 ms`** on `450 GB/s` uni NVLink vs `2.94 ms` on 400GbE.)*
   - **`Llama-3.1-405B` at `TP=8` ($H = 16,384, L = 126$, `252` AllReduces/step):**
     $$\text{Per AllReduce} = 2 \times \frac{7}{8} \times (32 \times 16,384 \times 2) = 1.835\text{ MB} \implies \mathbf{462.42\text{ MB/step}}$$
     Over `450 GB/s` uni NVLink: **`1.03 ms`** (+ small kernel launch overhead); over `50 GB/s` 400GbE RoCEv2: **`9.25 ms`** + network jitter, consuming >25% of the `ITL < 35 ms` budget on communication alone! Therefore, **keep TP inside NVLink** and use **PP or DP across nodes**.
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
   - With **HNSW** graph metadata (**`1.5× total`** = `+50%` graph overhead → `150 GB` for vectors + HNSW graph) + BM25 inverted index (`~30 GB`, using **Thai word-segmentation tokenizers** such as `PyThaiNLP`/`newmm` or ICU since Thai lacks whitespace word boundaries): Total RAM = $\mathbf{180\text{ GB}}$ → deploy **3 Vector DB shards × 64 GB RAM** (or `128 GB` each with replica HA).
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
- **Pre-Filtering vs Post-Filtering ACL & Revocation Latency:** Never use **Post-filtering** (fetch top-10, then drop unauthorized docs) because if a user lacks access to the top-10 matches, they get `0` results (recall collapse) and timing side-channels leak existence. Always use **Pre-filtering** (bitmap/inverted-index ACL filter evaluated during HNSW traversal). To prevent stale permissions when an employee leaves or changes roles (**ACL Revocation Latency**), tag chunks with opaque **Group/Role IDs** (not individual user IDs) and resolve active user→group memberships via a live IdP/Redis cache (`< 5 ms` lookup) at query time, paired with CDC metadata sync (`< 60 s`) for document-level re-classification.
- **Thai BM25 Tokenization:** Standard whitespace BM25 fails on Thai text (`"ประกันสุขภาพคุ้มครองโรคร้ายแรง"` becomes 1 token). Index Thai fields with dictionary/CRF segmentation (`PyThaiNLP` `newmm` or Elasticsearch ICU/Thai analyzer) alongside multilingual dense embeddings (`BGE-M3`).
- **Firecracker vs gVisor:** Choose **Firecracker MicroVM** when running arbitrary untrusted LLM-generated Python/bash code (strongest hypervisor boundary); choose **gVisor** when you need fast, native Kubernetes Pod semantics (`runtimeClassName: gvisor`) with minimal operational friction.
- **Prompt Injection Defense:** Separate system instructions from retrieved chunks, disable internet egress (`NetworkPolicy` default-deny) inside the Agent Sandbox, and enforce read-only DB credentials with row limits.

---

## Case 4: Multi-Tenant GPU Cluster for Mixed Training & Inference

### 4.1 Requirements & SLOs
- **Cluster:** `128× GPU` shared fleet serving daytime **Online Inference** (`tier-realtime`) and 24/7 **Distributed Training / Eval Sweeps** (`training-team`, `research-team`).
- **Targets:** Fleet GPU utilization `> 80%` (avoiding daytime-only idle waste), zero starvation for `tier-realtime`, and automated recovery from hardware faults (`NVIDIA XID` errors).

### 4.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Kueue Cohort Quota & Borrowing Allocation (`128` GPUs):**
   - Daytime peak: `80` GPUs pinned to `tier-realtime` (**Kueue-managed** `vLLM` Deployments + `KEDA`, so Kueue tracks both inference and training quota inside one shared `gpu-shared-cohort`), `48` GPUs for training (`training-team-cq` nominal `32` + `research-team-cq` nominal `16`). *(Note: unmanaged KEDA Deployments cannot lend quota back to Kueue; inference workloads must be admitted via Kueue's `Deployment`/`Pod` integration or a dedicated inference `ClusterQueue`.)*
   - Nighttime off-peak: `tier-realtime` scales down from `80` → `32` GPUs, lending `48` idle GPUs to `gpu-shared-cohort` (`96` GPUs active for Training). When morning traffic rises, `Kueue` `reclaimWithinCohort: Any` preempts low-priority research jobs (`priority: 100`) within `60 s`.
2. **Checkpoint I/O & Young-Daly Optimal Interval ($T_{\text{opt}}$):**
   - Training a `70B` model with AdamW persists **`12 Bytes/param`** (`FP32` master weights `4 B` + first moment $m$ `4 B` + second moment $v$ `4 B`; gradients are zeroed at the step boundary and **not** written to disk):
     $$\text{Checkpoint Size} = 70 \times 10^9 \times 12\text{ B} = \mathbf{0.84\text{ TB}}\text{ (}840\text{ GB)}$$
   - Writing to **Parallel Lustre / S3 Express One Zone** at `20 GB/s`:
     $$T_{\text{ckpt}} = \frac{840\text{ GB}}{20\text{ GB/s}} = \mathbf{42\text{ seconds}}$$
   - With a 128-GPU cluster $\text{MTBF} = 12\text{ hours} = 43,200\text{ seconds}$:
     $$T_{\text{opt}} = \sqrt{2 \cdot T_{\text{ckpt}} \cdot \text{MTBF}} = \sqrt{2 \times 42 \times 43,200} = \sqrt{3,628,800} = \mathbf{1,904.9\text{ s} \approx 31.8\text{ minutes}}$$
   - Resulting **Effective Training Goodput ($\eta$)** (under standard Young-Daly `T_restart ≈ 0` approximation):
     $$\eta = \frac{1,904.9}{1,904.9 + 42 + \frac{1,904.9^2}{2 \times 43,200}} = \frac{1,904.9}{1,904.9 + 42 + 42} = \frac{1,904.9}{1,988.9} = \mathbf{95.78\%}$$
     *(Sensitivity note: including a realistic `T_restart = 300 s` node-replacement & reload penalty adds $(T_{\text{opt}} / \text{MTBF}) \times 300 \approx 13.2\text{ s}$ per cycle, lowering effective goodput slightly from `95.78%` to **`95.14%`**.)*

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
- **Kueue + DRA vs Slurm:** Use **Kubernetes + Kueue + DRA** (`resource.k8s.io/v1` GA on K8s 1.34+, with `v1beta1` compatibility on K8s 1.31–1.33) when sharing GPUs dynamically between Online Serving and Batch Training on one control plane; use **Slurm** when running dedicated multi-thousand-GPU pre-training clusters where HPC gang scheduling and `slurmdbd` accounting dominate.
