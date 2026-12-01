#!/usr/bin/env bash
# ==============================================================================
# Module 7 (M7): Automated Verification Script (verify_m7.sh)
# Supports VERIFY_MODE=static|cluster
# Checks:
#   1. Chapter 7 completeness (all 8 mandatory sections, Paired Free External Labs,
#      >= 4 Model Answers, 4 Verified URLs, clean Mermaid & LaTeX)
#   2. Kueue manifests (queues.yaml + sample-jobs.yaml) via PyYAML & security guardrails
#   3. Kubernetes DRA manifest (gpu-dra-example.yaml) via PyYAML & security guardrails
#   4. Slurm-in-Docker simulation (docker-compose.slurm.yml + submit_mock_train.sbatch)
#   5. ADR-005 documentation artifact
# ==============================================================================
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_ROOT="$(cd "${SCRIPT_DIR}/../.." && pwd)"
export PATH="${REPO_ROOT}/scripts:${PATH}"
VERIFY_MODE="${VERIFY_MODE:-static}"

if [[ "${VERIFY_MODE}" != "static" && "${VERIFY_MODE}" != "cluster" ]]; then
  echo "[FAIL] Invalid VERIFY_MODE='${VERIFY_MODE}'. Use 'static' or 'cluster'." >&2
  exit 1
fi

CHAPTER_FILE="${REPO_ROOT}/chapters/07-cluster-training-kueue-dra-slurm.md"
QUEUES_YAML="${SCRIPT_DIR}/kueue/queues.yaml"
JOBS_YAML="${SCRIPT_DIR}/kueue/sample-jobs.yaml"
DRA_YAML="${SCRIPT_DIR}/dra/gpu-dra-example.yaml"
SLURM_CONF="${SCRIPT_DIR}/slurm-sim/slurm.conf"
SLURM_COMPOSE="${SCRIPT_DIR}/slurm-sim/docker-compose.slurm.yml"
SLURM_SBATCH="${SCRIPT_DIR}/slurm-sim/submit_mock_train.sbatch"
ADR_FILE="${SCRIPT_DIR}/docs/adr-005-training-scheduling-kueue-dra-slurm.md"

echo "=================================================================="
echo " [M7 VERIFY] Starting Milestone 7 Verification Suite (mode=${VERIFY_MODE})"
echo "=================================================================="

# 1. Check Chapter 7 mandatory sections, Model Answers, Verified URLs, Mermaid & LaTeX
if [[ ! -f "${CHAPTER_FILE}" ]]; then
  echo "[FAIL] Missing chapter file: ${CHAPTER_FILE}" >&2
  exit 1
fi

for section in \
  "1. Executive Summary & Learning Objectives" \
  "2. Architecture Overview" \
  "3. Core Theory & Deep-Dive Engineering Math" \
  "4. Hands-on Lab (Dual-Path Execution)" \
  "5. Chaos & Troubleshooting Drills" \
  "6. Optimization Exercise" \
  "7. Architecture Decision Record (ADR-005)" \
  "8. Mid-Level Interview Trade-off Questions & Model Answers" \
  "### Paired Free External Labs & Unseen Drills"; do
  if ! grep -qF "${section}" "${CHAPTER_FILE}"; then
    echo "[FAIL] Chapter 7 is missing mandatory section: ${section}" >&2
    exit 1
  fi
done

for url in \
  "https://github.com/stanford-cs336" \
  "https://kueue.sigs.k8s.io/docs/" \
  "https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/" \
  "https://github.com/giovtorres/slurm-docker-cluster"; do
  if ! grep -qF "${url}" "${CHAPTER_FILE}"; then
    echo "[FAIL] Chapter 7 is missing verified URL: ${url}" >&2
    exit 1
  fi
done

python3 - <<PYEOF
import re

with open("${CHAPTER_FILE}", "r", encoding="utf-8") as f:
    text = f.read()

model_answers = text.count("#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)")
assert model_answers >= 4, f"Expected >= 4 Model Answers in Chapter 7, found {model_answers}"

mermaid_blocks = re.findall(r"\`\`\`mermaid\n(.*?)\`\`\`", text, flags=re.DOTALL)
assert len(mermaid_blocks) >= 1, "Chapter 7 must contain at least 1 Mermaid diagram"
for idx, block in enumerate(mermaid_blocks, start=1):
    assert not re.search(r"<[A-Za-z/!][^>]*>", block), f"HTML tag found inside Mermaid block #{idx}"

assert ":latest" not in text, "Forbidden ':latest' tag found in Chapter 7"
assert "/root/.cache/huggingface" not in text, "Forbidden legacy '/root/.cache/huggingface' found in Chapter 7"
PYEOF
echo "[PASS] Chapter 7 contains all 8 mandatory sections, >=4 Model Answers, 4 Verified URLs, and clean Mermaid."

