# บทที่ 7: AI Cluster Scheduling & Training Infrastructure — Kubernetes Kueue, Dynamic Resource Allocation (DRA) และ Slurm

> **Module 7 (Block 7 — Weeks 19–21 | 15 ชั่วโมง/สัปดาห์):** ทฤษฎี 4 ชม. + Lab/Optimization 9 ชม. + Documentation/Review 2 ชม.  
> **เส้นทางหลัก:** [`PATHWAY_24_WEEKS.md`](../PATHWAY_24_WEEKS.md) | **Canonical SSOT:** [`SPEC_AND_STYLE_GUIDE.md`](../SPEC_AND_STYLE_GUIDE.md)  
> **หมายเหตุสำคัญ:** เนื้อหาและแล็บในบทที่ 7 ออกแบบให้รองรับทั้ง **`No-GPU Local Path (\$0 — 16GB RAM Safe)`** บน `kind` (`ai-platform-local`) + Slurm-in-Docker และ **`Cloud L4 GPU Path (~\$0.60–\$0.80/hr)`** โดยแยก CRD ของ Kueue และ DRA ออกจาก Core Zero-CRD Stack ของบทที่ 4 และบทที่ 6 อย่างเด็ดขาด

---

## สารบัญ (Table of Contents)
- [1. Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives)
- [2. Architecture Overview](#2-architecture-overview)
- [3. Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math)
- [4. Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution)
- [5. Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills)
- [6. Optimization Exercise](#6-optimization-exercise)
- [7. Architecture Decision Record (ADR-005)](#7-architecture-decision-record-adr-005)
- [8. Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers)
- [9. ตรวจสอบความสำเร็จของบทที่ 7 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-7-verification-command)

---

## 1. Executive Summary & Learning Objectives

ในบทที่ 1–6 เราสร้างแพลตฟอร์ม **Online Inference** (`vLLM` V1 + `LiteLLM` + `KEDA`) ที่เน้น Latency ระดับมิลลิวินาที (TTFT/ITL) และการขยายขนาดตามคิวคำขอแบบ Real-time แต่เมื่อองค์กรต้องรันงาน **Fine-Tuning, Evaluation Sweeps และ Distributed Training** ปัญหาของ Default Kubernetes Scheduler จะปรากฏขึ้นทันที เพราะ Default Scheduler ถูกออกแบบมาสำหรับ **Stateless Microservices** (จัดตารางทีละ Pod) ไม่ใช่ **All-or-Nothing Batch GPU Workloads**

หากปล่อยให้งาน Training 2–8 Pods แย่งการ์ดจอแบบ FIFO โดยไม่มี Queueing และ Gang Admission จะเกิดภาวะ **Deadlock** (Pod แรกได้ GPU ไปถือรอ แต่ Pod ที่เหลือติด `Pending` ทำให้การ์ดจอว่างค้างโดยไม่ได้เทรน) และเกิด **Quota Starvation** (ทีมหนึ่งยึด GPU ว่างไว้ทั้งหมดจนงาน Production Fine-Tuning เข้าไม่ได้)

บทที่ 7 เชื่อมโยงเข้ากับ **Definition of Done (DoD #1–#5)** และ **Block 7 (Weeks 19–21)** ใน [`PATHWAY_24_WEEKS.md`](../PATHWAY_24_WEEKS.md) โดยมุ่งเน้นระบบจัดตารางคลัสเตอร์ยุค 2026: **Kubernetes Kueue**, **Dynamic Resource Allocation (DRA)** และ **Slurm Cluster Simulation**

### วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)
1. **Multi-Tenant Queueing & Borrowing:** ออกแบบ `ResourceFlavor`, `ClusterQueue` (พร้อม `cohort`, `borrowingLimit`, `reclaimWithinCohort`) และ `LocalQueue` ใน Namespace `ai-platform` เพื่อแบ่งปัน GPU อย่างยุติธรรมและทวงคืนโควตาด้วย Priority Preemption
2. **Next-Gen GPU Allocation (DRA vs Device Plugin):** อธิบายข้อจำกัดของ `nvidia-device-plugin` Time-Slicing (`labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`) และเขียน `DeviceClass` + `ResourceClaimTemplate` (`resource.k8s.io/v1beta1`) ด้วย CEL Selectors ได้ถูกต้อง
3. **Training Goodput & Checkpoint Math:** คำนวณ Effective Training Goodput ($\eta$), Young-Daly Optimal Checkpoint Interval ($T_{\text{opt}}$) และ Ring-AllReduce Communication Volume ด้วยสมการและตัวเลขจริง
4. **Slurm HPC Operations & Incident Recovery:** ใช้งานชุดจำลอง Slurm-in-Docker (`sinfo`, `sbatch`, `squeue`, `scontrol`) และทำ Bad GPU Node Drain + Graceful `SIGTERM` Checkpoint Recovery ได้อย่างปลอดภัย

---

## 2. Architecture Overview

### 2.1 สถาปัตยกรรม Kueue Multi-Tenant Admission และ Kubernetes DRA

```mermaid
flowchart LR
    UserTrain["Training Team (LocalQueue: training-team-lq)"] -->|"Submit Job (suspend: true)"| CQTrain["ClusterQueue: training-team-cq (Nominal: 4 GPUs)"]
    UserRes["Research Team (LocalQueue: research-team-lq)"] -->|"Submit Sweep (suspend: true)"| CQRes["ClusterQueue: research-team-cq (Nominal: 2 GPUs)"]
    CQTrain <-->|"Cohort: gpu-shared-cohort (Borrow / Reclaim)"| CQRes
    CQTrain -->|"Admit + Unsuspend (Priority 1000)"| K8sSched["Kubernetes Scheduler + DRA Controller"]
    CQRes -->|"Admit or Preempt (Priority 100)"| K8sSched
    DC["DeviceClass (gpu.nvidia.com)"] --> RCT["ResourceClaimTemplate (CEL: memory >= 20Gi)"]
    RCT --> K8sSched
    K8sSched -->|"Bind Claim & Schedule Pods"| NodePool["GPU Worker Nodes (Namespace: ai-platform)"]
```

### 2.2 เปรียบเทียบ Control Plane: Slurm HPC vs Kubernetes + Kueue

```mermaid
flowchart TD
    subgraph SlurmPlane["Slurm Control Plane (HPC Native)"]
        SClient["sbatch / squeue / scontrol"] -->|"Submit & Drain"| Slurmctld["slurmctld (Centralized Controller)"]
        Slurmctld -->|"Fairshare & Accounting"| Slurmdbd["slurmdbd (Job DB)"]
        Slurmctld -->|"Dispatch Steps (Munge Auth)"| Slurmd["slurmd Daemons (Compute Nodes c1, c2)"]
    end
    subgraph K8sPlane["Kubernetes + Kueue Control Plane (Cloud-Native)"]
        KClient["kubectl apply (Job / JobSet)"] -->|"Created Suspended"| KueueCtrl["Kueue Manager (Cohort & Preemption)"]
        KueueCtrl -->|"Unsuspend Admitted Workload"| KubeSched["kube-scheduler + DRA"]
        KubeSched -->|"Bind Pod + ResourceClaim"| Kubelet["kubelet + CDI / NVIDIA Driver"]
    end
```

---

## 3. Core Theory & Deep-Dive Engineering Math

### 3.1 Effective Training Goodput และ Young-Daly Optimal Checkpoint Interval

ในการเทรนโมเดล LLM แบบ Distributed Training การสูญเสียเวลาไม่ได้เกิดจาก GPU ช้าเพียงอย่างเดียว แต่เกิดจาก **3 ปัจจัยหลัก**: (1) เวลาในการบันทึก Checkpoint ($T_{\text{ckpt}}$), (2) ความถี่ที่ฮาร์ดแวร์/โหนดล่มหรือถูก Preempt (**MTBF**: Mean Time Between Failures) และ (3) เวลาที่เสียไปกับการคำนวณซ้ำตั้งแต่ Checkpoint ล่าสุด (Rework)

ความสัมพันธ์ของ **Young-Daly Optimal Checkpoint Interval ($T_{\text{opt}}$)** และ **Effective Training Goodput ($\eta$)** แสดงได้ดังนี้:

$$T_{\text{opt}} = \sqrt{2 \cdot T_{\text{ckpt}} \cdot \text{MTBF}}$$

$$\eta = \frac{T_{\text{opt}}}{T_{\text{opt}} + T_{\text{ckpt}} + \frac{T_{\text{opt}}^2}{2 \cdot \text{MTBF}}}$$

#### ตัวอย่างการคำนวณจริง (Worked Numerical Example)
สมมติคลัสเตอร์ GPU L4 จำนวน 8 โหนด มีค่าเฉลี่ยการเกิด Node Failure หรือ Preemption $\text{MTBF} = 24\text{ ชั่วโมง} = 1,440\text{ นาที}$ และใช้เวลาบันทึก Checkpoint ลง Shared Storage (`HF_HOME=/cache/huggingface` / S3) เท่ากับ $T_{\text{ckpt}} = 5\text{ นาที}$:

1. **หาระยะห่างการเซฟ Checkpoint ที่ดีที่สุด ($T_{\text{opt}}$):**
   $$T_{\text{opt}} = \sqrt{2 \times 5 \times 1,440} = \sqrt{14,400} = 120\text{ นาที (ทุก 2 ชั่วโมง)}$$
2. **คำนวณ Effective Goodput ($\eta$):**
   $$\eta = \frac{120}{120 + 5 + \frac{120^2}{2 \times 1,440}} = \frac{120}{120 + 5 + 5} = \frac{120}{130} \approx 0.9231 \text{ (92.31\%)}$$
3. **เปรียบเทียบหากตั้ง Checkpoint ถี่เกินไป ($T = 10\text{ นาที}$):**
   $$\eta_{\text{bad}} = \frac{10}{10 + 5 + \frac{100}{2,880}} \approx \frac{10}{15.035} \approx 0.6651 \text{ (66.51\%)}$$
   การเซฟถี่เกินไปทำให้ Goodput ตกจาก **92.31% เหลือ 66.51%** (เสียเงินค่า GPU ทิ้งกว่า 25% ไปกับการเขียน I/O)

### 3.2 Cohort Borrowing, Preemption Headroom และ Gang Scheduling

ใน `labs/m7-cluster-training/kueue/queues.yaml` เราแบ่งคลัสเตอร์ขนาด 6 GPUs ออกเป็น `gpu-shared-cohort` ดังนี้:
- `training-team-cq`: `nominalQuota = 4`, `borrowingLimit = 2`, `lendingLimit = 2` (Priority `1000`)
- `research-team-cq`: `nominalQuota = 2`, `borrowingLimit = 4`, `lendingLimit = 2` (Priority `100`)

กำลังรวมสูงสุดที่ทีมหนึ่งสามารถใช้งานได้คือ:

$$Q_{\text{effective}}(i) = Q_{\text{nominal}}(i) + \min\left(B_{\text{limit}}(i),\; \sum_{j \neq i} \min\left(L_{\text{limit}}(j),\; Q_{\text{idle}}(j)\right)\right)$$

**ตัวอย่างตัวเลขจริง:** เมื่อ `training-team` ว่างงาน ($Q_{\text{idle}} = 4$), `research-team` สามารถยืมได้ $\min(4, \min(2, 4)) = 2\text{ GPUs}$ ทำให้ใช้ได้รวม $2 + 2 = 4\text{ GPUs}$ (เพิ่ม Cluster Utilization จาก 33% เป็น 67%) และทันทีที่ `training-team` ส่งงาน Priority `1000` เข้ามา 4 GPUs ระบบ `reclaimWithinCohort: Any` จะสั่ง Preempt Workload ที่ยืมอยู่ 2 GPUs ทันทีเพื่อให้ `training-team` ได้โควตาครบ 4 GPUs โดยไม่เกิด Starvation

### 3.3 Ring-AllReduce Communication Volume สำหรับ Distributed Training

เมื่อเทรนโมเดลขนาดพารามิเตอร์ $\Psi$ (Bytes) บน GPU จำนวน $N$ ตัวด้วย Data Parallelism (Ring-AllReduce) ปริมาณข้อมูลที่ GPU แต่ละตัวต้องส่งและรับต่อ 1 Step คือ:

$$V_{\text{comm}} = 2 \cdot \frac{N - 1}{N} \cdot \Psi$$

**ตัวอย่างตัวเลขจริง:** โมเดลขนาด $7\text{B}$ พารามิเตอร์ในความแม่นยำ FP16/BF16 ($\Psi_{\text{grad}} = 7 \times 10^9 \times 2\text{ bytes} = 14\text{ GB}$) บน $N = 4\text{ GPUs}$:
$$V_{\text{comm}} = 2 \times \frac{3}{4} \times 14\text{ GB} = 21\text{ GB per step per GPU}$$
หากลิงก์เครือข่ายระหว่างโหนดมีแบนด์วิดท์เพียง $10\text{ Gbps}$ ($1.25\text{ GB/s}$) เวลาสื่อสารจะสูงถึง $21 / 1.25 = 16.8\text{ วินาที/step}$ นี่คือเหตุผลที่ Training Scheduler ต้องรองรับ **Topology-Aware Placement** (วาง Pods ให้อยู่ใน Rack/NVLink เดียวกัน)

### 3.4 ตารางเปรียบเทียบทางเลือก (Trade-off Matrices)

#### ตารางที่ 1: Slurm vs Kubernetes + Kueue สำหรับ AI Training
| มิติการตัดสินใจ | Slurm (HPC Native) | Kubernetes + Kueue (Cloud-Native) |
| :--- | :--- | :--- |
| **Gang Scheduling & Topology** | Built-in (`sbatch --nodes`, Topology plugin) แม่นยำสูงสุด | รองรับผ่าน Kueue Admission + JobSet/PodGroup |
| **Multi-Tenancy & Borrowing** | Fairshare + QOS + Partition Preemption | `ClusterQueue` Cohort + `borrowingLimit` + `reclaimWithinCohort` |
| **Serving + Training Unification** | ไม่เหมาะกับ Online Serving / KEDA Autoscaling | **รวมทั้ง Serving (M1–M6) และ Training (M7) บนคลัสเตอร์เดียว** |
| **Cloud Portability & IaC** | ต้องดูแล Munge, `slurmctld`, `slurmdbd` เอง | ใช้ Kubernetes API + Helm + GitOps มาตรฐานเดียวกัน |

#### ตารางที่ 2: NVIDIA Device Plugin Time-Slicing (M2) vs Kubernetes DRA (M7)
| มิติการเปรียบเทียบ | Device Plugin Time-Slicing (`labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`) | Kubernetes DRA (`labs/m7-cluster-training/dra/gpu-dra-example.yaml`) |
| :--- | :--- | :--- |
| **Resource Abstraction** | Extended Resource แบบตัวเลขทื่อๆ (`nvidia.com/gpu: 4`) | **Structured Parameters (`DeviceClass` + `ResourceClaimTemplate`)** |
| **Per-Job Filtering (CEL)** | ไม่รองรับ (ทุก Pod เห็น `nvidia.com/gpu` เหมือนกันหมด) | **รองรับ CEL Expression (เช่น เลือก VRAM $\ge 20\text{Gi}$ หรือ Arch)** |
| **Cross-Pod Sharing & Isolation** | ConfigMap ระดับโหนด (`replicas: 4`), ต้องใส่ `--enforce-eager` เอง | จัดการ Driver/MIG/MPS parameters ผ่าน Claim ได้ละเอียดระดับ Workload |
| **ความเหมาะสมตามช่วงวัยคลัสเตอร์** | เหมาะกับคลัสเตอร์พื้นฐาน K8s <= 1.30 ที่เน้นเรียบง่าย | **มาตรฐานยุคใหม่ของ Kubernetes (v1.31+ `v1beta1` / v1.34+ GA)** |

---

## 4. Hands-on Lab (Dual-Path Execution)

### Business Scenario & Engineering Constraints
ทีมแพลตฟอร์มต้องเปิดให้บริการ Training Queue สำหรับ `training-team` (งาน Fine-Tuning ด่วน Priority สูง) และ `research-team` (งาน Evaluation Sweep Priority ต่ำ) บนคลัสเตอร์เดียวกันภายใต้เงื่อนไข:
- **Security & Cache Guardrails:** ทุก Job ต้องรันด้วย `runAsNonRoot: true`, `runAsUser: 10001`, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, ผูก `hf-model-cache-pvc` ที่ `HF_HOME=/cache/huggingface` และ `VLLM_CACHE_ROOT=/tmp/vllm-cache` (ห้ามใช้ unpinned image tag หรือพาธ cache ใต้ `/root/`)
- **Budget & Hardware:** รองรับการทดสอบบนเครื่อง 16GB RAM ที่ต้นทุน `\$0`

### 4.1 โครงสร้างไฟล์ใน `labs/m7-cluster-training/`
- `kueue/queues.yaml` — `ResourceFlavor`, `WorkloadPriorityClass`, `ClusterQueue`, `LocalQueue`
- `kueue/sample-jobs.yaml` — ตัวอย่าง High vs Low Priority `Job` (`suspend: true`) พร้อม `SIGTERM` Checkpoint Trap
- `dra/gpu-dra-example.yaml` — `DeviceClass`, `ResourceClaimTemplate`, และ `Pod`
- `slurm-sim/docker-compose.slurm.yml` — ชุดจำลอง Slurm-in-Docker (`slurmctld`, `c1`, `c2`)
- `slurm-sim/submit_mock_train.sbatch` — สคริปต์ Slurm Batch พร้อม `--signal=B:TERM@30`
- `docs/adr-005-training-scheduling-kueue-dra-slurm.md` — เอกสาร ADR-005
- `verify_m7.sh` — สคริปต์ตรวจสอบอัตโนมัติ (`static` / `cluster`)

### Path A: `No-GPU Local Path (\$0 — 16GB RAM Safe)`

#### ขั้นตอนที่ 1: ตรวจสอบ Manifests ด้วย Static Verification
```bash
VERIFY_MODE=static bash labs/m7-cluster-training/verify_m7.sh
```

#### ขั้นตอนที่ 2: ทดลอง Kueue & DRA Manifests บน `kind` (`ai-platform-local`)
```bash
# 1. ตรวจสอบหรือสร้าง Namespace & PVC ตามมาตรฐาน M1-M6
kubectl get namespace ai-platform >/dev/null 2>&1 || kubectl create namespace ai-platform

# 2. (Optional) ติดตั้ง Kueue บน kind หากต้องการทดสอบ Admission จริง
# ดูเวอร์ชันล่าสุดและคำสั่งติดตั้งได้จาก https://kueue.sigs.k8s.io/docs/
kubectl apply --dry-run=client -f labs/m7-cluster-training/kueue/sample-jobs.yaml
```

#### ขั้นตอนที่ 3: จำลอง Slurm Cluster ด้วย Docker Compose (< 1.6GB RAM)
```bash
# 1. ตรวจสอบไฟล์ Compose และเปิด Slurm Simulation Cluster (slurmctld + c1 + c2)
docker compose -f labs/m7-cluster-training/slurm-sim/docker-compose.slurm.yml config >/dev/null
docker compose -f labs/m7-cluster-training/slurm-sim/docker-compose.slurm.yml up -d

# 2. ตรวจสถานะโหนดและส่งงาน Batch Training
docker exec m7-slurmctld sinfo
docker exec m7-slurmctld sbatch /data/submit_mock_train.sbatch
docker exec m7-slurmctld squeue

# 3. ปิดชุดจำลองเมื่อจบแล็บ
docker compose -f labs/m7-cluster-training/slurm-sim/docker-compose.slurm.yml down -v
```

### Path B: `Cloud L4 GPU Path (~\$0.60–\$0.80/hr)`
เมื่อต้องการทดสอบ DRA และ Kueue กับ NVIDIA L4 จริงบน Full GPU VM (เช่น `g6.xlarge` Spot):
1. เปิดใช้ DRA Feature/Driver บนคลัสเตอร์ Kubernetes (v1.31+) และปรับ `sample-jobs.yaml` โดยเปิดคอมเมนต์ `# nvidia.com/gpu: "1"`
2. Apply `queues.yaml`, `gpu-dra-example.yaml` และสังเกต `kubectl get resourceclaims -n ai-platform`
3. **สำคัญ:** ปิดทรัพยากรทันทีหลังจบการทดสอบด้วย `tofu destroy -auto-approve` ใน `labs/optional-cloud-aws/infra` เพื่อคุมงบประมาณรวมไม่เกิน `\$10`

---

## 5. Chaos & Troubleshooting Drills

### Drill 1: Bad GPU Node Drain (จำลองการ์ดจอพัง `Xid 79` / ECC Error)
- **สถานการณ์:** โหนด `c1` (หรือ Worker Node ใน `ai-platform-local`) เกิด Error จากฮาร์ดแวร์ ทำให้งาน Training ค้างหรือ Fail ซ้ำ
- **การกู้คืนบน Slurm Simulation:**
  ```bash
  # 1. สั่ง Drain โหนด c1 เพื่อไม่ให้รับงานใหม่และบันทึกเหตุผลชัดเจน
  docker exec m7-slurmctld scontrol update NodeName=c1 State=DRAIN Reason="GPU Xid 79"
  docker exec m7-slurmctld sinfo

  # 2. หลังตรวจสอบ/เปลี่ยนเครื่องเสร็จ สั่งคืนสถานะ RESUME
  docker exec m7-slurmctld scontrol update NodeName=c1 State=RESUME
  ```
- **การกู้คืนบน Kubernetes:** ใช้ `kubectl cordon <node>` และ `kubectl drain <node> --ignore-daemonsets --delete-emptydir-data` เพื่อให้ Kueue/Scheduler ย้ายงานไปรันบนโหนดที่สมบูรณ์จาก Checkpoint ล่าสุด

### Drill 2: Cohort Borrowing Reclaim & Priority Preemption
- **สถานการณ์:** `research-eval-sweep-low` (Priority `100`) ยืม GPU จาก `training-team-cq` ไปใช้งานเต็มโควตา จากนั้น `training-llm-finetune-high` (Priority `1000`) ถูกส่งเข้าคิว
- **อาการที่สังเกตได้:** Kueue ส่ง `SIGTERM` ให้ Pod ของ `research-eval-sweep-low` (`terminationGracePeriodSeconds: 60`), สคริปต์ Python จับ `SIGTERM` แล้วเขียน `research_preempt.txt` ลง `/tmp/checkpoints` ก่อนออกด้วย exit code `0`, และ `training-llm-finetune-high` ถูก Unsuspend ทันที

---

## 6. Optimization Exercise

### 1. Baseline
ส่งงาน Training หลายทีมเข้า `default` Queue แบบ FIFO โดยไม่กำหนด `ClusterQueue` Cohort, ไม่ตั้ง `WorkloadPriorityClass` และไม่มี `SIGTERM` Checkpoint Trap

### 2. Hypothesis
หากเปิดใช้ **Kueue Cohort Borrowing (`gpu-shared-cohort`) + Priority Preemption (`1000` vs `100`) + Graceful `SIGTERM` Checkpoint Trap (`terminationGracePeriodSeconds: 60`)** อัตราการใช้ GPU ว่าง (Utilization) จะเพิ่มขึ้นเกิน 80%, เวลารอคิวของงานด่วนจะลดลงต่ำกว่า 15 วินาที และความสูญเสียจาก Preemption จะลดลงเกิน 85%

### 3. Fix
1. Deploy `labs/m7-cluster-training/kueue/queues.yaml` ที่แบ่ง `nominalQuota` (4 vs 2 GPUs) พร้อม `borrowingLimit` และ `reclaimWithinCohort: Any`
2. บังคับใช้งาน `WorkloadPriorityClass` (`training-high-priority` vs `research-low-priority`) และตั้ง `suspend: true` ใน `sample-jobs.yaml`
3. เพิ่ม `SIGTERM` Handler ในโค้ดเทรนและ `--signal=B:TERM@30` ใน `submit_mock_train.sbatch`

### 4. Measure (Before vs After)
| ตัวชี้วัด (Metric) | Baseline (FIFO No-Cohort) | Optimized (Kueue Cohort + Preemption + Trap) | ผลต่าง |
| :--- | :---: | :---: | :---: |
| **Idle-Cluster GPU Utilization** | `33%` (2/6 GPUs เมื่อทีมเดียวรัน) | **`83%–100%`** (ยืมโควตาว่างข้ามทีมได้) | **`+50% ถึง +67%`** |
| **High-Priority Queue Starvation** | `> 45 นาที` (รอ Sweeps จบ) | **`< 15 วินาที`** (Reclaim + Preempt อัตโนมัติ) | **ลดลง > 99%** |
| **Wasted Compute on Preemption** | `100%` ของรอบที่กำลังเทรน | **`< 5%`** (บันทึก Checkpoint ก่อน `SIGKILL`) | **ลดความสูญเสีย > 95%** |

### 5. Explain
`ClusterQueue` Cohort ช่วยปลดล็อก GPU ที่ว่างอยู่ให้ทีมอื่นยืมไปใช้ได้ทันทีโดยไม่เสียสิทธิ์เจ้าของเดิม เพราะ `reclaimWithinCohort: Any` รับประกันว่าเมื่อเจ้าของโควตาส่งงาน Priority สูงเข้ามา ระบบจะส่ง `SIGTERM` ไปทวงคืนทรัพยากรภายใน `terminationGracePeriodSeconds: 60` ทำให้ตัวงานเซฟ Checkpoint ล่าสุดเก็บไว้ได้ทันก่อนเริ่มใหม่

---

## 7. Architecture Decision Record (ADR-005)

สรุปการตัดสินใจทางสถาปัตยกรรมสำหรับระบบจัดตารางงาน Training ถูกบันทึกไว้ใน [`labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md`](../labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md) โดยเลือกใช้ **Kubernetes + Kueue + DRA** เป็นแกนหลักเพื่อรวม Serving (M1–M6) และ Batch Training (M7) บน Control Plane เดียวกัน พร้อมคง **Slurm-in-Docker** เป็นชุดฝึกทักษะ HPC Operations

---

## 8. Mid-Level Interview Trade-off Questions & Model Answers

### คำถามข้อที่ 1: ทำไม Default Kubernetes Scheduler ถึงเกิด Deadlock กับ Multi-Node Training และ Kueue แก้ปัญหานี้อย่างไร?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
Default `kube-scheduler` จัดตารางแบบ **Pod-by-Pod** ไม่ใช่ **Gang Scheduling (All-or-Nothing)** หากงาน Distributed Training ต้องการ 4 Pods แต่คลัสเตอร์เหลือ GPU ว่างเพียง 2 ใบ `kube-scheduler` จะรัน 2 Pods แรกค้างไว้ (ถือ GPU 2 ใบโดยเทรนไม่ได้ เพราะรอ Rank 2–3) ส่วนอีก 2 Pods ติด `Pending` หากมี 2 งานทำแบบนี้พร้อมกัน จะเกิด **Resource Deadlock** ทันที  
**การแก้ด้วย Kueue:** งานที่ส่งเข้ามาต้องตั้ง `spec.suspend: true` เพื่อให้ Kueue ประเมินทรัพยากรทั้ง Workload ในระดับ `ClusterQueue` ก่อน หากโควตาและทรัพยากรไม่พอสำหรับทั้งชุด Kueue จะยังไม่ Unsuspend Job ทำให้ไม่มีการกั๊ก GPU เปล่าๆ

### คำถามข้อที่ 2: การตั้ง `borrowingLimit` และ `reclaimWithinCohort: Any` มีความสำคัญอย่างไรในคลัสเตอร์หลายทีม?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
หากอนุญาตให้ยืมข้ามทีมโดยไม่มีกลไกทวงคืน (`reclaimWithinCohort: Never`) ทีมที่ส่ง Sweeps จำนวนมาก (`research-team`) จะยึด GPU ของทีมอื่นไว้ได้ถาวรจนเกิด **Starvation** ในทางกลับกัน หากไม่ให้ยืมเลย GPU ของทีมที่ไม่ได้รันงานจะว่างเปล่า (ต่ำกว่า 40% Utilization)  
**ทางออก:** ใช้ `cohort: gpu-shared-cohort` เพื่อเปิดให้ยืม GPU ว่างตาม `borrowingLimit` แต่ตั้ง `reclaimWithinCohort: Any` คู่กับ `WorkloadPriorityClass` (`1000` vs `100`) เพื่อให้เจ้าของโควตาทวงคืน GPU กลับมาได้ภายในเวลา `terminationGracePeriodSeconds`

### คำถามข้อที่ 3: Kubernetes DRA (`resource.k8s.io/v1beta1`) เหนือกว่า NVIDIA Device Plugin Time-Slicing อย่างไร?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
NVIDIA Device Plugin (`labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`) มองทรัพยากรเป็นเพียงตัวเลขจำนวนเต็ม (`nvidia.com/gpu: 4`) ไม่สามารถระบุเงื่อนไขละเอียดระดับ Job เช่น ขนาด VRAM ขั้นต่ำ, รุ่นสถาปัตยกรรม, หรือการปรับสัดส่วน MIG/MPS ต่อ Pod ได้  
**Kubernetes DRA** แยกส่วนการนิยามอุปกรณ์ออกเป็น `DeviceClass` และ `ResourceClaimTemplate` ที่ใช้ **CEL Expressions** กรองคุณสมบัติฮาร์ดแวร์อย่างแม่นยำ (เช่น `device.attributes["gpu.nvidia.com"].memory >= quantity("20Gi")`) และส่งพารามิเตอร์ให้ Driver ผ่าน Container Device Interface (CDI) โดยตรง

### คำถามข้อที่ 4: ทำไมการฝึก Slurm (`sinfo`, `sbatch`, `scontrol`) จึงยังจำเป็นสำหรับ AI Infrastructure Engineer ในยุค Kubernetes?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
ในองค์กรและศูนย์วิจัย AI ขนาดใหญ่ (รวมถึง Neocloud GPU Providers) คลัสเตอร์เทรนขนาดใหญ่ระดับหลายร้อยถึงหลายพัน GPUs ยังคงนิยมใช้ **Slurm** เพราะมี Overhead ต่ำ, รองรับ Topology-aware Scheduling และ Fairshare/Accounting (`slurmdbd`) ที่พิสูจน์แล้วในระดับ HPC ในขณะที่ฝั่ง Online Inference นิยมใช้ **Kubernetes** (`vLLM` + `KEDA`) ดังนั้นวิศวกรระดับ Mid-Level ต้องสามารถดูแลได้ทั้ง 2 โลก รวมถึงจัดการ Node Drain (`scontrol update NodeName=... State=DRAIN`) และเขียน Job Signal Trap (`#SBATCH --signal=B:TERM@30`) ได้คล่องตัว

### คำถามข้อที่ 5: หากคำนวณพบว่า Effective Goodput ตกเหลือ 66% ทั้งที่ GPU ไม่ได้ช้าลง คุณจะตรวจสอบและจูนค่าใดเป็นอันดับแรก?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
ต้องตรวจสอบ **Checkpoint Overhead ($T_{\text{ckpt}}$)** เทียบกับ **Checkpoint Interval** ตามสมการ Young-Daly ($T_{\text{opt}} = \sqrt{2 \cdot T_{\text{ckpt}} \cdot \text{MTBF}}$) ทันที อาการ Goodput ตกมักเกิดจากการตั้งระยะเวลาเซฟ Checkpoint ถี่เกินไป (เช่น เซฟทุก 10 นาทีทั้งที่ใช้เวลาเขียน 5 นาที) หรือไม่ได้ใช้ Asynchronous Checkpointing จึงบล็อก GPU ระหว่างเขียนไฟล์ลง Storage จากตัวอย่างคำนวณในบทที่ 7 เมื่อปรับระยะห่างเป็น $T_{\text{opt}} = 120\text{ นาที}$ (สำหรับ $\text{MTBF} = 24\text{ ชม.}$) Goodput จะฟื้นกลับจาก **66.51% เป็น 92.31%** ทันที

---

## 9. ตรวจสอบความสำเร็จของบทที่ 7 (Verification Command)

```bash
# 1. ตรวจสอบความครบถ้วนของบทที่ 7, Kueue/DRA/Slurm Manifests และ Security Guardrails
VERIFY_MODE=static bash labs/m7-cluster-training/verify_m7.sh

# 2. ตรวจสอบภาพรวมทั้ง Repository
python3 scripts/make verify-static
```

### 9.1 รายการไฟล์ส่งมอบใน [`labs/m7-cluster-training/`](../labs/m7-cluster-training/) (Deliverables)
1. `kueue/queues.yaml` (`ResourceFlavor`, `WorkloadPriorityClass`, `ClusterQueue`, `LocalQueue`)
2. `kueue/sample-jobs.yaml` (High vs Low Priority `Job` พร้อม `UID 10001`, `readOnlyRootFilesystem: true`, `HF_HOME=/cache/huggingface`)
3. `dra/gpu-dra-example.yaml` (`DeviceClass`, `ResourceClaimTemplate`, `Pod`)
4. `slurm-sim/docker-compose.slurm.yml` และ `slurm-sim/submit_mock_train.sbatch`
5. `docs/adr-005-training-scheduling-kueue-dra-slurm.md`
6. `verify_m7.sh`

### 9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] รัน `VERIFY_MODE=static bash labs/m7-cluster-training/verify_m7.sh` ผ่าน 100%
- [ ] รัน `python3 scripts/make verify-static` ผ่าน 100%
- [ ] เข้าใจความแตกต่างของ Slurm vs Kueue และ Device Plugin Time-Slicing vs Kubernetes DRA พร้อมคำนวณ Goodput / Young-Daly Checkpoint ได้

### 9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 7 (Curated Verified Resources)
1. **Kubernetes Kueue Official Documentation** — https://kueue.sigs.k8s.io/docs/
2. **Kubernetes Dynamic Resource Allocation (DRA) Docs** — https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/
3. **Stanford CS336: Language Modeling from Scratch & Systems** — https://github.com/stanford-cs336
4. **Slurm Docker Cluster (`giovtorres/slurm-docker-cluster`)** — https://github.com/giovtorres/slurm-docker-cluster

### Paired Free External Labs & Unseen Drills
- ฝึกแนวคิด **Multi-Tenant Queueing, Cohort Borrowing & Preemption** จากเอกสารทางการของ [Kubernetes Kueue Docs](https://kueue.sigs.k8s.io/docs/) คู่กับ `labs/m7-cluster-training/kueue/`
- ฝึกเขียน **CEL Device Selectors & ResourceClaimTemplate** ตามสเปกใน [Kubernetes DRA Docs](https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/) เปรียบเทียบกับ `labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`
- ฝึกปฏิบัติการ **HPC Job Scheduling & Node Drain Drills** บนชุดจำลอง [slurm-docker-cluster](https://github.com/giovtorres/slurm-docker-cluster) ผ่าน `labs/m7-cluster-training/slurm-sim/`
- ศึกษา **Distributed Training Systems, Scaling & Hardware Bottlenecks** เพิ่มเติมฟรีจาก [Stanford CS336](https://github.com/stanford-cs336)
