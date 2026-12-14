# บทที่ 0ข: รากฐานวิศวกรรมระบบสำหรับผู้เปลี่ยนสาย (Module 0: Core Infrastructure & AI Systems Fundamentals)

> **เวลาที่ใช้:** 4–6 ชั่วโมง (SWE ที่มีพื้นฐาน Docker) / 8–10 ชั่วโมง (ผู้เริ่มต้น Infra ใหม่จากสาย Data) — Pre-Flight Foundation ก่อนเริ่มบทที่ 1  
> **ค่าใช้จ่าย:** \$0.00 (รันบนเครื่อง Local 16GB RAM 100% — ไม่ต้องใช้ GPU)  
> **เป้าหมายของบทนี้:** ปิดช่องว่างความรู้ ("หน้าผาความรู้") สำหรับผู้เรียนสาย SWE / Data ที่ยังไม่เคยดูแลระบบ Production Infrastructure ให้เข้าใจกลไกต้นน้ำครบทั้ง **5 เสาหลัก** (Linux & Containers, Networking & Streaming, Kubernetes Core/QoS/RBAC, GPU Hardware & Transformer 101, และ IaC State/Drift) พร้อมลงมือทำแล็บจริง 5 ชุดใน [`labs/m0-fundamentals/`](../labs/m0-fundamentals/) ก่อนเข้าสู่บทที่ 1–7

---

## 1. ภาพรวมบทเรียนและเป้าหมายเชิงสมรรถนะ (Chapter Overview & Learning Objectives)

ในบทที่ 1–7 ของหนังสือเล่มนี้ คุณจะได้ลงมือสร้างระบบระดับ Production เช่น Read-Only Container, Cilium eBPF, Helm Charts, PagedAttention บน `vLLM` V1, Gateway API Inference Extension (`EPP`), และ KEDA Autoscaling แต่หากคุณมาจากสายพัฒนาซอฟต์แวร์ (SWE) หรือ Data Science โดยที่ยังไม่เคยสัมผัสการทำงานระดับระบบปฏิบัติการและคลัสเตอร์มาก่อน การกระโดดเข้าสู่เครื่องมือเหล่านั้นทันทีอาจทำให้เกิดอาการ **"รันคำสั่งผ่าน แต่ดีบักเองไม่ได้เมื่อระบบพัง"**

บทที่ 0ข จึงทำหน้าที่เป็น **สะพานเชื่อม (Pre-Flight Bridge)** ที่สรุปเฉพาะแก่นวิศวกรรมที่ต้องใช้จริงในหน้างาน AI Infrastructure โดยไม่เสียเวลาอ้อมไปเรื่องที่ไม่เกี่ยวกับ AI Serving

### เป้าหมายเชิงสมรรถนะที่วัดผลได้ (Verifiable Learning Objectives)
1. **Linux & Container Primitives:** อธิบายการทำงานของ Namespaces, cgroups, OverlayFS, ปัญหา **PID 1 Signal Swallowing** (`CMD` shell-form vs `ENTRYPOINT` exec-form), และสาเหตุของ **`OOMKilled` (`ExitCode 137`)** พร้อมจำลองเหตุการณ์จริงได้
2. **Networking & Streaming Protocols:** แยกแยะ **REST vs Server-Sent Events (SSE) vs gRPC**, TCP/DNS/CoreDNS, TLS Termination, และเหตุผลที่ L4 Load Balancer มีปัญหากับ HTTP/2/gRPC
3. **Kubernetes Core, QoS & RBAC:** เขียน Raw Kubernetes YAML (`ConfigMap`, `Secret`, `Deployment`, `Service`) โดยไม่อาศัย Helm, คำนวณ **QoS Class (`Guaranteed`, `Burstable`, `BestEffort`)**, อธิบาย **CPU CFS Throttling**, และออกแบบสิทธิ์แบบ Least-Privilege **RBAC** ได้
4. **GPU Hardware & Transformer 101:** อธิบายเส้นทางข้อมูล `CPU RAM ↔ PCIe ↔ GPU HBM ↔ L2/SRAM ↔ Tensor Cores`, คำนวณเหตุผลที่ **KV-Cache** ลดงานช่วง Decode จาก $O(S^2)$ เหลือ $O(S)$, เข้าใจ **Thai Token Fertility**, และพิสูจน์ข้อแตกต่างระหว่าง `FP16` Overflow vs `BF16` และ `INT4-RTN` vs `AWQ` ด้วย Python Lab
5. **Infrastructure as Code (IaC) Core:** อธิบายวงจร `Provider` → `Resource` → `terraform.tfstate` → `Plan/Apply` และตรวจจับ **Configuration Drift** ด้วย OpenTofu ได้

---

## 2. แผนภาพสถาปัตยกรรมรากฐานทั้ง 3 ชั้น (Core Architecture Diagrams)

