# 24-Week Hybrid Pathway: AI Infrastructure & Platform Engineering

> **เส้นทางฝึกปฏิบัติ 24 สัปดาห์ (8 บล็อก × 3 สัปดาห์ | 12–15 ชม./สัปดาห์ = 288–360 ชม.)**  
> ผสานเนื้อหาและแล็บมาตรฐานใน `ai-infra-handbook` (Core 12-Week Competency Roadmap) เข้ากับ **Free External Simulators & Unseen Incident Drills** จากแหล่งทางการ เพื่อปั้นทักษะจากพื้นฐานสู่ระดับ **Mid-Level-Capable AI Platform / AI Infrastructure Engineer** โดยใช้เส้นทาง **`No-GPU Local Path ($0 — 16GB RAM Safe)`** เป็นหลัก (85–90% ของเวลาเรียน) และเสริม Cloud L4 GPU เฉพาะช่วง Benchmark  
> **Portfolio & Interview Prep:** [`README.en.md`](./README.en.md) | [`docs/system-design-playbooks.md`](./docs/system-design-playbooks.md)

---

## 1. มาตรฐานกลางและสภาพแวดล้อมที่ใช้ร่วมกัน (Canonical Environment & SSOT)

ทุกบล็อกในเส้นทาง 24 สัปดาห์ยึดตัวแปรกลางจาก [`SPEC_AND_STYLE_GUIDE.md`](./SPEC_AND_STYLE_GUIDE.md) และ [`Makefile`](./Makefile) ตรงกัน 100%:
- **Cluster & Namespaces:** `ai-platform-local` (`kind`) | `ai-platform`, `monitoring`, `gpu-operator`, `keda`
- **Model Cache & Security:** `HF_HOME=/cache/huggingface`, `VLLM_CACHE_ROOT=/tmp/vllm-cache`, `runAsUser: 10001`, `readOnlyRootFilesystem: true` (ห้ามใช้ `/root/.cache/huggingface` หรือ image tag `:latest`)
- **Execution Paths:**
  - `No-GPU Local Path ($0 — 16GB RAM Safe)`: `kind` + `fake-gpu-operator` + `Qwen/Qwen2.5-0.5B-Instruct` (CPU 1 Pod) หรือ `mock-vllm-server:1.0.0` (`<80MB RAM/Pod`) สำหรับ Multi-Replica / Gateway / KEDA
  - `Local CUDA Path / Cloud L4 GPU Path`: `Qwen/Qwen2.5-3B-Instruct-AWQ` (RTX 4050 6GB) หรือ `Qwen/Qwen2.5-7B-Instruct` / `AWQ` / `FP8` (NVIDIA L4 24GB)

---

## 2. รูทีนการเรียนรายสัปดาห์ (12–15 ชม./สัปดาห์)

| ช่วงเวลา / กิจกรรม | สัดส่วนเวลา | กิจกรรมหลัก | เป้าหมายเชิงผลลัพธ์ |
| :--- | :---: | :--- | :--- |
| **1. Theory & Engineering Math** | 3–4 ชม. | อ่านบทเรียนใน `chapters/00–07` + ทบทวนสมการ VRAM, Little's Law, Roofline, PromQL | เข้าใจ **"Why"** และคำนวณ Sizing ด้วยมือได้ |
| **2. Repo Hands-On Labs** | 5–6 ชม. | ลงมือทำโค้ดและ Manifests ใน `labs/m1`–`labs/m7` + รัน `Static` / `Cluster` verification | สร้างชิ้นงานจริงใน Git Portfolio |
| **3. External Unseen Drills** | 2–3 ชม. | ฝึกโจทย์นอกบทเรียนบน Simulator ฟรี (iximiuz, SadServers, Killercoda, MIT EfficientML, NVIDIA Blueprints) | แก้ปัญหาหน้างานที่ไม่เคยเห็นมาก่อน (Unseen Scenarios) |
| **4. Docs, ADR & Verification** | 2 ชม. | เขียน ADR / Runbook / Postmortem / Optimization Report และรัน `python3 scripts/make verify-static` | ปิดสัปดาห์ด้วยหลักฐานที่ตรวจสอบได้ (Verifiable Artifacts) |

---

## 3. ตารางแผนการเรียนรู้ 24 สัปดาห์ (8 บล็อก)

