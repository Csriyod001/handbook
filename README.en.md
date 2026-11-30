# AI Infrastructure & Platform Engineering Handbook (English Portfolio Showcase)

> 🌐 **Language / Navigation:** [ภาษาไทย (Thai Handbook)](./README.md) | **English Showcase** | [High-Scale System Design Playbooks](./docs/system-design-playbooks.md) | [24-Week Hybrid Pathway](./PATHWAY_24_WEEKS.md)

[![Track](https://img.shields.io/badge/Primary_Track-GPU_Serving_%26_vLLM_on_K8s-0066CC?style=for-the-badge)](#)
[![Training](https://img.shields.io/badge/Cluster_Scheduling-Kueue_%2B_DRA_%2B_Slurm-663399?style=for-the-badge)](#)
[![Local Lab](https://img.shields.io/badge/Local_Lab-16GB_RAM_Safe_%2F_32GB%2BRTX4050-FF9900?style=for-the-badge)](#)
[![CI Gate](https://img.shields.io/badge/Verification-Static_%2B_E2E_100%25-009966?style=for-the-badge)](#)

A production-oriented **AI Infrastructure & Platform Engineering Handbook & Lab Suite (2026 Edition)** engineered to build and verify end-to-end **Mid-Level-Capable AI Platform** skills — tailored for engineering teams at **Agoda, SCBX / SCB DataX, KBTG, Sertis, LINE MAN Wongnai, True Digital, KTB/TTB, Amity, Grab, Shopee**, and **Remote Cloud-Native AI Teams**.

---

## End-to-End Platform Architecture (`Project SiamShield AI` + Training Infra)

```mermaid
flowchart LR
    Client["Client Traffic (Realtime + Batch)"] -->|"TLS + PDPA Pre-Call Masking"| GW["LiteLLM AI Gateway (Port 4000)"]
    GW -->|"Exact Cache (< 5ms)"| Redis["Redis Cache & Rate Limiter (Port 6379)"]
    GW -->|"Priority Routing (EPP / InferencePool v1)"| VLLM["vLLM V1 Serving Pool (Port 8000)"]
    Batch["Batch Fine-Tuning & Sweeps"] -->|"Cohort Borrowing & Preemption"| Kueue["Kubernetes Kueue + DRA / Slurm Sim"]
    VLLM -->|"DCGM & vLLM V1 Metrics"| Prom["Prometheus + Grafana + KEDA"]
    Prom -->|"Scale on Waiting Queue & KV-Cache"| VLLM
```

---

## Verified Benchmark & Engineering Highlights

All figures below are backed by executable configs, simulators, and unit/static verification suites in this repository:

- **KV-Cache & Unit Economics (`Qwen/Qwen2.5-7B-Instruct-AWQ` on NVIDIA L4 24GB):**
  - Expanded KV-Cache pool **4.76×** (from `3.36 GB` BF16 to **`16.00 GB` / `~299,593 tokens`**) using `awq_marlin`, `--gpu-memory-utilization 0.92`, Automatic Prefix Caching (APC), and Unified Chunked Prefill (`2048`).
  - Achieved **`TTFT p95 = 640 ms`** (`< 800 ms` SLO), **`ITL p95 = 23.5 ms`** (`< 30 ms` SLO), **`\$0.33 / 1M tokens`** at `50%` utilization (**45% cheaper** than `\$0.60/1M` Managed API), with a **`27.1%` break-even utilization**.
- **Enterprise Governance, Security & PDPA Compliance:**
  - Pre-call PDPA masking (`<THAI_ID_REDACTED>`, `<THAI_PHONE_REDACTED>`) executed *before* Redis cache lookup (`0` PII leaks) + Thai Quality Eval Gate (`eval_thai_quality.py`).
  - Hardened containers across all modules (`runAsNonRoot: true`, `runAsUser: 10001`, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, `HF_HOME=/cache/huggingface`, pinned image tags), **Cilium eBPF + Hubble** `NetworkPolicy` isolation, **Kyverno** admission policies, and **Argo CD** GitOps App-of-Apps.
- **SRE Observability, KEDA Autoscaling & Multi-Tenant Training:**
  - Canonical `vLLM` V1 + `DCGM` telemetry (`vllm:kv_cache_usage_perc`, `vllm:num_requests_waiting`, `vllm:prefix_cache_hits_total`, `DCGM_FI_PROF_SM_ACTIVE`), multi-window SLO burn-rate alerts, and `KEDA` `ScaledObject` (`AverageValue` + `Value`) with `60s` graceful drain.
  - Multi-tenant batch scheduling with **Kubernetes Kueue** (`Cohort` borrowing + priority preemption), **Kubernetes DRA** (`DeviceClass` + CEL `ResourceClaimTemplate`), and **Slurm-in-Docker** (`sinfo`, `sbatch`, `scontrol ... State=DRAIN`).

---

## Complete Module & Playbook Map

| Module | Focus Area & Core Technologies | Chapter | Lab & Verification |
| :---: | :--- | :--- | :--- |
| **M0** | 16GB/32GB Local Hybrid Lab Setup, Canonical SSOT, `uv`, `kind`, `OpenTofu` | [`chapters/00`](./chapters/00-onboarding-and-setup.md) | [`scripts/check-env.sh`](./scripts/check-env.sh) |
| **M1** | Multi-stage Docker (`uv`, `UID 10001`, `readOnlyRootFilesystem`), FastAPI Bounded Queue (`429`), OpenTofu + Cilium eBPF, Trivy CI | [`chapters/01`](./chapters/01-foundations-containers-iac.md) | [`labs/m1-foundations/`](./labs/m1-foundations/) |
| **M2** | K8s Probes (`startup`/`readiness`/`liveness`), `preStop`, Helm Chart, GQA VRAM Calculator, Time-Slicing vs MIG | [`chapters/02`](./chapters/02-kubernetes-gpu-orchestration.md) | [`labs/m2-k8s-gpu/`](./labs/m2-k8s-gpu/) |
| **M3** | `vLLM` V1 (`v0.11.0`), PagedAttention, APC, Chunked Prefill, `AWQ`/`FP8`, Thai Eval Gate, Unit Economics | [`chapters/03`](./chapters/03-vllm-serving-optimization.md) | [`labs/m3-vllm/`](./labs/m3-vllm/) |
| **M4** | `LiteLLM` Proxy, Virtual Keys, Redis Cache, `num_retries: 0` Failover, PDPA Masking, K8s `InferencePool` v1 / EPP, Kyverno | [`chapters/04`](./chapters/04-ai-gateway-governance.md) | [`labs/m4-gateway/`](./labs/m4-gateway/) |
| **M5** | Prometheus, Grafana (9 Panels), DCGM & `vLLM` V1 Metrics, Multi-Window Burn-Rate Alerts, KEDA, OTel 32GB Overlay, Chaos & Postmortem | [`chapters/05`](./chapters/05-observability-autoscaling-sre.md) | [`labs/m5-observability-sre/`](./labs/m5-observability-sre/) |
| **M6** | **Capstone (`Project SiamShield AI`):** Two-Tier (`tier-realtime` vs `tier-batch`), Design Doc, Argo CD GitOps, 100-pt Grader | [`chapters/06`](./chapters/06-capstone-siamshield-ai.md) | [`labs/m6-capstone-siamshield/`](./labs/m6-capstone-siamshield/) |
| **M7** | **AI Cluster Scheduling & Training:** Kubernetes Kueue (Cohort/Preemption), Kubernetes DRA (`v1beta1`), Slurm-in-Docker, ADR-005 | [`chapters/07`](./chapters/07-cluster-training-kueue-dra-slurm.md) | [`labs/m7-cluster-training/`](./labs/m7-cluster-training/) |
| **AWS** | Optional Cloud Track: Private S3 Model Cache, ECR, IAM, Budgets, `g6.xlarge` Spot + Dead-Man's Switch | — | [`labs/optional-cloud-aws/`](./labs/optional-cloud-aws/) |
| **Design** | **High-Scale System Design Playbooks:** 45-Min Whiteboard Framework + 4 Enterprise Case Studies (5,000+ QPS, 70B–405B P/D, PDPA RAG/Agents, 128-GPU Cluster) | [`docs/system-design-playbooks.md`](./docs/system-design-playbooks.md) | — |

---

## Quick Verification Commands

Run the full offline verification suite on any Linux/macOS/WSL2 host (no GPU or Docker required):

```bash
# 1. Verify environment, canonical structure (M0-M7), and all static suites
python3 scripts/make verify-static

# 2. Validate unabridged manuscript assembly, Mermaid blocks, LaTeX, and links
python3 scripts/build_manuscript.py --check
```