### 2.1 สถาปัตยกรรม Container Isolation & PID 1 Signal Flow (Linux Kernel Layer)
คอนเทนเนอร์ไม่ใช่ Virtual Machine แต่คือโปรเซส Linux ธรรมดาที่ถูก **Namespaces** (แยกมุมมอง) และ **cgroups** (จำกัดทรัพยากร) ครอบไว้:

```mermaid
flowchart LR
    subgraph HostKernel["Linux Host Kernel (Shared Kernel)"]
        CGroup["cgroups v2 (CPU Quota + Memory Limit 64Mi)"]
        NS["Namespaces (PID, NET, MNT, UTS)"]
        OOM["Linux OOM Killer (ExitCode 137 if RSS > Limit)"]
    end

    subgraph BadContainer["Shell-Form Container (Anti-Pattern)"]
        SH["PID 1: /bin/sh -c (Swallows SIGTERM)"]
        PY1["PID 7: python3 app.py (Orphaned until SIGKILL)"]
        SH --> PY1
    end

    subgraph GoodContainer["Exec-Form Container (Production)"]
        PY2["PID 1: python3 app.py (Receives SIGTERM Directly)"]
    end

    CGroup --> BadContainer & GoodContainer
    CGroup -.->|"Exceeds Memory Limit"| OOM
    NS -->|"Isolates Process Tree"| GoodContainer
```

### 2.2 สถาปัตยกรรม Kubernetes Control Plane vs Worker Node
ก่อนใช้ Helm ในบทที่ 2 ต้องเข้าใจก่อนว่าเมื่อคุณสั่ง `kubectl apply` คำสั่งนั้นเดินทางผ่านองค์ประกอบใดบ้าง:

```mermaid
flowchart TB
    User["Engineer (kubectl apply)"] -->|"HTTPS + RBAC Auth"| API["kube-apiserver (Control Plane)"]

    subgraph ControlPlane["Kubernetes Control Plane"]
        API <--> ETCD[("etcd (Cluster State Store)")]
        SCHED["kube-scheduler (Binds Pending Pods to Nodes)"]
        CTRL["kube-controller-manager (Reconciles Replicas & Endpoints)"]
        API <--> SCHED & CTRL
    end

    subgraph WorkerNode["Worker Node (Kind / VM)"]
        KL["kubelet (Watches PodSpec & Runs Probes)"]
        RT["containerd + runc (Pulls Image & Sets cgroups)"]
        KP["kube-proxy (Updates iptables/IPVS Service Routing)"]
        POD["AI Inference Pod (UID 10001, Port 8000)"]
        KL --> RT --> POD
    end

    API <-->|"Watch & Report Status"| KL
    API -->|"EndpointSlice Updates"| KP
```

### 2.3 สถาปัตยกรรมลำดับชั้นหน่วยความจำการ์ดจอ (GPU Hardware & Memory Hierarchy)
ความเข้าใจเรื่องคอขวด Memory-Bandwidth vs Compute-Bound ในบทที่ 2–3 ตั้งอยู่บนลำดับชั้นของฮาร์ดแวร์การ์ดจอนี้:

```mermaid
flowchart LR
    CPU["Host CPU & System RAM (DDR5 ~50-100 GB/s)"] <-->|"PCIe Gen4 x16 (~24-28 GB/s Bottleneck)"| HBM["GPU HBM / VRAM (24 GB L4: 300 GB/s | H100: 3,350 GB/s)"]
    HBM <-->|"L2 Cache (~50 MB)"| SRAM["On-Chip SRAM / Shared Memory (~20 TB/s, KB per SM)"]
    SRAM <-->|"Register File"| SM["Streaming Multiprocessors (SMs) & Tensor Cores (Compute)"]
```

---

## 3. ทฤษฎีเจาะลึก คณิตศาสตร์วิศวกรรม และตาราง Trade-offs

### 3.1 Linux Containers, PID 1 Signals และ OOM Killer

1. **Namespaces vs cgroups:**
   - **Namespaces (`PID`, `NET`, `MNT`, `IPC`, `UTS`):** ทำให้โปรเซสในคอนเทนเนอร์เห็นเหมือนมีเครื่องเป็นของตัวเอง (มี `PID 1`, มี IP/Port `8000` ของตัวเองโดยไม่ชนกับคอนเทนเนอร์อื่น)
   - **cgroups v2 (Control Groups):** ทำหน้าที่เป็น "รั้วกั้นทรัพยากร" กำหนดว่าโปรเซสใช้ CPU ได้กี่ millicores และใช้ RAM (`RSS` + `Page Cache`) ได้สูงสุดกี่ MiB