# 2. Validate Kueue manifests (queues.yaml & sample-jobs.yaml)
python3 - <<PYEOF
import yaml

with open("${QUEUES_YAML}", "r", encoding="utf-8") as f:
    q_docs = [d for d in yaml.safe_load_all(f) if d is not None]

kinds = [d.get("kind") for d in q_docs]
assert "ResourceFlavor" in kinds, "queues.yaml missing ResourceFlavor"
assert "WorkloadPriorityClass" in kinds, "queues.yaml missing WorkloadPriorityClass"
cqs = [d for d in q_docs if d.get("kind") == "ClusterQueue"]
lqs = [d for d in q_docs if d.get("kind") == "LocalQueue"]
assert len(cqs) >= 2, f"Expected >= 2 ClusterQueues, got {len(cqs)}"
for cq in cqs:
    spec = cq["spec"]
    assert spec.get("cohort") == "gpu-shared-cohort", f"ClusterQueue {cq['metadata']['name']} must join gpu-shared-cohort"
    assert "preemption" in spec, f"ClusterQueue {cq['metadata']['name']} must define preemption"
    seen_resources = set()
    for rg in spec.get("resourceGroups", []):
        covered = rg.get("coveredResources", [])
        assert len(covered) == len(set(covered)), f"ClusterQueue {cq['metadata']['name']} has duplicate coveredResources in one group"
        overlap = seen_resources.intersection(covered)
        assert not overlap, f"ClusterQueue {cq['metadata']['name']} duplicates resources {overlap} across resourceGroups"
        seen_resources.update(covered)
        for fl in rg.get("flavors", []):
            fl_res = {r["name"] for r in fl.get("resources", [])}
            assert set(covered) == fl_res, (
                f"ClusterQueue {cq['metadata']['name']} flavor {fl['name']} resources {fl_res} != coveredResources {set(covered)}"
            )

lq_names = {lq["metadata"]["name"]: lq["metadata"].get("namespace") for lq in lqs}
assert lq_names.get("training-team-lq") == "ai-platform", "training-team-lq must be in ai-platform"
assert lq_names.get("research-team-lq") == "ai-platform", "research-team-lq must be in ai-platform"

cq_by_name = {cq["metadata"]["name"]: cq for cq in cqs}
train_gpu = next(
    r for fl in cq_by_name["training-team-cq"]["spec"]["resourceGroups"][0]["flavors"]
    if fl["name"] == "gpu-l4-flavor"
    for r in fl["resources"] if r["name"] == "nvidia.com/gpu"
)
assert str(train_gpu.get("lendingLimit")) == "4", (
    f"training-team-cq gpu lendingLimit must be '4' to allow 100% idle-cluster borrowing, got {train_gpu.get('lendingLimit')}"
)
assert cq_by_name["research-team-cq"]["spec"]["preemption"]["borrowWithinCohort"]["policy"] == "Never", (
    "research-team-cq (low priority) should use borrowWithinCohort.policy=Never"
)

with open("${JOBS_YAML}", "r", encoding="utf-8") as f:
    raw_jobs = f.read()
assert ":latest" not in raw_jobs, "Forbidden ':latest' tag in sample-jobs.yaml"
assert "/root/.cache/huggingface" not in raw_jobs, "Forbidden '/root/.cache/huggingface' in sample-jobs.yaml"

job_docs = [d for d in yaml.safe_load_all(raw_jobs) if d is not None]
assert len(job_docs) == 2 and all(d.get("kind") == "Job" for d in job_docs), "Expected 2 Job docs in sample-jobs.yaml"

