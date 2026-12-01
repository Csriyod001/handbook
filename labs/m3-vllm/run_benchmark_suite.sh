#!/usr/bin/env bash
# ==============================================================================
# Module 3 (M3): vLLM V1 Serving Benchmark Suite & Unit Economics Calculator
# Supports:
#   --simulate : Deterministic benchmark evaluation & Unit Economics calculation
#   --live     : Runs `vllm bench serve` against a live server on http://localhost:8000
# ==============================================================================
set -euo pipefail

MODE="simulate"
SERVER_URL="http://localhost:8000"
METRICS_URL=""
API_KEY="${OPENAI_API_KEY:-}"
MODEL="${MODEL:-Qwen/Qwen2.5-7B-Instruct-AWQ}"
BACKEND="${BACKEND:-vllm}"
GPU_HOURLY_COST="${GPU_HOURLY_COST:-0.85}"
MANAGED_API_COST_PER_1M="${MANAGED_API_COST_PER_1M:-0.60}"
UTILIZATION_RATIO="${UTILIZATION_RATIO:-0.50}"

while [[ $# -gt 0 ]]; do
  case "$1" in
    --simulate)
      MODE="simulate"
      shift
      ;;
    --live)
      MODE="live"
      shift
      ;;
    --url)
      SERVER_URL="$2"
      shift 2
      ;;
    --metrics-url)
      METRICS_URL="$2"
      shift 2
      ;;
    --api-key)
      API_KEY="$2"
      shift 2
      ;;
    --model)
      MODEL="$2"
      shift 2
      ;;
    --backend)
      BACKEND="$2"
      shift 2
      ;;
    *)
      echo "Unknown argument: $1" >&2
      echo "Usage: $0 [--simulate | --live] [--url http://localhost:8000] [--metrics-url http://localhost:8000] [--api-key KEY] [--model MODEL_NAME] [--backend vllm|openai-chat]" >&2
      exit 1
      ;;
  esac
done

METRICS_URL="${METRICS_URL:-${SERVER_URL}}"

echo "================================================================================"
echo " vLLM V1 Serving Benchmark Suite & Unit Economics Calculator"
echo " Shared System Prompt Prefix: 2048 tokens | Suffix: 128 tokens | Output: 256 tokens"
echo "================================================================================"

if [[ "${MODE}" == "live" ]]; then
  if ! command -v vllm >/dev/null 2>&1; then
    echo "[FAIL] --live mode requires 'vllm' CLI installed in the active environment." >&2
    exit 1
  fi
  if [[ -n "${API_KEY}" ]]; then
    export OPENAI_API_KEY="${API_KEY}"
  fi
  echo "[LIVE BENCHMARK] Target Server: ${SERVER_URL} | Metrics: ${METRICS_URL} | Backend: ${BACKEND} | Model: ${MODEL}"
  echo "[INFO] Ensure --model matches the served model name on ${SERVER_URL}."
  for conc in 1 8 16 32; do
    num_prompts=$((conc * 4))
    if (( num_prompts < 20 )); then
      num_prompts=20
    fi
    echo "--------------------------------------------------------------------------------"
    echo "[LIVE BENCHMARK] Running concurrency=${conc} (num-prompts=${num_prompts})..."
    vllm bench serve \
      --backend "${BACKEND}" \
      --base-url "${SERVER_URL}" \
      --model "${MODEL}" \
      --dataset-name prefix_repetition \
      --prefix-repetition-prefix-len 2048 \
      --prefix-repetition-suffix-len 128 \
      --prefix-repetition-num-prefixes 1 \
      --prefix-repetition-output-len 256 \
      --num-prompts "${num_prompts}" \
      --max-concurrency "${conc}" \
      --percentile-metrics ttft,itl,e2el
  done

  echo "--------------------------------------------------------------------------------"
  echo "[LIVE METRICS] Scraping Prometheus V1 metrics from ${METRICS_URL}/metrics ..."
  METRICS_PAYLOAD="$(curl -s "${METRICS_URL}/metrics" || true)"
  echo "${METRICS_PAYLOAD}" | grep -E "vllm:(kv_cache_usage_perc|num_requests_waiting|prefix_cache_hits_total|prefix_cache_queries_total|num_preemptions_total|inter_token_latency_seconds|time_per_output_token_seconds)" || true
  METRICS_PAYLOAD="${METRICS_PAYLOAD}" python3 - <<'PYEOF'