2. **กับดัก `PID 1` (`CMD` Shell-form vs `ENTRYPOINT` Exec-form):**
   - เมื่อ Kubernetes หรือ Docker สั่งหยุด Pod จะส่งสัญญาณ **`SIGTERM`** ไปยัง **`PID 1`** ของคอนเทนเนอร์ แล้วรอ `terminationGracePeriodSeconds` (ค่าเริ่มต้น 30 วินาที) ก่อนส่ง **`SIGKILL`** (บังคับฆ่าทันที)
   - หากคุณเขียน `CMD python3 /app/app.py` (Shell-form) ตัวที่รับตำแหน่ง `PID 1` คือ `/bin/sh -c` ซึ่งไม่ส่งต่อ `SIGTERM` ให้ Python ส่งผลให้คำขอที่ค้างอยู่ถูกตัดขาดตอนโดน `SIGKILL` และ Pod เสียเวลาค้างรอ 30 วินาทีทุกครั้งที่ Deploy
   - **วิธีที่ถูกต้อง:** ใช้ Exec-form `ENTRYPOINT ["python3", "/app/app.py"]` เพื่อให้ Python เป็น `PID 1` โดยตรง
3. **Linux OOM Killer (`ExitCode 137`):**
   - เมื่อหน่วยความจำจริงที่โปรเซสจองและเขียนข้อมูลลงไป (**RSS: Resident Set Size**) ทะลุเพดาน `memory` limit ของ cgroup เคอร์เนลจะส่งสัญญาณ `SIGKILL` (Signal 9) ทันที รหัสจบงานจะเป็น $128 + 9 = \mathbf{137}$ (`OOMKilled`)

---

### 3.2 Networking & Protocols สำหรับระบบ AI (TCP, DNS, SSE, gRPC, TLS)

วิศวกร AI Infrastructure ต้องรู้ว่าข้อมูลระหว่าง Client, AI Gateway และ `vLLM` เดินทางผ่านโปรโตคอลใด:

| โปรโตคอล / กลไก | หน้าที่ใน AI Platform | ข้อควรระวังหน้างานจริง |
| :--- | :--- | :--- |
| **TCP & TLS/mTLS** | สร้างท่อส่งข้อมูลที่เชื่อถือได้และเข้ารหัส (TLS Termination ที่ Gateway/Ingress) | การเปิด TLS Handshake ใหม่ทุกคำขอเพิ่ม Latency ~20–50ms; ควรใช้ HTTP Keep-Alive Connection Pooling |
| **DNS / CoreDNS** | แปลงชื่อ K8s Service เช่น `vllm-primary-svc.ai-platform.svc.cluster.local` เป็น ClusterIP | หาก CoreDNS ช้าหรือล่ม ทุก Pod จะต่อหากันไม่ได้แม้ IP จะยังปกติ |
| **REST (HTTP/1.1 JSON)** | รอจนประมวลผลเสร็จทั้งก้อนแล้วค่อยส่ง `Content-Length` กลับมาครั้งเดียว | เหมาะกับ API ทั่วไป แต่ **ไม่เหมาะกับ LLM** เพราะผู้ใช้ต้องรอ TTFT = เวลารวมทั้งหมด (10–30 วินาที) |
| **SSE (`text/event-stream`)** | ส่งข้อมูลแบบ Streaming ทีละ Token (`data: {...}\n\n`) บน HTTP Response เดียว | **มาตรฐานหลักของ LLM API** — ต้องตั้ง Timeout แบบ `stream_timeout` (TTFT) แยกจาก Total Request Timeout |
| **HTTP/2 & gRPC** | ส่งหลาย Stream พร้อมกันบน TCP Connection เดียว (Multiplexing) เช่น Envoy `ext_proc` กับ EPP | **กับดัก L4 Load Balancer:** K8s `ClusterIP` (`kube-proxy` iptables) กระจายโหลดระดับ TCP Connection ไม่ใช่ระดับ Request ทำให้ HTTP/2/gRPC อาจติด Sticky Connection อยู่กับ Pod เดียว |

---

### 3.3 Kubernetes Core, QoS Classes, CPU Throttling, RBAC และ Secrets

#### 1. `requests` vs `limits` และ QoS Classes (เหตุผลที่ Pod ถูก Evict หรือช้า)
Kubernetes จัดอันดับความสำคัญเวลาโหนดทรัพยากรเต็ม (QoS Class) จากการตั้งค่า `resources`:

| QoS Class | เงื่อนไขการตั้งค่า | พฤติกรรมเมื่อ Node RAM ตึง | คำแนะนำสำหรับ AI Workloads |
| :--- | :--- | :--- | :--- |
| **`Guaranteed`** | ตั้ง `requests == limits` ทั้ง CPU และ Memory (ทุก Container) | ถูก Evict **หลังสุด** | ใช้กับ Production `vLLM` / Gateway ที่ต้องการเสถียรภาพสูงสุด |
| **`Burstable`** | ตั้ง `requests < limits` หรือตั้งแค่บางส่วน | ถูก Evict **ระดับกลาง** (ถ้าใช้เกิน `requests`) | เหมาะกับงาน Batch หรือ Dev (ระวัง `memory` limit ต่ำเกินไปจะโดน `OOMKilled 137`) |
| **`BestEffort`** | ไม่ตั้งทั้ง `requests` และ `limits` | ถูก Evict **เป็นรายแรก** | **ห้ามใช้ใน Production** |