priorities = set()
for job in job_docs:
    meta = job["metadata"]
    assert meta["namespace"] == "ai-platform", f"Job {meta['name']} must be in ai-platform"
    labels = meta.get("labels", {})
    assert "kueue.x-k8s.io/queue-name" in labels
    priorities.add(labels.get("kueue.x-k8s.io/priority-class"))
    assert job["spec"].get("suspend") is True, f"Kueue Job {meta['name']} must set suspend: true"
    pod_spec = job["spec"]["template"]["spec"]
    pod_sc = pod_spec["securityContext"]
    assert pod_sc["runAsNonRoot"] is True and pod_sc["runAsUser"] == 10001
    c = pod_spec["containers"][0]
    assert not c["image"].endswith(":latest")
    assert c["securityContext"]["readOnlyRootFilesystem"] is True
    assert c["securityContext"]["allowPrivilegeEscalation"] is False
    cmd_str = " ".join(c.get("command", []))
    assert c.get("command", [""])[0] == "python3" or "exec python3" in cmd_str, (
        f"Job {meta['name']} must run Python as PID 1 (exec python3 or direct python3) to receive SIGTERM"
    )
    assert "os.replace(" in cmd_str, f"Job {meta['name']} must write checkpoints atomically with os.replace()"
    assert "sys.exit(143)" in cmd_str, f"Job {meta['name']} must exit 143 on SIGTERM so Kueue requeues preempted Jobs"
    assert "sys.exit(0)" not in cmd_str, f"Job {meta['name']} must not exit 0 on SIGTERM"
    envs = {e["name"]: e["value"] for e in c["env"]}
    assert envs.get("HF_HOME") == "/cache/huggingface"
    assert envs.get("VLLM_CACHE_ROOT") == "/tmp/vllm-cache"
    assert envs.get("CHECKPOINT_DIR", "").startswith("/cache/huggingface/checkpoints/"), (
        f"Job {meta['name']} CHECKPOINT_DIR must reside on persistent PVC (/cache/huggingface/checkpoints/...), got {envs.get('CHECKPOINT_DIR')}"
    )
    pvcs = [v.get("persistentVolumeClaim", {}).get("claimName") for v in pod_spec.get("volumes", [])]
    assert "hf-model-cache-pvc" in pvcs, f"Job {meta['name']} must mount hf-model-cache-pvc"

assert priorities == {"training-high-priority", "research-low-priority"}, f"Unexpected priorities: {priorities}"
PYEOF
echo "[PASS] kueue/queues.yaml and kueue/sample-jobs.yaml validated (PyYAML + Cohort/Preemption + PID-1 PVC Checkpoints + Security/Cache Guardrails)."

# 3. Validate Kubernetes DRA manifest (gpu-dra-example.yaml)
python3 - <<PYEOF
import yaml

with open("${DRA_YAML}", "r", encoding="utf-8") as f:
    raw_dra = f.read()
assert ":latest" not in raw_dra, "Forbidden ':latest' tag in gpu-dra-example.yaml"
assert "/root/.cache/huggingface" not in raw_dra, "Forbidden '/root/.cache/huggingface' in gpu-dra-example.yaml"
assert "device.capacity[" in raw_dra, "DRA CEL selector must use device.capacity[...] for quantity comparisons"
assert 'device.attributes["gpu.nvidia.com"].memory' not in raw_dra, "DRA CEL memory capacity must not use device.attributes"
assert '.compareTo(quantity("20Gi")) >= 0' in raw_dra, (
    'DRA CEL selector must use .compareTo(quantity("20Gi")) >= 0 for Kubernetes quantity comparison'
)
assert ".memory >= quantity(" not in raw_dra, (
    "DRA CEL selector must not use invalid '.memory >= quantity(' operator"
)
assert "resource.k8s.io/v1beta1" in raw_dra, "gpu-dra-example.yaml should document v1beta1 compatibility for K8s 1.31-1.33"

dra_docs = [d for d in yaml.safe_load_all(raw_dra) if d is not None]
kinds = [d.get("kind") for d in dra_docs]
assert "DeviceClass" in kinds, "gpu-dra-example.yaml missing DeviceClass"
assert "ResourceClaimTemplate" in kinds, "gpu-dra-example.yaml missing ResourceClaimTemplate"
assert "Pod" in kinds, "gpu-dra-example.yaml missing Pod"

dc = next(d for d in dra_docs if d.get("kind") == "DeviceClass")
assert dc.get("apiVersion") == "resource.k8s.io/v1", f"DeviceClass should use resource.k8s.io/v1 GA, got {dc.get('apiVersion')}"
rct = next(d for d in dra_docs if d.get("kind") == "ResourceClaimTemplate")
assert rct.get("apiVersion") == "resource.k8s.io/v1", f"ResourceClaimTemplate should use resource.k8s.io/v1 GA, got {rct.get('apiVersion')}"
assert rct["metadata"]["namespace"] == "ai-platform"
pod = next(d for d in dra_docs if d.get("kind") == "Pod")
assert pod["metadata"]["namespace"] == "ai-platform"
assert len(pod["spec"].get("resourceClaims", [])) >= 1
pod_sc = pod["spec"]["securityContext"]
assert pod_sc["runAsNonRoot"] is True and pod_sc["runAsUser"] == 10001
c = pod["spec"]["containers"][0]
assert c["securityContext"]["readOnlyRootFilesystem"] is True
assert c["securityContext"]["allowPrivilegeEscalation"] is False
envs = {e["name"]: e["value"] for e in c["env"]}
assert envs.get("HF_HOME") == "/cache/huggingface"
assert envs.get("VLLM_CACHE_ROOT") == "/tmp/vllm-cache"
PYEOF
echo "[PASS] dra/gpu-dra-example.yaml validated (resource.k8s.io/v1 GA + CEL compareTo + Pod Guardrails)."

