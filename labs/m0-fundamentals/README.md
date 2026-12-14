# Module 0: Core Fundamentals Hands-On Labs (`labs/m0-fundamentals/`)

ชุดแล็บปูพื้นสำหรับผู้เรียนเปลี่ยนสาย (SWE/Data -> AI Infrastructure Engineer) ที่ต้องการเห็นกลไกพื้นฐานของระบบปฏิบัติการ, เครือข่าย, Kubernetes Core, สถาปัตยกรรม LLM/GPU, และ OpenTofu ด้วยตาตัวเอง **โดยรันได้ 100% บนเครื่อง Local 16GB RAM (`$0`, ไม่ต้องใช้ GPU)**

## โครงสร้าง 5 แล็บย่อย (4–6 ชั่วโมงรวม)

| ลำดับ | โฟลเดอร์แล็บ | สิ่งที่ได้ลงมือทำและพิสูจน์จริง | เวลาโดยประมาณ |
| :---: | :--- | :--- | :---: |
| **01** | [`01-linux-container-signals/`](./01-linux-container-signals/) | เทียบ `Dockerfile` Shell-form vs Exec-form (PID 1 `SIGTERM` handling) และจำลอง Linux OOM Killer (`ExitCode 137`) | 45 นาที |
| **02** | [`02-networking-sse-dns/`](./02-networking-sse-dns/) | รัน Server เทียบ REST vs Server-Sent Events (SSE) Streaming เพื่อดู TTFT vs ITL บนสายจริง | 45 นาที |
| **03** | [`03-k8s-core-qos-rbac/`](./03-k8s-core-qos-rbac/) | เขียน Raw K8s YAML (`Deployment`/`Service`/`ConfigMap`/`Secret`), ทดสอบ `Guaranteed` vs `Burstable` QoS, CPU Throttling, และ RBAC | 60 นาที |
| **04** | [`04-transformer-kv-precision/`](./04-transformer-kv-precision/) | รัน Python Lab จำลอง Self-Attention KV-Cache ($O(S^2)$ vs $O(S)$), Thai Token Fertility, FP16 Overflow vs BF16, และ INT4-RTN vs AWQ | 60 นาที |
| **05** | [`05-iac-state-drift/`](./05-iac-state-drift/) | รัน OpenTofu `hashicorp/local` (`init`/`plan`/`apply`), อ่าน `terraform.tfstate`, และจำลอง Configuration Drift | 45 นาที |

## การตรวจสอบอัตโนมัติ (Automated Verification)

```bash
# 1. โหมด Static (ไม่ต้องใช้ Docker/Kind/GPU — ตรวจ Syntax, Unit Tests, YAML, Dockerfile, HCL)
VERIFY_MODE=static bash labs/m0-fundamentals/verify_m0.sh

# 2. โหมด Cluster/Local (ตรวจ Static + kubectl dry-run + tofu fmt -check เมื่อมีเครื่องมือติดตั้งแล้ว)
VERIFY_MODE=cluster bash labs/m0-fundamentals/verify_m0.sh
```