| บล็อก | สัปดาห์ | บทเรียนและแล็บใน Repo | จุดเน้นหลัก (Core Competency) | Paired Free External Labs (Allowlist) | Gate / เป้าหมายปลายบล็อก |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **Block 1** | **W1–W3** | [`chapters/00`](./chapters/00-onboarding-and-setup.md), [`chapters/00b`](./chapters/00b-core-fundamentals.md), [`chapters/01`](./chapters/01-foundations-containers-iac.md)<br>[`labs/m0-fundamentals/`](./labs/m0-fundamentals/), [`labs/m1-foundations/`](./labs/m1-foundations/) | Pre-Flight Core Fundamentals (PID 1/OOM, SSE, K8s QoS/RBAC, KV-Cache/Precision, Drift) + Multi-stage Docker (`uv`, Non-root `10001`), Bounded Queue (`429`), OpenTofu & Trivy CI | • [iximiuz Labs](https://labs.iximiuz.com/) (Containers & Linux Networking)<br>• [SadServers](https://sadservers.com/) (Easy 8–10 scenarios)<br>• [Linux Foundation](https://training.linuxfoundation.org/) (ค้นหา LFS101) | `verify_m0.sh` + `verify_m1.sh` ผ่าน + ADR-001 |
| **Block 2** | **W4–W6** | [`chapters/02`](./chapters/02-kubernetes-gpu-orchestration.md)<br>[`labs/m2-k8s-gpu/`](./labs/m2-k8s-gpu/) | K8s Probes (`startup`/`readiness`/`liveness`), `preStop`, Helm Chart, `vram_calculator.py` (GQA), Time-Slicing (`--enforce-eager`) vs MIG, `fake-gpu-operator` | • [Linux Foundation LFS158](https://training.linuxfoundation.org/training/introduction-to-kubernetes/)<br>• [Killercoda](https://killercoda.com/) (CKA & CKNE scenarios)<br>• [Kubernetes the Hard Way](https://github.com/kelseyhightower/kubernetes-the-hard-way)<br>• [SadServers](https://sadservers.com/) (Medium 5 scenarios) | **Milestone Gate 1:** `verify_m1` + `verify_m2` ผ่าน 100% + ADR-002 |
| **Block 3** | **W7–W9** | [`chapters/03`](./chapters/03-vllm-serving-optimization.md)<br>[`labs/m3-vllm/`](./labs/m3-vllm/) | `vLLM` V1 (`v0.11.0`), PagedAttention, Unified Chunked Prefill, APC, Quantization (`AWQ`/`FP8`), Thai Eval Gate, Benchmark (TTFT/ITL/TPS) & Unit Economics | • [MIT 6.5940 EfficientML.ai (Course)](https://hanlab.mit.edu/course)<br>• [EfficientML.ai](https://efficientml.ai) (Quantization & LLM Deployment) | `verify_m3.sh` ผ่าน + Optimization Report (Before vs After) |
| **Block 4** | **W10–W12** | [`chapters/04`](./chapters/04-ai-gateway-governance.md)<br>[`labs/m4-gateway/`](./labs/m4-gateway/) | LiteLLM Proxy, Virtual Keys & TPM/RPM, Redis Cache, `num_retries: 0` + Fallback, PDPA 13-Digit Masking, Gateway API Inference Extension (`InferencePool` v1 / EPP) | • [Killercoda](https://killercoda.com/) (Gateway API & NetworkPolicies)<br>• [NVIDIA AI Blueprints (GitHub)](https://github.com/NVIDIA-AI-Blueprints)<br>• [NVIDIA Build Blueprints](https://build.nvidia.com/blueprints) | **Milestone Gate 2:** `verify_m4.sh` + `test_gateway_resilience.py` + ADR-003 |
| **Block 5** | **W13–W15** | [`chapters/05`](./chapters/05-observability-autoscaling-sre.md)<br>[`labs/m5-observability-sre/`](./labs/m5-observability-sre/) | Prometheus, Grafana (9 Panels), DCGM & `vLLM` V1 Metrics, Multi-Window Burn-Rate Alerts, KEDA `ScaledObject`, Chaos Drill, Runbook & Postmortem | • [Linux Foundation](https://training.linuxfoundation.org/) (ค้นหา LFS148 OpenTelemetry & LFS144 Istio)<br>• [Killercoda](https://killercoda.com/) (Prometheus & Alerting) | `verify_m5.sh` + ADR-004 + Runbook + Blameless Postmortem |
| **Block 6** | **W16–W18** | **GitOps & LLMOps Bridge**<br>*(ต่อยอดจาก M1–M5)* | Local IDP & GitOps Delivery, Production ML/LLM Pipelines, End-to-End Evaluation & Service Catalog Workflows | • [CNOE idpbuilder (GitHub)](https://github.com/cnoe-io/idpbuilder) & [Docs](https://cnoe.io/docs/idpbuilder)<br>• [Made With ML](https://madewithml.com/)<br>• [DataTalks.Club MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) & [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)<br>• [Linux Foundation](https://training.linuxfoundation.org/) (ค้นหา LFS169 GitOps & LFS142 Backstage) | ทดลอง GitOps/IDP workflow และเชื่อมต่อ LLMOps Eval เข้ากับโมเดลใน M3–M4 |
| **Block 7** | **W19–W21** | [`chapters/07`](./chapters/07-cluster-training-kueue-dra-slurm.md)<br>[`labs/m7-cluster-training/`](./labs/m7-cluster-training/) | Batch Queueing บน K8s (`Kueue`), Dynamic Resource Allocation (`DRA`), Slurm Cluster Simulation & LLM Scaling Systems | • [Stanford CS336](https://github.com/stanford-cs336)<br>• [Kubernetes Kueue Docs](https://kueue.sigs.k8s.io/docs/)<br>• [Kubernetes DRA Docs](https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/)<br>• [slurm-docker-cluster](https://github.com/giovtorres/slurm-docker-cluster) | `verify_m7.sh` ผ่าน + [`ADR-005`](./labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md) + Batch GPU Scheduling & DRA |
| **Block 8** | **W22–W24** | [`chapters/06`](./chapters/06-capstone-siamshield-ai.md)<br>[`labs/m6-capstone-siamshield/`](./labs/m6-capstone-siamshield/) | Capstone `Project SiamShield AI`: Two-Tier (`tier-realtime` vs `tier-batch`), Design Doc, Two-Tier Optimization, Chaos Defense & 34 Interview Questions (Ch1–7) | • ทบทวน Unseen Drills บน [Killercoda](https://killercoda.com/) & [SadServers](https://sadservers.com/)<br>• ปิดงาน Portfolio ครบ 5 DoDs | **Milestone Gate 3:** `verify_capstone.sh --target workspace` ได้ **100/100** |

---

## 4. เช็กลิสต์ติดตามผลรายบล็อก (Static Pass vs Cluster + Workspace Pass)

> **วิธีใช้:** ทำเครื่องหมาย `- [x]` เมื่อผ่านเกณฑ์ในแต่ละโหมด  
> - **Static Pass:** รันบนเครื่องทุกสเปกได้ทันที (ไม่ต้องมี Docker/Kind/GPU) เพื่อตรวจโค้ด, YAML/Helm/HCL, Unit Tests และ Simulation  
> - **Cluster + Workspace Pass:** รันเมื่อมีเครื่องมือครบ (`docker`, `kind`, `kubectl`, `helm`, `tofu`, `trivy`, `promtool`) และกรอกเอกสารใน Workspace เสร็จสมบูรณ์ (ห้ามคัดลอก `examples/` มาส่ง)

### Block 1 (W1–W3): M0 Core Fundamentals, M1 Foundations & Linux Networking
- **Static Pass:**
  - [ ] รัน `python3 scripts/make check-env` และ `python3 scripts/make verify-structure` ผ่าน
  - [ ] รัน `VERIFY_MODE=static bash labs/m0-fundamentals/verify_m0.sh` และ `VERIFY_MODE=static bash labs/m1-foundations/verify_m1.sh` ผ่าน 100%
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m0-fundamentals/verify_m0.sh` และ `VERIFY_MODE=cluster bash labs/m1-foundations/verify_m1.sh` (`tofu` + `trivy` + container build & `kind` deploy) ผ่าน 100%
  - [ ] กรอก `labs/m1-foundations/docs/adr-001-container-and-model-cache-strategy.md` ครบถ้วน และฝึกจบ Easy scenarios (8–10 ด่าน) บน SadServers / iximiuz Labs

### Block 2 (W4–W6): M2 Kubernetes & GPU Orchestration (Milestone Gate 1)
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m2-k8s-gpu/verify_m2.sh` ผ่าน (รวม `test_vram_calculator.py`)
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m2-k8s-gpu/verify_m2.sh` (`helm lint/template` + deploy บน `ai-platform-local`) ผ่าน 100%
  - [ ] กรอก `labs/m2-k8s-gpu/docs/adr-002-gpu-sharing-and-scheduling.md` และฝึก CKA/CKNE + SadServers Medium (5 ด่าน)

### Block 3 (W7–W9): M3 vLLM V1 Serving & Optimization
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m3-vllm/verify_m3.sh --target examples` และ `bash labs/m3-vllm/run_benchmark_suite.sh --simulate` ผ่าน
- **Cluster + Workspace Pass:**
  - [ ] รัน Benchmark จริง (`--local-cpu`, `--local-rtx4050`, หรือ Cloud L4) + `eval_thai_quality.py`
  - [ ] กรอก `labs/m3-vllm/optimization-report-template.md` เองจน `bash labs/m3-vllm/verify_m3.sh --target workspace` ผ่าน 100%

### Block 4 (W10–W12): M4 Enterprise AI Gateway & Governance (Milestone Gate 2)
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m4-gateway/verify_m4.sh` ผ่าน 100% (14 Core docs + PDPA masking + `test_gateway_resilience.py`)
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m4-gateway/verify_m4.sh` (Deploy `litellm-gateway-svc`, `mock-vllm-server`, `redis-svc`, `postgres-svc` บน `ai-platform`) ผ่าน 100%
  - [ ] กรอก `labs/m4-gateway/docs/adr-003-ai-gateway-and-inference-routing.md` และซ้อม Gateway API / NetworkPolicies บน Killercoda

### Block 5 (W13–W15): M5 AI Observability, KEDA & SRE
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m5-observability-sre/verify_m5.sh` ผ่าน 100% (Grafana 9 panels + Multi-window Burn-Rate + KEDA + Chaos sim)
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m5-observability-sre/verify_m5.sh` (`promtool check rules` + KEDA/ServiceMonitor validation) ผ่าน 100%
  - [ ] ทบทวน/ปรับแต่ง Runbook, Postmortem และ `adr-004` พร้อมซ้อม Prometheus & Alerting บน Killercoda

### Block 6 (W16–W18): GitOps & LLMOps Bridge
- **Static Pass:**
  - [ ] รัน `python3 scripts/make verify-static` ยืนยันว่าโครงสร้าง Repo และโมดูล M1–M5 ยังผ่าน 100% หลังทดลองแนวคิด GitOps/LLMOps
- **Cluster + Workspace Pass:**
  - [ ] ทดลอง Local IDP ด้วย CNOE `idpbuilder` และฝึก Pipeline/Eval จาก Made With ML & DataTalks.Club MLOps/LLM Zoomcamp

### Block 7 (W19–W21): M7 AI Cluster Scheduling & Training ([`chapters/07`](./chapters/07-cluster-training-kueue-dra-slurm.md))
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m7-cluster-training/verify_m7.sh` ผ่าน 100% (Kueue `ClusterQueue`/`LocalQueue`, DRA `DeviceClass`/`ResourceClaimTemplate`, Slurm-in-Docker configs)
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m7-cluster-training/verify_m7.sh` และทดลองจำลอง Slurm Cluster (`slurm-sim/`) หรือ Queueing & DRA concepts บนคลัสเตอร์ทดสอบ
  - [ ] ทบทวน/กรอก [`labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md`](./labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md) เปรียบเทียบ Online Serving (`vLLM` + `KEDA`) กับ Batch Queueing (`Kueue` + `DRA` + `Slurm`)

### Block 8 (W22–W24): M6 Capstone — Project SiamShield AI (Milestone Gate 3)
- **Static Pass:**
  - [ ] รัน `python3 scripts/make verify-static` ผ่าน 100% (`verify_capstone.sh --target examples` ได้ 100/100)
- **Cluster + Workspace Pass:**
  - [ ] กรอกเอกสาร Workspace ครบ 5 ไฟล์ (`design-doc.md`, `capstone-optimization-report.md`, `capstone-runbook.md`, `capstone-postmortem.md`, `interview-defense-guide.md`) โดยไม่เหลือ `<TODO>`
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m6-capstone-siamshield/verify_capstone.sh --target workspace` ได้คะแนน **100 / 100** (และไม่ติด Auto-Fail ทั้ง 3 ข้อ)
  - [ ] ซ้อมรอบ Whiteboard System Design 45–60 นาที ด้วย [`docs/system-design-playbooks.md`](./docs/system-design-playbooks.md) และตรวจสอบหน้า Portfolio ภาษาอังกฤษ [`README.en.md`](./README.en.md) ก่อนยื่นสมัครงาน

---

## 5. แหล่งเรียนรู้และ Simulator ฟรีที่ผ่านการคัดกรอง (Verified URL Allowlist)

| หมวดหมู่ / บล็อก | แหล่งเรียนรู้ / Simulator | URL ทางการ | ใช้ฝึกทักษะอะไร |
| :--- | :--- | :--- | :--- |
| **M1 (Block 1)** | iximiuz Labs | https://labs.iximiuz.com/ | Containers & Linux Networking |
| **M1 (Block 1)** | SadServers (Easy) | https://sadservers.com/ | Linux Troubleshooting (Easy 8–10 scenarios) |
| **M1 (Block 1)** | Linux Foundation (LFS101) | https://training.linuxfoundation.org/ | ค้นหา `LFS101` — Introduction to Linux |
| **M2 (Block 2)** | Linux Foundation LFS158 | https://training.linuxfoundation.org/training/introduction-to-kubernetes/ | Introduction to Kubernetes |
| **M2 (Block 2)** | Killercoda | https://killercoda.com/ | CKA & CKNE scenarios |
| **M2 (Block 2)** | Kubernetes the Hard Way | https://github.com/kelseyhightower/kubernetes-the-hard-way | K8s Control Plane & Networking Internals |
| **M2 (Block 2)** | SadServers (Medium) | https://sadservers.com/ | Linux/Service Incident Drills (Medium 5 scenarios) |
| **M3 (Block 3)** | MIT 6.5940 EfficientML.ai | https://hanlab.mit.edu/course และ https://efficientml.ai | Quantization & LLM Deployment |
| **M4 (Block 4)** | Killercoda | https://killercoda.com/ | Gateway API & NetworkPolicies |
| **M4 (Block 4)** | NVIDIA AI Blueprints | https://github.com/NVIDIA-AI-Blueprints และ https://build.nvidia.com/blueprints | Enterprise AI Reference Architectures |
| **M5 (Block 5)** | Linux Foundation (LFS148 / LFS144) | https://training.linuxfoundation.org/ | ค้นหา `LFS148` OpenTelemetry & `LFS144` Istio |
| **M5 (Block 5)** | Killercoda | https://killercoda.com/ | Prometheus & Alerting |
| **Bridge (Block 6)** | CNOE idpbuilder | https://github.com/cnoe-io/idpbuilder และ https://cnoe.io/docs/idpbuilder | Local Internal Developer Platform (IDP) & GitOps |
| **Bridge (Block 6)** | Made With ML | https://madewithml.com/ | Production ML Systems & Engineering |
| **Bridge (Block 6)** | DataTalks.Club | https://github.com/DataTalksClub/mlops-zoomcamp และ https://github.com/DataTalksClub/llm-zoomcamp | MLOps & LLM Engineering Zoomcamps |
| **Bridge (Block 6)** | Linux Foundation (LFS169 / LFS142) | https://training.linuxfoundation.org/ | ค้นหา `LFS169` GitOps & `LFS142` Backstage |
| **M7 (Block 7)** | Stanford CS336 | https://github.com/stanford-cs336 | Language Modeling from Scratch & Systems |
| **M7 (Block 7)** | Kubernetes Kueue | https://kueue.sigs.k8s.io/docs/ | Job Queueing & Multi-Tenant Batch GPU |
| **M7 (Block 7)** | Kubernetes DRA | https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/ | Dynamic Resource Allocation for GPUs |
| **M7 (Block 7)** | slurm-docker-cluster | https://github.com/giovtorres/slurm-docker-cluster | Local Slurm Cluster Simulation |