> [!WARNING]
> **กับดัก CPU CFS Throttling:** ใน Linux cgroups การตั้ง `cpu: limits` (เช่น `500m`) จะบีบให้โปรเซสหยุดทำงานกลางคันทุกๆ 100ms (CFS Quota Period) ทันทีที่ใช้โควตาครบ แม้โหนดจะมี CPU ว่างเหลือเฟือก็ตาม! สำหรับ **Tokenizer หรือ AI Gateway ที่ไวต่อความหน่วง (Latency-Sensitive)** ให้ตั้ง `memory` `requests == limits` แต่ **ตั้ง `cpu` `requests` ให้พอเพียงโดยไม่ต้องบีบ `cpu` `limits` แคบเกินไป**

#### 2. RBAC (`ServiceAccount`, `Role`, `RoleBinding`) และ Secrets Hygiene
- **RBAC:** Pod ไม่ควรใช้สิทธิ์ `cluster-admin` แต่ให้ผูก **`ServiceAccount`** เฉพาะงานเข้ากับ **`Role`** (สิทธิ์ภายใน Namespace เช่น `get/list` เฉพาะ `pods`) ผ่าน **`RoleBinding`** (หลัก **Least Privilege**)
- **Secrets Hygiene:** Kubernetes `Secret` มาตรฐานเป็นเพียงข้อความ **Base64-encoded (ถอดรหัสกลับได้ทันทีด้วย `base64 -d`) ไม่ใช่การเข้ารหัส!** ในระบบ Production จึงต้องเปิด `etcd` Encryption at Rest และดึง Secret จาก **External Secrets Operator (ESO) + AWS Secrets Manager / HashiCorp Vault** โดยใช้ **IRSA / Workload Identity** แทนการฝัง Static Key

---

### 3.4 GPU Hardware & Transformer 101 (คณิตศาสตร์ก่อนเข้าบทที่ 2–3)

#### 1. Tokenization & Thai Token Fertility (ทำไมภาษาไทยถึงแพงและช้ากว่าอังกฤษ?)
โมเดล LLM ไม่ได้อ่านตัวอักษรทีละตัว แต่หั่นข้อความเป็นหน่วยย่อย (**Tokens**) ด้วยอัลกอริทึมอย่าง **BPE (Byte-Pair Encoding)**:
- **ภาษาอังกฤษ:** คำทั่วไป 1 คำใช้เฉลี่ย **~4 ตัวอักษร/Token** (ข้อความ 1,000 ตัวอักษร $\approx 250$ tokens)
- **ภาษาไทย:** เนื่องจากไม่มีช่องว่างคั่นคำและพยัญชนะ/สระ/วรรณยุกต์แยกไบต์ใน UTF-8 Tokenizer ทั่วไปจะหั่นละเอียดกว่าถึง **~1.5 ตัวอักษร/Token** (ข้อความ 1,000 ตัวอักษร $\approx 667$ tokens หรือ **2.67× Token Fertility**)
- **ผลกระทบทางวิศวกรรม:** Prompt ภาษาไทยที่ความยาวเนื้อหาเท่าภาษาอังกฤษจะกิน **KV-Cache VRAM เพิ่มขึ้น 2.67 เท่า**, ใช้เวลา Decode นานขึ้น 2.67 เท่า, และคิดเป็นค่าใช้จ่ายต่อข้อความแพงขึ้น 2.67 เท่า!

#### 2. Self-Attention ($Q, K, V$) และคณิตศาสตร์ของ KV-Cache
ในสถาปัตยกรรม **Decoder-only Transformer** (เช่น Qwen2.5, Llama-3.1) ทุก Token จะถูกแปลงเป็น 3 เวกเตอร์: **Query ($Q$)**, **Key ($K$)**, และ **Value ($V$)** แล้วคำนวณความสัมพันธ์:
$$\text{Attention}(Q, K, V) = \text{softmax}\left(\frac{Q K^T}{\sqrt{d_{\text{head}}}}\right) V$$

- **ทำไมต้องแคชเฉพาะ $K$ และ $V$ (ไม่แคช $Q$)?** เพราะในเฟส **Decode (สร้างคำตอบทีละ Token)** เวกเตอร์ $Q$ ของ Token เก่าไม่ถูกนำมาใช้คำนวณอีกต่อไป มีเพียง $Q_{\text{new}}$ ของ Token ล่าสุดที่ต้องนำไปเทียบกับ $K_{\text{all}}$ และดึงข้อมูลจาก $V_{\text{all}}$ ของทุก Token ก่อนหน้า
- **ตัวอย่างการคำนวณจริง (Worked Numerical Example — Prompt $S=2048$, Gen $G=256$, $L=28$, $d=3584$):**
  - **หากไม่ใช้ KV-Cache:** ทุกครั้งที่สร้าง Token ใหม่ ต้องคำนวณ Attention ใหม่ทั้งแถว ($O(S^2)$ ต่อ Step):
    $$\text{Ops}_{\text{no\_cache}} = \sum_{t=2049}^{2304} 2 \cdot L \cdot t^2 \cdot d \approx \mathbf{2.44 \times 10^{14}\text{ ops}}$$
  - **หากใช้ KV-Cache:** เก็บ $K, V$ เดิมไว้ใน VRAM แล้วคำนวณเฉพาะ $Q_{\text{new}}$ เทียบกับ $K, V$ ($O(S)$ ต่อ Step):
    $$\text{Ops}_{\text{with\_cache}} = \sum_{t=2049}^{2304} 2 \cdot L \cdot t \cdot d \approx \mathbf{1.12 \times 10^{11}\text{ ops}}$$
  - **ผลลัพธ์:** KV-Cache ช่วยลดจำนวนการคำนวณลงถึง **~2,179 เท่า** โดยแลกกับการใช้พื้นที่ VRAM (ซึ่งเป็นเหตุผลที่เราต้องคำนวณ VRAM Sizing ในบทที่ 2 และใช้ PagedAttention ในบทที่ 3)