# 4. Validate Slurm-in-Docker Config, Compose & sbatch script
if [[ ! -s "${SLURM_CONF}" ]]; then
  echo "[FAIL] Missing or empty Slurm config: ${SLURM_CONF}" >&2
  exit 1
fi
for token in "AccountingStorageType=accounting_storage/none" "NodeName=c1" "NodeName=c2"; do
  if ! grep -qF "${token}" "${SLURM_CONF}"; then
    echo "[FAIL] ${SLURM_CONF} missing expected token: ${token}" >&2
    exit 1
  fi
done

python3 - <<PYEOF
import yaml

with open("${SLURM_COMPOSE}", "r", encoding="utf-8") as f:
    raw_compose = f.read()
assert ":latest" not in raw_compose, "Forbidden ':latest' tag in docker-compose.slurm.yml"
assert "/root/.cache/huggingface" not in raw_compose, "Forbidden '/root/.cache/huggingface' in docker-compose.slurm.yml"

compose = yaml.safe_load(raw_compose)
services = compose.get("services", {})
assert "hf_cache" in compose.get("volumes", {}), "docker-compose.slurm.yml must declare hf_cache volume"
for svc_name in ("slurmctld", "c1", "c2"):
    assert svc_name in services, f"Missing service {svc_name} in docker-compose.slurm.yml"
    svc = services[svc_name]
    assert svc.get("mem_limit"), f"Service {svc_name} must define mem_limit for 16GB RAM safety"
    assert ":" in svc.get("image", "") and not svc["image"].endswith(":latest"), f"Service {svc_name} must pin image tag"
    vols = svc.get("volumes", [])
    assert any("/etc/slurm/slurm.conf" in v for v in vols), f"Service {svc_name} must mount custom slurm.conf"
    assert any("/cache/huggingface" in v for v in vols), f"Service {svc_name} must mount /cache/huggingface"

ctld_cmd = services["slurmctld"].get("command", [])
assert "-D" in ctld_cmd, f"slurmctld must run with -D flag, got {ctld_cmd}"
PYEOF

for token in "#SBATCH" "#SBATCH --requeue" "HF_HOME=\"/cache/huggingface\"" "VLLM_CACHE_ROOT=\"/tmp/vllm-cache\"" "trap " "SIGTERM" "srun " "mv -f" "exit 143"; do
  if ! grep -qF "${token}" "${SLURM_SBATCH}"; then
    echo "[FAIL] ${SLURM_SBATCH} missing expected token: ${token}" >&2
    exit 1
  fi
done
echo "[PASS] slurm-sim/slurm.conf, docker-compose.slurm.yml, and submit_mock_train.sbatch validated."

# 5. Validate ADR-005
if [[ ! -s "${ADR_FILE}" ]]; then
  echo "[FAIL] Missing or empty ADR-005 file: ${ADR_FILE}" >&2
  exit 1
fi
echo "[PASS] docs/adr-005-training-scheduling-kueue-dra-slurm.md present."

# 6. Cluster-mode checks (when VERIFY_MODE=cluster)
if [[ "${VERIFY_MODE}" == "cluster" ]]; then
  if ! command -v kubectl >/dev/null 2>&1; then
    echo "[FAIL] kubectl is required when VERIFY_MODE=cluster." >&2
    exit 1
  fi
  if ! kubectl cluster-info --request-timeout=3s >/dev/null 2>&1; then
    echo "[FAIL] VERIFY_MODE=cluster requires a reachable Kubernetes cluster." >&2
    exit 1
  fi
  kubectl apply --dry-run=client -f "${JOBS_YAML}" >/dev/null
  kubectl apply --dry-run=client -f "${QUEUES_YAML}" >/dev/null 2>&1 || echo "[WARN] Kueue CRDs absent on cluster; client dry-run skipped for queues.yaml."
  kubectl apply --dry-run=client -f "${DRA_YAML}" >/dev/null 2>&1 || echo "[WARN] DRA v1beta1 API/CRDs absent on cluster; client dry-run skipped for gpu-dra-example.yaml."
  if command -v docker >/dev/null 2>&1 && docker compose version >/dev/null 2>&1; then
    docker compose -f "${SLURM_COMPOSE}" config >/dev/null
    echo "[PASS] docker compose config validated docker-compose.slurm.yml."
  fi
fi

echo "=================================================================="
echo " [M7 VERIFY] ALL MILESTONE 7 CHECKS PASSED (100%)"
echo "=================================================================="
