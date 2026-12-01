#!/usr/bin/env bash
#SBATCH --job-name=m7-mock-llm-train
#SBATCH --nodes=2
#SBATCH --ntasks=2
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --time=00:10:00
#SBATCH --requeue
#SBATCH --signal=B:TERM@30
#SBATCH --output=/data/slurm-%j.out

set -euo pipefail

export HF_HOME="/cache/huggingface"
export VLLM_CACHE_ROOT="/tmp/vllm-cache"
CHECKPOINT_FILE="/data/checkpoint-${SLURM_JOB_ID:-local}.state"
TMP_CHECKPOINT="${CHECKPOINT_FILE}.tmp"

save_checkpoint_and_exit() {
  echo "[SLURM][$(date -u +%Y-%m-%dT%H:%M:%SZ)] SIGTERM caught — writing atomic checkpoint to ${CHECKPOINT_FILE}"
  printf "job_id=%s status=preempted_cleanly\n" "${SLURM_JOB_ID:-local}" > "${TMP_CHECKPOINT}"
  mv -f "${TMP_CHECKPOINT}" "${CHECKPOINT_FILE}"
  # Exit 143 (128+SIGTERM) so Slurm honors --requeue instead of marking COMPLETED
  exit 143
}

trap save_checkpoint_and_exit SIGTERM

echo "[SLURM] Starting distributed training on nodes=${SLURM_JOB_NODELIST:-c1,c2}"
echo "[SLURM] HF_HOME=${HF_HOME} | VLLM_CACHE_ROOT=${VLLM_CACHE_ROOT}"

srun --ntasks=2 --ntasks-per-node=1 bash -c '
  set -euo pipefail
  RANK_CKPT="/data/checkpoint-${SLURM_JOB_ID:-local}-rank${SLURM_PROCID:-0}.state"
  RANK_TMP="${RANK_CKPT}.tmp"
  rank_trap() {
    printf "job_id=%s rank=%s node=%s status=preempted\n" "${SLURM_JOB_ID:-local}" "${SLURM_PROCID:-0}" "$(hostname)" > "${RANK_TMP}"
    mv -f "${RANK_TMP}" "${RANK_CKPT}"
    exit 143
  }
  trap rank_trap SIGTERM
  for step in 1 2 3 4 5; do
    loss=$(awk "BEGIN {printf \"%.3f\", 2.5 - (${step} * 0.25)}")
    echo "[SLURM] node=$(hostname) rank=${SLURM_PROCID:-0} step=${step}/5 loss=${loss} hf_home=${HF_HOME}"
    sleep 2
  done
  printf "job_id=%s rank=%s node=%s status=completed\n" "${SLURM_JOB_ID:-local}" "${SLURM_PROCID:-0}" "$(hostname)" > "${RANK_TMP}"
  mv -f "${RANK_TMP}" "${RANK_CKPT}"
' &
SRUN_PID=$!
wait "${SRUN_PID}"

printf "job_id=%s status=completed\n" "${SLURM_JOB_ID:-local}" > "${TMP_CHECKPOINT}"
mv -f "${TMP_CHECKPOINT}" "${CHECKPOINT_FILE}"
echo "[SLURM] Distributed training completed cleanly across all ranks."