#### 3. Floating-Point Formats & Quantization Mechanics (`FP32` / `FP16` / `BF16` / `FP8` / `INT4`)
ตัวเลขทศนิยมในคอมพิวเตอร์ประกอบด้วย **Sign (1 bit) + Exponent (ช่วงค่า/Dynamic Range) + Mantissa (ความละเอียดทศนิยม)**:

| Format | Bits (S / E / M) | ค่าสูงสุด (Max Normal) | จุดเด่น / ข้อควรระวังสำหรับ AI Infra |
| :--- | :---: | :---: | :--- |
| **`FP32`** | `1 / 8 / 23` | `3.4 × 10^38` | แม่นยำสูงสุด แต่กิน VRAM 4 bytes/param (ใหญ่เกินไปสำหรับ LLM Serving) |
| **`FP16`** | `1 / 5 / 10` | **`65,504`** | Exponent แค่ 5 บิต — **เกิด Overflow (`inf` / `NaN`) ง่ายมาก** เมื่อค่า Activation พุ่งเกิน `65,504` |
| **`BF16`** | `1 / 8 / 7` | **`3.4 × 10^38`** | มี 8-bit Exponent เท่า `FP32` ไม่เกิด Overflow แต่ใช้ VRAM แค่ครึ่งเดียว (2 bytes/param) — **มาตรฐานของ Modern LLM** |
| **`FP8`** | `1 / 4 / 3` (`E4M3`) | `448` | ใช้บน GPU ยุค Ada (L4/RTX 40xx) และ Hopper (H100) ลด VRAM และเพิ่ม Bandwidth 2× |
| **`INT4 (AWQ)`** | 4-bit Integer | `-8 .. +7` (ต่อ Group) | **Naive RTN** ปัดเศษทุก Weight เท่ากันจนพังเมื่อเจอ Activation Outlier; **`AWQ`** ค้นหา ~1% Salient Weight Channels แล้วคูณ Scale ป้องกันความคลาดเคลื่อนก่อน Quantize |

---

### 3.5 Infrastructure as Code (IaC) Core: OpenTofu State & Drift
- **Declarative vs Imperative:** แทนที่จะเขียนสคริปต์สั่งทีละขั้น (`kubectl create ...`), IaC แบบ Declarative (OpenTofu) ให้เราประกาศ **"สถานะปลายทางที่ต้องการ"** แล้วให้เครื่องมือเทียบกับ **`terraform.tfstate`** เพื่อสร้างแผน (`tofu plan`) และปรับระบบให้ตรง (`tofu apply`)
- **Configuration Drift:** เกิดขึ้นเมื่อมีคนเข้าไปแก้ทรัพยากรด้วยมือใน Console/Terminal โดยไม่ผ่าน IaC ทำให้ของจริงไม่ตรงกับ `tfstate`
- **State Security & Locking:** ห้ามเก็บ `terraform.tfstate` ที่มีรหัสผ่านลง Git และในทีมต้องเปิด **Remote State Locking** (เช่น S3 + DynamoDB/Lockfile) เพื่อป้องกันวิศวกร 2 คนสั่ง `tofu apply` ชนกัน

---

## 4. ปฏิบัติการ Hands-On Lab แบบ Step-by-Step (`labs/m0-fundamentals/`)

แล็บทั้งหมดในโมดูลนี้รันบนเครื่อง Local 16GB RAM ได้ 100% ด้วยงบ **\$0** (ไม่ต้องใช้ GPU) โดยชุดแล็บ Python และ Static Verification (`verify_m0.sh`) ใช้ RAM น้อยกว่า **512 MB** จึงสามารถรันทดสอบได้ทันทีแม้บนเครื่อง WSL2 ที่ยังไม่ได้ปรับ `.wslconfig`:

