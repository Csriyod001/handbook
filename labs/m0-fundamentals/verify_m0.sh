#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
VERIFY_MODE="${VERIFY_MODE:-static}"

echo "================================================================================"
echo "  Module 0 Verification (VERIFY_MODE=${VERIFY_MODE})"
echo "================================================================================"

# 1. Verify required files exist
REQUIRED_FILES=(
  "labs/m0-fundamentals/README.md"
  "labs/m0-fundamentals/01-linux-container-signals/app.py"
  "labs/m0-fundamentals/01-linux-container-signals/Dockerfile.shell-form"
  "labs/m0-fundamentals/01-linux-container-signals/Dockerfile.exec-form"
  "labs/m0-fundamentals/01-linux-container-signals/oom_trigger.py"
  "labs/m0-fundamentals/02-networking-sse-dns/sse_vs_rest_server.py"
  "labs/m0-fundamentals/02-networking-sse-dns/test_sse_vs_rest.py"
  "labs/m0-fundamentals/03-k8s-core-qos-rbac/01-raw-deployment-service.yaml"
  "labs/m0-fundamentals/03-k8s-core-qos-rbac/02-oom-and-throttle-demo.yaml"
  "labs/m0-fundamentals/03-k8s-core-qos-rbac/03-rbac-least-privilege.yaml"
  "labs/m0-fundamentals/04-transformer-kv-precision/kv_cache_and_precision_lab.py"
  "labs/m0-fundamentals/04-transformer-kv-precision/test_kv_cache_and_precision_lab.py"
  "labs/m0-fundamentals/05-iac-state-drift/versions.tf"
  "labs/m0-fundamentals/05-iac-state-drift/variables.tf"
  "labs/m0-fundamentals/05-iac-state-drift/main.tf"
  "labs/m0-fundamentals/05-iac-state-drift/outputs.tf"
)

for rel in "${REQUIRED_FILES[@]}"; do
  if [ ! -f "${REPO_ROOT}/${rel}" ]; then
    echo "[FAIL] Missing required file: ${rel}"
    exit 1
  fi
done
echo "[OK] All ${#REQUIRED_FILES[@]} Module 0 lab files present."

# 2. Python syntax checks
python3 -m py_compile \
  "${SCRIPT_DIR}/01-linux-container-signals/app.py" \
  "${SCRIPT_DIR}/01-linux-container-signals/oom_trigger.py" \
  "${SCRIPT_DIR}/02-networking-sse-dns/sse_vs_rest_server.py" \
  "${SCRIPT_DIR}/02-networking-sse-dns/test_sse_vs_rest.py" \
  "${SCRIPT_DIR}/04-transformer-kv-precision/kv_cache_and_precision_lab.py" \
  "${SCRIPT_DIR}/04-transformer-kv-precision/test_kv_cache_and_precision_lab.py"
echo "[OK] Python syntax check passed."

# 3. Run dry-run and unit tests (stdlib only)
python3 "${SCRIPT_DIR}/01-linux-container-signals/oom_trigger.py" --dry-run >/dev/null
python3 -m unittest "${SCRIPT_DIR}/02-networking-sse-dns/test_sse_vs_rest.py" -v
python3 -m unittest "${SCRIPT_DIR}/04-transformer-kv-precision/test_kv_cache_and_precision_lab.py" -v
python3 "${SCRIPT_DIR}/04-transformer-kv-precision/kv_cache_and_precision_lab.py" >/dev/null
echo "[OK] Module 0 Python unit tests & Transformer/Precision simulation passed."

# 4. Validate Dockerfiles, K8s YAML manifests, and OpenTofu HCL statically
grep -q 'ENTRYPOINT \["python3"' "${SCRIPT_DIR}/01-linux-container-signals/Dockerfile.exec-form"
grep -q 'USER 10001' "${SCRIPT_DIR}/01-linux-container-signals/Dockerfile.exec-form"
grep -q 'CMD python3' "${SCRIPT_DIR}/01-linux-container-signals/Dockerfile.shell-form"
grep -q 'resource "local_file" "platform_config"' "${SCRIPT_DIR}/05-iac-state-drift/main.tf"

python3 - "${SCRIPT_DIR}/03-k8s-core-qos-rbac" <<'PYEOF'
import pathlib, sys
yaml_dir = pathlib.Path(sys.argv[1])
try:
    import yaml  # type: ignore
    has_yaml = True
except ImportError:
    has_yaml = False

for path in sorted(yaml_dir.glob("*.yaml")):
    text = path.read_text(encoding="utf-8")
    assert "apiVersion:" in text and "kind:" in text and "metadata:" in text, f"Invalid K8s manifest: {path}"
    if has_yaml:
        docs = list(yaml.safe_load_all(text))
        assert len(docs) >= 1 and all(isinstance(d, dict) for d in docs), f"Empty/invalid YAML in {path}"
print("[OK] K8s YAML manifests validated (PyYAML=" + str(has_yaml) + ").")
PYEOF

if [ "${VERIFY_MODE}" = "cluster" ]; then
  if command -v kubectl >/dev/null 2>&1 && kubectl cluster-info >/dev/null 2>&1; then
    kubectl apply --dry-run=client --validate=false -f "${SCRIPT_DIR}/03-k8s-core-qos-rbac/" >/dev/null
    echo "[OK] kubectl client dry-run passed on 03-k8s-core-qos-rbac/."
  else
    echo "[SKIP] kubectl not installed or cluster unreachable; skipping client dry-run."
  fi

  if command -v tofu >/dev/null 2>&1; then
    tofu -chdir="${SCRIPT_DIR}/05-iac-state-drift" fmt -check
    echo "[OK] tofu fmt -check passed on 05-iac-state-drift/."
  else
    echo "[SKIP] tofu not installed; skipping OpenTofu fmt check."
  fi
fi

echo "================================================================================"
echo "  [SUCCESS] Module 0 Core Fundamentals verification passed (${VERIFY_MODE})!"
echo "================================================================================"
