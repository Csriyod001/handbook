# Antigravity Workspace Rules — csriyod001-handbook

1. **SSOT First:** อ่าน `SPEC_AND_STYLE_GUIDE.md` และ `Makefile` ก่อนวางแผนหรือแก้ไฟล์ทุกครั้ง
2. **ห้ามเปลี่ยน Canonical Variables เดิม:**
   - Cluster: `ai-platform-local` | Namespaces: `ai-platform`, `monitoring`, `gpu-operator`, `keda`
   - Cache & Security: `HF_HOME=/cache/huggingface`, `VLLM_CACHE_ROOT=/tmp/vllm-cache`, `runAsUser: 10001`, `readOnlyRootFilesystem: true` (ห้ามใช้ `/root/.cache/huggingface` หรือแท็ก `:latest`)
3. **ห้ามเติมคำตอบลง `<TODO>` ใน Starter Templates ของผู้เรียน:**
   - `labs/m3-vllm/optimization-report-template.md`
   - `labs/m6-capstone-siamshield/docs/design-doc.md`
   - `labs/m6-capstone-siamshield/reports/capstone-optimization-report.md`
   - `labs/m6-capstone-siamshield/docs/runbooks/capstone-runbook.md`
   - `labs/m6-capstone-siamshield/docs/postmortems/capstone-postmortem.md`
4. **ห้ามทำ Core Zero-CRD Manifest พัง Parity:**
   - คงจำนวนเอกสารของ `labs/m4-gateway/k8s/gateway-stack.yaml` (14 docs) และชุด decoupled ของ Capstone คือ `labs/m6-capstone-siamshield/k8s/siamshield-platform.yaml` (10 docs: Gateway/State stack) + `labs/m6-capstone-siamshield/k8s/siamshield-mock-backends.yaml` (6 docs: Local Path A Mock vLLM + PV/PVC) ไว้ตามเดิม
   - คอนฟิกที่ต้องใช้ CRD ใหม่ (Kyverno, Argo CD, Kueue, DRA) หรือ Overlay สำหรับเครื่อง 32GB (OTel/Tempo) ต้องแยกเป็นไฟล์/โฟลเดอร์ใหม่เสมอ เพื่อรักษาเส้นทาง `No-GPU Local Path ($0 — 16GB RAM Safe)`
5. **URL Integrity:** ใช้เฉพาะ Official URLs ที่ระบุใน Prompt ห้ามเดาหรือสร้าง deep-link ขึ้นมาเอง
6. **Planning & Verification Gate:**
   - เสนอ Implementation Plan พร้อมรายชื่อไฟล์ที่จะสร้าง/แก้ให้ผู้ใช้ยืนยันก่อนลงมือเขียนโค้ดทุกครั้ง
   - ห้ามลบหรือลดความเข้มงวดของ Assertion ใน `verify_*.sh` เพื่อหนี Error
   - ปิดงานทุก Wave ด้วยการรันชุดตรวจสอบตาม CI ให้ผ่าน 100%:
     - `python3 scripts/make verify-static`
     - `python3 scripts/build_manuscript.py --check`
     - `python3 tests/e2e/test_runner.py`