### 4.1 แล็บที่ 1: Linux PID 1 `SIGTERM` & cgroup OOMKiller (`01-linux-container-signals/`)
```bash
cd labs/m0-fundamentals/01-linux-container-signals

# 1. ทดสอบ Python Worker รับ SIGTERM แบบตรงไปตรงมา (กด Ctrl+C หรือส่ง kill -TERM)
python3 app.py

# 2. (ถ้ามี Docker) เทียบความเร็วในการปิดตัวของ Shell-form vs Exec-form
docker build -f Dockerfile.shell-form -t m0-shell:1.0 .
docker build -f Dockerfile.exec-form  -t m0-exec:1.0 .
# docker run -d --name test-shell m0-shell:1.0 && time docker stop test-shell  # รอ ~10 วินาที!
# docker run -d --name test-exec  m0-exec:1.0  && time docker stop test-exec   # ปิดทันที < 1 วินาที!

# 3. ทดสอบ OOMKiller (รันแบบ dry-run ก่อน หรือจำกัด RAM 64MB ใน Docker)
python3 oom_trigger.py --dry-run
# docker run --rm --memory=64m --memory-swap=64m -v "$PWD:/app" python:3.12-slim python3 /app/oom_trigger.py --mb 128
# echo $?  -> จะได้ Exit Code 137 (OOMKilled)
```

### 4.2 แล็บที่ 2: REST vs SSE Token Streaming (`02-networking-sse-dns/`)
```bash
cd labs/m0-fundamentals/02-networking-sse-dns

# 1. รัน Automated Test เปรียบเทียบ TTFT ของ /v1/rest vs /v1/stream
python3 -m unittest test_sse_vs_rest.py -v

# 2. (ทางเลือก) เปิด Server แล้วดูความต่างด้วยตาผ่าน curl -N
# Terminal 1: python3 sse_vs_rest_server.py --port 8080
# Terminal 2: curl -N "http://127.0.0.1:8080/v1/stream?tokens=8&delay_ms=150"
```

### 4.3 แล็บที่ 3: Raw Kubernetes YAML, QoS & RBAC (`03-k8s-core-qos-rbac/`)
```bash
cd labs/m0-fundamentals/03-k8s-core-qos-rbac

# ตรวจสอบความถูกต้องของ Raw Manifests (ไม่ต้องมี Helm)
# หากมี kind cluster อยู่แล้ว สามารถลอง kubectl apply --dry-run=client -f .
cat 01-raw-deployment-service.yaml
cat 02-oom-and-throttle-demo.yaml
cat 03-rbac-least-privilege.yaml

# พิสูจน์ว่า K8s Secret เป็นแค่ Base64 (ไม่ใช่ Encryption)
python3 -c 'import base64; enc = base64.b64encode(b"my-api-key").decode(); print("Encoded:", enc, "| Decoded:", base64.b64decode(enc).decode())'
```

### 4.4 แล็บที่ 4: Zero-GPU Transformer KV-Cache & Precision Lab (`04-transformer-kv-precision/`)
```bash
cd labs/m0-fundamentals/04-transformer-kv-precision

# 1. รัน Lab ดูตัวเลขจริงทั้ง 4 การทดลอง (KV-Cache Ops, Thai Fertility, FP16 Overflow, RTN vs AWQ)
python3 kv_cache_and_precision_lab.py

# 2. รัน Unit Tests ตรวจสอบความถูกต้องทางคณิตศาสตร์
python3 -m unittest test_kv_cache_and_precision_lab.py -v
```

### 4.5 แล็บที่ 5: OpenTofu State & Configuration Drift (`05-iac-state-drift/`)
```bash
cd labs/m0-fundamentals/05-iac-state-drift

# (เมื่อติดตั้ง OpenTofu แล้ว) ทดลองสร้างไฟล์ผ่าน hashicorp/local provider
# tofu init
# tofu plan
# tofu apply -auto-approve
# แก้ไข generated/platform-config.json ด้วยมือ แล้วรัน tofu plan อีกรอบเพื่อสังเกต Drift!
# tofu destroy -auto-approve
```

ตัวอย่างผลลัพธ์เมื่อรัน `tofu plan` หลังแก้ไข `generated/platform-config.json` ด้วยมือ (OpenTofu ตรวจพบ Configuration Drift และวางแผนเขียนทับกลับให้ตรงกับโค้ด):
```text
  # local_file.platform_config will be replaced (or updated in-place) due to drift
-/+ resource "local_file" "platform_config" {
      ~ content        = jsonencode(...) -> (known after apply)
      ~ content_sha256 = "..." -> (known after apply)
    }
Plan: 1 to add, 0 to change, 1 to destroy.
```

---

## 5. การจำลองความล้มเหลวและการกู้คืน (Failure Injection & Chaos Drills)

1. **Chaos Drill #1 — Graceful Shutdown ล้มเหลวตอน Deploy (`PID 1` Shell-form):**
   - **อาการ:** สั่ง `docker stop` หรือ `kubectl delete pod` แล้วค้างนาน 10–30 วินาทีก่อนดับด้วย `ExitCode 137` ทำให้คำขอ SSE ที่กำลังสตรีมขาดกลางคัน
   - **การแก้ไข:** เปลี่ยนจาก `CMD python3 ...` เป็น `ENTRYPOINT ["python3", "/app/app.py"]` เพื่อให้ Python เป็น `PID 1` รับ `SIGTERM` ได้ทันที
