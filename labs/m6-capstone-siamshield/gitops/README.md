# Project SiamShield AI — Argo CD GitOps (App-of-Apps)

โฟลเดอร์นี้จัดเตรียม **Declarative GitOps Delivery** สำหรับ Project SiamShield AI โดยแยกออกจาก `labs/m6-capstone-siamshield/Makefile` (ซึ่งยังคงคำสั่ง `kubectl apply` เดิมไว้ครบถ้วนสำหรับโหมด Manual/Imperative)

## ลำดับการ Sync (Argo CD Sync Waves)

1. **Wave 1 (`apps/siamshield-core.yaml`):** Deploy Core Zero-CRD Stack (`siamshield-platform.yaml` 15 docs) ลงใน Namespace `ai-platform`
2. **Wave 2 (`apps/siamshield-netpol.yaml` & `apps/siamshield-kyverno.yaml`):** เปิดใช้งาน Zero-Trust NetworkPolicies (`network-policies.yaml`) และ Admission Policy Gate (`kyverno-policies.yaml`)
3. **Wave 3 (`apps/siamshield-crds.yaml`):** Deploy GAIE v1 (`InferencePool`), `llm-d` (`InferenceObjective`) และ KEDA `ScaledObject` (`siamshield-crds.yaml` 9 docs)

## การใช้งานคู่กับ CNOE `idpbuilder` และ Argo CD

หากต้องการจำลอง Internal Developer Platform (IDP) ที่มี Argo CD + Gitea พร้อมใช้งานบนเครื่อง Local สามารถใช้ **CNOE `idpbuilder`** (`https://github.com/cnoe-io/idpbuilder`) หรือ Argo CD บน `ai-platform-local`:

1. แก้ไข `spec.source.repoURL` ใน `root-app.yaml` และ `apps/*.yaml` ให้ชี้ไปยัง Repository Fork ของคุณ (หรือ Local Gitea URL จาก `idpbuilder`)
2. ตรวจสอบว่าสร้าง Secret `litellm-secrets` ใน Namespace `ai-platform` แล้ว (`make create-secrets`) เพื่อไม่ให้ Hardcode Secret ใน Git
3. สั่ง Apply Root Application:
   ```bash
   kubectl apply -f labs/m6-capstone-siamshield/gitops/root-app.yaml
   kubectl -n argocd get applications
   ```
4. สำหรับการ Deploy ตรงแบบไม่ใช้ Argo CD สามารถใช้คำสั่งเดิมใน [`labs/m6-capstone-siamshield/Makefile`](../Makefile) (`make deploy-k8s`) ได้ทันที
