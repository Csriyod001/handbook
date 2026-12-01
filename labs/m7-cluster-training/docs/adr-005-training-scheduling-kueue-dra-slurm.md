# ADR-005: Multi-Tenant Batch Training Scheduling & GPU Allocation (Kueue, DRA, and Slurm)

- **Status:** Accepted
- **Date:** 2026-11-30
- **Owner:** AI Platform & Infrastructure Engineering Team
- **Related Namespace / Components:** `ai-platform` (`training-team-lq`, `research-team-lq`, `gpu-shared-cohort`, `l4-gpu-claim-template`)

---

## 1. Context & Problem Statement
หลังจากวางระบบ Online Inference Stack (`vLLM` V1 + `LiteLLM` + `KEDA` ในบทที่ 1–6) องค์กรต้องรองรับงาน **Batch Fine-Tuning, Evaluation Sweeps และ Distributed Training** บนคลัสเตอร์เดียวกันหรือคลัสเตอร์เฉพาะทาง ปัญหาที่เกิดขึ้นเมื่อใช้ Default Kubernetes Scheduler เพียงอย่างเดียวคือ:
1. **No Gang Scheduling & Deadlock:** งาน Multi-Node Training (เช่น 2 Pods) อาจได้ Pod แรกไปถือ GPU ไว้แล้วรอ Pod ที่สองไม่สำเร็จ เกิดการกั๊ก GPU โดยไม่ได้เริ่มเทรนจริง
2. **No Fair-Share Borrowing / Priority Preemption:** ทีมวิจัยที่รัน Low-Priority Sweep สามารถยึด GPU ว่างทั้งหมดไว้ได้ ทำให้ Production Fine-Tuning Job ของ `training-team` ต้องรอคิวโดยไม่เกิดการทวงคืนโควตา (Reclaim)
3. **Opaque Device Plugin Limits:** `nvidia-device-plugin` Time-Slicing ในบทที่ 2 (`labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`) แสดงทรัพยากรเพียงจำนวนเต็ม `nvidia.com/gpu` โดยไม่สามารถคัดกรองคุณสมบัติการ์ดจอ (เช่น VRAM, Driver, Architecture) แบบ per-job ได้อย่างยืดหยุ่น

---

## 2. Options Considered

| เกณฑ์การประเมิน | Option A: Slurm Standalone Cluster Only | Option B (ที่เลือกสำหรับ K8s Platform): Kubernetes + Kueue + DRA | Option C: Hybrid (K8s Inference + Slurm Dedicated Training Cluster) |
| :--- | :--- | :--- | :--- |
| **Gang Scheduling & Topology** | ดีเยี่ยมในระดับ HPC (`sbatch --nodes`) | **ดีมาก** (Kueue Admission + PodGroup/JobSet) | ดีเยี่ยมในฝั่ง Training แต่ต้องดูแล Control Plane 2 ชุด |
| **Multi-Tenant Cohort Borrowing & Preemption** | รองรับผ่าน Fairshare + QOS | **รองรับโดยตรงผ่าน `ClusterQueue` Cohort, `borrowingLimit`, `reclaimWithinCohort`** | แยกคลัสเตอร์จึงแชร์ GPU ว่างระหว่าง Inference/Training ได้ยาก |
| **Per-Job Hardware Selection** | GRES (`--gres=gpu:l4:1`) | **Kubernetes DRA (`DeviceClass` + CEL `ResourceClaimTemplate`)** | ผสมกัน (GRES + Device Plugin) |
| **Operational Complexity (16GB Local / Cloud)** | ต้องตั้ง `slurmctld`/`slurmdbd`/Munge แยก | **ใช้ K8s Control Plane เดิม (`ai-platform-local` / Cloud VM)** | สูงสุด (2 Control Planes) |

---