import os, re
raw = os.environ.get("METRICS_PAYLOAD", "")
def sum_metric(name):
    total = 0.0
    for line in raw.splitlines():
        if line.startswith(name) and not line.startswith("#"):
            parts = line.strip().split()
            if parts:
                try:
                    total += float(parts[-1])
                except ValueError:
                    pass
    return total
hits = sum_metric("vllm:prefix_cache_hits_total")
queries = sum_metric("vllm:prefix_cache_queries_total")
if queries > 0:
    print(f"[LIVE APC SUMMARY] hits={hits:.0f} tokens | queries={queries:.0f} tokens | Hit Rate = {(hits / queries) * 100.0:.1f}%")
else:
    print("[LIVE APC SUMMARY] prefix_cache_queries_total=0 (no prefix cache queries recorded yet)")
PYEOF
  exit 0
fi

echo "[SIMULATE MODE] Modeled L4 GPU projections anchored to 300 GB/s GDDR6 bandwidth & 22.50 GiB ECC-usable VRAM."
echo "[SIMULATE MODE] Real Cloud GPU numbers vary slightly by kernel & PCIe; run --live on L4 VM to measure."
GPU_HOURLY_COST="${GPU_HOURLY_COST}" \
MANAGED_API_COST_PER_1M="${MANAGED_API_COST_PER_1M}" \
UTILIZATION_RATIO="${UTILIZATION_RATIO}" \
python3 - <<'PYEOF'
import os

gpu_hourly_cost = float(os.environ["GPU_HOURLY_COST"])
ha_hourly_cost = gpu_hourly_cost * 2.0
api_cost_1m = float(os.environ["MANAGED_API_COST_PER_1M"])
util = float(os.environ["UTILIZATION_RATIO"])

# Anchored to NVIDIA L4 300 GB/s GDDR6 memory bandwidth & pure-binary 22.50 GiB ECC-usable VRAM:
# - Config A/B (BF16 14.19 GiB / 15.24 GB weights, KV pool 3.135 GiB = 58,700 tok):
#   min decode floor = 15.24 GB / 300 GB/s = 50.8 ms/tok -> C=1 ITL 55.5 ms (17.8 tok/s);
#   C=32 No-APC needs 32 * 2432 = 77,824 tok > 58,700 -> 100.0% KV saturation & preemption thrashing.
# - Config C (AWQ real untied 5.22 GiB / 5.60 GB weights, KV pool 13.82 GiB = 258,773 tok = 4.41x):
#   min decode floor = 5.60 GB / 300 GB/s = 18.67 ms/tok -> C=1 ITL 22.0 ms (44.5 tok/s);
#   C=32 throughput = 1,450.0 eff/blended tok/s (~1,320 decode output + ~130 uncached suffix prefill,
#   within 1,551 tok/s cascade-KV roof at p95 ITL = 23.8 ms).
# - Config D (FP8 weights ~8.11 GiB + FP8 KV 28 KiB/tok, floor ~27.0 ms): C=32 ITL 29.2 ms, 1,040.0 tok/s.
rows = [
    ("A: BF16-NoAPC",   1,  310.0, 55.5,   17.8,   4.1,  0.0, " (FAIL ITL >30ms)"),
    ("A: BF16-NoAPC",   8,  980.0, 60.0,  130.0,  33.1,  0.0, ""),
    ("A: BF16-NoAPC",  16, 2450.0, 68.5,  225.0,  66.3,  0.0, ""),
    ("A: BF16-NoAPC",  32, 6120.0, 96.0,  315.0, 100.0,  0.0, " (SLA BREACH: Preemption!)"),
    ("SEP", 0, 0, 0, 0, 0, 0, ""),
    ("B: BF16+APC",    16,  520.0, 61.0,  252.0,  14.0, 88.5, ""),
    ("B: BF16+APC",    32, 1420.0, 65.5,  475.0,  24.4, 89.1, ""),
    ("SEP", 0, 0, 0, 0, 0, 0, ""),
    ("C: AWQ+APC+Tune", 1,  195.0, 22.0,   44.5,   0.9, 89.4, ""),
    ("C: AWQ+APC+Tune", 8,  280.0, 22.8,  342.0,   2.0, 88.2, ""),
    ("C: AWQ+APC+Tune",16,  390.0, 24.0,  650.0,   3.2, 88.9, ""),
    ("C: AWQ+APC+Tune",32,  640.0, 23.8, 1450.0,   5.5, 89.4, " (PASS SLA; ~1320 dec + ~130 pref eff)"),
    ("SEP", 0, 0, 0, 0, 0, 0, ""),
    ("D: FP8+FP8KV",   32,  680.0, 29.2, 1040.0,   3.3, 89.4, " (Ada FP8 + 2x KV Capacity)"),
]