2. **Chaos Drill #2 — `OOMKilled` (`ExitCode 137`) & `403 Forbidden` RBAC:**
   - **อาการ:** Pod ใน `02-oom-and-throttle-demo.yaml` จอง RAM 128 MiB ภายใต้เพดาน `64Mi` จึงโดนเคอร์เนลสั่งฆ่าทันที หรือ ServiceAccount พยายาม `delete pods` แต่ได้ `403 Forbidden`
   - **การแก้ไข:** ตรวจ `kubectl describe pod` (ดู `Reason: OOMKilled`, `Exit Code: 137`) เพื่อปรับ `memory` requests/limits ให้สมดุล และเช็กสิทธิ์ด้วย `kubectl auth can-i get pods --as=system:serviceaccount:ai-platform:ai-platform-readonly -n ai-platform`

---

## 6. Mid-Level Interview Fundamental Q&A (5 ข้อพร้อมเฉลย)

### คำถามข้อที่ 1: ทำไมการตั้ง `CMD python3 app.py` ใน Dockerfile ถึงทำให้ระบบ AI เสียคำขอตอน Rolling Update?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
เพราะรูปแบบ Shell-form (`CMD python3 app.py`) จะให้ `/bin/sh -c` ขึ้นเป็น **`PID 1`** ของคอนเทนเนอร์ และรัน `python3` เป็น Child Process เมื่อ Kubernetes ส่ง `SIGTERM` เพื่อทำ Graceful Shutdown ตัว `/bin/sh` จะไม่ส่งต่อสัญญาณให้ Python ทำให้แอปไม่รู้ตัวว่ากำลังถูกปิดและยังรับคำขอค้างอยู่ จนครบ `terminationGracePeriodSeconds` แล้วโดน `SIGKILL` (`ExitCode 137`) ตัดสายกลางคัน วิธีแก้คือใช้ **Exec-form (`ENTRYPOINT ["python3", "app.py"]`)** หรือ `exec` ใน entrypoint script เพื่อให้แอปเป็น `PID 1` โดยตรง

### คำถามข้อที่ 2: ทำไมผู้เชี่ยวชาญถึงแนะนำให้ตั้ง `memory requests == limits` แต่ระมัดระวังการตั้ง `cpu limits` บน AI Gateway / Tokenizer?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
Memory เป็น **Incompressible Resource** (บีบอัดไม่ได้ — ถ้าเกินคือ `OOMKilled` ทันที) การตั้ง `memory requests == limits` ร่วมกับ `cpu requests == limits` จะได้ **`Guaranteed` QoS** ซึ่งถูก Evict หลังสุด แต่สำหรับ CPU ซึ่งเป็น **Compressible Resource** การตั้ง `cpu limits` จะไปเปิดกลไก **Linux CFS Quota Throttling** ทำให้โปรเซสถูกแช่แข็งทุกๆ 100ms เมื่อใช้โควตาหมดแม้โหนดจะยังว่าง ส่งผลให้ **TTFT/ITL พุ่งเป็น Spike** ดังนั้นบริการที่ไวต่อความหน่วงจึงนิยมตั้ง `cpu requests` ให้เพียงพอและปล่อย `cpu limits` กว้าง (หรือเปิด headroom สูง)

### คำถามข้อที่ 3: อธิบายด้วยภาษาเข้าใจง่ายว่า KV-Cache คืออะไร และทำไมภาษาไทยถึงกิน KV-Cache มากกว่าภาษาอังกฤษ?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
ใน Transformer Decoder การสร้างคำตอบทีละ Token ต้องนำเวกเตอร์ $Q_{\text{new}}$ ของ Token ล่าสุดไปคูณกับ $K$ และ $V$ ของทุก Token ก่อนหน้า ถ้าไม่เก็บ $K, V$ ไว้ (**KV-Cache**) ระบบต้องคำนวณ $K, V$ ของข้อความเก่าซ้ำใหม่ทุกรอบ ($O(S^2)$) การแคช $K, V$ ช่วยลดงานคำนวณเหลือ $O(S)$ ส่วนสาเหตุที่ภาษาไทยกิน KV-Cache มากกว่าอังกฤษ **~2.5–3 เท่า** เพราะ Tokenizer (BPE) ส่วนใหญ่ถูกเทรนบนภาษาอังกฤษเป็นหลัก ทำให้ข้อความภาษาไทยถูกหั่นเป็น Token ย่อยถี่กว่า (~1.5 ตัวอักษร/Token เทียบกับ ~4 ตัวอักษร/Token ของอังกฤษ)

