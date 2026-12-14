# AI Infrastructure & Platform Engineering Handbook (English Overview)

> 🌐 **Language / Navigation:** [ภาษาไทย (Thai Handbook)](./README.md) | **English Overview** | [High-Scale System Design Playbooks](./docs/system-design-playbooks.md) | [24-Week Hybrid Pathway](./PATHWAY_24_WEEKS.md)

[![Track](https://img.shields.io/badge/Primary_Track-GPU_Serving_%26_vLLM_on_K8s-0066CC?style=for-the-badge)](#)
[![Training](https://img.shields.io/badge/Cluster_Scheduling-Kueue_%2B_DRA_%2B_Slurm-663399?style=for-the-badge)](#)
[![Local Lab](https://img.shields.io/badge/Local_Lab-16GB_RAM_Safe_%2F_32GB%2BRTX4050-FF9900?style=for-the-badge)](#)
[![CI Gate](https://img.shields.io/badge/Verification-Static_%2B_E2E_100%25-009966?style=for-the-badge)](#)

A hands-on **AI Infrastructure & Platform Engineering Handbook & Lab Suite (2026 Edition)** designed to build and verify end-to-end **Mid-Level-Capable AI Platform** skills — covering GPU serving (`vLLM` V1), enterprise AI gateways (`LiteLLM` + Kubernetes Gateway API Inference Extension), observability/autoscaling (`Prometheus` + `Grafana` + `KEDA`), and multi-tenant cluster training (`Kueue` + Kubernetes `DRA` + `Slurm` simulation).

---

## End-to-End Platform Architecture (`Project SiamShield AI` + Training Infra)

```mermaid
flowchart LR
    Client["Client Traffic (Realtime + Batch)"] -->|"TLS + Layer-1 PDPA Pre-Filter"| GW["LiteLLM AI Gateway (Port 4000)"]
    GW -->|"Exact Cache (< 5ms)"| Redis["Redis Cache & Rate Limiter (Port 6379)"]
    GW -->|"Direct (Local) or GAIE EPP (v1.0.0)"| VLLM["vLLM V1 Serving Pool (Port 8000)"]
    Batch["Batch Fine-Tuning & Sweeps"] -->|"Cohort Borrowing & Preemption"| Kueue["Kubernetes Kueue + DRA / Slurm Sim"]
    VLLM -->|"DCGM & vLLM V1 Metrics"| Prom["Prometheus + Grafana + KEDA"]
    Prom -->|"Scale on Waiting Queue & KV-Cache"| VLLM
```

---

## Modeled Reference Benchmarks & Verified Engineering Highlights

All figures below are backed by executable configs, pure-binary `GiB` sizing calculators, simulators, and unit/static verification suites in this repository (and verifiable against real GPUs via `--live`):

- **KV-Cache & Unit Economics (`Qwen/Qwen2.5-7B-Instruct-AWQ` on NVIDIA L4 `22.50 GiB` ECC-Usable / `24.00 GiB` Raw):**
  - Expanded KV-Cache pool **4.41×** (from `3.135 GiB` / `58,700 tokens` BF16 to **`13.82 GiB` / `258,773 tokens`**) using `awq_marlin` (`~5.22 GiB` / `5.60 GB` real untied weights), `--gpu-memory-utilization 0.92`, Automatic Prefix Caching (APC), and Unified Chunked Prefill.
  - Modeled L4 Roofline Reference (`300 GB/s` GDDR6, `1,450 eff tok/s` blended): **`TTFT p95 = 640 ms`** (`< 800 ms` SLO), **`ITL p95 = 23.8 ms`** (`< 30 ms` SLO), **`$0.33 / 1M tokens`** at `50%` utilization (**45.7% cheaper** than `$0.60/1M` Managed API), with a **`27.1%` break-even (1× L4)** and **`54.3%` break-even (2× L4 Warm-Standby HA)** before platform TCO (`+15–25%`) and 2026 serverless 7B pricing trade-offs.
- **Enterprise Governance, Security & Layer-1 PDPA Defense-in-Depth:**
  - Pre-call **Layer-1 Fast Regex Pre-Filter** (`PDPAPIIMasker` with NFKC normalization, zero-width stripping, Thai digit folding, `(?<!\d)...(?!\d)`, and post-call output hook) executed *before* Redis cache lookup (`<THAI_ID_REDACTED>`, `<THAI_PHONE_REDACTED>`) as Layer 1 of Defense-in-Depth (paired with NER + streaming buffer + audit in production), plus Thai Quality Eval Gate (`eval_thai_quality.py`).
  - Hardened custom inference/training workloads & Helm charts (`runAsNonRoot: true`, `runAsUser: 10001`, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, `HF_HOME=/cache/huggingface`, pinned image tags), **Cilium eBPF + Hubble** `NetworkPolicy` isolation, **Kyverno** admission policies, and **Argo CD** GitOps App-of-Apps.
- **SRE Observability, KEDA Autoscaling & Multi-Tenant Training:**
  - Canonical `vLLM` V1 + `DCGM` telemetry (`vllm:kv_cache_usage_perc`, `vllm:num_requests_waiting`, `vllm:prefix_cache_hits_total`, `DCGM_FI_PROF_SM_ACTIVE`, plus `XID`/`ECC`/`CLOCK_THROTTLE` hardware alerts), multi-window SLO burn-rate alerts, and `KEDA` `ScaledObject` (`AverageValue` + `Value`, HPA `scaleDown.stabilizationWindowSeconds: 300`) with `60s` graceful drain.
  - Multi-tenant batch scheduling with **Kubernetes Kueue** (`Cohort` borrowing up to `100%` + priority preemption + PID-1 PVC atomic checkpoints + `exit 143` requeue), **Kubernetes DRA** (`resource.k8s.io/v1` GA on K8s 1.34+ / `v1beta1` on K8s 1.31–1.33 with CEL `.compareTo(quantity("20Gi")) >= 0`), and **Slurm-in-Docker** (`slurm.conf` + `srun` + `--requeue` + `scontrol ... State=DRAIN`).

---

## Known Local-vs-Production Trade-offs

To keep 85–90% of the labs runnable at `$0` on a 16GB RAM laptop while staying honest about production realities:

1. **Mock vLLM (`<80 MB` RAM, `~8.5s` ready) vs Production GPU Pod (`~10 GB` `vllm/vllm-openai` image, `~35–75s` warm PVC boot):** Local `kind` labs use `mock-vllm-server:1.0.0` (decoupled into `siamshield-mock-backends.yaml` / `mock-vllm-deployment.yaml` so Cloud GPU Path B never overwrites real GPU pods).
2. **Zero-CRD Local Direct Mode vs GAIE EPP Double-Proxy:** By default `litellm_config.yaml` routes directly to `vllm-primary-svc:8000/v1` on 16GB `kind`; enabling `litellm-gaie-epp-overlay.yaml` routes through `ai-inference-gateway:8080/v1` (Envoy + EPP) at the cost of an extra hop (`+3–10 ms`), and `5,000+ QPS` production systems migrate hot-path auth/PII to Envoy ExtProc or a Rust data plane.
3. **Layer-1 Regex PDPA Pre-Filter vs Full Compliance:** `PDPAPIIMasker` deterministically masks Thai 13-digit IDs and phone numbers in `<1 ms`, but production PDPA compliance requires layering ML/NER classifiers, streaming chunk-window redaction, and immutable audit trails.
4. **Lab Stateful Dependencies vs Production HA:** Local manifests use single-replica `StatefulSet` Postgres and memory-capped Redis (`--maxmemory 96mb`, fail-open); production deployments should use managed RDS/`CloudNativePG` + `PgBouncer` and Redis Sentinel/Cluster.
5. **1× L4 (`27.1%` Break-Even) vs 2× L4 HA (`54.3%` Break-Even):** High-availability warm-standby doubles GPU hourly cost (`$1.70/hr`), so self-hosting 7B models is justified primarily by PDPA data residency, deterministic latency SLAs, and sustained utilization (e.g., filling standby capacity with sheddable batch workloads).

---

## Complete Module & Playbook Map

| Module | Focus Area & Core Technologies | Chapter | Lab & Verification |
| :---: | :--- | :--- | :--- |
| **M0** | 16GB/32GB Local Hybrid Lab Setup, Pre-Flight Core Fundamentals (Linux/SSE/K8s/KV-Cache/IaC), Canonical SSOT | [`chapters/00`](./chapters/00-onboarding-and-setup.md), [`chapters/00b`](./chapters/00b-core-fundamentals.md) | [`scripts/check-env.sh`](./scripts/check-env.sh), [`labs/m0-fundamentals/`](./labs/m0-fundamentals/) |
| **M1** | Multi-stage Docker (`uv`, `UID 10001`, `readOnlyRootFilesystem`), FastAPI Bounded Queue (`429`), OpenTofu + Cilium eBPF, Trivy CI | [`chapters/01`](./chapters/01-foundations-containers-iac.md) | [`labs/m1-foundations/`](./labs/m1-foundations/) |
| **M2** | K8s Probes (`startup`/`readiness`/`liveness`), `preStop`, Helm Chart, GQA VRAM Calculator (Pure Binary `GiB`), Time-Slicing vs MIG | [`chapters/02`](./chapters/02-kubernetes-gpu-orchestration.md) | [`labs/m2-k8s-gpu/`](./labs/m2-k8s-gpu/) |
| **M3** | `vLLM` V1 (`v0.11.0`), PagedAttention, APC, Chunked Prefill, `AWQ`/`FP8`, Thai Eval Gate, Unit Economics (1× & 2× L4 HA) | [`chapters/03`](./chapters/03-vllm-serving-optimization.md) | [`labs/m3-vllm/`](./labs/m3-vllm/) |
| **M4** | `LiteLLM` Proxy, Virtual Keys, Redis Cache, `num_retries: 0` Failover, Layer-1 PDPA Masking, GAIE `v1.0.0` (`InferencePool` v1 / `InferenceObjective` `v1alpha2`), Kyverno | [`chapters/04`](./chapters/04-ai-gateway-governance.md) | [`labs/m4-gateway/`](./labs/m4-gateway/) |
| **M5** | Prometheus, Grafana (9 Panels), DCGM (`XID`/`ECC`/`CLOCK_THROTTLE`) & `vLLM` V1 Metrics, Multi-Window Burn-Rate Alerts, KEDA, OTel 32GB Overlay, Chaos & Postmortem | [`chapters/05`](./chapters/05-observability-autoscaling-sre.md) | [`labs/m5-observability-sre/`](./labs/m5-observability-sre/) |
| **M6** | **Capstone (`Project SiamShield AI`):** Two-Tier (`tier-realtime` vs `tier-batch`), Design Doc, Argo CD GitOps, 100-pt Grader | [`chapters/06`](./chapters/06-capstone-siamshield-ai.md) | [`labs/m6-capstone-siamshield/`](./labs/m6-capstone-siamshield/) |
| **M7** | **AI Cluster Scheduling & Training:** Kubernetes Kueue (Cohort/Preemption + PID-1 PVC Checkpoints), Kubernetes DRA (`resource.k8s.io/v1` GA / `v1beta1`), Slurm-in-Docker (`srun` + `slurm.conf`), ADR-005 | [`chapters/07`](./chapters/07-cluster-training-kueue-dra-slurm.md) | [`labs/m7-cluster-training/`](./labs/m7-cluster-training/) |
| **AWS** | Optional Cloud Track: Private S3 Model Cache, ECR, IAM, Budgets, `g6.xlarge` Spot + Dead-Man's Switch | — | [`labs/optional-cloud-aws/`](./labs/optional-cloud-aws/) |
| **Design** | **High-Scale System Design Playbooks:** 45-Min Whiteboard Framework + 4 Enterprise Case Studies (5,000+ QPS, 70B/405B P/D, PDPA RAG/Agents, 128-GPU Cluster) | [`docs/system-design-playbooks.md`](./docs/system-design-playbooks.md) | — |

---

## Quick Verification Commands

Run the full offline verification suite on any Linux/macOS/WSL2 host (no GPU or Docker required):

```bash
# 1. Verify environment, canonical structure (M0-M7), and all static suites
python3 scripts/make verify-static

# 2. Validate unabridged manuscript assembly, Mermaid blocks, LaTeX, and links
python3 scripts/build_manuscript.py --check
```