print(f"Config          | Conc | TTFT p95 (ms) | ITL p95 (ms) | Throughput (tok/s) | KV Usage | Prefix Hit % | Cost/1M (${gpu_hourly_cost:.2f}/h @ {util * 100:.0f}% util)")
print("-" * 144)

for cfg, conc, ttft, itl, tput, kv, hit, note in rows:
    if cfg == "SEP":
        print("-" * 144)
        continue
    # Cost per 1M tokens at utilization `util`:
    # tokens_per_hour = tput * 3600 * util
    # cost_1m = gpu_hourly_cost / (tokens_per_hour / 1_000_000)
    cost_1m = (gpu_hourly_cost * 1_000_000) / (tput * 3600.0 * util)
    print(f"{cfg:<15} | {conc:>4} | {ttft:>13.1f} | {itl:>12.1f} | {tput:>18.1f} | {kv:>7.1f}% | {hit:>11.1f}% | ${cost_1m:.2f}{note}")

print("=" * 96)
be_a = (gpu_hourly_cost * 1_000_000) / (225.0 * 3600.0 * api_cost_1m) * 100.0
be_b = (gpu_hourly_cost * 1_000_000) / (475.0 * 3600.0 * api_cost_1m) * 100.0
be_d = (gpu_hourly_cost * 1_000_000) / (1040.0 * 3600.0 * api_cost_1m) * 100.0
be_c_1x = (gpu_hourly_cost * 1_000_000) / (1450.0 * 3600.0 * api_cost_1m) * 100.0
be_c_2x = (ha_hourly_cost * 1_000_000) / (1450.0 * 3600.0 * api_cost_1m) * 100.0
cost_c_50 = (gpu_hourly_cost * 1_000_000) / (1450.0 * 3600.0 * 0.50)
savings_c_50 = (1.0 - cost_c_50 / api_cost_1m) * 100.0
cost_ha_50 = (ha_hourly_cost * 1_000_000) / (1450.0 * 3600.0 * 0.50)
cost_ha_80 = (ha_hourly_cost * 1_000_000) / (1450.0 * 3600.0 * 0.80)
savings_ha_80 = (1.0 - cost_ha_80 / api_cost_1m) * 100.0

print(f"Break-even Utilization vs Managed API (${api_cost_1m:.2f} / 1M tokens):")
print(f"  - Config A (225 tok/s @ C=16, 1x L4):          {be_a:.1f}% utilization required (non-viable)")
print(f"  - Config B (475 tok/s @ C=32, 1x L4):          {be_b:.1f}% utilization required")
print(f"  - Config D (1040 tok/s @ C=32, 1x L4):         {be_d:.1f}% utilization required")
print(f"  - Config C (1450 eff tok/s, 1x L4 ${gpu_hourly_cost:.2f}/hr):   {be_c_1x:.1f}% utilization required (@ 50% util = ${cost_c_50:.3f} ~ ${cost_c_50:.2f}/1M, -{savings_c_50:.1f}%)")
print(f"  - Config C (1450 eff tok/s, 2x L4 HA ${ha_hourly_cost:.2f}/hr): {be_c_2x:.1f}% utilization required (@ 50% util = ${cost_ha_50:.2f}/1M; @ 80% util = ${cost_ha_80:.2f}/1M, -{savings_ha_80:.1f}%)")
print("  Note: Add +15-25% Platform TCO (K8s control plane, egress, observability); 2026 serverless 7B APIs")
print("        range $0.05-$0.20/1M, making self-hosted L4 primarily a PDPA/sovereignty + sustained-volume win.")
PYEOF