## 3. Decision
1. **Batch Queueing บน Kubernetes ด้วย Kueue (`kueue/queues.yaml`):**
   - จัดกลุ่ม `training-team-cq` (Nominal 4 GPUs, `lendingLimit: 4`) และ `research-team-cq` (Nominal 2 GPUs, `borrowingLimit: 4`) ไว้ใน `cohort: gpu-shared-cohort`
   - อนุญาตให้ `research-team` ยืม GPU ว่างได้สูงสุดถึง 100% (`6/6` GPUs; หรือลด `lendingLimit` เหลือ `2` หากต้องการจำกัดที่ `67%`) แต่เปิด `reclaimWithinCohort: Any` คู่กับ `WorkloadPriorityClass` (`training-high-priority: 1000` vs `research-low-priority: 100`) เพื่อทวงคืนทรัพยากรทันทีเมื่อ Production Training เข้าคิว
   - งานทุกชิ้นใน `sample-jobs.yaml` รัน Python เป็น PID 1 ด้วย `exec python3` เพื่อรับ `SIGTERM` โดยตรง, เขียน Atomic Checkpoint (`tmp` + `os.replace`) ลง Persistent PVC (`/cache/huggingface/checkpoints/<job>`), และออกด้วย `sys.exit(143)` เพื่อให้ Kubernetes/Kueue สั่ง Requeue แทนการติดสถานะ `Succeeded`
2. **วิวัฒนาการการจัดการ GPU จาก Device Plugin Time-Slicing สู่ Kubernetes DRA (`dra/gpu-dra-example.yaml`):**
   - คง `gpu-time-slicing-config.yaml` ใน Module 2 สำหรับ Static Dev Time-Slicing บน Device Plugin เดิม
   - ใช้ `resource.k8s.io/v1` (K8s 1.34+ GA; รองรับ `resource.k8s.io/v1beta1` บน K8s 1.31–1.33) สำหรับ `DeviceClass` + `ResourceClaimTemplate` พร้อม CEL filter `device.capacity["gpu.nvidia.com"].memory.compareTo(quantity("20Gi")) >= 0` เป็นมาตรฐานใหม่สำหรับ Workload ที่ต้องการเลือก Spec การ์ดจออย่างแม่นยำ
3. **Slurm-in-Docker Simulation (`slurm-sim/slurm.conf` + `docker-compose.slurm.yml` + `submit_mock_train.sbatch`):**
   - จัดเตรียมชุดจำลอง Slurm น้ำหนักเบา (`slurmctld -D`, `c1`, `c2`, `mem_limit: 512m`) พร้อม `slurm.conf` ที่ตั้ง `AccountingStorageType=accounting_storage/none` (แก้ปัญหา `slurmctld` ค้างรอ `slurmdbd`) และ Mount `hf_cache:/cache/huggingface` ร่วมกันทุกโหนด เพื่อฝึกคำสั่งมาตรฐาน HPC (`sinfo`, `sbatch`, `squeue`, `scontrol update ... State=DRAIN`) และ Distributed `srun --ntasks=2 --ntasks-per-node=1` + `#SBATCH --requeue` + Atomic `SIGTERM` Checkpoint (`exit 143`)
4. **Canonical Security & Cache Guardrails:**
   - ทุก Training Job/Pod ใน `ai-platform` ต้องรันด้วย `runAsNonRoot: true`, `runAsUser: 10001`, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, ใช้ `HF_HOME=/cache/huggingface` (`hf-model-cache-pvc`), `VLLM_CACHE_ROOT=/tmp/vllm-cache` และ Pin Image Tag เสมอ

---

## 4. Consequences & Verification Guardrails
- **Positive:** ทีมแพลตฟอร์มสามารถรวม Serving (M1–M6) และ Batch Training (M7) บน Kubernetes Control Plane เดียวกันได้โดยยังคงความสามารถทวงคืนโควตาแบบ HPC และรองรับ Slurm interoperability
- **Trade-off:** Workload ที่ส่งเข้า Kueue ต้องตั้ง `spec.suspend: true`, รัน Training Process เป็น PID 1 (`exec python3`), เขียน Atomic Checkpoint ลง Persistent PVC (ห้ามลง `emptyDir`), และออกด้วย Non-Zero (`exit 143`) เมื่อถูก Preempt เพื่อให้ Kueue Requeue ได้อย่างปลอดภัยโดยไม่ทำสถานะ Job เพี้ยนเป็น `Succeeded`
- **Verification:** ตรวจสอบอัตโนมัติผ่าน `VERIFY_MODE=static bash labs/m7-cluster-training/verify_m7.sh` และ `python3 scripts/make verify-static`
