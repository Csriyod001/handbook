#!/usr/bin/env bash
# ==============================================================================
# Install Cilium CNI + Hubble Relay/UI on Kind Cluster (`ai-platform-local`)
# Required when `enable_cilium_cni = true` (disable_default_cni = true) in M1.
# Usage:
#   bash labs/m1-foundations/infra/install-cilium.sh --dry-run
#   bash labs/m1-foundations/infra/install-cilium.sh [--cluster ai-platform-local] [--version 1.16.5]
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
CLUSTER_NAME="${CLUSTER_NAME:-ai-platform-local}"
CILIUM_VERSION="${CILIUM_VERSION:-1.16.5}"
KUBECONFIG_PATH="${KUBECONFIG:-}"
DRY_RUN=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --dry-run)
      DRY_RUN=true
      shift
      ;;
    --cluster)
      CLUSTER_NAME="$2"
      shift 2
      ;;
    --version)
      CILIUM_VERSION="$2"
      shift 2
      ;;
    --kubeconfig)
      KUBECONFIG_PATH="$2"
      shift 2
      ;;
    -h|--help)
      echo "Usage: $0 [--dry-run] [--cluster ai-platform-local] [--version 1.16.5] [--kubeconfig path]"
      exit 0
      ;;
    *)
      echo "[FAIL] Unknown argument: $1" >&2
      exit 1
      ;;
  esac
done

if [[ -z "${KUBECONFIG_PATH}" && -f "${SCRIPT_DIR}/ai-platform-local-config" ]]; then
  KUBECONFIG_PATH="${SCRIPT_DIR}/ai-platform-local-config"
fi

echo "================================================================================"
echo "  Cilium CNI + Hubble Relay/UI Installer (Cluster: ${CLUSTER_NAME}, v${CILIUM_VERSION})"
echo "================================================================================"

if [[ "${DRY_RUN}" == "true" ]]; then
  echo "[DRY-RUN] Plan for installing Cilium + Hubble on Kind cluster '${CLUSTER_NAME}':"
  echo "  1. helm repo add cilium https://helm.cilium.io/ && helm repo update"
  echo "  2. helm upgrade --install cilium cilium/cilium \\"
  echo "       --version ${CILIUM_VERSION} \\"
  echo "       --namespace kube-system \\"
  echo "       --set image.pullPolicy=IfNotPresent \\"
  echo "       --set ipam.mode=kubernetes \\"
  echo "       --set operator.replicas=1 \\"
  echo "       --set hubble.enabled=true \\"
  echo "       --set hubble.relay.enabled=true \\"
  echo "       --set hubble.ui.enabled=true"
  echo "  3. kubectl -n kube-system rollout status daemonset/cilium --timeout=180s"
  echo "  4. kubectl -n kube-system rollout status deployment/cilium-operator --timeout=180s"
  echo "  5. kubectl -n kube-system rollout status deployment/hubble-relay --timeout=180s"
  echo "  6. kubectl -n kube-system rollout status deployment/hubble-ui --timeout=180s"
  echo "  7. kubectl wait --for=condition=Ready node --all --timeout=180s"
  echo "  8. Hubble UI access: kubectl -n kube-system port-forward svc/hubble-ui 12000:80"
  echo "[DRY-RUN] Skipping live Helm/kubectl execution."
  exit 0
fi

for cmd in helm kubectl; do
  if ! command -v "${cmd}" >/dev/null 2>&1; then
    echo "[FAIL] '${cmd}' CLI is required for live Cilium installation." >&2
    exit 1
  fi
done

if [[ -n "${KUBECONFIG_PATH}" ]]; then
  export KUBECONFIG="${KUBECONFIG_PATH}"
fi

echo "[1/4] Adding Cilium Helm repository..."
helm repo add cilium https://helm.cilium.io/ >/dev/null 2>&1 || true
helm repo update >/dev/null

echo "[2/4] Installing Cilium ${CILIUM_VERSION} with Hubble Relay & UI into kube-system..."
helm upgrade --install cilium cilium/cilium \
  --version "${CILIUM_VERSION}" \
  --namespace kube-system \
  --set image.pullPolicy=IfNotPresent \
  --set ipam.mode=kubernetes \
  --set operator.replicas=1 \
  --set hubble.enabled=true \
  --set hubble.relay.enabled=true \
  --set hubble.ui.enabled=true

echo "[3/4] Waiting for Cilium & Hubble components to become ready..."
kubectl -n kube-system rollout status daemonset/cilium --timeout=180s
kubectl -n kube-system rollout status deployment/cilium-operator --timeout=180s
kubectl -n kube-system rollout status deployment/hubble-relay --timeout=180s
kubectl -n kube-system rollout status deployment/hubble-ui --timeout=180s

echo "[4/4] Verifying all Kind nodes in '${CLUSTER_NAME}' are Ready..."
kubectl wait --for=condition=Ready node --all --timeout=180s

echo "================================================================================"
echo "  [OK] Cilium CNI + Hubble Relay/UI installed on '${CLUSTER_NAME}'!"
echo "  Open Hubble UI: kubectl -n kube-system port-forward svc/hubble-ui 12000:80"
echo "================================================================================"
