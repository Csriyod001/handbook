#!/usr/bin/env bash
#SBATCH --job-name=m7-mock-llm-train
#SBATCH --nodes=2
#SBATCH --ntasks-per-node=1
#SBATCH --cpus-per-task=1
#SBATCH --time=00:10:00
#SBATCH --signal=B:TERM@30
#SBATCH --output=/data/slurm-%j.out

set -euo pipefail

export HF_HOME="/cache/huggingface"
export VLLM_CACHE_ROOT="/tmp/vllm-cache"
CHECKPOINT_FILE="/data/checkpoint-${SLURM_JOB_ID:-local}.state"

save_checkpoint_and_exit() {
  echo "[SLURM][$(date -u +%Y-%m-%dT%H:%M:%SZ)] SIGTERM caught — writing checkpoint to ${CHECKPOINT_FILE}"
  printf "job_id=%s status=preempted_cleanly\n" "${SLURM_JOB_ID:-local}" > "${CHECKPOINT_FILE}"
  exit 0
}

trap save_checkpoint_and_exit SIGTERM

echo "[SLURM] Starting mock distributed training on nodes=${SLURM_JOB_NODELIST:-c1,c2}"
echo "[SLURM] HF_HOME=${HF_HOME} | VLLM_CACHE_ROOT=${VLLM_CACHE_ROOT}"

for step in 1 2 3 4 5; do
  echo "[SLURM] rank=${SLURM_PROCID:-0} step=${step}/5 loss=$(awk "BEGIN {printf \"%.3f\", 2.5 - (${step} * 0.25)}")"
  sleep 2
done

printf "job_id=%s status=completed\n" "${SLURM_JOB_ID:-local}" > "${CHECKPOINT_FILE}"
echo "[SLURM] Training completed cleanly."