### คำถามข้อที่ 4: ทำไม Production LLM Inference ถึงนิยม `BF16` มากกว่า `FP16` และ `AWQ` เหนือกว่า Naive `INT4` อย่างไร?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
`FP16` มี Exponent แค่ 5 บิต ทำให้ค่าสูงสุดอยู่ที่ **`65,504`** เมื่อค่า Activation พุ่งเกินจุดนี้จะเกิด Overflow (`inf`/`NaN`) ได้ง่าย ในขณะที่ **`BF16`** ใช้ 8-bit Exponent เท่า `FP32` (รับค่าได้ถึง `~3.4 × 10^38`) จึงเสถียรกว่ามาก ส่วนการลดขนาดเหลือ `INT4`: **Naive RTN** จะปัดเศษ Weight ทุกช่องด้วยสเกลเดียวกัน ทำให้ Weight ที่เชื่อมกับ Activation Outlier ขนาดใหญ่เกิดความคลาดเคลื่อนสูง แต่ **`AWQ` (Activation-Aware Weight Quantization)** จะสเกล Weight ช่องสำคัญขึ้นก่อน Quantize เพื่อรักษาความละเอียด ทำให้ Output Error (MSE) ต่ำกว่าอย่างชัดเจน

### คำถามข้อที่ 5: Kubernetes `Secret` ปลอดภัยแค่ไหนใน Production และ `OpenTofu` `terraform.tfstate` มีความเสี่ยงด้าน Security อย่างไร?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
โดยค่าเริ่มต้น Kubernetes `Secret` เก็บข้อมูลใน `etcd` เป็นเพียง **Base64-encoded ไม่ได้เข้ารหัส** ใครที่มีสิทธิ์ `get secrets` ก็ถอดรหัสอ่านได้ทันที จึงต้องเปิด `etcd` Encryption at Rest และใช้ **External Secrets Operator (ESO)** ดึงความลับจาก Vault/AWS Secrets Manager ผ่าน Workload Identity (**IRSA**) เช่นเดียวกับ **`terraform.tfstate`** ของ OpenTofu ที่เก็บ Attribute ทั้งหมดรวมถึง Secret เป็น Plaintext จึงห้าม Commit ลง Git เด็ดขาด และต้องเก็บใน Remote Backend ที่เข้ารหัส (KMS) พร้อม State Locking

---

## 7. ตรวจสอบความสำเร็จของบทที่ 0ข (Verification, Deliverables & Resources)

```bash
# 1. ตรวจสอบโค้ด Unit Tests และ Manifests ของ Module 0 (Static Mode)
VERIFY_MODE=static bash labs/m0-fundamentals/verify_m0.sh

# 2. ตรวจสอบโหมด Cluster/Tooling (เมื่อมี kubectl / tofu)
VERIFY_MODE=cluster bash labs/m0-fundamentals/verify_m0.sh
```

### 7.1 รายการไฟล์ส่งมอบใน [`labs/m0-fundamentals/`](../labs/m0-fundamentals/) (Deliverables)
- [`01-linux-container-signals/`](../labs/m0-fundamentals/01-linux-container-signals/): `app.py`, `Dockerfile.shell-form`, `Dockerfile.exec-form`, `oom_trigger.py`
- [`02-networking-sse-dns/`](../labs/m0-fundamentals/02-networking-sse-dns/): `sse_vs_rest_server.py`, `test_sse_vs_rest.py`
- [`03-k8s-core-qos-rbac/`](../labs/m0-fundamentals/03-k8s-core-qos-rbac/): `01-raw-deployment-service.yaml`, `02-oom-and-throttle-demo.yaml`, `03-rbac-least-privilege.yaml`
- [`04-transformer-kv-precision/`](../labs/m0-fundamentals/04-transformer-kv-precision/): `kv_cache_and_precision_lab.py`, `test_kv_cache_and_precision_lab.py`
- [`05-iac-state-drift/`](../labs/m0-fundamentals/05-iac-state-drift/): `versions.tf`, `variables.tf`, `main.tf`, `outputs.tf`
- [`verify_m0.sh`](../labs/m0-fundamentals/verify_m0.sh): สคริปต์ตรวจสอบอัตโนมัติ

### 7.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] รัน `VERIFY_MODE=static bash labs/m0-fundamentals/verify_m0.sh` ผ่าน 100%
- [ ] อธิบายความต่างของ PID 1 Shell-form vs Exec-form และ `ExitCode 137` (`OOMKilled`) ได้
- [ ] รัน `kv_cache_and_precision_lab.py` และเข้าใจเหตุผลที่ KV-Cache ลดงาน Decode, Thai Token Fertility, `FP16` vs `BF16`, และ `RTN` vs `AWQ`
- [ ] พร้อมเข้าสู่ **บทที่ 1: Reproducible AI Foundations** ([`chapters/01-foundations-containers-iac.md`](../chapters/01-foundations-containers-iac.md))

### 7.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 0ข (Curated Verified Resources)
- **Containers & Linux Internals:** [iximiuz Labs](https://labs.iximiuz.com/) และ [SadServers](https://sadservers.com/)
- **Kubernetes Core Concepts:** [Kubernetes Official Concepts](https://kubernetes.io/docs/concepts/) และ [Killercoda](https://killercoda.com/)
- **Quantization & Efficient LLM Systems:** [MIT 6.5940 EfficientML.ai](https://hanlab.mit.edu/course)
- **OpenTofu Core Docs:** [OpenTofu Documentation](https://opentofu.org/docs/)
