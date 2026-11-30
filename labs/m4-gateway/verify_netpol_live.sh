#!/usr/bin/env bash
# ==============================================================================
# Live Zero-Trust NetworkPolicy Verification (`labs/m4-gateway/verify_netpol_live.sh`)
# Verifies on a Cilium-enabled cluster (`ai-platform-local`) that:
#   1. Unauthorized pods in `ai-platform` are BLOCKED from hitting `vllm-primary-svc:8000`
#   2. `litellm-gateway` (`app=litellm-gateway`) IS ALLOWED to reach `vllm-primary-svc:8000/health`
# Usage:
#   bash labs/m4-gateway/verify_netpol_live.sh --dry-run
#   bash labs/m4-gateway/verify_netpol_live.sh [--namespace ai-platform]
# ==============================================================================
set -euo pipefail

NAMESPACE="${K8S_NAMESPACE:-ai-platform}"
PROBE_IMAGE="${PROBE_IMAGE:-curlimages/curl:8.11.1}"
DRY_RUN=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)
      DRY_RUN=true
      shift
      ;;
    --namespace)
      NAMESPACE="$2"
      shift 2
      ;;
    -h|--help)
      echo "Usage: $0 [--dry-run] [--namespace ai-platform]"
      exit 0
      ;;
    *)
      echo "[FAIL] Unknown argument: $1" >&2
      exit 1
      ;;
  esac
done

TARGET_URL="http://vllm-primary-svc.${NAMESPACE}.svc.cluster.local:8000/health"

echo "================================================================================"
echo "  M4 Live Zero-Trust NetworkPolicy Verification (Namespace: ${NAMESPACE})"
echo "================================================================================"

if [[ "${DRY_RUN}" == "true" ]]; then
  echo "[DRY-RUN] Verification Plan:"
  echo "  1. Check Cilium CNI DaemonSet in 'kube-system' & NetworkPolicy 'vllm-serving-only-via-gateway-and-monitoring' in '${NAMESPACE}'"
  echo "  2. Negative Test: Launch non-root pod (app=unauthorized-probe, image=${PROBE_IMAGE}, UID=10001)"
  echo "     -> curl --connect-timeout 3 --max-time 5 -fsS ${TARGET_URL}"
  echo "     -> MUST FAIL / TIMEOUT (blocked by Cilium NetworkPolicy)"
  echo "  3. Positive Test: Probe from 'app=litellm-gateway' pod in '${NAMESPACE}'"
  echo "     -> curl --connect-timeout 3 --max-time 5 -fsS ${TARGET_URL}"
  echo "     -> MUST SUCCEED (HTTP 200)"
  echo "  4. Optional Hubble inspection: hubble observe --namespace ${NAMESPACE} --verdict DROPPED"
  echo "[DRY-RUN] Skipping live kubectl execution."
  exit 0
fi

if ! command -v kubectl >/dev/null 2>&1; then
  echo "[FAIL] 'kubectl' CLI is required for live NetworkPolicy verification." >&2
  exit 1
fi

if ! kubectl cluster-info --request-timeout=5s >/dev/null 2>&1; then
  echo "[FAIL] Kubernetes cluster is not reachable." >&2
  exit 1
fi

if ! kubectl -n kube-system get daemonset cilium >/dev/null 2>&1; then
  echo "[FAIL] Cilium DaemonSet not found in kube-system. Run labs/m1-foundations/infra/install-cilium.sh first." >&2
  exit 1
fi

if ! kubectl -n "${NAMESPACE}" get networkpolicy vllm-serving-only-via-gateway-and-monitoring >/dev/null 2>&1; then
  echo "[FAIL] NetworkPolicy 'vllm-serving-only-via-gateway-and-monitoring' not found in '${NAMESPACE}'." >&2
  exit 1
fi

UNAUTH_POD="netpol-unauth-probe"
GW_PROBE_POD="netpol-gateway-probe"

cleanup() {
  kubectl -n "${NAMESPACE}" delete pod "${UNAUTH_POD}" "${GW_PROBE_POD}" --ignore-not-found --wait=false >/dev/null 2>&1 || true
}
trap cleanup EXIT

OVERRIDES_JSON='{"spec":{"securityContext":{"runAsNonRoot":true,"runAsUser":10001},"containers":[{"name":"probe","image":"'"${PROBE_IMAGE}"'","securityContext":{"readOnlyRootFilesystem":true,"allowPrivilegeEscalation":false},"command":["curl","--connect-timeout","3","--max-time","5","-fsS","'"${TARGET_URL}"'"]}]}}'

echo "[1/2] Negative Test: Verifying unauthorized pod is BLOCKED from ${TARGET_URL}..."
if kubectl -n "${NAMESPACE}" run "${UNAUTH_POD}" \
  --rm -i --restart=Never \
  --image="${PROBE_IMAGE}" \
  --labels="app=unauthorized-probe" \
  --overrides="${OVERRIDES_JSON}" >/dev/null 2>&1; then
  echo "[FAIL] Unauthorized pod reached vllm-primary-svc:8000! NetworkPolicy is NOT enforced." >&2
  exit 1
fi
echo "  [PASS] Unauthorized pod was blocked by Cilium NetworkPolicy."

echo "[2/2] Positive Test: Verifying 'app=litellm-gateway' CAN reach ${TARGET_URL}..."
EXISTING_GW_POD=$(kubectl -n "${NAMESPACE}" get pods -l app=litellm-gateway -o jsonpath='{.items[0].metadata.name}' 2>/dev/null || true)
if [[ -n "${EXISTING_GW_POD}" ]]; then
  kubectl -n "${NAMESPACE}" exec "${EXISTING_GW_POD}" -- python3 -c "import urllib.request; print(urllib.request.urlopen('${TARGET_URL}', timeout=5).status)" >/dev/null
else
  kubectl -n "${NAMESPACE}" run "${GW_PROBE_POD}" \
    --rm -i --restart=Never \
    --image="${PROBE_IMAGE}" \
    --labels="app=litellm-gateway" \
    --overrides="${OVERRIDES_JSON}" >/dev/null
fi
echo "  [PASS] Authorized litellm-gateway reached vllm-primary-svc:8000."

echo "================================================================================"
echo "  [SUCCESS] Zero-Trust Cilium NetworkPolicy Enforcement Verified!"
echo "  Tip: Inspect dropped packets with 'hubble observe --namespace ${NAMESPACE} --verdict DROPPED'"
echo "================================================================================"
