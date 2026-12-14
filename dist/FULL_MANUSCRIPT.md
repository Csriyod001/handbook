# AI Infrastructure & Platform Engineering Handbook (Complete Unabridged Edition)

> **ฉบับรวมเล่มสมบูรณ์ (Zero-Truncation Master Manuscript):** รวบรวมเนื้อหาทั้งหมดจาก `README.md`, `บทที่ 0–7`, พร้อม **สารบัญหลักอัตโนมัติ (ToC)** และ **ภาคผนวกครบทั้ง Modules 0–7, 5 DoDs Verification Matrix, 24-Week Hybrid Pathway และ System Design Playbooks**

## สารบัญหลักของหนังสือ (Master Table of Contents)

- [AI Infrastructure & Platform Engineering Handbook](#ai-infrastructure--platform-engineering-handbook)
  - [Zero to Mid-Level-Capable in 12 Weeks (Competency-Based Roadmap & Hands-On Labs)](#zero-to-mid-level-capable-in-12-weeks-competency-based-roadmap--hands-on-labs)
  - [ทำไมต้องใช้คู่มือเล่มนี้? (Why This Roadmap & Handbook?)](#ทำไมต้องใช้คู่มือเล่มนี้-why-this-roadmap--handbook)
  - [แผนภาพเส้นทางการเรียนรู้ 12 สัปดาห์ (Visual Learning Roadmap)](#แผนภาพเส้นทางการเรียนรู้-12-สัปดาห์-visual-learning-roadmap)
  - [สถาปัตยกรรมระบบปลายทางที่เราจะสร้างจริง (`Project SiamShield AI`)](#สถาปัตยกรรมระบบปลายทางที่เราจะสร้างจริง-project-siamshield-ai)
  - [สารบัญหนังสือและโฟลเดอร์แล็บ (Table of Contents & Navigation)](#สารบัญหนังสือและโฟลเดอร์แล็บ-table-of-contents--navigation)
  - [ตารางแผนการเรียนรู้ 12 สัปดาห์ × 6 Modules × 3 Milestone Gates](#ตารางแผนการเรียนรู้-12-สัปดาห์--6-modules--3-milestone-gates)
  - [ตารางเชื่อมโยงกับเกณฑ์ผ่านระดับ Mid-Level (5 Definition of Done Traceability Matrix)](#ตารางเชื่อมโยงกับเกณฑ์ผ่านระดับ-mid-level-5-definition-of-done-traceability-matrix)
  - [7. เริ่มต้นใช้งานอย่างรวดเร็ว 4 เส้นทาง (Quickstart — 4 Tracks)](#7-เริ่มต้นใช้งานอย่างรวดเร็ว-4-เส้นทาง-quickstart--4-tracks)
    - [Track 1: อ่านหนังสือและแผนภาพแบบ Offline ทันที (Zero-Install)](#track-1-อ่านหนังสือและแผนภาพแบบ-offline-ทันที-zero-install)
    - [Track 2: รันใน Containerized Lab (VS Code DevContainer / Docker Compose)](#track-2-รันใน-containerized-lab-vs-code-devcontainer--docker-compose)
    - [Track 3: รันบนเครื่อง WSL2 / Linux ส่วนตัว (แนะนำสำหรับ HP Victus 32GB + RTX 4050 6GB)](#track-3-รันบนเครื่อง-wsl2--linux-ส่วนตัว-แนะนำสำหรับ-hp-victus-32gb--rtx-4050-6gb)
    - [Track 4: รันบน AWS Cloud (งบ \$10–\$30 USD: S3 + ECR + `g6.xlarge` Spot L4)](#track-4-รันบน-aws-cloud-งบ-1030-usd-s3--ecr--g6xlarge-spot-l4)
  - [8. หนังสือและแหล่งเรียนรู้มาตรฐานที่ใช้อ้างอิงร่วม (Curated 2025–2026 References)](#8-หนังสือและแหล่งเรียนรู้มาตรฐานที่ใช้อ้างอิงร่วม-curated-20252026-references)
- [บทที่ 0: การเตรียมสภาพแวดล้อมวิศวกรรมและกลยุทธ์การเรียนแบบ Hybrid (Onboarding & 16GB RAM Local Setup)](#บทที่-0-การเตรียมสภาพแวดล้อมวิศวกรรมและกลยุทธ์การเรียนแบบ-hybrid-onboarding--16gb-ram-local-setup)
  - [1. ภาพรวมเส้นทางสายอาชีพและความคาดหวังที่สมจริง (Realistic Career Expectations)](#1-ภาพรวมเส้นทางสายอาชีพและความคาดหวังที่สมจริง-realistic-career-expectations)
    - [1.1 ทำไมองค์กรในไทยและทั่วโลกถึงต้องการตำแหน่งนี้อย่างเร่งด่วน?](#11-ทำไมองค์กรในไทยและทั่วโลกถึงต้องการตำแหน่งนี้อย่างเร่งด่วน)
    - [1.2 ความจริงใจต่อผู้เรียน: อะไรที่คุณจะทำได้จริง และอะไรที่ต้องสะสมเพิ่ม?](#12-ความจริงใจต่อผู้เรียน-อะไรที่คุณจะทำได้จริง-และอะไรที่ต้องสะสมเพิ่ม)
  - [2. สถาปัตยกรรมการเรียนแบบ Hybrid 85/15 และการป้องกันเครื่อง 16GB RAM ค้าง](#2-สถาปัตยกรรมการเรียนแบบ-hybrid-8515-และการป้องกันเครื่อง-16gb-ram-ค้าง)
    - [2.1 คณิตศาสตร์การจัดสรรหน่วยความจำบนเครื่อง RAM 16GB (Memory Budget Math)](#21-คณิตศาสตร์การจัดสรรหน่วยความจำบนเครื่อง-ram-16gb-memory-budget-math)
    - [2.2 การผูก Shared Model Cache (`HF_HOME`) เพื่อตัดเวลาดาวน์โหลดโมเดลซ้ำ](#22-การผูก-shared-model-cache-hf_home-เพื่อตัดเวลาดาวน์โหลดโมเดลซ้ำ)
  - [3. ขั้นตอนการติดตั้งเครื่องมือประจำเครื่อง (Step-by-Step Tooling Setup)](#3-ขั้นตอนการติดตั้งเครื่องมือประจำเครื่อง-step-by-step-tooling-setup)
    - [3.1 ติดตั้งแพ็กเกจพื้นฐานและ Docker Engine](#31-ติดตั้งแพ็กเกจพื้นฐานและ-docker-engine)
    - [3.2 ติดตั้ง `uv` (Astral Python Package & Environment Manager)](#32-ติดตั้ง-uv-astral-python-package--environment-manager)
    - [3.3 ติดตั้ง `kubectl`, `kind`, และ `helm` (Kubernetes Toolchain)](#33-ติดตั้ง-kubectl-kind-และ-helm-kubernetes-toolchain)
    - [3.4 ติดตั้ง `OpenTofu` (`tofu`) และ `Trivy` (IaC & Security Scanner)](#34-ติดตั้ง-opentofu-tofu-และ-trivy-iac--security-scanner)
  - [4. กฎความปลอดภัยในการเช่า Cloud GPU และการใช้ AWS / GCP Credit](#4-กฎความปลอดภัยในการเช่า-cloud-gpu-และการใช้-aws--gcp-credit)
    - [4.1 ข้อควรรู้ก่อนใช้ AWS / GCP Free Credit กับ GPU Quota](#41-ข้อควรรู้ก่อนใช้-aws--gcp-free-credit-กับ-gpu-quota)
    - [4.2 ข้อแตกต่างสำคัญระหว่างผู้ให้บริการ GPU แบบ Container vs แบบ Full VM](#42-ข้อแตกต่างสำคัญระหว่างผู้ให้บริการ-gpu-แบบ-container-vs-แบบ-full-vm)
    - [4.3 กฎเหล็ก 3 ข้อก่อนกดสร้าง Cloud GPU ทุกครั้ง (Zero-Surprise Billing Protocol)](#43-กฎเหล็ก-3-ข้อก่อนกดสร้าง-cloud-gpu-ทุกครั้ง-zero-surprise-billing-protocol)
  - [5. การตรวจสอบความพร้อมของเครื่องด้วย `make check-env`](#5-การตรวจสอบความพร้อมของเครื่องด้วย-make-check-env)
    - [5.1 เกณฑ์ผ่านของบทที่ 0 (Pass Criteria ก่อนเริ่มบทที่ 1)](#51-เกณฑ์ผ่านของบทที่-0-pass-criteria-ก่อนเริ่มบทที่-1)
    - [5.2 แบบประเมินความพร้อมก่อนเริ่ม (Pre-Flight Self-Assessment สำหรับผู้เปลี่ยนสาย)](#52-แบบประเมินความพร้อมก่อนเริ่ม-pre-flight-self-assessment-สำหรับผู้เปลี่ยนสาย)
- [บทที่ 0ข: รากฐานวิศวกรรมระบบสำหรับผู้เปลี่ยนสาย (Module 0: Core Infrastructure & AI Systems Fundamentals)](#บทที่-0ข-รากฐานวิศวกรรมระบบสำหรับผู้เปลี่ยนสาย-module-0-core-infrastructure--ai-systems-fundamentals)
  - [1. ภาพรวมบทเรียนและเป้าหมายเชิงสมรรถนะ (Chapter Overview & Learning Objectives)](#1-ภาพรวมบทเรียนและเป้าหมายเชิงสมรรถนะ-chapter-overview--learning-objectives)
    - [เป้าหมายเชิงสมรรถนะที่วัดผลได้ (Verifiable Learning Objectives)](#เป้าหมายเชิงสมรรถนะที่วัดผลได้-verifiable-learning-objectives)
  - [2. แผนภาพสถาปัตยกรรมรากฐานทั้ง 3 ชั้น (Core Architecture Diagrams)](#2-แผนภาพสถาปัตยกรรมรากฐานทั้ง-3-ชั้น-core-architecture-diagrams)
    - [2.1 สถาปัตยกรรม Container Isolation & PID 1 Signal Flow (Linux Kernel Layer)](#21-สถาปัตยกรรม-container-isolation--pid-1-signal-flow-linux-kernel-layer)
    - [2.2 สถาปัตยกรรม Kubernetes Control Plane vs Worker Node](#22-สถาปัตยกรรม-kubernetes-control-plane-vs-worker-node)
    - [2.3 สถาปัตยกรรมลำดับชั้นหน่วยความจำการ์ดจอ (GPU Hardware & Memory Hierarchy)](#23-สถาปัตยกรรมลำดับชั้นหน่วยความจำการ์ดจอ-gpu-hardware--memory-hierarchy)
  - [3. ทฤษฎีเจาะลึก คณิตศาสตร์วิศวกรรม และตาราง Trade-offs](#3-ทฤษฎีเจาะลึก-คณิตศาสตร์วิศวกรรม-และตาราง-trade-offs)
    - [3.1 Linux Containers, PID 1 Signals และ OOM Killer](#31-linux-containers-pid-1-signals-และ-oom-killer)
    - [3.2 Networking & Protocols สำหรับระบบ AI (TCP, DNS, SSE, gRPC, TLS)](#32-networking--protocols-สำหรับระบบ-ai-tcp-dns-sse-grpc-tls)
    - [3.3 Kubernetes Core, QoS Classes, CPU Throttling, RBAC และ Secrets](#33-kubernetes-core-qos-classes-cpu-throttling-rbac-และ-secrets)
    - [3.4 GPU Hardware & Transformer 101 (คณิตศาสตร์ก่อนเข้าบทที่ 2–3)](#34-gpu-hardware--transformer-101-คณิตศาสตร์ก่อนเข้าบทที่-23)
    - [3.5 Infrastructure as Code (IaC) Core: OpenTofu State & Drift](#35-infrastructure-as-code-iac-core-opentofu-state--drift)
  - [4. ปฏิบัติการ Hands-On Lab แบบ Step-by-Step (`labs/m0-fundamentals/`)](#4-ปฏิบัติการ-hands-on-lab-แบบ-step-by-step-labsm0-fundamentals)
    - [4.1 แล็บที่ 1: Linux PID 1 `SIGTERM` & cgroup OOMKiller (`01-linux-container-signals/`)](#41-แล็บที่-1-linux-pid-1-sigterm--cgroup-oomkiller-01-linux-container-signals)
    - [4.2 แล็บที่ 2: REST vs SSE Token Streaming (`02-networking-sse-dns/`)](#42-แล็บที่-2-rest-vs-sse-token-streaming-02-networking-sse-dns)
    - [4.3 แล็บที่ 3: Raw Kubernetes YAML, QoS & RBAC (`03-k8s-core-qos-rbac/`)](#43-แล็บที่-3-raw-kubernetes-yaml-qos--rbac-03-k8s-core-qos-rbac)
    - [4.4 แล็บที่ 4: Zero-GPU Transformer KV-Cache & Precision Lab (`04-transformer-kv-precision/`)](#44-แล็บที่-4-zero-gpu-transformer-kv-cache--precision-lab-04-transformer-kv-precision)
    - [4.5 แล็บที่ 5: OpenTofu State & Configuration Drift (`05-iac-state-drift/`)](#45-แล็บที่-5-opentofu-state--configuration-drift-05-iac-state-drift)
  - [5. การจำลองความล้มเหลวและการกู้คืน (Failure Injection & Chaos Drills)](#5-การจำลองความล้มเหลวและการกู้คืน-failure-injection--chaos-drills)
  - [6. Mid-Level Interview Fundamental Q&A (5 ข้อพร้อมเฉลย)](#6-mid-level-interview-fundamental-qa-5-ข้อพร้อมเฉลย)
    - [คำถามข้อที่ 1: ทำไมการตั้ง `CMD python3 app.py` ใน Dockerfile ถึงทำให้ระบบ AI เสียคำขอตอน Rolling Update?](#คำถามข้อที่-1-ทำไมการตั้ง-cmd-python3-apppy-ใน-dockerfile-ถึงทำให้ระบบ-ai-เสียคำขอตอน-rolling-update)
    - [คำถามข้อที่ 2: ทำไมผู้เชี่ยวชาญถึงแนะนำให้ตั้ง `memory requests == limits` แต่ระมัดระวังการตั้ง `cpu limits` บน AI Gateway / Tokenizer?](#คำถามข้อที่-2-ทำไมผู้เชี่ยวชาญถึงแนะนำให้ตั้ง-memory-requests--limits-แต่ระมัดระวังการตั้ง-cpu-limits-บน-ai-gateway--tokenizer)
    - [คำถามข้อที่ 3: อธิบายด้วยภาษาเข้าใจง่ายว่า KV-Cache คืออะไร และทำไมภาษาไทยถึงกิน KV-Cache มากกว่าภาษาอังกฤษ?](#คำถามข้อที่-3-อธิบายด้วยภาษาเข้าใจง่ายว่า-kv-cache-คืออะไร-และทำไมภาษาไทยถึงกิน-kv-cache-มากกว่าภาษาอังกฤษ)
    - [คำถามข้อที่ 4: ทำไม Production LLM Inference ถึงนิยม `BF16` มากกว่า `FP16` และ `AWQ` เหนือกว่า Naive `INT4` อย่างไร?](#คำถามข้อที่-4-ทำไม-production-llm-inference-ถึงนิยม-bf16-มากกว่า-fp16-และ-awq-เหนือกว่า-naive-int4-อย่างไร)
    - [คำถามข้อที่ 5: Kubernetes `Secret` ปลอดภัยแค่ไหนใน Production และ `OpenTofu` `terraform.tfstate` มีความเสี่ยงด้าน Security อย่างไร?](#คำถามข้อที่-5-kubernetes-secret-ปลอดภัยแค่ไหนใน-production-และ-opentofu-terraformtfstate-มีความเสี่ยงด้าน-security-อย่างไร)
  - [7. ตรวจสอบความสำเร็จของบทที่ 0ข (Verification, Deliverables & Resources)](#7-ตรวจสอบความสำเร็จของบทที่-0ข-verification-deliverables--resources)
    - [7.1 รายการไฟล์ส่งมอบใน `labs/m0-fundamentals/` (Deliverables)](#71-รายการไฟล์ส่งมอบใน-labsm0-fundamentals-deliverables)
    - [7.2 เกณฑ์ผ่าน (Pass Criteria Checklist)](#72-เกณฑ์ผ่าน-pass-criteria-checklist)
    - [7.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 0ข (Curated Verified Resources)](#73-แหล่งเรียนรู้อ้างอิงประจำบทที่-0ข-curated-verified-resources)
- [บทที่ 1: รากฐานระบบ AI ที่สร้างซ้ำได้จริง — Production Containers, Bounded Concurrency, CI/CD & Infrastructure as Code (Module 1)](#บทที่-1-รากฐานระบบ-ai-ที่สร้างซ้ำได้จริง--production-containers-bounded-concurrency-cicd--infrastructure-as-code-module-1)
  - [1. ภาพรวมบทเรียนและเป้าหมายเชิงสมรรถนะ (Chapter Overview & Learning Objectives)](#1-ภาพรวมบทเรียนและเป้าหมายเชิงสมรรถนะ-chapter-overview--learning-objectives-1)
    - [เป้าหมายเชิงสมรรถนะที่วัดผลได้ (Verifiable Learning Objectives)](#เป้าหมายเชิงสมรรถนะที่วัดผลได้-verifiable-learning-objectives-1)
  - [2. แผนภาพสถาปัตยกรรมและบริบทของระบบ (Architecture Diagram & System Context)](#2-แผนภาพสถาปัตยกรรมและบริบทของระบบ-architecture-diagram--system-context)
    - [2.1 สถาปัตยกรรมการแยกชั้น Container Image, Read-Only RootFS และ Shared Model Cache (`HF_HOME`)](#21-สถาปัตยกรรมการแยกชั้น-container-image-read-only-rootfs-และ-shared-model-cache-hf_home)
    - [2.2 สายพานอัตโนมัติ CI/CD และ Declarative OpenTofu Workflow](#22-สายพานอัตโนมัติ-cicd-และ-declarative-opentofu-workflow)
  - [3. ทฤษฎีเจาะลึก คณิตศาสตร์วิศวกรรม และตาราง Trade-offs (Deep-Dive Theory & Math)](#3-ทฤษฎีเจาะลึก-คณิตศาสตร์วิศวกรรม-และตาราง-trade-offs-deep-dive-theory--math)
    - [3.1 ทำไมห้ามฝัง (Bake) ไฟล์โมเดลขนาดใหญ่ลงใน Docker Image โดยตรง?](#31-ทำไมห้ามฝัง-bake-ไฟล์โมเดลขนาดใหญ่ลงใน-docker-image-โดยตรง)
    - [3.2 คณิตศาสตร์การจำกัดคิว (Bounded Concurrency, Little's Law & Load Shedding)](#32-คณิตศาสตร์การจำกัดคิว-bounded-concurrency-littles-law--load-shedding)
    - [3.3 Container Security Hardening สำหรับงาน AI (`Non-Root` & `Read-Only RootFS`)](#33-container-security-hardening-สำหรับงาน-ai-non-root--read-only-rootfs)
  - [4. ปฏิบัติการ Hands-On Lab แบบ Step-by-Step (Module 1 Lab)](#4-ปฏิบัติการ-hands-on-lab-แบบ-step-by-step-module-1-lab)
    - [4.1 โจทย์ธุรกิจและข้อจำกัด (Business Scenario & Constraints)](#41-โจทย์ธุรกิจและข้อจำกัด-business-scenario--constraints)
    - [4.2 เส้นทางที่ 1: `No-GPU Local Path ($0 — 16GB RAM Safe)` (เส้นทางหลัก)](#42-เส้นทางที่-1-no-gpu-local-path-0--16gb-ram-safe-เส้นทางหลัก)
    - [4.3 เส้นทางที่ 2: `Cloud L4 GPU Path (Policy Guardrail + AWS Optional Track)`](#43-เส้นทางที่-2-cloud-l4-gpu-path-policy-guardrail--aws-optional-track)
  - [5. การจำลองความล้มเหลวและการกู้คืน (Failure Injection & Chaos Engineering Drill)](#5-การจำลองความล้มเหลวและการกู้คืน-failure-injection--chaos-engineering-drill)
    - [5.1 Chaos Drill #1: จำลองอาการพังเมื่อลืมผูก Volume ให้ `HF_HOME` ภายใต้ `readOnlyRootFilesystem: true`](#51-chaos-drill-1-จำลองอาการพังเมื่อลืมผูก-volume-ให้-hf_home-ภายใต้-readonlyrootfilesystem-true)
    - [5.2 Chaos Drill #2: จำลอง Unbounded Traffic Spike และการป้องกันด้วย Load Shedding (`HTTP 429`)](#52-chaos-drill-2-จำลอง-unbounded-traffic-spike-และการป้องกันด้วย-load-shedding-http-429)
  - [6. โจทย์ปรับจูนประสิทธิภาพเชิงประจักษ์ (Measurable Optimization Exercise)](#6-โจทย์ปรับจูนประสิทธิภาพเชิงประจักษ์-measurable-optimization-exercise)
    - [ขั้นที่ 1: Baseline (สภาพก่อนปรับจูน — `Dockerfile.baseline`)](#ขั้นที่-1-baseline-สภาพก่อนปรับจูน--dockerfilebaseline)
    - [ขั้นที่ 2: Hypothesis (สมมติฐานเชิงวิศวกรรม)](#ขั้นที่-2-hypothesis-สมมติฐานเชิงวิศวกรรม)
    - [ขั้นที่ 3: Fix (การลงมือแก้ไขใน `Dockerfile` และ `app/main.py`)](#ขั้นที่-3-fix-การลงมือแก้ไขใน-dockerfile-และ-appmainpy)
    - [ขั้นที่ 4: Measure (ตารางเปรียบเทียบผลลัพธ์ Before vs After)](#ขั้นที่-4-measure-ตารางเปรียบเทียบผลลัพธ์-before-vs-after)
    - [ขั้นที่ 5: Explain (คำอธิบายกลไกภายในว่าทำไมจึงดีขึ้น)](#ขั้นที่-5-explain-คำอธิบายกลไกภายในว่าทำไมจึงดีขึ้น)
  - [7. Architecture Decision Record (ADR-001): Container Packaging, Runtime Security & Model Cache Strategy](#7-architecture-decision-record-adr-001-container-packaging-runtime-security--model-cache-strategy)
  - [8. Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers)
    - [คำถามข้อที่ 1: การแยก Model Weights ออกจาก Container Image และการรับมือคอขวดตอน Scale-up](#คำถามข้อที่-1-การแยก-model-weights-ออกจาก-container-image-และการรับมือคอขวดตอน-scale-up)
    - [คำถามข้อที่ 2: การตั้งค่า `runAsNonRoot` และ `readOnlyRootFilesystem` กับไลบรารี AI](#คำถามข้อที่-2-การตั้งค่า-runasnonroot-และ-readonlyrootfilesystem-กับไลบรารี-ai)
    - [คำถามข้อที่ 3: Bounded Queue (`HTTP 429`) vs Unbounded Queue และการแยก `/healthz` กับ `/readyz`](#คำถามข้อที่-3-bounded-queue-http-429-vs-unbounded-queue-และการแยก-healthz-กับ-readyz)
    - [คำถามข้อที่ 4: การออกแบบสายพาน CI/CD สำหรับ OpenTofu และการป้องกัน Configuration Drift](#คำถามข้อที่-4-การออกแบบสายพาน-cicd-สำหรับ-opentofu-และการป้องกัน-configuration-drift)
  - [9. การตรวจสอบผลลัพธ์อัตโนมัติ รายการส่งมอบ และเกณฑ์ผ่าน (Automated Verification, Deliverables & Pass Criteria Checklist)](#9-การตรวจสอบผลลัพธ์อัตโนมัติ-รายการส่งมอบ-และเกณฑ์ผ่าน-automated-verification-deliverables--pass-criteria-checklist)
    - [9.1 รายการไฟล์ส่งมอบใน `labs/m1-foundations/` (Deliverables)](#91-รายการไฟล์ส่งมอบใน-labsm1-foundations-deliverables)
    - [9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)](#92-เกณฑ์ผ่าน-pass-criteria-checklist)
    - [9.3 วิธีรันสคริปต์ตรวจผลลัพธ์อัตโนมัติ](#93-วิธีรันสคริปต์ตรวจผลลัพธ์อัตโนมัติ)
    - [9.4 แหล่งเรียนรู้อ้างอิงประจำบทที่ 1 (Curated Verified Resources)](#94-แหล่งเรียนรู้อ้างอิงประจำบทที่-1-curated-verified-resources)
    - [Paired Free External Labs & Unseen Drills](#paired-free-external-labs--unseen-drills)
- [บทที่ 2: การจัดการคลัสเตอร์ Kubernetes สำหรับงาน AI และการจัดสรรทรัพยากร GPU (Module 2)](#บทที่-2-การจัดการคลัสเตอร์-kubernetes-สำหรับงาน-ai-และการจัดสรรทรัพยากร-gpu-module-2)
  - [1. ภาพรวมบทเรียนและเป้าหมายเชิงสมรรถนะ (Chapter Overview & Learning Objectives)](#1-ภาพรวมบทเรียนและเป้าหมายเชิงสมรรถนะ-chapter-overview--learning-objectives-2)
    - [เป้าหมายเชิงสมรรถนะที่วัดผลได้ (Verifiable Learning Objectives)](#เป้าหมายเชิงสมรรถนะที่วัดผลได้-verifiable-learning-objectives-2)
  - [2. แผนภาพสถาปัตยกรรมและบริบทของระบบ (Architecture Diagram & System Context)](#2-แผนภาพสถาปัตยกรรมและบริบทของระบบ-architecture-diagram--system-context-1)
    - [2.1 วงจรชีวิตของ AI Pod บน Kubernetes: Probes ทั้ง 3 ชนิด และ Graceful Shutdown (`preStop`)](#21-วงจรชีวิตของ-ai-pod-บน-kubernetes-probes-ทั้ง-3-ชนิด-และ-graceful-shutdown-prestop)
    - [2.2 เปรียบเทียบสถาปัตยกรรม GPU Time-Slicing (L4/A10G) vs Hardware MIG (A100/H100)](#22-เปรียบเทียบสถาปัตยกรรม-gpu-time-slicing-l4a10g-vs-hardware-mig-a100h100)
  - [3. ทฤษฎีเจาะลึก คณิตศาสตร์วิศวกรรม และตาราง Trade-offs (Deep-Dive Theory & Math)](#3-ทฤษฎีเจาะลึก-คณิตศาสตร์วิศวกรรม-และตาราง-trade-offs-deep-dive-theory--math-1)
    - [3.1 คณิตศาสตร์การคำนวณหน่วยความจำการ์ดจอ (GPU VRAM Sizing Math สำหรับสถาปัตยกรรม GQA)](#31-คณิตศาสตร์การคำนวณหน่วยความจำการ์ดจอ-gpu-vram-sizing-math-สำหรับสถาปัตยกรรม-gqa)
    - [3.2 ทำไมช่วง Prefill ถึงเป็น Compute-Bound แต่ช่วง Decode ถึงเป็น Memory-Bandwidth-Bound?](#32-ทำไมช่วง-prefill-ถึงเป็น-compute-bound-แต่ช่วง-decode-ถึงเป็น-memory-bandwidth-bound)
    - [3.3 ตารางเปรียบเทียบกลไกการแชร์ GPU บน Kubernetes (Time-Slicing vs MIG vs MPS)](#33-ตารางเปรียบเทียบกลไกการแชร์-gpu-บน-kubernetes-time-slicing-vs-mig-vs-mps)
    - [3.4 ยุคใหม่ของการจัดสรร GPU: NVIDIA Device Plugin vs Kubernetes DRA (Dynamic Resource Allocation)](#34-ยุคใหม่ของการจัดสรร-gpu-nvidia-device-plugin-vs-kubernetes-dra-dynamic-resource-allocation)
  - [4. ปฏิบัติการ Hands-On Lab แบบ Step-by-Step (Module 2 Lab)](#4-ปฏิบัติการ-hands-on-lab-แบบ-step-by-step-module-2-lab)
    - [4.1 โจทย์ธุรกิจและข้อจำกัด (Business Scenario & Constraints)](#41-โจทย์ธุรกิจและข้อจำกัด-business-scenario--constraints-1)
    - [4.2 เส้นทางที่ 1: `No-GPU Local Path ($0 — Kind + Run:ai fake-gpu-operator)` (เส้นทางหลัก)](#42-เส้นทางที่-1-no-gpu-local-path-0--kind--runai-fake-gpu-operator-เส้นทางหลัก)
    - [4.3 เส้นทางที่ 2: `Cloud GPU VM Path (~$1.50 สำหรับ 2 ชม. — ทดสอบ Time-Slicing จริงบน NVIDIA L4)`](#43-เส้นทางที่-2-cloud-gpu-vm-path-150-สำหรับ-2-ชม--ทดสอบ-time-slicing-จริงบน-nvidia-l4)
  - [5. การจำลองความล้มเหลวและการกู้คืน (Failure Injection & Chaos Engineering Drill)](#5-การจำลองความล้มเหลวและการกู้คืน-failure-injection--chaos-engineering-drill-1)
    - [5.1 Chaos Drill #1: จำลองอาการ `CrashLoopBackOff` จากการตั้ง `livenessProbe` โดยไม่มี `startupProbe`](#51-chaos-drill-1-จำลองอาการ-crashloopbackoff-จากการตั้ง-livenessprobe-โดยไม่มี-startupprobe)
    - [5.2 Chaos Drill #2: ทดสอบการถอดถอนพอดงาน Batch อัตโนมัติด้วย `PriorityClass` (Pod Preemption)](#52-chaos-drill-2-ทดสอบการถอดถอนพอดงาน-batch-อัตโนมัติด้วย-priorityclass-pod-preemption)
  - [6. โจทย์ปรับจูนประสิทธิภาพเชิงประจักษ์ (Measurable Optimization Exercise)](#6-โจทย์ปรับจูนประสิทธิภาพเชิงประจักษ์-measurable-optimization-exercise-1)
    - [ขั้นที่ 1: Baseline (สภาพก่อนปรับจูน)](#ขั้นที่-1-baseline-สภาพก่อนปรับจูน)
    - [ขั้นที่ 2: Hypothesis (สมมติฐานเชิงวิศวกรรม)](#ขั้นที่-2-hypothesis-สมมติฐานเชิงวิศวกรรม-1)
    - [ขั้นที่ 3: Fix (การลงมือแก้ไขใน Helm Chart และ Time-Slicing ConfigMap)](#ขั้นที่-3-fix-การลงมือแก้ไขใน-helm-chart-และ-time-slicing-configmap)
    - [ขั้นที่ 4: Measure (ตารางเปรียบเทียบผลลัพธ์ Before vs After)](#ขั้นที่-4-measure-ตารางเปรียบเทียบผลลัพธ์-before-vs-after-1)
    - [ขั้นที่ 5: Explain (คำอธิบายกลไกภายในว่าทำไมจึงเกิด `502 Bad Gateway` เมื่อไม่มี `preStop`)](#ขั้นที่-5-explain-คำอธิบายกลไกภายในว่าทำไมจึงเกิด-502-bad-gateway-เมื่อไม่มี-prestop)
  - [7. Architecture Decision Record (ADR-002): GPU Sharing, Three-Tier Probes & Zero-Downtime Rollout Strategy](#7-architecture-decision-record-adr-002-gpu-sharing-three-tier-probes--zero-downtime-rollout-strategy)
  - [8. Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-1)
    - [คำถามข้อที่ 1: การคำนวณ VRAM สดและการแก้ปัญหาเมื่อโมเดลไม่พอดีกับการ์ดจอ](#คำถามข้อที่-1-การคำนวณ-vram-สดและการแก้ปัญหาเมื่อโมเดลไม่พอดีกับการ์ดจอ)
    - [คำถามข้อที่ 2: Compute-Bound (Prefill) vs Memory-Bandwidth-Bound (Decode) กับการเลือกซื้อ GPU](#คำถามข้อที่-2-compute-bound-prefill-vs-memory-bandwidth-bound-decode-กับการเลือกซื้อ-gpu)
    - [คำถามข้อที่ 3: ปัญหา CUDA Context & CUDA Graph Tax เมื่อทำ GPU Time-Slicing และการเทียบกับ MIG / MPS](#คำถามข้อที่-3-ปัญหา-cuda-context--cuda-graph-tax-เมื่อทำ-gpu-time-slicing-และการเทียบกับ-mig--mps)
    - [คำถามข้อที่ 4: กลยุทธ์ RollingUpdate เมื่อคลัสเตอร์มีจำนวน GPU พอดีเป๊ะ (Zero Spare GPUs)](#คำถามข้อที่-4-กลยุทธ์-rollingupdate-เมื่อคลัสเตอร์มีจำนวน-gpu-พอดีเป๊ะ-zero-spare-gpus)
    - [คำถามข้อที่ 5: การออกแบบ Kubernetes Probes ทั้ง 3 ตัวสำหรับโมเดลขนาดใหญ่](#คำถามข้อที่-5-การออกแบบ-kubernetes-probes-ทั้ง-3-ตัวสำหรับโมเดลขนาดใหญ่)
  - [9. การตรวจสอบผลลัพธ์อัตโนมัติ รายการส่งมอบ และเกณฑ์ผ่าน (Milestone Gate 1 & Pass Criteria Checklist)](#9-การตรวจสอบผลลัพธ์อัตโนมัติ-รายการส่งมอบ-และเกณฑ์ผ่าน-milestone-gate-1--pass-criteria-checklist)
    - [9.1 รายการไฟล์ส่งมอบใน `labs/m2-k8s-gpu/` (Deliverables)](#91-รายการไฟล์ส่งมอบใน-labsm2-k8s-gpu-deliverables)
    - [9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)](#92-เกณฑ์ผ่าน-pass-criteria-checklist-1)
    - [9.3 วิธีรันสคริปต์ตรวจผลลัพธ์อัตโนมัติ](#93-วิธีรันสคริปต์ตรวจผลลัพธ์อัตโนมัติ-1)
    - [9.4 แหล่งเรียนรู้อ้างอิงประจำบทที่ 2 (Curated Verified Resources)](#94-แหล่งเรียนรู้อ้างอิงประจำบทที่-2-curated-verified-resources)
    - [Paired Free External Labs & Unseen Drills](#paired-free-external-labs--unseen-drills-1)
- [บทที่ 3: การเพิ่มประสิทธิภาพเอ็นจินเสิร์ฟโมเดลด้วย `vLLM` (Model Serving & `vLLM` Optimization)](#บทที่-3-การเพิ่มประสิทธิภาพเอ็นจินเสิร์ฟโมเดลด้วย-vllm-model-serving--vllm-optimization)
  - [สารบัญ (Table of Contents)](#สารบัญ-table-of-contents)
  - [1. Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives)
    - [วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)](#วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ-competency-objectives)
  - [2. Architecture Overview](#2-architecture-overview)
    - [2.1 สถาปัตยกรรมภายในของ `vLLM` V1 Engine (Multiprocessing & Unified Scheduler)](#21-สถาปัตยกรรมภายในของ-vllm-v1-engine-multiprocessing--unified-scheduler)
    - [2.2 การเชื่อมต่อไร้รอยต่อจาก Helm Chart ในบทที่ 2 สู่การเสิร์ฟจริงในบทที่ 3](#22-การเชื่อมต่อไร้รอยต่อจาก-helm-chart-ในบทที่-2-สู่การเสิร์ฟจริงในบทที่-3)
  - [3. Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math)
    - [3.1 PagedAttention และการกำจัด Memory Fragmentation](#31-pagedattention-และการกำจัด-memory-fragmentation)
    - [3.2 พฤติกรรมเริ่มต้นของ `vLLM` V1 Engine (V1 Default Behaviors & Preemption)](#32-พฤติกรรมเริ่มต้นของ-vllm-v1-engine-v1-default-behaviors--preemption)
    - [3.3 คณิตศาสตร์การขยายขนาด KV-Cache Pool (Pure Binary `GiB`): ทำไม Quantization + `--gpu-memory-utilization` จึงเป็นตัวจริง (ไม่ใช่ `--max-model-len`)](#33-คณิตศาสตร์การขยายขนาด-kv-cache-pool-pure-binary-gib-ทำไม-quantization----gpu-memory-utilization-จึงเป็นตัวจริง-ไม่ใช่---max-model-len)
    - [3.4 คณิตศาสตร์เศรษฐศาสตร์ต่อหน่วย (Unit Economics: 1× L4 vs 2× L4 HA, Platform TCO & 2026 Market Nuance)](#34-คณิตศาสตร์เศรษฐศาสตร์ต่อหน่วย-unit-economics-1-l4-vs-2-l4-ha-platform-tco--2026-market-nuance)
    - [3.5 สถาปัตยกรรม Inference ยุค 2026: Native FP8, Disaggregated PD, Multi-GPU TP/MoE & Agentic Serving](#35-สถาปัตยกรรม-inference-ยุค-2026-native-fp8-disaggregated-pd-multi-gpu-tpmoe--agentic-serving)
  - [4. Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution)
    - [4.1 โครงสร้างไฟล์ใน `labs/m3-vllm/`](#41-โครงสร้างไฟล์ใน-labsm3-vllm)
    - [Path A: No-GPU Local Path (\$0 — รันบนเครื่อง Local 16GB RAM)](#path-a-no-gpu-local-path-0--รันบนเครื่อง-local-16gb-ram)
    - [Path A2: Local RTX 4050 6GB CUDA Path (\$0 — สำหรับเครื่อง HP Victus / WSL2)](#path-a2-local-rtx-4050-6gb-cuda-path-0--สำหรับเครื่อง-hp-victus--wsl2)
    - [Path B: Cloud L4 GPU Path (รันจริงบนการ์ด NVIDIA L4 24GB VRAM)](#path-b-cloud-l4-gpu-path-รันจริงบนการ์ด-nvidia-l4-24gb-vram)
  - [5. Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills)
    - [สถานการณ์จำลอง: KV-Cache Starvation & Preemption Thrashing Storm](#สถานการณ์จำลอง-kv-cache-starvation--preemption-thrashing-storm)
  - [6. Optimization Exercise](#6-optimization-exercise)
    - [1. Baseline (การวัดค่าตั้งต้น — Config A)](#1-baseline-การวัดค่าตั้งต้น--config-a)
    - [2. Hypothesis (การตั้งสมมติฐาน)](#2-hypothesis-การตั้งสมมติฐาน)
    - [3. Fix (การลงมือปรับจูน)](#3-fix-การลงมือปรับจูน)
    - [4. Measure (ตารางเปรียบเทียบผลการวัดค่า Config A vs B vs C vs D ที่ Concurrency = 32)](#4-measure-ตารางเปรียบเทียบผลการวัดค่า-config-a-vs-b-vs-c-vs-d-ที่-concurrency--32)
    - [5. Explain (การอธิบายผลลัพธ์เชิงกลไกฮาร์ดแวร์)](#5-explain-การอธิบายผลลัพธ์เชิงกลไกฮาร์ดแวร์)
  - [7. Architecture Decision Record (ADR) & Cost/Handoff Documentation](#7-architecture-decision-record-adr--costhandoff-documentation)
    - [สรุปเกณฑ์การส่งมอบงานจากทีม Model Serving สู่ทีม AI Gateway (M3 → M4 Handoff Contract)](#สรุปเกณฑ์การส่งมอบงานจากทีม-model-serving-สู่ทีม-ai-gateway-m3--m4-handoff-contract)
  - [8. Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-2)
    - [คำถามข้อที่ 1: PagedAttention & Memory Fragmentation](#คำถามข้อที่-1-pagedattention--memory-fragmentation)
    - [คำถามข้อที่ 2: พฤติกรรมเริ่มต้นของ `vLLM` V1 Engine และการจัดการ Preemption (`RECOMPUTE` vs `SWAP`)](#คำถามข้อที่-2-พฤติกรรมเริ่มต้นของ-vllm-v1-engine-และการจัดการ-preemption-recompute-vs-swap)
    - [คำถามข้อที่ 3: ความเข้าใจที่ถูกต้องเรื่อง `--max-model-len`, `--gpu-memory-utilization`, และ Quantization](#คำถามข้อที่-3-ความเข้าใจที่ถูกต้องเรื่อง---max-model-len---gpu-memory-utilization-และ-quantization)
    - [คำถามข้อที่ 4: การจูน Unified Chunked Prefill (`--max-num-batched-tokens`) เพื่อแลกเปลี่ยนระหว่าง TTFT กับ ITL](#คำถามข้อที่-4-การจูน-unified-chunked-prefill---max-num-batched-tokens-เพื่อแลกเปลี่ยนระหว่าง-ttft-กับ-itl)
    - [คำถามข้อที่ 5: การวิเคราะห์ Unit Economics และการตัดสินใจทางสถาปัตยกรรม (Build vs Buy)](#คำถามข้อที่-5-การวิเคราะห์-unit-economics-และการตัดสินใจทางสถาปัตยกรรม-build-vs-buy)
    - [คำถามข้อที่ 6 (2026 Extension): Disaggregated Prefill–Decode (PD) และการตรวจ Eval Gate หลัง Quantization](#คำถามข้อที่-6-2026-extension-disaggregated-prefilldecode-pd-และการตรวจ-eval-gate-หลัง-quantization)
  - [9. ตรวจสอบความสำเร็จของบทที่ 3 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-3-verification-command)
    - [9.1 รายการไฟล์ส่งมอบใน `labs/m3-vllm/` (Deliverables)](#91-รายการไฟล์ส่งมอบใน-labsm3-vllm-deliverables)
    - [9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)](#92-เกณฑ์ผ่าน-pass-criteria-checklist-2)
    - [9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 3 (Curated Verified Resources)](#93-แหล่งเรียนรู้อ้างอิงประจำบทที่-3-curated-verified-resources)
    - [Paired Free External Labs & Unseen Drills](#paired-free-external-labs--unseen-drills-2)
- [บทที่ 4: สถาปัตยกรรม AI Gateway, การจัดเส้นทางอัจฉริยะ และการกำกับดูแลระบบหลายผู้เช่า (AI Gateway, Intelligent Routing & Multi-Tenant Governance)](#บทที่-4-สถาปัตยกรรม-ai-gateway-การจัดเส้นทางอัจฉริยะ-และการกำกับดูแลระบบหลายผู้เช่า-ai-gateway-intelligent-routing--multi-tenant-governance)
  - [สารบัญ (Table of Contents)](#สารบัญ-table-of-contents-1)
  - [1. Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives-1)
    - [วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)](#วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ-competency-objectives-1)
  - [2. Architecture Overview](#2-architecture-overview-1)
    - [2.1 สถาปัตยกรรมระบบเต็มรูปแบบ: `LiteLLM Proxy` + `Kubernetes Gateway API Inference Extension (EPP)`](#21-สถาปัตยกรรมระบบเต็มรูปแบบ-litellm-proxy--kubernetes-gateway-api-inference-extension-epp)
    - [2.2 กลไกการทำงานของ Kubernetes Gateway API Inference Extension (`InferencePool` v1, `InferenceObjective`, และ `EPP`)](#22-กลไกการทำงานของ-kubernetes-gateway-api-inference-extension-inferencepool-v1-inferenceobjective-และ-epp)
  - [3. Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math-1)
    - [3.1 สมการการให้คะแนนของ Endpoint Picker (EPP Routing Score Math)](#31-สมการการให้คะแนนของ-endpoint-picker-epp-routing-score-math)
    - [3.2 คณิตศาสตร์ความคุ้มค่าของ Response Caching บน AI Gateway (Cache Hit Savings Math)](#32-คณิตศาสตร์ความคุ้มค่าของ-response-caching-บน-ai-gateway-cache-hit-savings-math)
    - [3.3 คณิตศาสตร์พายุการลองซ้ำ (Retry Amplification Math) และการตั้งค่า Failover อย่างปลอดภัย](#33-คณิตศาสตร์พายุการลองซ้ำ-retry-amplification-math-และการตั้งค่า-failover-อย่างปลอดภัย)
    - [3.4 คณิตศาสตร์การตรวจสอบเลขบัตรประชาชนไทย 13 หลัก (PDPA PII Masking & OWASP LLM Top 10 2025)](#34-คณิตศาสตร์การตรวจสอบเลขบัตรประชาชนไทย-13-หลัก-pdpa-pii-masking--owasp-llm-top-10-2025)
  - [4. Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution-1)
    - [4.1 โครงสร้างไฟล์ใน `labs/m4-gateway/`](#41-โครงสร้างไฟล์ใน-labsm4-gateway)
    - [Path A: No-GPU Local Path (\$0 — รันด้วย `mock_vllm_server` บนเครื่อง Local 16GB RAM)](#path-a-no-gpu-local-path-0--รันด้วย-mock_vllm_server-บนเครื่อง-local-16gb-ram)
    - [Path B: Cloud L4 GPU Path (รันจริงร่วมกับ `vLLM` บนการ์ด NVIDIA L4)](#path-b-cloud-l4-gpu-path-รันจริงร่วมกับ-vllm-บนการ์ด-nvidia-l4)
  - [5. Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills-1)
    - [Drill 1: Primary Engine Blackhole / Latency Spike (> 5.0s)](#drill-1-primary-engine-blackhole--latency-spike--50s)
    - [Drill 2: Quota Flood & PDPA Thai National ID Leak Attempt](#drill-2-quota-flood--pdpa-thai-national-id-leak-attempt)
  - [6. Optimization Exercise](#6-optimization-exercise-1)
    - [1. Baseline (การกระจายโหลดแบบ Round-Robin ไร้แคชและไร้ Timeout Guard)](#1-baseline-การกระจายโหลดแบบ-round-robin-ไร้แคชและไร้-timeout-guard)
    - [2. Hypothesis (การตั้งสมมติฐาน)](#2-hypothesis-การตั้งสมมติฐาน-1)
    - [3. Fix (การลงมือปรับจูน)](#3-fix-การลงมือปรับจูน-1)
    - [4. Measure (ตารางเปรียบเทียบผลลัพธ์จากแบบจำลองและชุดทดสอบ)](#4-measure-ตารางเปรียบเทียบผลลัพธ์จากแบบจำลองและชุดทดสอบ)
    - [5. Explain (การอธิบายผลลัพธ์เชิงวิศวกรรม)](#5-explain-การอธิบายผลลัพธ์เชิงวิศวกรรม)
  - [7. Architecture Decision Record (ADR) & Cost/Handoff Documentation](#7-architecture-decision-record-adr--costhandoff-documentation-1)
    - [ADR-003: การเลือกใช้ `LiteLLM Proxy` ร่วมกับ Kubernetes Gateway API Inference Extension สำหรับระบบ AI Gateway หลายผู้เช่า](#adr-003-การเลือกใช้-litellm-proxy-ร่วมกับ-kubernetes-gateway-api-inference-extension-สำหรับระบบ-ai-gateway-หลายผู้เช่า)
  - [8. Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-3)
    - [คำถามข้อที่ 1: ทำไม Round-Robin / Least-Connections ถึงล้มเหลวกับ LLM และการแก้ปัญหาด้วย Kubernetes Gateway API Inference Extension (`EPP`)](#คำถามข้อที่-1-ทำไม-round-robin--least-connections-ถึงล้มเหลวกับ-llm-และการแก้ปัญหาด้วย-kubernetes-gateway-api-inference-extension-epp)
    - [คำถามข้อที่ 2: การป้องกัน Retry Storm และการตั้งค่า Timeout สำหรับ SSE Streaming](#คำถามข้อที่-2-การป้องกัน-retry-storm-และการตั้งค่า-timeout-สำหรับ-sse-streaming)
    - [คำถามข้อที่ 3: การออกแบบระบบจำกัดโควตาหลายผู้เช่า (RPM vs TPM Rate Limiting)](#คำถามข้อที่-3-การออกแบบระบบจำกัดโควตาหลายผู้เช่า-rpm-vs-tpm-rate-limiting)
    - [คำถามข้อที่ 4: การออกแบบชั้นป้องกันข้อมูลส่วนบุคคล (PDPA PII Masking & OWASP LLM Top 10 2025)](#คำถามข้อที่-4-การออกแบบชั้นป้องกันข้อมูลส่วนบุคคล-pdpa-pii-masking--owasp-llm-top-10-2025)
  - [9. ตรวจสอบความสำเร็จของบทที่ 4 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-4-verification-command)
    - [9.1 รายการไฟล์ส่งมอบใน `labs/m4-gateway/` (Deliverables)](#91-รายการไฟล์ส่งมอบใน-labsm4-gateway-deliverables)
    - [9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)](#92-เกณฑ์ผ่าน-pass-criteria-checklist-3)
    - [9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 4 (Curated Verified Resources)](#93-แหล่งเรียนรู้อ้างอิงประจำบทที่-4-curated-verified-resources)
    - [Paired Free External Labs & Unseen Drills](#paired-free-external-labs--unseen-drills-3)
- [บทที่ 5: ระบบสังเกตการณ์ระดับลึก, การขยายขนาดอัตโนมัติด้วย KEDA และวิศวกรรมความน่าเชื่อถือสำหรับ AI (AI Observability, GPU Telemetry, KEDA Autoscaling & SRE)](#บทที่-5-ระบบสังเกตการณ์ระดับลึก-การขยายขนาดอัตโนมัติด้วย-keda-และวิศวกรรมความน่าเชื่อถือสำหรับ-ai-ai-observability-gpu-telemetry-keda-autoscaling--sre)
  - [สารบัญ (Table of Contents)](#สารบัญ-table-of-contents-2)
  - [1. Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives-2)
    - [วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)](#วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ-competency-objectives-2)
  - [2. Architecture Overview](#2-architecture-overview-2)
    - [2.1 สถาปัตยกรรม Full-Stack AI Observability & KEDA Autoscaling Loop](#21-สถาปัตยกรรม-full-stack-ai-observability--keda-autoscaling-loop)
  - [3. Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math-2)
    - [3.1 การผ่าตัดเมทริกซ์การ์ดจอ NVIDIA DCGM: ทำไม `DCGM_FI_DEV_GPU_UTIL` ถึงหลอกตาวิศวกร?](#31-การผ่าตัดเมทริกซ์การ์ดจอ-nvidia-dcgm-ทำไม-dcgm_fi_dev_gpu_util-ถึงหลอกตาวิศวกร)
    - [3.2 คณิตศาสตร์ของ PromQL สำหรับ `vLLM` V1 Histograms และ Counters](#32-คณิตศาสตร์ของ-promql-สำหรับ-vllm-v1-histograms-และ-counters)
    - [3.3 คณิตศาสตร์การขยายขนาดด้วย KEDA (`ScaledObject`) และ Error Budget Burn Rate](#33-คณิตศาสตร์การขยายขนาดด้วย-keda-scaledobject-และ-error-budget-burn-rate)
    - [3.4 มาตรฐาน OpenTelemetry GenAI Semantic Conventions Schema](#34-มาตรฐาน-opentelemetry-genai-semantic-conventions-schema)
  - [4. Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution-2)
    - [4.1 โครงสร้างไฟล์ใน `labs/m5-observability-sre/`](#41-โครงสร้างไฟล์ใน-labsm5-observability-sre)
    - [Path A: No-GPU Local Path (\$0 — รันบนเครื่อง Local 16GB RAM ด้วย `mock_vllm_server` + KEDA Simulator)](#path-a-no-gpu-local-path-0--รันบนเครื่อง-local-16gb-ram-ด้วย-mock_vllm_server--keda-simulator)
    - [Path B: Cloud L4 GPU Path (รันพร้อม NVIDIA DCGM Exporter จริงบนโหนดการ์ดจอ L4)](#path-b-cloud-l4-gpu-path-รันพร้อม-nvidia-dcgm-exporter-จริงบนโหนดการ์ดจอ-l4)
  - [5. Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills-2)
    - [สถานการณ์จำลอง: 10x Traffic Surge & KV-Cache Saturation Incident (`INC-2026-1111`)](#สถานการณ์จำลอง-10x-traffic-surge--kv-cache-saturation-incident-inc-2026-1111)
  - [6. Optimization Exercise](#6-optimization-exercise-2)
    - [1. Baseline (การใช้ CPU-based HPA และไม่มี Shared `HF_HOME` Volume Cache)](#1-baseline-การใช้-cpu-based-hpa-และไม่มี-shared-hf_home-volume-cache)
    - [2. Hypothesis (การตั้งสมมติฐาน)](#2-hypothesis-การตั้งสมมติฐาน-2)
    - [3. Fix (การลงมือปรับจูน)](#3-fix-การลงมือปรับจูน-2)
    - [4. Measure (ตารางเปรียบเทียบผลลัพธ์ Before vs After)](#4-measure-ตารางเปรียบเทียบผลลัพธ์-before-vs-after)
    - [5. Explain (การอธิบายผลลัพธ์เชิงวิศวกรรม)](#5-explain-การอธิบายผลลัพธ์เชิงวิศวกรรม-1)
  - [7. Architecture Decision Record (ADR), Production Runbook & Blameless Postmortem](#7-architecture-decision-record-adr-production-runbook--blameless-postmortem)
    - [7.1 เอกสารการตัดสินใจทางสถาปัตยกรรม (`ADR-004`: AI Observability & KEDA Autoscaling)](#71-เอกสารการตัดสินใจทางสถาปัตยกรรม-adr-004-ai-observability--keda-autoscaling)
    - [7.2 เอกสารคู่มือปฏิบัติการกู้คืนระบบ (Production Incident Runbook: `RB-AI-005`)](#72-เอกสารคู่มือปฏิบัติการกู้คืนระบบ-production-incident-runbook-rb-ai-005)
    - [7.3 รายงานการทบทวนหลังเกิดเหตุแบบไม่กล่าวโทษตัวบุคคล (Blameless Postmortem: `PM-2026-1111`)](#73-รายงานการทบทวนหลังเกิดเหตุแบบไม่กล่าวโทษตัวบุคคล-blameless-postmortem-pm-2026-1111)
  - [8. Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-4)
    - [คำถามข้อที่ 1: ความแตกต่างของ `DCGM_FI_DEV_GPU_UTIL` vs `DCGM_FI_PROF_SM_ACTIVE` และ `DRAM_ACTIVE`](#คำถามข้อที่-1-ความแตกต่างของ-dcgm_fi_dev_gpu_util-vs-dcgm_fi_prof_sm_active-และ-dram_active)
    - [คำถามข้อที่ 2: ทำไมต้องใช้ KEDA ที่ผูกกับ `vllm:num_requests_waiting` และ `vllm:kv_cache_usage_perc` แทน CPU/Memory HPA](#คำถามข้อที่-2-ทำไมต้องใช้-keda-ที่ผูกกับ-vllmnum_requests_waiting-และ-vllmkv_cache_usage_perc-แทน-cpumemory-hpa)
    - [คำถามข้อที่ 3: การแก้ปัญหา Cold-Start Time ตอน Autoscale และการป้องกันคำขอหลุดตอน Scale-In](#คำถามข้อที่-3-การแก้ปัญหา-cold-start-time-ตอน-autoscale-และการป้องกันคำขอหลุดตอน-scale-in)
    - [คำถามข้อที่ 4: การคำนวณ PromQL สำหรับ Prefix Cache Hit Rate และ TTFT p95 ใน `vLLM` V1](#คำถามข้อที่-4-การคำนวณ-promql-สำหรับ-prefix-cache-hit-rate-และ-ttft-p95-ใน-vllm-v1)
    - [คำถามข้อที่ 5: การวินิจฉัยเหตุการณ์ Prefix Cache Hit Rate ตกเป็น 0% อย่างกะทันหัน](#คำถามข้อที่-5-การวินิจฉัยเหตุการณ์-prefix-cache-hit-rate-ตกเป็น-0-อย่างกะทันหัน)
  - [9. ตรวจสอบความสำเร็จของบทที่ 5 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-5-verification-command)
    - [9.1 รายการไฟล์ส่งมอบใน `labs/m5-observability-sre/` (Deliverables)](#91-รายการไฟล์ส่งมอบใน-labsm5-observability-sre-deliverables)
    - [9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)](#92-เกณฑ์ผ่าน-pass-criteria-checklist-4)
    - [9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 5 (Curated Verified Resources)](#93-แหล่งเรียนรู้อ้างอิงประจำบทที่-5-curated-verified-resources)
    - [Paired Free External Labs & Unseen Drills](#paired-free-external-labs--unseen-drills-4)
- [บทที่ 6: โปรเจกต์จบระดับวิศวกรอาชีพ — แพลตฟอร์ม `Project SiamShield AI` (End-to-End Multi-Tier Enterprise AI Platform Capstone)](#บทที่-6-โปรเจกต์จบระดับวิศวกรอาชีพ--แพลตฟอร์ม-project-siamshield-ai-end-to-end-multi-tier-enterprise-ai-platform-capstone)
  - [สารบัญ (Table of Contents)](#สารบัญ-table-of-contents-3)
  - [1. Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives-3)
    - [โจทย์ทางธุรกิจและข้อจำกัดทางวิศวกรรมของ `Project SiamShield AI`](#โจทย์ทางธุรกิจและข้อจำกัดทางวิศวกรรมของ-project-siamshield-ai)
    - [วัตถุประสงค์การเรียนรู้และ 5 ชิ้นงานพอร์ตโฟลิโอ (5 Program DoDs)](#วัตถุประสงค์การเรียนรู้และ-5-ชิ้นงานพอร์ตโฟลิโอ-5-program-dods)
  - [2. Architecture Overview](#2-architecture-overview-3)
    - [แผนภาพสถาปัตยกรรม End-to-End ของ `Project SiamShield AI`](#แผนภาพสถาปัตยกรรม-end-to-end-ของ-project-siamshield-ai)
  - [3. Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math-3)
    - [3.1 ทฤษฎีการแยกโหลด 2 ระดับ (Two-Tier Workload Isolation Strategies)](#31-ทฤษฎีการแยกโหลด-2-ระดับ-two-tier-workload-isolation-strategies)
    - [3.2 คณิตศาสตร์การจัดสรรงบประมาณเวลาแฝง 2 ระดับ (Multi-Tier Latency Budget Breakdown Math)](#32-คณิตศาสตร์การจัดสรรงบประมาณเวลาแฝง-2-ระดับ-multi-tier-latency-budget-breakdown-math)
  - [4. Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution-3)
    - [4.1 โครงสร้างไฟล์ใน `labs/m6-capstone-siamshield/` (ครบทั้ง 5 DoDs)](#41-โครงสร้างไฟล์ใน-labsm6-capstone-siamshield-ครบทั้ง-5-dods)
    - [Path A: No-GPU Local Path (\$0 — รันและตรวจสอบครบทุก DoD บนเครื่อง Local 16GB RAM)](#path-a-no-gpu-local-path-0--รันและตรวจสอบครบทุก-dod-บนเครื่อง-local-16gb-ram)
    - [Path B: Cloud L4 GPU Path (รันโปรเจกต์จบจริงบนคลัสเตอร์ NVIDIA L4)](#path-b-cloud-l4-gpu-path-รันโปรเจกต์จบจริงบนคลัสเตอร์-nvidia-l4)
  - [5. Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills-3)
    - [สถานการณ์จำลองระดับ Capstone: Multi-Fault Compound Incident ("The Perfect Storm")](#สถานการณ์จำลองระดับ-capstone-multi-fault-compound-incident-the-perfect-storm)
  - [6. Optimization Exercise](#6-optimization-exercise-3)
    - [1. Baseline (Unisolated Single-Tier BF16 Stack)](#1-baseline-unisolated-single-tier-bf16-stack)
    - [2. Hypothesis (สมมติฐานการปรับจูนแบบบูรณาการ)](#2-hypothesis-สมมติฐานการปรับจูนแบบบูรณาการ)
    - [3. Fix (การลงมือปรับจูนครบทั้ง 4 เลเยอร์)](#3-fix-การลงมือปรับจูนครบทั้ง-4-เลเยอร์)
    - [4. Measure (ตารางเปรียบเทียบผลลัพธ์ End-to-End ภายใต้โหลดผสม Realtime + Batch Flood)](#4-measure-ตารางเปรียบเทียบผลลัพธ์-end-to-end-ภายใต้โหลดผสม-realtime--batch-flood)
    - [5. Explain (การอธิบายผลลัพธ์เชิงสถาปัตยกรรม)](#5-explain-การอธิบายผลลัพธ์เชิงสถาปัตยกรรม)
  - [7. Architecture Decision Record (ADR) & Capstone Design Documentation](#7-architecture-decision-record-adr--capstone-design-documentation)
  - [8. Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-5)
    - [คำถามข้อที่ 1: การออกแบบระบบแยกโหลด `tier-realtime` กับ `tier-batch` ภายใต้งบการ์ดจอจำกัด (1–2× L4 GPUs)](#คำถามข้อที่-1-การออกแบบระบบแยกโหลด-tier-realtime-กับ-tier-batch-ภายใต้งบการ์ดจอจำกัด-12-l4-gpus)
    - [คำถามข้อที่ 2: การไล่เรียงเส้นทางชีวิตของ 1 คำขอ (End-to-End Request Lifecycle Walkthrough)](#คำถามข้อที่-2-การไล่เรียงเส้นทางชีวิตของ-1-คำขอ-end-to-end-request-lifecycle-walkthrough)
    - [คำถามข้อที่ 3: การพิสูจน์ความเชื่อมโยงระหว่างการทำ PDPA PII Masking กับการเพิ่มอัตรา Cache Hit](#คำถามข้อที่-3-การพิสูจน์ความเชื่อมโยงระหว่างการทำ-pdpa-pii-masking-กับการเพิ่มอัตรา-cache-hit)
    - [คำถามข้อที่ 4: การออกแบบและป้องกันจุดอ่อนของระบบ Autoscaling บน Kubernetes สำหรับโมเดลขนาดใหญ่](#คำถามข้อที่-4-การออกแบบและป้องกันจุดอ่อนของระบบ-autoscaling-บน-kubernetes-สำหรับโมเดลขนาดใหญ่)
    - [คำถามข้อที่ 5: การวิเคราะห์ความคุ้มค่าทางการเงินเมื่อต้องขยายระบบจาก 2 GPUs ไปสู่ 20 GPUs](#คำถามข้อที่-5-การวิเคราะห์ความคุ้มค่าทางการเงินเมื่อต้องขยายระบบจาก-2-gpus-ไปสู่-20-gpus)
  - [9. Capstone Evaluation Rubric (Mapped to 5 Program DoDs)](#9-capstone-evaluation-rubric-mapped-to-5-program-dods)
  - [10. ตรวจสอบความสำเร็จของโปรเจกต์จบ (Capstone Verification Command)](#10-ตรวจสอบความสำเร็จของโปรเจกต์จบ-capstone-verification-command)
    - [10.1 รายการไฟล์ส่งมอบใน `labs/m6-capstone-siamshield/` (Deliverables)](#101-รายการไฟล์ส่งมอบใน-labsm6-capstone-siamshield-deliverables)
    - [10.2 เกณฑ์ผ่าน (Pass Criteria Checklist)](#102-เกณฑ์ผ่าน-pass-criteria-checklist)
    - [10.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 6 (Curated Verified Resources)](#103-แหล่งเรียนรู้อ้างอิงประจำบทที่-6-curated-verified-resources)
    - [Paired Free External Labs & Unseen Drills](#paired-free-external-labs--unseen-drills-5)
- [บทที่ 7: AI Cluster Scheduling & Training Infrastructure — Kubernetes Kueue, Dynamic Resource Allocation (DRA) และ Slurm](#บทที่-7-ai-cluster-scheduling--training-infrastructure--kubernetes-kueue-dynamic-resource-allocation-dra-และ-slurm)
  - [สารบัญ (Table of Contents)](#สารบัญ-table-of-contents-4)
  - [1. Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives-4)
    - [วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)](#วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ-competency-objectives-3)
  - [2. Architecture Overview](#2-architecture-overview-4)
    - [2.1 สถาปัตยกรรม Kueue Multi-Tenant Admission และ Kubernetes DRA](#21-สถาปัตยกรรม-kueue-multi-tenant-admission-และ-kubernetes-dra)
    - [2.2 เปรียบเทียบ Control Plane: Slurm HPC vs Kubernetes + Kueue](#22-เปรียบเทียบ-control-plane-slurm-hpc-vs-kubernetes--kueue)
  - [3. Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math-4)
    - [3.1 Effective Training Goodput และ Young-Daly Optimal Checkpoint Interval](#31-effective-training-goodput-และ-young-daly-optimal-checkpoint-interval)
    - [3.2 Cohort Borrowing, Preemption Headroom และ Gang Scheduling](#32-cohort-borrowing-preemption-headroom-และ-gang-scheduling)
    - [3.3 Ring-AllReduce Communication Volume สำหรับ Distributed Training](#33-ring-allreduce-communication-volume-สำหรับ-distributed-training)
    - [3.4 ตารางเปรียบเทียบทางเลือก (Trade-off Matrices)](#34-ตารางเปรียบเทียบทางเลือก-trade-off-matrices)
  - [4. Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution-4)
    - [Business Scenario & Engineering Constraints](#business-scenario--engineering-constraints)
    - [4.1 โครงสร้างไฟล์ใน `labs/m7-cluster-training/`](#41-โครงสร้างไฟล์ใน-labsm7-cluster-training)
    - [Path A: `No-GPU Local Path ($0 — 16GB RAM Safe)`](#path-a-no-gpu-local-path-0--16gb-ram-safe)
    - [Path B: `Cloud L4 GPU Path (~$0.60–$0.80/hr)`](#path-b-cloud-l4-gpu-path-060080hr)
  - [5. Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills-4)
    - [Drill 1: Bad GPU Node Drain (จำลองการ์ดจอพัง `Xid 79` / ECC Error)](#drill-1-bad-gpu-node-drain-จำลองการ์ดจอพัง-xid-79--ecc-error)
    - [Drill 2: Cohort Borrowing Reclaim & Priority Preemption](#drill-2-cohort-borrowing-reclaim--priority-preemption)
  - [6. Optimization Exercise](#6-optimization-exercise-4)
    - [1. Baseline](#1-baseline)
    - [2. Hypothesis](#2-hypothesis)
    - [3. Fix](#3-fix)
    - [4. Measure (Before vs After)](#4-measure-before-vs-after)
    - [5. Explain](#5-explain)
  - [7. Architecture Decision Record (ADR-005)](#7-architecture-decision-record-adr-005)
  - [8. Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-6)
    - [คำถามข้อที่ 1: ทำไม Default Kubernetes Scheduler ถึงเกิด Deadlock กับ Multi-Node Training และ Kueue แก้ปัญหานี้อย่างไร?](#คำถามข้อที่-1-ทำไม-default-kubernetes-scheduler-ถึงเกิด-deadlock-กับ-multi-node-training-และ-kueue-แก้ปัญหานี้อย่างไร)
    - [คำถามข้อที่ 2: การตั้ง `borrowingLimit` และ `reclaimWithinCohort: Any` มีความสำคัญอย่างไรในคลัสเตอร์หลายทีม?](#คำถามข้อที่-2-การตั้ง-borrowinglimit-และ-reclaimwithincohort-any-มีความสำคัญอย่างไรในคลัสเตอร์หลายทีม)
    - [คำถามข้อที่ 3: Kubernetes DRA (`resource.k8s.io/v1` GA / `v1beta1`) เหนือกว่า NVIDIA Device Plugin Time-Slicing อย่างไร?](#คำถามข้อที่-3-kubernetes-dra-resourcek8siov1-ga--v1beta1-เหนือกว่า-nvidia-device-plugin-time-slicing-อย่างไร)
    - [คำถามข้อที่ 4: ทำไมการฝึก Slurm (`sinfo`, `sbatch`, `scontrol`) จึงยังจำเป็นสำหรับ AI Infrastructure Engineer ในยุค Kubernetes?](#คำถามข้อที่-4-ทำไมการฝึก-slurm-sinfo-sbatch-scontrol-จึงยังจำเป็นสำหรับ-ai-infrastructure-engineer-ในยุค-kubernetes)
    - [คำถามข้อที่ 5: หากคำนวณพบว่า Effective Goodput ตกเหลือ 66% ทั้งที่ GPU ไม่ได้ช้าลง คุณจะตรวจสอบและจูนค่าใดเป็นอันดับแรก?](#คำถามข้อที่-5-หากคำนวณพบว่า-effective-goodput-ตกเหลือ-66-ทั้งที่-gpu-ไม่ได้ช้าลง-คุณจะตรวจสอบและจูนค่าใดเป็นอันดับแรก)
  - [9. ตรวจสอบความสำเร็จของบทที่ 7 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-7-verification-command)
    - [9.1 รายการไฟล์ส่งมอบใน `labs/m7-cluster-training/` (Deliverables)](#91-รายการไฟล์ส่งมอบใน-labsm7-cluster-training-deliverables)
    - [9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)](#92-เกณฑ์ผ่าน-pass-criteria-checklist-5)
    - [9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 7 (Curated Verified Resources)](#93-แหล่งเรียนรู้อ้างอิงประจำบทที่-7-curated-verified-resources)
    - [Paired Free External Labs & Unseen Drills](#paired-free-external-labs--unseen-drills-6)
- [ภาคผนวก (Appendices)](#ภาคผนวก-appendices)
  - [ภาคผนวก ก: รวมแหล่งเรียนรู้อ้างอิงฉบับสมบูรณ์ครบทุก Module (Consolidated Curated Verified Resources: M0–M7)](#ภาคผนวก-ก-รวมแหล่งเรียนรู้อ้างอิงฉบับสมบูรณ์ครบทุก-module-consolidated-curated-verified-resources-m0m7)
    - [Module 0: สภาพแวดล้อมวิศวกรรม, 16GB RAM Strategy & มาตรฐานกลาง (`chapters/00`)](#module-0-สภาพแวดล้อมวิศวกรรม-16gb-ram-strategy--มาตรฐานกลาง-chapters00)
    - [Module 1: Production Containers, Bounded Concurrency, CI/CD & IaC (`chapters/01`)](#module-1-production-containers-bounded-concurrency-cicd--iac-chapters01)
    - [Module 2: Kubernetes GPU Orchestration, VRAM Sizing & Time-Slicing (`chapters/02`)](#module-2-kubernetes-gpu-orchestration-vram-sizing--time-slicing-chapters02)
    - [Module 3: `vLLM` V1 Internals, Prefix Caching, Quantization & FinOps (`chapters/03`)](#module-3-vllm-v1-internals-prefix-caching-quantization--finops-chapters03)
    - [Module 4: `LiteLLM` AI Gateway, K8s `InferencePool`/`EPP` & PDPA Guardrails (`chapters/04`)](#module-4-litellm-ai-gateway-k8s-inferencepoolepp--pdpa-guardrails-chapters04)
    - [Module 5: NVIDIA DCGM Telemetry, Prometheus, KEDA & SRE Drills (`chapters/05`)](#module-5-nvidia-dcgm-telemetry-prometheus-keda--sre-drills-chapters05)
    - [Module 6: Capstone — `Project SiamShield AI` (`chapters/06`)](#module-6-capstone--project-siamshield-ai-chapters06)
    - [Module 7: AI Cluster Scheduling — Kueue, DRA & Slurm (`chapters/07`)](#module-7-ai-cluster-scheduling--kueue-dra--slurm-chapters07)
  - [ภาคผนวก ข: ตารางตรวจสอบเกณฑ์ผ่าน 5 Definitions of Done (5 DoDs Traceability & Verification Matrix)](#ภาคผนวก-ข-ตารางตรวจสอบเกณฑ์ผ่าน-5-definitions-of-done-5-dods-traceability--verification-matrix)
    - [ชุดคำสั่งตรวจสอบอัตโนมัติครบทั้งเล่ม (Complete Verification Suite Commands)](#ชุดคำสั่งตรวจสอบอัตโนมัติครบทั้งเล่ม-complete-verification-suite-commands)
    - [เงื่อนไขตกอัตโนมัติที่ต้องเฝ้าระวังเป็นพิเศษ (Mandatory Auto-Fail Checklist)](#เงื่อนไขตกอัตโนมัติที่ต้องเฝ้าระวังเป็นพิเศษ-mandatory-auto-fail-checklist)
  - [ภาคผนวก ค: แผนการเรียนรู้แบบผสมผสาน 24 สัปดาห์ (24-Week Hybrid Pathway)](#ภาคผนวก-ค-แผนการเรียนรู้แบบผสมผสาน-24-สัปดาห์-24-week-hybrid-pathway)
- [24-Week Hybrid Pathway: AI Infrastructure & Platform Engineering](#24-week-hybrid-pathway-ai-infrastructure--platform-engineering)
  - [1. มาตรฐานกลางและสภาพแวดล้อมที่ใช้ร่วมกัน (Canonical Environment & SSOT)](#1-มาตรฐานกลางและสภาพแวดล้อมที่ใช้ร่วมกัน-canonical-environment--ssot)
  - [2. รูทีนการเรียนรายสัปดาห์ (12–15 ชม./สัปดาห์)](#2-รูทีนการเรียนรายสัปดาห์-1215-ชมสัปดาห์)
  - [3. ตารางแผนการเรียนรู้ 24 สัปดาห์ (8 บล็อก)](#3-ตารางแผนการเรียนรู้-24-สัปดาห์-8-บล็อก)
  - [4. เช็กลิสต์ติดตามผลรายบล็อก (Static Pass vs Cluster + Workspace Pass)](#4-เช็กลิสต์ติดตามผลรายบล็อก-static-pass-vs-cluster--workspace-pass)
    - [Block 1 (W1–W3): M0 Core Fundamentals, M1 Foundations & Linux Networking](#block-1-w1w3-m0-core-fundamentals-m1-foundations--linux-networking)
    - [Block 2 (W4–W6): M2 Kubernetes & GPU Orchestration (Milestone Gate 1)](#block-2-w4w6-m2-kubernetes--gpu-orchestration-milestone-gate-1)
    - [Block 3 (W7–W9): M3 vLLM V1 Serving & Optimization](#block-3-w7w9-m3-vllm-v1-serving--optimization)
    - [Block 4 (W10–W12): M4 Enterprise AI Gateway & Governance (Milestone Gate 2)](#block-4-w10w12-m4-enterprise-ai-gateway--governance-milestone-gate-2)
    - [Block 5 (W13–W15): M5 AI Observability, KEDA & SRE](#block-5-w13w15-m5-ai-observability-keda--sre)
    - [Block 6 (W16–W18): GitOps & LLMOps Bridge](#block-6-w16w18-gitops--llmops-bridge)
    - [Block 7 (W19–W21): M7 AI Cluster Scheduling & Training (`chapters/07`)](#block-7-w19w21-m7-ai-cluster-scheduling--training-chapters07)
    - [Block 8 (W22–W24): M6 Capstone — Project SiamShield AI (Milestone Gate 3)](#block-8-w22w24-m6-capstone--project-siamshield-ai-milestone-gate-3)
  - [5. แหล่งเรียนรู้และ Simulator ฟรีที่ผ่านการคัดกรอง (Verified URL Allowlist)](#5-แหล่งเรียนรู้และ-simulator-ฟรีที่ผ่านการคัดกรอง-verified-url-allowlist)
  - [ภาคผนวก ง: คู่มือออกแบบระบบระดับ High-Scale (System Design Playbooks)](#ภาคผนวก-ง-คู่มือออกแบบระบบระดับ-high-scale-system-design-playbooks)
- [High-Scale AI Infrastructure System Design Playbooks (45–60 Minute Whiteboard Guide)](#high-scale-ai-infrastructure-system-design-playbooks-4560-minute-whiteboard-guide)
  - [Part 0: 45-Minute Blank-Whiteboard Estimation Framework](#part-0-45-minute-blank-whiteboard-estimation-framework)
    - [Hardware & Capacity Cheat-Sheet (Memorize for Whiteboard Math)](#hardware--capacity-cheat-sheet-memorize-for-whiteboard-math)
  - [Case 1: Multi-Region High-QPS LLM Gateway & Hybrid FinOps (5,000+ QPS)](#case-1-multi-region-high-qps-llm-gateway--hybrid-finops-5000-qps)
    - [1.1 Requirements & SLOs](#11-requirements--slos)
    - [1.2 Back-of-the-Envelope Math (Worked Numerical Example)](#12-back-of-the-envelope-math-worked-numerical-example)
    - [1.3 Architecture Diagram](#13-architecture-diagram)
    - [1.4 Bottlenecks, Trade-offs & Interview Follow-up Questions](#14-bottlenecks-trade-offs--interview-follow-up-questions)
  - [Case 2: Large Model Serving (70B–405B+) & Disaggregated Prefill/Decode](#case-2-large-model-serving-70b405b--disaggregated-prefilldecode)
    - [2.1 Requirements & SLOs](#21-requirements--slos)
    - [2.2 Back-of-the-Envelope Math (Worked Numerical Example)](#22-back-of-the-envelope-math-worked-numerical-example)
    - [2.3 Architecture Diagram](#23-architecture-diagram)
    - [2.4 Bottlenecks, Trade-offs & Interview Follow-up Questions](#24-bottlenecks-trade-offs--interview-follow-up-questions)
  - [Case 3: PDPA-Compliant Enterprise RAG & Secure Agent Platform](#case-3-pdpa-compliant-enterprise-rag--secure-agent-platform)
    - [3.1 Requirements & SLOs](#31-requirements--slos)
    - [3.2 Back-of-the-Envelope Math (Worked Numerical Example)](#32-back-of-the-envelope-math-worked-numerical-example)
    - [3.3 Architecture Diagram](#33-architecture-diagram)
    - [3.4 Bottlenecks, Trade-offs & Interview Follow-up Questions](#34-bottlenecks-trade-offs--interview-follow-up-questions)
  - [Case 4: Multi-Tenant GPU Cluster for Mixed Training & Inference](#case-4-multi-tenant-gpu-cluster-for-mixed-training--inference)
    - [4.1 Requirements & SLOs](#41-requirements--slos)
    - [4.2 Back-of-the-Envelope Math (Worked Numerical Example)](#42-back-of-the-envelope-math-worked-numerical-example)
    - [4.3 Architecture Diagram](#43-architecture-diagram)
    - [4.4 Bottlenecks, Trade-offs & Interview Follow-up Questions](#44-bottlenecks-trade-offs--interview-follow-up-questions)

---

> **ส่วนนำ — ภาพรวมแผนการเรียนรู้และสถาปัตยกรรมหลัก** ([`README.md`](../README.md))

# AI Infrastructure & Platform Engineering Handbook
### Zero to Mid-Level-Capable in 12 Weeks (Competency-Based Roadmap & Hands-On Labs)

> 🌐 **Language:** **ภาษาไทย (หลัก)** | [English Showcase](../README.en.md) | [High-Scale System Design Playbooks](../docs/system-design-playbooks.md)

[![Track](https://img.shields.io/badge/Primary_Track-GPU_Serving_%26_vLLM_on_K8s-0066CC?style=for-the-badge)](#)
[![Secondary Track](https://img.shields.io/badge/Secondary_Track-Enterprise_AI_Gateway_%26_SRE-009966?style=for-the-badge)](#)
[![Training](https://img.shields.io/badge/Cluster_Scheduling-Kueue_%2B_DRA_%2B_Slurm-663399?style=for-the-badge)](#)
[![Local Hardware](https://img.shields.io/badge/Local_Lab-16GB_Safe_%2F_32GB%2BRTX4050-FF9900?style=for-the-badge)](#)
[![Cloud Budget](https://img.shields.io/badge/Cloud_GPU-Prepaid_%3C%2410_%7C_AWS_%2410--%2430-76B900?style=for-the-badge)](#)
[![CI Gate](https://img.shields.io/badge/Verification-Static_%2B_51_E2E_100%25-009966?style=for-the-badge)](#)

> **คู่มือวิศวกรรมเชิงปฏิบัติการ (Practical Engineering Handbook — 2026 Edition)** และชุดแล็บครบวงจร สำหรับปั้นวิศวกรจากระดับเริ่มต้น (เขียนโค้ดและใช้ Linux/Git พื้นฐานได้ แต่ยังไม่เคยดูแลระบบ Production) ไปสู่ระดับ **Mid-Level-Capable AI Platform / AI Infrastructure Engineer** ภายใน **12 สัปดาห์ (Intensive 15 ชม./สัปดาห์ = 180 ชม.)** หรือเลือกเรียนแบบ [**24-Week Hybrid Pathway (`PATHWAY_24_WEEKS.md`)**](../PATHWAY_24_WEEKS.md) *(8 บล็อก | 12–15 ชม./สัปดาห์ พร้อม Paired Free External Labs, GitOps/LLMOps Bridge และ M7 Cluster Training: Kueue, DRA & Slurm)*

---

## ทำไมต้องใช้คู่มือเล่มนี้? (Why This Roadmap & Handbook?)

จากการวิเคราะห์ความต้องการของตลาดงานจริงทั้งในประเทศไทย (**Agoda, SCBX / SCB DataX, KBTG, Sertis, LINE MAN Wongnai, True Digital, KTB/TTB, Amity**) และบริษัทระดับภูมิภาค/ระดับโลก (**Grab, Shopee, Remote Cloud-Native AI Teams**) พบว่าคอขวดที่สำคัญที่สุดขององค์กรในยุค Generative AI ไม่ใช่การเทรนโมเดลขนาดยักษ์ตั้งแต่ศูนย์ แต่คือ:

> **"จะนำ Open-weights LLM และบริการ AI ขึ้นรันบน Production Kubernetes อย่างไรให้มีความหน่วงต่ำ (Low TTFT/ITL), รับโหลดพร้อมกันได้สูงโดยไม่เกิดอาการการ์ดจอค้าง (CUDA OOM), ปลอดภัยตามกฎหมาย PDPA / OWASP LLM Top 10, มีระบบสลับสายอัตโนมัติเมื่อเกิดเหตุขัดข้อง (High Availability), และควบคุมต้นทุนต่อ 1 ล้าน Tokens ได้อย่างคุ้มค่าที่สุด"**

หนังสือและชุดแล็บนี้ถูกออกแบบด้วยหลักการ **Backward Competency Design** โดยยึดแนวทาง **3-Tier Hybrid Execution**:
- **Tier 1 — Local Lab (\$0 — 85–90% ของเวลาเรียน):**
  - *โหมด RAM 16GB No-GPU Safe:* ใช้ `Docker`, `OpenTofu`, `kind`, `Run:ai fake-gpu-operator`, `vllm-cpu` (`Qwen2.5-0.5B-Instruct`), และ `Lightweight FastAPI Mock vLLM Streaming Server (<80MB RAM/Pod)`
  - *โหมด HP Victus / WSL2 (RAM 32GB + RTX 4050 6GB Ada Lovelace):* รัน Full Local K8s Stack (Gateway + Prometheus + Grafana + KEDA) พร้อมกันโดยไม่เกิด OOM และรัน **`vLLM` V1 บน CUDA จริง** ด้วย `Qwen/Qwen2.5-1.5B-Instruct` vs `Qwen/Qwen2.5-3B-Instruct-AWQ` + `--kv-cache-dtype fp8`
- **Tier 2 — On-Demand Cloud GPU 24GB (Prepaid < \$10 หรือ AWS Spot \$10–\$30):** เช่าการ์ด **NVIDIA L4 (24GB VRAM / 22.50 GiB ECC-Usable)** (`RunPod`/`Vast.ai` หรือ **AWS EC2 `g6.xlarge` Spot + Auto-Terminate 180 นาที**) เฉพาะช่วงรัน Benchmark `Qwen2.5-7B` (`BF16` vs `AWQ` vs `FP8 + FP8 KV-Cache`) และเก็บตัวเลข Optimization จริงเข้า Portfolio
- **Tier 3 — Optional Cloud Platform Infra (`labs/optional-cloud-aws/`):** ใช้ OpenTofu สร้าง Private S3 Model Cache, Private ECR, IAM Role และ AWS Budget Alarm (เปิด-ปิดโหมด `enable_gpu_ec2 = true` ได้เมื่อพร้อมรัน `g6.xlarge` Spot) พร้อมตารางเทียบ Service ของ GCP

---

## แผนภาพเส้นทางการเรียนรู้ 12 สัปดาห์ (Visual Learning Roadmap)

```mermaid
flowchart TD
    Start(["เริ่มต้น: บทที่ 0 Onboarding & Setup\n(ตรวจสภาพแวดล้อม 16GB–32GB / RTX 4050 ด้วย make check-env)"])

    subgraph Phase1 ["Phase 1: Cloud-Native & GPU Foundations (Weeks 1–4)"]
        M1["บทที่ 1 (W1–W2): Reproducible AI Foundations\n• Multi-stage Docker + uv + Non-root + Read-only RootFS\n• FastAPI Bounded Queue (HTTP 429 Load Shedding)\n• OpenTofu IaC + Cilium eBPF & Hubble + Trivy CI"]
        M2["บทที่ 2 (W3–W4): Kubernetes for AI & GPU Orchestration\n• Startup / Readiness / Liveness Probes + preStop Hook\n• Shared HF_HOME Model Cache PVC/HostPath\n• GPU VRAM Math (GQA) + Time-Slicing vs MIG + Fake GPU"]
        G1{{"Milestone Gate 1 (จบสัปดาห์ที่ 4)\nสั่ง tofu apply สร้าง K8s + Mock GPU + Deploy Helm ผ่าน CI 100%"}}
    end

    subgraph Phase2 ["Phase 2: LLM Serving Core & Enterprise AI Gateway (Weeks 5–8)"]
        M3["บทที่ 3 (W5–W6): High-Performance LLM Serving (vLLM V1)\n• PagedAttention + Continuous Batching + Unified Chunked Prefill\n• Automatic Prefix Caching (APC) + Quantization (AWQ / FP8)\n• Benchmarking (TTFT, ITL, TPS) & Unit Economics (USD/1M Tokens)"]
        M4["บทที่ 4 (W7–W8): Enterprise AI Gateway & Governance\n• LiteLLM Proxy + Multi-tenant Virtual Keys & TPM Budgets\n• Redis Caching + Automated Fallbacks & Kyverno Policies\n• Layer-1 PDPA PII Masking + GAIE v1.0.0 EPP Overlay"]
        G2{{"Milestone Gate 2 & Buffer Week (จบสัปดาห์ที่ 8)\nต่อสายพาน Client → LiteLLM → K8s → vLLM พร้อมตัวเลข Before/After"}}
    end

    subgraph Phase3 ["Phase 3: AI SRE, Autoscaling & Capstone Defense (Weeks 9–12)"]
        M5["บทที่ 5 (W9–W10): AI Observability, Autoscaling & SRE\n• Prometheus + Grafana + DCGM Hardware Alerts + vLLM V1 Metrics\n• KEDA Autoscaling (Queue Depth & KV-Cache %) + OTel/Tempo 32GB Overlay\n• Chaos Failure Injection + Runbook + Blameless Postmortem"]
        M6["บทที่ 6 (W11–W12): Capstone — Project SiamShield AI\n• Multi-Tier Serving Platform (tier-realtime vs tier-batch)\n• System Design Doc + Argo CD GitOps App-of-Apps\n• Two-Tier Optimization + Chaos Drill + Interview Trade-off Defense"]
        G3{{"Milestone Gate 3 (จบสัปดาห์ที่ 12)\nผ่านเกณฑ์ Definition of Done (DoD) ครบ 5 ข้อ พร้อมยื่นสมัครงาน"}}
    end

    subgraph Extended ["Extended Track (24-Week Pathway & High-Scale Architecture)"]
        M7["บทที่ 7 (W19–W21): Cluster Training & Scheduling\n• Kubernetes Kueue (Cohort Borrowing & Preemption)\n• Kubernetes DRA (v1 GA / v1beta1) + Slurm-in-Docker"]
        PB["System Design Playbooks\n• 45-Min Whiteboard Framework\n• 5,000+ QPS, 70B/405B P/D, PDPA RAG & 128-GPU Cluster"]
    end

    Start --> M1 --> M2 --> G1 --> M3 --> M4 --> G2 --> M5 --> M6 --> G3
    G3 -.-> M7
    G3 -.-> PB
```

---

## สถาปัตยกรรมระบบปลายทางที่เราจะสร้างจริง (`Project SiamShield AI`)

```mermaid
flowchart LR
    subgraph Clients ["Enterprise Clients"]
        RT["Realtime Chatbot\n(tier-realtime: p95 TTFT < 800ms)"]
        BT["Document Summarizer\n(tier-batch: p95 TTFT < 10,000 ms)"]
    end

    subgraph GatewayLayer ["AI Gateway & Governance (Namespace: ai-platform)"]
        LL["LiteLLM Proxy Gateway (Port 4000)\n• Virtual Keys & TPM Rate Limit\n• Layer-1 PDPA PII Masking (Thai ID & Phone)\n• Stream Timeout & Automated Fallback"]
        RD[("Redis (Port 6379)\nExact Cache & RPM/TPM Counter")]
        PG[("PostgreSQL (Port 5432)\nKey & Spend Ledger")]
    end

    subgraph ServingLayer ["Inference Engine Pool (Namespace: ai-platform)"]
        EPP["Direct (Local) / GAIE v1.0.0 EPP Overlay\n(Queue & KV-Cache Aware)"]
        V1["vLLM V1 Primary Pod (Port 8000)\nQwen2.5-7B-AWQ + APC Enabled"]
        V2["vLLM V1 Secondary / Fallback Pod\n(Port 8000)"]
        PVC[("Shared HF_HOME Volume Cache\n(/cache/huggingface)")]
    end

    subgraph SRELayer ["Observability & Autoscaling (Namespace: monitoring / keda)"]
        PROM["Prometheus + Alertmanager (Port 9090)\nScrape vLLM V1 & DCGM Metrics"]
        GRAF["Grafana Dashboard (Port 3000)\nTTFT / ITL / KV-Cache % / VRAM"]
        KEDA["KEDA ScaledObject\nScale on waiting_requests & kv_cache_perc"]
    end

    RT & BT --> LL
    LL <--> RD
    LL <--> PG
    LL --> EPP
    EPP --> V1 & V2
    V1 & V2 --- PVC
    V1 & V2 -.->|"/metrics"| PROM
    PROM --> GRAF
    PROM --> KEDA
    KEDA -.->|"Scale Replicas (1..3)"| V1
```

---

## สารบัญหนังสือและโฟลเดอร์แล็บ (Table of Contents & Navigation)

| ลำดับ | บทเรียนในหนังสือ (`chapters/`) | โฟลเดอร์โค้ดปฏิบัติการ (`labs/`) | เวลาเรียน | สถานะ |
| :--- | :--- | :--- | :---: | :---: |
| **SSOT** | [**`SPEC_AND_STYLE_GUIDE.md`**](../SPEC_AND_STYLE_GUIDE.md)<br>*(มาตรฐานโครงสร้างบท ตัวแปรกลาง และกฎความถูกต้องทางวิศวกรรม 12 ข้อ)* | — | อ้างอิงตลอดเล่ม | พร้อมใช้งาน |
| **Pathway** | [**`PATHWAY_24_WEEKS.md`**](../PATHWAY_24_WEEKS.md)<br>*(แผนการเรียน 24 สัปดาห์ 8 บล็อก, รูทีน 12–15 ชม./สัปดาห์, เช็กลิสต์ Static/Cluster & Verified Free External Labs)* | — | สัปดาห์ที่ 1–24 | พร้อมใช้งาน |
| **บทที่ 0** | [**`chapters/00-onboarding-and-setup.md`**](../chapters/00-onboarding-and-setup.md)<br>*การเตรียมเครื่อง Local 16GB–32GB (รองรับ RTX 4050 6GB & Containerized Lab), การติดตั้งเครื่องมือ (`Docker`, `kind`, `kubectl`, `helm`, `tofu`, `uv`) และวิธีป้องกันเครื่องค้าง* | [`Makefile`](../Makefile) (`make check-env`) | 2 ชม. (ก่อนเริ่ม W1) | พร้อมใช้งาน |
| **บทที่ 0ข** | [**`chapters/00b-core-fundamentals.md`**](../chapters/00b-core-fundamentals.md)<br>*Pre-Flight สำหรับผู้เปลี่ยนสาย: Linux/cgroups/PID 1, REST vs SSE vs gRPC, K8s Core/QoS/RBAC, GPU/Transformer 101 (KV-Cache/Precision) & OpenTofu State/Drift* | [`labs/m0-fundamentals/`](../labs/m0-fundamentals/) | 4–10 ชม. (Pre-Flight) | พร้อมใช้งาน |
| **บทที่ 1** | [**`chapters/01-foundations-containers-iac.md`**](../chapters/01-foundations-containers-iac.md)<br>*Production AI Containers (`uv`, Multi-stage, Non-root), FastAPI Bounded Queue, GitHub Actions CI (`Trivy`), OpenTofu IaC & Cilium eBPF/Hubble* | [`labs/m1-foundations/`](../labs/m1-foundations/) | สัปดาห์ที่ 1–2 (30 ชม.) | พร้อมใช้งาน |
| **บทที่ 2** | [**`chapters/02-kubernetes-gpu-orchestration.md`**](../chapters/02-kubernetes-gpu-orchestration.md)<br>*Kubernetes Probes สำหรับ LLM, Helm Chart, Shared `HF_HOME` Cache, GPU VRAM Math (GQA), Time-Slicing vs MIG & Fake GPU* | [`labs/m2-k8s-gpu/`](../labs/m2-k8s-gpu/) | สัปดาห์ที่ 3–4 (30 ชม.) | พร้อมใช้งาน |
| **บทที่ 3** | [**`chapters/03-vllm-serving-optimization.md`**](../chapters/03-vllm-serving-optimization.md)<br>*เจาะลึก `vLLM` V1 Engine, PagedAttention, Continuous Batching, Prefix Caching (APC), Quantization (AWQ/FP8), Thai Eval Gate & Unit Economics* | [`labs/m3-vllm/`](../labs/m3-vllm/) | สัปดาห์ที่ 5–6 (30 ชม.) | พร้อมใช้งาน |
| **บทที่ 4** | [**`chapters/04-ai-gateway-governance.md`**](../chapters/04-ai-gateway-governance.md)<br>*Enterprise AI Gateway (`LiteLLM Proxy`), Multi-tenancy, Redis Cache, Automated Fallbacks, Layer-1 PDPA Guardrails, Kyverno & GAIE `v1.0.0` EPP* | [`labs/m4-gateway/`](../labs/m4-gateway/) | สัปดาห์ที่ 7–8 (30 ชม.) | พร้อมใช้งาน |
| **บทที่ 5** | [**`chapters/05-observability-autoscaling-sre.md`**](../chapters/05-observability-autoscaling-sre.md)<br>*AI Observability (`Prometheus`, `Grafana`, `DCGM`, `vLLM` V1 Metrics), `KEDA` Autoscaling, OTel/Tempo 32GB Overlay, Chaos Drill, Runbook & Postmortem* | [`labs/m5-observability-sre/`](../labs/m5-observability-sre/) | สัปดาห์ที่ 9–10 (30 ชม.) | พร้อมใช้งาน |
| **บทที่ 6** | [**`chapters/06-capstone-siamshield-ai.md`**](../chapters/06-capstone-siamshield-ai.md)<br>*Capstone Project (`Project SiamShield AI`): System Design Doc, End-to-End Multi-Tier Platform, Argo CD GitOps, Optimization & Interview Defense* | [`labs/m6-capstone-siamshield/`](../labs/m6-capstone-siamshield/) | สัปดาห์ที่ 11–12 (30 ชม.) | พร้อมใช้งาน |
| **บทที่ 7** | [**`chapters/07-cluster-training-kueue-dra-slurm.md`**](../chapters/07-cluster-training-kueue-dra-slurm.md)<br>*AI Cluster Scheduling & Training Infrastructure: Kubernetes `Kueue` (Cohort/Preemption), Dynamic Resource Allocation (`DRA`), `Slurm-in-Docker` & ADR-005* | [`labs/m7-cluster-training/`](../labs/m7-cluster-training/) | Block 7 (W19–W21) | พร้อมใช้งาน |
| **Playbooks** | [**`docs/system-design-playbooks.md`**](../docs/system-design-playbooks.md)<br>*High-Scale System Design Playbooks: 45-Min Whiteboard Framework & 4 Enterprise Case Studies (5,000+ QPS, 70B/405B P/D, PDPA RAG, 128-GPU Cluster)* | — | อ้างอิงสัมภาษณ์ & ออกแบบ | พร้อมใช้งาน |
| **เสริม Cloud** | [**`labs/optional-cloud-aws/README.md`**](../labs/optional-cloud-aws/README.md)<br>*Optional AWS Cloud Track: S3 Model Cache, ECR, IAM, Budgets & `g6.xlarge` Spot (NVIDIA L4 + Auto-Terminate)* | [`labs/optional-cloud-aws/`](../labs/optional-cloud-aws/) | เสริมช่วง W2/W3/W6 | พร้อมใช้งาน |
| **รวมเล่ม** | **หนังสือฉบับสมบูรณ์ & Interactive Portal (`dist/`)**<br>*[`dist/FULL_MANUSCRIPT.md`](../dist/FULL_MANUSCRIPT.md) (Unabridged) & [`dist/AI_Infra_Interactive_Handbook.html`](../dist/AI_Infra_Interactive_Handbook.html)* | [`dist/`](../dist/) | — | พร้อมใช้งาน |

---

## ตารางแผนการเรียนรู้ 12 สัปดาห์ × 6 Modules × 3 Milestone Gates

| สัปดาห์ | Module | หัวข้อการเรียนรู้และฝึกปฏิบัติ | ชิ้นงานที่ต้องส่งมอบใน Git Portfolio (Deliverables) | Milestone Gate |
| :---: | :---: | :--- | :--- | :--- |
| **W1** | **Module 1** | Production AI Containers (`uv`, Multi-stage, Non-root, Read-only RootFS), FastAPI Bounded Queue (`HTTP 429`) & GitHub Actions CI (`Trivy`) | `labs/m1-foundations/`: `Dockerfile`, `app/main.py`, CI workflow | — |
| **W2** | **Module 1** | Infrastructure as Code ด้วย `OpenTofu` (Declarative Local `kind` Cluster, ExtraMounts Cache, Cilium eBPF & Helm Provider) | `labs/m1-foundations/infra/`: OpenTofu Modules + `install-cilium.sh` + `docs/adr-001-container-and-model-cache-strategy.md` | — |
| **W3** | **Module 2** | Kubernetes สำหรับ AI Workloads (`startupProbe`, `readinessProbe`, `preStop` Hook, Taints/Tolerations, `PriorityClass`, Shared `HF_HOME` PVC) | `labs/m2-k8s-gpu/charts/`: Production Helm Chart | — |
| **W4** | **Module 2** | GPU Hardware Math (VRAM & Memory Bandwidth), NVIDIA GPU Operator, Time-Slicing (`--enforce-eager`) vs MIG & `fake-gpu-operator` | `vram_calculator.py` + `gpu-time-slicing-config.yaml` + `docs/adr-002-gpu-sharing-and-scheduling.md` | **Gate 1 (จบ W4):** สั่ง `tofu apply` สร้าง K8s + Mock GPU + Deploy Helm ผ่าน CI 100% |
| **W5** | **Module 3** | LLM Inference Internals (`vLLM` V1 Engine, PagedAttention, Continuous Batching, Unified Chunked Prefill) & Baseline Benchmarking | `labs/m3-vllm/`: สคริปต์รัน `vLLM` (Local CPU 0.5B / RTX 4050 3B-AWQ & Cloud L4 7B) | — |
| **W6** | **Module 3** | Inference Optimization: Quantization (`AWQ`/`FP8`), Automatic Prefix Caching (APC), Thai Eval Gate & Cost per 1M Tokens Math | `optimization-report-template.md` + `eval_thai_quality.py` (ตัวเลข Before/After ครบทุกมิติ) | — |
| **W7** | **Module 4** | Enterprise AI Gateway (`LiteLLM Proxy`), Multi-tenant Virtual Keys, TPM/RPM Budgets, Redis Caching & Automated Fallbacks | `labs/m4-gateway/`: `litellm_config.yaml` + `mock_vllm_server/` | — |
| **W8** | **Module 4 + Buffer** | Intelligent Routing (GAIE `v1.0.0` EPP), Layer-1 PDPA PII Masking, Kyverno Policies + **Buffer & Consolidation Week** | `tests/test_gateway_resilience.py` + `k8s/kyverno-policies.yaml` + `k8s/litellm-gaie-epp-overlay.yaml` + `docs/adr-003-ai-gateway-and-inference-routing.md` | **Gate 2 (จบ W8):** ต่อสายพาน `Gateway → K8s → vLLM` พร้อมผลทดสอบ Failover & Optimization |
| **W9** | **Module 5** | AI Observability Stack: `Prometheus`, `Grafana`, `DCGM Exporter` (Hardware Alerts) & `vLLM` V1 Metrics (`kv_cache_usage_perc`, `prefix_cache_hits_total`) | `labs/m5-observability-sre/`: Grafana Dashboard JSON + Alert Rules + `otel-32gb-overlay/` | — |
| **W10** | **Module 5** | Event-Driven Autoscaling ด้วย `KEDA` (Queue/KV-Cache triggers), Chaos Failure Injection, Runbook & Blameless Postmortem | `keda-vllm-scaledobject.yaml` + `docs/runbook-kvcache-saturation-and-high-ttft.md` + `docs/postmortem-001-peak-hour-latency-outage.md` + `docs/adr-004-observability-and-keda-autoscaling.md` | — |
| **W11** | **Module 6** | Capstone Design Doc & End-to-End Implementation (`Project SiamShield AI`: Multi-Tier `tier-realtime` + `tier-batch` Platform + Argo CD GitOps) | `labs/m6-capstone-siamshield/`: `docs/design-doc.md` + `gitops/` + Full Stack Repo | — |
| **W12** | **Module 6 + Buffer** | Capstone Two-Tier Load Testing & Optimization, Chaos Drill, Architecture Defense & **Final Buffer** | `reports/capstone-optimization-report.md` + `docs/runbooks/capstone-runbook.md` + `docs/postmortems/capstone-postmortem.md` + `docs/interview-defense-guide.md` | **Gate 3 (จบ W12):** ผ่านเกณฑ์ **Definition of Done (DoD)** ครบทั้ง 5 ข้อ |

> **Extended 24-Week Track:** สำหรับผู้ที่เรียนตามแผน [`PATHWAY_24_WEEKS.md`](../PATHWAY_24_WEEKS.md) สามารถต่อยอด **Module 7 (Block 7: W19–W21)** ด้าน AI Cluster Training (`Kueue`, `DRA`, `Slurm`) ใน [`chapters/07-cluster-training-kueue-dra-slurm.md`](../chapters/07-cluster-training-kueue-dra-slurm.md) และทบทวนสถาปัตยกรรมระดับ High-Scale ใน [`docs/system-design-playbooks.md`](../docs/system-design-playbooks.md)

---

## ตารางเชื่อมโยงกับเกณฑ์ผ่านระดับ Mid-Level (5 Definition of Done Traceability Matrix)

เมื่อเรียนจบและทำแล็บครบทั้ง 6 บทหลัก (+ บทที่ 7 สำหรับสาย Cluster Training Infra) คุณจะมีหลักฐานเชิงประจักษ์ (Verifiable Engineering Artifacts) ใน Git Portfolio ที่พิสูจน์สมรรถนะครบทั้ง **5 ข้อของ Definition of Done (DoD)**:

| ข้อกำหนด Definition of Done (DoD) | ความสามารถระดับ Mid-Level ที่ต้องพิสูจน์ได้ | บทเรียนและแล็บที่สร้างหลักฐานชิ้นนี้ | ชิ้นงานหลักฐานใน Portfolio (Verifiable Artifacts) |
| :--- | :--- | :--- | :--- |
| **DoD #1: System Design & Architecture Trade-Offs** | รับโจทย์ธุรกิจและข้อจำกัด (SLO, ปริมาณงาน, งบประมาณ, กฎหมาย PDPA) แล้วคำนวณขนาด VRAM/Cost พร้อมเขียน Design Doc เปรียบเทียบทางเลือก $\ge 2$ ทางในทุกการตัดสินใจหลัก | บทที่ 1, 2, 4, 5, 6, 7<br>(`m1`, `m2`, `m4`, `m5`, `m6`, `m7`) | • `adr-001` (Model Artifact Strategy)<br>• `adr-002` (GPU Sharing: Time-Slicing vs MIG)<br>• `adr-003` (Gateway & EPP Routing)<br>• `adr-004` (Observability & KEDA Autoscaling)<br>• `adr-005` (Training: Kueue, DRA & Slurm)<br>• `labs/m6-capstone-siamshield/docs/design-doc.md` |
| **DoD #2: Reproducible IaC & Automated CI/CD** | สร้างและทำลายโครงสร้างพื้นฐานรวมถึง Deploy ระบบซ้ำได้ 100% ด้วยโค้ด (`OpenTofu` + `Helm` + `GitHub Actions` + `Trivy` + `Kyverno` + `Argo CD`) โดยไม่ต้องคลิกตั้งค่าด้วยมือใน Console | บทที่ 1, 2, 4, 6<br>(`m1`, `m2`, `m4`, `m6`) | • Multi-stage `Dockerfile` (`uv`, Non-root)<br>• OpenTofu Modules (`infra/`) + Cilium eBPF<br>• Production Helm Chart (`charts/`) + `kyverno-policies.yaml`<br>• `labs/m6-capstone-siamshield/gitops/` + `.github/workflows/ci.yml` |
| **DoD #3: AI Observability & Measurable Optimization** | ติดตั้งระบบวัดผลระดับ Token/GPU (`Prometheus` + `Grafana` + `vLLM` V1 / `DCGM`), รัน Load Test และปรับจูนจนได้ตัวเลข **Before vs After** ที่ดีขึ้นอย่างมีนัยสำคัญพร้อมผ่าน Eval Gate | บทที่ 2, 3, 4, 5, 6<br>(`m2`, `m3`, `m4`, `m5`, `m6`) | • `vram_calculator.py` + `eval_thai_quality.py`<br>• `optimization-report-template.md` (KV-Cache `4.41×`: `13.82 GiB` / `258,773 tokens`, TTFT ลด $\ge 50\%$)<br>• `grafana-dashboard-vllm-v1.json` + `KEDA ScaledObject` |
| **DoD #4: Incident Management, Runbook & Postmortem** | จำลองเหตุวิกฤตจริง (Chaos Injection: KV-Cache เต็ม, Noisy Neighbor, Primary Pod ค้าง, Bad Rollout) วินิจฉัยผ่านกราฟ กู้คืนระบบ และเขียน Runbook + Blameless Postmortem | บทที่ 4, 5, 6<br>(`m4`, `m5`, `m6`) | • `tests/test_gateway_resilience.py`<br>• `chaos/trigger_incident.py`<br>• `docs/runbook-kvcache-saturation-and-high-ttft.md`<br>• `docs/postmortem-001-peak-hour-latency-outage.md` |
| **DoD #5: Mid-Level Interview Trade-Off Defense** | อธิบายเหตุผลเชิงวิศวกรรมว่า **"ทำไมถึงเลือกวิธีนี้"** และ **"ได้อะไรแลกกับเสียอะไร"** พร้อมคำนวณตัวเลขสดและตอบโจทย์เมื่อเงื่อนไขเปลี่ยน (เช่น โหลดพุ่ง 10 เท่า หรือเปลี่ยนเป็นโมเดล 70B) | ทุกบท (บทที่ 1–7 หัวข้อที่ 8) & Playbooks | • คำถามสัมภาษณ์เชิงลึก 34 ข้อพร้อมเฉลย Model Answer ในบทที่ 1–7<br>• `docs/interview-defense-guide.md` ใน Capstone<br>• [`docs/system-design-playbooks.md`](../docs/system-design-playbooks.md) |

---

## 7. เริ่มต้นใช้งานอย่างรวดเร็ว 4 เส้นทาง (Quickstart — 4 Tracks)

ดูรายละเอียดขั้นตอนติดตั้งและแก้ปัญหาครบทุกสภาพแวดล้อมได้ที่ [**`PORTABILITY_AND_QUICKSTART.md`**](../PORTABILITY_AND_QUICKSTART.md)

### Track 1: อ่านหนังสือและแผนภาพแบบ Offline ทันที (Zero-Install)
เปิดไฟล์ [**`index.html`**](../index.html) หรือ [**`dist/AI_Infra_Interactive_Handbook.html`**](../dist/AI_Infra_Interactive_Handbook.html) ในเบราว์เซอร์ (รองรับ 100% แบบไม่มีอินเทอร์เน็ต) หรือสร้างไฟล์พกพา:
```bash
python3 scripts/make package
python3 scripts/make verify-archive
```

### Track 2: รันใน Containerized Lab (VS Code DevContainer / Docker Compose)
เหมาะสำหรับผู้ที่ไม่อยากติดตั้งเครื่องมือ CLI ทีละตัวบนเครื่องหลัก:
```bash
python3 scripts/make verify-container
docker compose -f docker-compose.lab.yml run --rm --service-ports lab
```

### Track 3: รันบนเครื่อง WSL2 / Linux ส่วนตัว (แนะนำสำหรับ HP Victus 32GB + RTX 4050 6GB)
1. **อ่านบทที่ 0 เพื่อตั้งค่า `.wslconfig` (22GB RAM) และ NVIDIA Container Toolkit:**
   เปิดอ่านไฟล์ [**`chapters/00-onboarding-and-setup.md`**](../chapters/00-onboarding-and-setup.md)
2. **ตรวจสอบความพร้อมของเครื่อง (RAM, GPU VRAM, Docker, Kind, Kubectl, Helm, OpenTofu, uv):**
   ```bash
   python3 scripts/make check-env
   ```
3. **รันชุดตรวจสอบอัตโนมัติฉบับเต็มตาม CI (`Static M0–M7 + Optional AWS`, `Manuscript Check`, `51-Test E2E Suite`):**
   ```bash
   python3 scripts/make verify-static
   python3 scripts/build_manuscript.py --check
   python3 tests/e2e/test_runner.py
   ```
   *(เมื่อมี `kind` Cluster แล้ว สามารถทดสอบ Runtime จริงทุกโมดูลด้วย `python3 scripts/make verify-cluster`)*

### Track 4: รันบน AWS Cloud (งบ \$10–\$30 USD: S3 + ECR + `g6.xlarge` Spot L4)
1. ขอ GPU Service Quota ล่วงหน้า (`All G and VT Spot Instance Requests = 4`) และตั้ง AWS Budgets
2. ตรวจสอบโค้ดและเปิดใช้งานผ่าน [**`labs/optional-cloud-aws/README.md`**](../labs/optional-cloud-aws/README.md):
   ```bash
   python3 scripts/make verify-aws-optional
   ```

---

## 8. หนังสือและแหล่งเรียนรู้มาตรฐานที่ใช้อ้างอิงร่วม (Curated 2025–2026 References)

| หมวดหมู่ | ชื่อหนังสือ / เอกสารทางการ | จุดเด่นที่นำมาประยุกต์ใช้ใน Handbook ฉบับ 2026 |
| :--- | :--- | :--- |
| **GPU & Inference Performance** | **AI Systems Performance Engineering** *(Chris Fregly, O'Reilly 2025)* | เจาะลึก GPU Kernels, Roofline Model, vLLM/SGLang/NVIDIA Dynamo, Disaggregated Prefill–Decode และ Checklist จูน Production |
| **AI Platform & Eval** | **AI Engineering** *(Chip Huyen, O'Reilly 2025)* | กรอบการประเมินคุณภาพโมเดล (Eval Gate หลัง Quantization), Latency/Cost Engineering, Guardrails |
| **Distributed & Hardware Scaling** | **The Ultra-Scale Playbook** *(Hugging Face, 2025)* & **How to Scale Your Model** *(Google DeepMind, 2025)* | คณิตศาสตร์ Memory Bandwidth, Arithmetic Intensity, Tensor/Pipeline/Expert Parallelism สำหรับโมเดล 70B+ และ MoE |
| **Kubernetes & Platform Engineering** | **Production Kubernetes** *(O'Reilly)*, **Kubernetes Patterns (2nd Ed.)**, **Platform Engineering** *(O'Reilly)* | การออกแบบ Multi-tenant K8s, `NetworkPolicy`, Golden Paths, Kubernetes DRA และ Workload Isolation |
| **SRE & Incident Management** | **The Site Reliability Workbook** *(Google, Free Online)* | Multi-Window Error Budget Burn-Rate Alerts, Runbook Design และ Blameless Postmortem |
| **2026 Open Standards** | **Kubernetes Gateway API Inference Extension (`v1`) & CNCF `llm-d`**, **OWASP LLM Top 10 (2025)**, **OTel GenAI SemConv** | มาตรฐาน `InferencePool v1`, `InferenceObjective`, KV-Cache-Aware Routing และความปลอดภัยระดับองค์กร |

---

> **ส่วนที่ 0 — Onboarding & 16GB RAM Setup** ([`chapters/00-onboarding-and-setup.md`](../chapters/00-onboarding-and-setup.md))

# บทที่ 0: การเตรียมสภาพแวดล้อมวิศวกรรมและกลยุทธ์การเรียนแบบ Hybrid (Onboarding & 16GB RAM Local Setup)

> **เวลาที่ใช้:** ~2 ชั่วโมง (ทำครั้งเดียวก่อนเริ่มสัปดาห์ที่ 1)  
> **ค่าใช้จ่าย:** \$0.00 (รันบนเครื่องคอมพิวเตอร์ส่วนตัว 100%)  
> **เป้าหมายของบทนี้:** ตั้งค่าเครื่องคอมพิวเตอร์ส่วนตัว (Linux, Windows WSL2 RAM 16GB หรือ **HP Victus 32GB + RTX 4050 6GB**, macOS, หรือ **Containerized Lab** ใน [`PORTABILITY_AND_QUICKSTART.md`](../PORTABILITY_AND_QUICKSTART.md)) ให้พร้อมรันชุดแล็บ Kubernetes, OpenTofu, vLLM และระบบ Observability ตลอดทั้ง 12 สัปดาห์โดยไม่เกิดอาการเครื่องค้าง (Out-of-Memory) และวางมาตรการควบคุมงบ Cloud GPU (Prepaid < \$10 หรือ AWS Spot \$10–\$30) อย่างปลอดภัย

---

## 1. ภาพรวมเส้นทางสายอาชีพและความคาดหวังที่สมจริง (Realistic Career Expectations)

ยินดีต้อนรับสู่คู่มือปฏิบัติการ **AI Infrastructure & Platform Engineering** หลักสูตรนี้ออกแบบมาสำหรับผู้ที่มีพื้นฐานการเขียนโค้ด (Python/Bash พื้นฐาน) และใช้คำสั่ง Linux/Git เบื้องต้นได้ แต่ **ยังไม่เคยดูแลระบบ Production หรือคลัสเตอร์ Kubernetes สำหรับงาน AI มาก่อน**

### 1.1 ทำไมองค์กรในไทยและทั่วโลกถึงต้องการตำแหน่งนี้อย่างเร่งด่วน?
เมื่อสำรวจตลาดงานจริงในประเทศไทย (เช่น Agoda, SCBX / SCB DataX, KBTG, Sertis, LINE MAN Wongnai, True Digital, KTB/TTB, Amity) และบริษัทเทคโนโลยีระดับภูมิภาค/ระดับโลก จะพบว่าบทบาทด้าน AI Infrastructure แบ่งออกเป็น 3 สายงานย่อย (Tracks):
1. **Track A — Inference & GPU Serving Infrastructure (สายหลักของเรา):** โฟกัสการนำโมเดลภาษาขนาดใหญ่ (LLM) ขึ้นรันบน Kubernetes, การจัดสรรทรัพยากรการ์ดจอ (NVIDIA GPU Operator, Time-Slicing, MIG), การรีดประสิทธิภาพด้วย `vLLM` (PagedAttention, Continuous Batching, Automatic Prefix Caching, Quantization), และการขยายระบบอัตโนมัติตามปริมาณงานจริง
2. **Track B — Classic MLOps & Distributed Training Platform:** โฟกัสไปที่ระบบท่อส่งข้อมูลสำหรับเทรนโมเดล (Kubeflow, Airflow, Feast) และการเทรนโมเดลข้ามเครื่องจำนวนมากด้วย InfiniBand/NCCL
3. **Track C — Enterprise LLM Platform, Gateway & Governance (สายรองของเรา):** โฟกัสไปที่การสร้างด่านหน้าควบคุมการใช้งาน AI ของทั้งองค์กรด้วย `LiteLLM Proxy` และ Kubernetes Gateway API Inference Extension เพื่อจัดการโควตารายแผนก (TPM/RPM Rate Limiting), การแคชคำตอบ (Redis), การสลับสายอัตโนมัติเมื่อระบบล่ม (Automated Fallbacks), และการกรองข้อมูลส่วนบุคคลตามกฎหมาย **PDPA** และมาตรฐาน **OWASP Top 10 for LLM Applications**

หลักสูตร 12 สัปดาห์นี้มุ่งเน้นที่จุดตัดของ **Track A + Track C** เนื่องจากเป็นทักษะที่มีความต้องการสูงที่สุดในตลาด และสามารถฝึกปฏิบัติจริงได้ครบทุกมิติภายใต้งบประมาณที่ต่ำมาก

### 1.2 ความจริงใจต่อผู้เรียน: อะไรที่คุณจะทำได้จริง และอะไรที่ต้องสะสมเพิ่ม?
ภายในเวลา 180 ชั่วโมง (15 ชั่วโมง/สัปดาห์ × 12 สัปดาห์) คุณจะก้าวขึ้นสู่ระดับ **Mid-Level-Capable ในขอบเขต AI Inference & Platform Engineering** ที่มีหลักฐานเชิงประจักษ์ครบทั้ง **5 ข้อของ Definition of Done (DoD)**:
- **สิ่งที่คุณจะทำได้ถึงระดับ Mid-Level จริง:**
  1. คำนวณขนาดหน่วยความจำการ์ดจอ (**GPU VRAM Math**) และต้นทุนต่อ 1 ล้าน Tokens พร้อมเขียนเอกสาร **System Design Doc** เปรียบเทียบข้อดี-ข้อเสียของแต่ละทางเลือกได้อย่างแม่นยำ
  2. เขียนโค้ดสร้างโครงสร้างพื้นฐานและสายพานอัตโนมัติด้วย **OpenTofu + Helm + GitHub Actions CI/CD + Trivy Security Scan**
  3. ติดตั้งระบบ **Observability (`Prometheus` + `Grafana` + `vLLM` V1 / `DCGM` Metrics)** รันทดสอบโหลดจริง และปรับจูนระบบจนมีตัวเลข **Before vs After** ที่พิสูจน์ได้
  4. รับมือกับเหตุวิกฤตจำลอง (Chaos Engineering) พร้อมเขียนคู่มือกู้คืนระบบ (**Runbook**) และรายงานวิเคราะห์สาเหตุโดยไม่กล่าวโทษตัวบุคคล (**Blameless Postmortem**)
  5. ตอบคำถามสัมภาษณ์เชิงลึกเรื่อง Trade-offs ได้อย่างมีหลักการและอ้างอิงตัวเลขจากโปรเจกต์ของตัวเองได้ทันที
- **สิ่งที่ยังไปไม่ถึงใน 12 สัปดาห์ (ต้องเก็บเกี่ยวต่อในการทำงานจริง):**
  - การดูแลระบบเครือข่ายและสิทธิ์ข้ามบัญชีที่ซับซ้อนระดับองค์กรขนาดใหญ่หลายร้อยโหนด (เช่น Multi-account Transit Gateway หรือ Multi-cluster Service Mesh)
  - การเขียนชุดคำสั่งระดับฮาร์ดแวร์ (Custom CUDA / Triton Kernels)

---

## 2. สถาปัตยกรรมการเรียนแบบ Hybrid 85/15 และการป้องกันเครื่อง 16GB RAM ค้าง

ปัญหาคลาสสิกของผู้เรียนสาย AI Infrastructure ที่ไม่มีการ์ดจอ NVIDIA ส่วนตัวมีอยู่ 2 ข้อ คือ: **(1) หากเช่า Cloud GPU เปิดทิ้งไว้ตลอดเวลา ค่าใช้จ่ายจะพุ่งทะลุหลักหมื่นบาท** และ **(2) หากพยายามรันโมเดล LLM ด้วย CPU หลายๆ ตัวพร้อมกับ Kubernetes และ Prometheus บนแล็ปท็อปที่มี RAM 16GB เครื่องจะค้างทันที (Linux OOM Killer ทำงาน)**

เพื่อแก้ปัญหาทั้งสองข้ออย่างเด็ดขาด เราจึงออกแบบสถาปัตยกรรมการฝึกปฏิบัติแบบ **Hybrid 85/15** ดังแผนภาพต่อไปนี้:

```mermaid
flowchart TB
    subgraph Local16GB ["1. เครื่องคอมพิวเตอร์ส่วนตัว (85% ของเวลาเรียน — ค่าใช้จ่าย \$0)"]
        direction TB
        HostCache[("Host Model Cache\n/tmp/ai-infra-hf-cache")]
        subgraph KindCluster ["Kind Kubernetes Cluster (ai-platform-local)"]
            FakeGPU["Run:ai fake-gpu-operator\n(จำลอง nvidia.com/gpu บนโหนด CPU)"]
            Gateway["LiteLLM Gateway + Redis + Postgres\n(ใช้ RAM รวม ~1.2 GB)"]
            MockPods["Mode A (Multi-Replica / Chaos / KEDA Labs):\n2–3× Lightweight Mock vLLM Streaming Pods\n(จำลอง TTFT/ITL & vLLM V1 Metrics — ใช้ RAM <80 MB/Pod!)"]
            RealCPUPod["Mode B (Single-Pod Engine Test):\n1× Real vLLM CPU Pod (Qwen2.5-0.5B-Instruct)\n(VLLM_CPU_KVCACHE_SPACE=1 — ใช้ RAM ~2.2 GB)"]
            MonStack["Prometheus + Grafana + KEDA\n(ใช้ RAM รวม ~2.0 GB)"]
        end
        HostCache ===|"extraMounts -> /cache/huggingface"| RealCPUPod
    end

    subgraph CloudGPU ["2. On-Demand Cloud GPU (15% ของเวลาเรียน — รวมทั้งคอร์ส < \$10)"]
        direction TB
        L4["NVIDIA L4 GPU (24GB VRAM — ~\$0.60–\$0.80/ชม.)\n• บทที่ 2 (ทางเลือก): Full GPU VM + k3s + Time-Slicing (2 ชม.)\n• บทที่ 3: vLLM V1 Benchmark Qwen2.5-7B BF16 vs AWQ (4 ชม.)\n• บทที่ 6: Capstone Two-Tier Real Load Validation (4–6 ชม.)"]
    end

    Local16GB -.->|"ใช้โค้ดชุดเดียวกันสลับ Values/Config\nเมื่อพร้อมเก็บผล Benchmark จริง"| CloudGPU
```

### 2.1 คณิตศาสตร์การจัดสรรหน่วยความจำบนเครื่อง RAM 16GB (Memory Budget Math)
ลองมาดูตัวเลขจริงว่าทำไมเราถึงต้องแยก **Mode A (Lightweight Mock vLLM Streaming Server)** และ **Mode B (Single-Pod Real vLLM CPU)** บนเครื่องที่มี RAM 16GB:

- **หากทำแบบไม่ระวัง (สิ่งที่ทำให้แล็ปท็อป 16GB ค้าง):**
  ถ้ารันคอนเทนเนอร์ `vllm-cpu` ด้วยโมเดลขนาด 1.5B (BF16 weights ~3.0 GB) ร่วมกับการจอง `VLLM_CPU_KVCACHE_SPACE=4` (4.0 GiB) และ PyTorch CPU runtime (~1.5 GB) จะกินหน่วยความจำถึง **~8.5 GB ต่อ 1 Pod** หากสั่งรัน 2 Pods เพื่อทดสอบ Load Balancing จะใช้ RAM ไปแล้ว **17.0 GB** เมื่อรวมกับ OS (3.5 GB), `kind` (1.5 GB), `LiteLLM/Postgres/Redis` (1.2 GB) และ `Prometheus/Grafana` (2.0 GB) จะพุ่งไปถึง **~25.2 GB** ซึ่งทำให้เครื่อง 16GB ค้างทันที!
- **การจัดสรรหน่วยความจำที่ปลอดภัยของเรา (16GB RAM Safe Budget):**

$$\text{Total Local RAM Usage} = \underbrace{3.5\text{ GB}}_{\text{OS / WSL2}} + \underbrace{1.5\text{ GB}}_{\text{Kind Nodes}} + \underbrace{1.2\text{ GB}}_{\text{LiteLLM + DB + Redis}} + \underbrace{2.0\text{ GB}}_{\text{Prometheus + Grafana + KEDA}} + \underbrace{\text{Inference Pods}}_{\le 2.5\text{ GB}} \approx \mathbf{10.7\text{ GB} < 16.0\text{ GB}}$$

โดยในส่วนของ **Inference Pods** เราแบ่งวิธีใช้งานอย่างชัดเจน:
1. **เมื่อต้องการทดสอบกลไกของ `vLLM` จริงบน CPU (บทที่ 3):** รันเพียง **1 Pod** ด้วยโมเดล **`Qwen/Qwen2.5-0.5B-Instruct`** พร้อมตั้งค่า `VLLM_CPU_KVCACHE_SPACE=1` และ `--max-model-len 2048` ซึ่งใช้ RAM เพียง **~2.2 GB**
2. **เมื่อต้องการรันหลาย Pods พร้อมกันเพื่อทดสอบ Gateway Failover, Rate Limiting, และ KEDA Autoscaling (บทที่ 4, 5, 6):** ใช้ **Lightweight FastAPI Mock vLLM Streaming Server** ที่เราเตรียมไว้ในแล็บ ซึ่งจำลองการส่งข้อความแบบ Streaming (Server-Sent Events), จำลองความหน่วง TTFT/ITL และส่งออก Prometheus Metrics ชื่อเดียวกับ `vLLM` V1 ทุกประการ (`vllm:kv_cache_usage_perc`, `vllm:num_requests_waiting`, `vllm:prefix_cache_hits_total`) โดยใช้ RAM เพียง **< 80 MB ต่อ Pod** (รัน 3 Pods ใช้ RAM รวมกันไม่ถึง 250 MB!)

### 2.2 การผูก Shared Model Cache (`HF_HOME`) เพื่อตัดเวลาดาวน์โหลดโมเดลซ้ำ
ในทุกบทเรียน เราจะสร้างโฟลเดอร์ `/tmp/ai-infra-hf-cache` บนเครื่องหลัก (Host) แล้วผูกเข้าสู่โหนดของ `kind` ผ่านการตั้งค่า `extraMounts` เพื่อให้ทุก Pod มองเห็นโฟลเดอร์นี้ที่พาธมาตรฐานสำหรับผู้ใช้ Non-root: `HF_HOME=/cache/huggingface` ผลลัพธ์คือ:
- ดาวน์โหลดโมเดลจาก Hugging Face เพียง **ครั้งเดียว**
- เมื่อ Pod ถูกลบ รีสตาร์ท หรือถูกสั่งขยายจำนวน (Scale-up):
  - **Mode A (Mock Pod):** สตาร์ทพร้อมรับโหลดภายใน **~8–10 วินาที** (ไม่ต้องโหลด weights จริง)
  - **Mode B / Cloud L4 Real vLLM:** ไม่ต้องดาวน์โหลดโมเดลซ้ำผ่านเน็ต เหลือเฉพาะเวลาอ่าน Safetensors เข้า GPU และคอมไพล์ CUDA Graph (**~35–75 วินาที**) แทนที่จะเป็น 5–10 นาที

---

## 3. ขั้นตอนการติดตั้งเครื่องมือประจำเครื่อง (Step-by-Step Tooling Setup)

รองรับระบบปฏิบัติการ **Ubuntu / Debian Linux**, **Windows 11 ที่เปิดใช้งาน WSL2 (Ubuntu 22.04/24.04)**, **macOS (Apple Silicon / Intel)** หรือรันผ่าน **Docker Compose / VS Code DevContainer** (ดูรายละเอียดใน [`PORTABILITY_AND_QUICKSTART.md`](../PORTABILITY_AND_QUICKSTART.md))

> **คำแนะนำสำหรับผู้ใช้ Windows WSL2 (เลือกตาม RAM เครื่องจริง):**  
> ให้สร้างหรือแก้ไขไฟล์ `%UserProfile%\.wslconfig` บนฝั่ง Windows แล้วรัน `wsl --shutdown` ใน PowerShell ก่อนเปิด Ubuntu ขึ้นมาใหม่:
> - **กรณีเครื่อง RAM 16GB:**
> ```ini
> [wsl2]
> memory=12GB
> processors=4
> swap=4GB
> ```
> - **กรณีเครื่อง RAM 32GB (เช่น HP Victus 16-r0357tx พร้อม RTX 4050 6GB):**
> ```ini
> [wsl2]
> memory=22GB
> processors=10
> swap=4GB
> ```
> *หมายเหตุสำหรับ HP Victus / WSL2 ที่มี NVIDIA GPU:* ติดตั้ง Game Ready / Studio Driver เวอร์ชันล่าสุดบนฝั่ง Windows (ไม่ต้องลง Driver ซ้ำใน WSL2) จากนั้นติดตั้ง **NVIDIA Container Toolkit** ใน Ubuntu WSL2 เพื่อให้ `docker run --gpus all` ส่งผ่าน RTX 4050 6GB เข้าคอนเทนเนอร์ `vLLM` ได้ทันที:
> ```bash
> nvidia-smi --query-gpu=name,memory.total --format=csv,noheader
> docker run --rm --gpus all nvidia/cuda:12.4.1-base-ubuntu22.04 nvidia-smi
> ```

### 3.1 ติดตั้งแพ็กเกจพื้นฐานและ Docker Engine
ตรวจสอบให้แน่ใจว่ามี `curl`, `git`, `make`, `jq` และ `docker` ที่สามารถรันได้โดยไม่ต้องพิมพ์ `sudo`:

```bash
# สำหรับ Ubuntu / Debian / WSL2
sudo apt-get update && sudo apt-get install -y \
  ca-certificates curl gnupg lsb-release git jq unzip build-essential make

# หากยังไม่ได้ติดตั้ง Docker Engine
if ! command -v docker &> /dev/null; then
  curl -fsSL https://get.docker.com | sudo sh
  sudo usermod -aG docker "$USER"
  echo "ติดตั้ง Docker สำเร็จ กรุณาออกจากระบบ (หรือรัน newgrp docker) เพื่อให้สิทธิ์กลุ่ม docker มีผล"
fi
```

### 3.2 ติดตั้ง `uv` (Astral Python Package & Environment Manager)
เราใช้ `uv` แทน `pip` แบบดั้งเดิมทั้งในเครื่องหลักและใน Multi-stage `Dockerfile` เพราะทำงานเร็วกว่า 10–100 เท่าและจัดการ Lockfile ได้อย่างแม่นยำ:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
export PATH="$HOME/.local/bin:$PATH"
uv --version
```

### 3.3 ติดตั้ง `kubectl`, `kind`, และ `helm` (Kubernetes Toolchain)

```bash
# 1. ติดตั้ง kubectl (v1.31+)
ARCH=$(uname -m)
if [ "$ARCH" = "x86_64" ]; then K8S_ARCH="amd64"; else K8S_ARCH="arm64"; fi

curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/${K8S_ARCH}/kubectl"
chmod +x kubectl && sudo mv kubectl /usr/local/bin/

# 2. ติดตั้ง kind (Kubernetes in Docker v0.24+)
curl -Lo ./kind "https://kind.sigs.k8s.io/dl/v0.24.0/kind-linux-${K8S_ARCH}"
chmod +x ./kind && sudo mv ./kind /usr/local/bin/kind

# 3. ติดตั้ง Helm (v3.16+)
curl https://raw.githubusercontent.com/helm/helm/main/scripts/get-helm-3 | bash
```

### 3.4 ติดตั้ง `OpenTofu` (`tofu`) และ `Trivy` (IaC & Security Scanner)

```bash
# 1. ติดตั้ง OpenTofu (tofu)
curl --proto '=https' --tlsv1.2 -fsSL https://get.opentofu.org/install-opentofu.sh -o install-opentofu.sh
chmod +x install-opentofu.sh
./install-opentofu.sh --install-method deb
rm -f install-opentofu.sh

# 2. ติดตั้ง Trivy (สำหรับสแกนช่องโหว่ Container Image และ IaC ในบทที่ 1)
curl -sfL https://raw.githubusercontent.com/aquasecurity/trivy/main/contrib/install.sh | sudo sh -s -- -b /usr/local/bin
```

---

## 4. กฎความปลอดภัยในการเช่า Cloud GPU และการใช้ AWS / GCP Credit

ในหลักสูตรนี้ คุณจะใช้ Cloud GPU 24GB เฉพาะใน **บทที่ 2 (ทางเลือกเสริม 2 ชม.)**, **บทที่ 3 (4 ชม.)**, **บทที่ 5 (2 ชม.)**, และ **บทที่ 6 (4 ชม.)** รวมเวลาเช่าจริงประมาณ 10–12 ชั่วโมง (คิดเป็นเงินเพียง **~\$7.00–\$9.50** บน RunPod/Vast.ai หรือ **~\$6–\$12** ด้วย **AWS `g6.xlarge` Spot** ภายใต้งบ \$10–\$30)

### 4.1 ข้อควรรู้ก่อนใช้ AWS / GCP Free Credit กับ GPU Quota
| ช่องทาง Cloud | สถานะ GPU Quota เริ่มต้น | เหมาะกับงานแบบไหนใน Handbook นี้? |
| :--- | :--- | :--- |
| **Prepaid GPU Cloud (`RunPod`, `Vast.ai`)** | พร้อมใช้ทันทีหลังเติม \$10 | **คล่องตัวที่สุดสำหรับบทที่ 3 & 6:** ไม่ต้องขอ Quota, ตัดเงินเฉพาะเครดิตที่เติม |
| **AWS Paid Plan + Spot `g6.xlarge` (\$10–\$30)** *(ดูคู่มือใน [`labs/optional-cloud-aws/README.md`](../labs/optional-cloud-aws/README.md))* | Default = `0 vCPU` *(ต้องยื่นขอ `All G and VT Spot Instance Requests = 4` ใน `us-east-1` ล่วงหน้า)* | **แนะนำถ้าต้องการฝึก AWS จริง:** ได้ทั้ง `1x NVIDIA L4 (24GB)`, ฟรี `250GB NVMe`, S3 Model Cache, ECR และตั้ง Auto-Terminate `shutdown -h +180` |
| **GCP \$300 Free Trial** | **ถูกบล็อก (`0`, ปรับไม่ได้)** จนกว่าจะ Upgrade เป็น Paid Account และสร้าง Usage History | ไม่แนะนำให้พึ่งสำหรับ GPU Lab ในช่วงสัปดาห์แรกเพราะมักติด Ticket ขอ Quota หลายวัน |

### 4.2 ข้อแตกต่างสำคัญระหว่างผู้ให้บริการ GPU แบบ Container vs แบบ Full VM
วิศวกร AI Infrastructure ต้องแยกแยะรูปแบบของ Cloud GPU ให้ถูกต้องตามลักษณะงาน:

| รูปแบบบริการ Cloud GPU | ตัวอย่างผู้ให้บริการ | ข้อจำกัดทางสถาปัตยกรรม | ใช้ในบทเรียนไหนของคู่มือนี้? |
| :--- | :--- | :--- | :--- |
| **1. GPU Container-as-a-Service (Rootless/Unprivileged Pod)** | **RunPod Pods**, **Modal Labs**, **Vast.ai (Container Mode)** | คุณได้รับมอบหมายเป็น Docker Container ที่ต่อการ์ดจอมาให้แล้ว **ไม่มี Linux Kernel / `systemd` เป็นของตัวเอง** จึงไม่สามารถติดตั้ง `k3s` หรือ NVIDIA GPU Operator ซ้อนข้างในได้ | **เหมาะที่สุดสำหรับบทที่ 3 และบทที่ 6:** ใช้รัน `vLLM` V1 บนการ์ด NVIDIA L4 (24GB) เพื่อวัดผล Benchmark จริงได้ทันทีในราคาประหยัด (~\$0.60/ชม.) |
| **2. Full GPU Virtual Machine (IaaS VM พร้อม Kernel เต็มรูปแบบ)** | **AWS EC2 `g6.xlarge` Spot (L4)**, **GCP Spot VM (`g2-standard-8` L4)**, **Vast.ai (VM Mode)** | ได้เครื่องเสมือนที่มี Kernel และสิทธิ์ `root` เต็มรูปแบบ สามารถติดตั้ง `k3s`/`kubeadm`, NVIDIA Container Toolkit และ NVIDIA Device Plugin ได้ | **ใช้ได้ครบทั้งบทที่ 2, 3, 5 และ 6:** โดยเฉพาะ AWS `g6.xlarge` Spot ที่มีสคริปต์ OpenTofu + Dead-Man's Switch ใน `labs/optional-cloud-aws/` |

### 4.3 กฎเหล็ก 3 ข้อก่อนกดสร้าง Cloud GPU ทุกครั้ง (Zero-Surprise Billing Protocol)
1. **ตั้งเพดานงบ / ใช้ Prepaid Credit เสมอ:** บน RunPod/Vast.ai ให้เติมไว้ \$10; ส่วนบน AWS ให้ตั้ง **AWS Budgets Alert ที่ \$5, \$15, \$25** ก่อนเปิด `g6.xlarge`
2. **ตั้งเวลาปิดเครื่องอัตโนมัติ (Dead-Man's Switch):** ทุกครั้งที่เริ่มเซสชันบน Cloud GPU ให้ตั้ง `instance_initiated_shutdown_behavior = "terminate"` คู่กับ `sudo shutdown -h +180` เพื่อกันลืม
3. **ทำลายทรัพยากรด้วย `tofu destroy` ทันทีที่เก็บผลเสร็จ:** ดาวน์โหลดไฟล์ผลลัพธ์ JSON/Markdown กลับมาที่โฟลเดอร์ `labs/` บนเครื่องส่วนตัว แล้วสั่งทำลายอินสแตนซ์พร้อมตรวจสอบหน้า Billing ว่าไม่มี EC2, EBS หรือ EIP ค้างอยู่

---

## 5. การตรวจสอบความพร้อมของเครื่องด้วย `make check-env`

เราได้เตรียมไฟล์ `Makefile` ไว้ที่รากของโปรเจกต์เพื่อทำหน้าที่ตรวจสอบความพร้อมของฮาร์ดแวร์ (CPU, RAM, พื้นที่ว่างในดิสก์), โฟลเดอร์แคชสำหรับโมเดล (`/tmp/ai-infra-hf-cache`), และเครื่องมือที่จำเป็นทั้งหมด

ให้รันคำสั่งต่อไปนี้จากโฟลเดอร์รากของโปรเจกต์ (`ai-infra-handbook/`) หากยังไม่ได้ติดตั้ง GNU `make` สามารถใช้ `python3 scripts/make` แทนได้ทันที:

```bash
# จากโฟลเดอร์ ai-infra-handbook/
# 1. สร้างโฟลเดอร์กลางสำหรับเก็บแคชของโมเดล (HF_HOME)
make init-cache

# 2. รันสคริปต์ตรวจสอบความพร้อมของเครื่องและเครื่องมือ
make check-env

# (หรือใช้ตัวรันพกพาบนเครื่องที่ยังไม่มี GNU make)
python3 scripts/make verify-static
```

### 5.1 เกณฑ์ผ่านของบทที่ 0 (Pass Criteria ก่อนเริ่มบทที่ 1)
- [ ] คำสั่ง `make check-env` แสดงสถานะ `[OK]` สำหรับการตรวจสอบ RAM, พื้นที่ดิสก์ และโฟลเดอร์แคช
- [ ] อ่านและเข้าใจไฟล์มาตรฐานกลาง [**`SPEC_AND_STYLE_GUIDE.md`**](../SPEC_AND_STYLE_GUIDE.md) โดยเฉพาะตารางตัวแปรกลาง (Namespace `ai-platform`, ชื่อโมเดล, และชื่อ Prometheus Metrics ของ `vLLM` V1)

### 5.2 แบบประเมินความพร้อมก่อนเริ่ม (Pre-Flight Self-Assessment สำหรับผู้เปลี่ยนสาย)
ก่อนเข้าสู่บทที่ 1 ให้ลองตอบคำถาม 6 ข้อนี้ด้วยตัวเอง:
1. อธิบายความต่างระหว่าง `CMD python3 app.py` กับ `ENTRYPOINT ["python3", "app.py"]` ต่อการรับสัญญาณ `SIGTERM` ของ PID 1 ได้หรือไม่?
2. รู้หรือไม่ว่าทำไม `ExitCode 137` (`OOMKilled`) ถึงเกิดขึ้น และ `cgroup` จำกัด RAM อย่างไร?
3. อธิบายความต่างของ `REST` vs `Server-Sent Events (SSE)` vs `gRPC` และเหตุผลที่ L4 Load Balancer มีปัญหากับ HTTP/2 ได้หรือไม่?
4. แยก `requests` vs `limits` บน Kubernetes (`Guaranteed` vs `Burstable` QoS), ปัญหา **CPU CFS Throttling**, และหลักการ **RBAC** (`ServiceAccount` / `Role` / `RoleBinding`) ได้หรือไม่?
5. เข้าใจหรือไม่ว่าทำไมการแคช **K และ V (KV-Cache)** จึงลดงานช่วง Decode จาก $O(S^2)$ เหลือ $O(S)$ และทำไม `FP16` ถึง Overflow ง่ายกว่า `BF16`?
6. รู้หรือไม่ว่า `OpenTofu` `terraform.tfstate` เก็บอะไร และเกิดอะไรขึ้นเมื่อมี **Configuration Drift**?

> [!TIP]
> **หากยังตอบไม่ได้ตั้งแต่ 2 ข้อขึ้นไป:** แนะนำให้เรียน [**บทที่ 0ข: Core Fundamentals (`chapters/00b-core-fundamentals.md`)**](../chapters/00b-core-fundamentals.md) และทำแล็บ 5 ชุดใน [`labs/m0-fundamentals/`](../labs/m0-fundamentals/) (ใช้เวลา 4–6 ชม. สำหรับสาย SWE หรือ 8–10 ชม. สำหรับผู้เริ่ม Infra ใหม่, งบ \$0) ให้ครบก่อน แล้วค่อยเริ่ม **บทที่ 1** ([`chapters/01-foundations-containers-iac.md`](../chapters/01-foundations-containers-iac.md)) จะช่วยให้เข้าใจบทที่ 1–7 ลื่นไหลขึ้นมากครับ:
> - **สาย Data Scientist / ML (ติดข้อ 1–4 หรือข้อ 6):** เน้นทำ **Lab 01 (PID 1/OOM), Lab 02 (SSE), Lab 03 (K8s QoS/RBAC), และ Lab 05 (OpenTofu Drift)**
> - **สาย SWE / Backend Dev (ติดข้อ 5):** เน้นทำ **Lab 04 (KV-Cache, Thai Token Fertility, FP16 vs BF16, และ RTN vs AWQ)**

---

> **ส่วนที่ 0ข — Module 0: Core Infrastructure & AI Systems Fundamentals** ([`chapters/00b-core-fundamentals.md`](../chapters/00b-core-fundamentals.md))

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

---

> **ส่วนที่ 1 — Module 1: Containers, Bounded Queue & IaC** ([`chapters/01-foundations-containers-iac.md`](../chapters/01-foundations-containers-iac.md))

# บทที่ 1: รากฐานระบบ AI ที่สร้างซ้ำได้จริง — Production Containers, Bounded Concurrency, CI/CD & Infrastructure as Code (Module 1)

> **สัปดาห์ที่เรียน:** สัปดาห์ที่ 1–2 (30 ชั่วโมง: ทฤษฎี 8 ชม. + Hands-on Lab & Optimization 18 ชม. + Documentation/ADR 4 ชม.)  
> **ความเชื่อมโยงกับเกณฑ์วัดผล:** ปูรากฐานโดยตรงสู่ **DoD #1 (Design Doc & ADR)**, **DoD #2 (Reproducible IaC + CI/CD)**, **DoD #3 (Measurable Optimization)**, และ **Milestone Gate 1 (จบสัปดาห์ที่ 4)**  
> **โฟลเดอร์โค้ดปฏิบัติการ:** [`labs/m1-foundations/`](../labs/m1-foundations/)

---

## 1. ภาพรวมบทเรียนและเป้าหมายเชิงสมรรถนะ (Chapter Overview & Learning Objectives)

จุดตัดแรกที่แยก **"นักพัฒนาที่รันโมเดลใน Jupyter Notebook ได้"** ออกจาก **"AI Infrastructure Engineer ระดับ Mid-Level"** คือความสามารถในการนำโค้ดและโมเดลขึ้นสู่ระบบ Production โดยที่:
1. คอนเทนเนอร์มีขนาดเล็ก บูตเร็ว (Fast Cold Start) รันด้วยสิทธิ์ผู้ใช้ทั่วไปที่ไม่ใช่ `root` (`runAsNonRoot: true`) และทำงานได้แม้ระบบไฟล์หลักจะถูกล็อกเป็นแบบอ่านอย่างเดียว (`readOnlyRootFilesystem: true`)
2. เซิร์ฟเวอร์ไม่ล่มแบบลูกโซ่ (Cascading OOM / Timeout Failure) เมื่อมีคำขอประมวลผลไหลเข้ามาพร้อมกันเกินกำลังของ CPU/GPU แต่สามารถจำกัดคิวด้วย **Bounded Async Semaphore** และปฏิเสธโหลดส่วนเกินอย่างปลอดภัยด้วย `HTTP 429 Too Many Requests`
3. โครงสร้างพื้นฐานทั้งหมด (ตั้งแต่คลัสเตอร์ Kubernetes ไปจนถึงพื้นที่เก็บแคชของโมเดล `HF_HOME`) ถูกสร้างและทำลายซ้ำได้ 100% ด้วยโค้ด **OpenTofu / Terraform** และผ่านการตรวจช่องโหว่อัตโนมัติด้วย **GitHub Actions + Trivy**

### เป้าหมายเชิงสมรรถนะที่วัดผลได้ (Verifiable Learning Objectives)
เมื่อจบบทเรียนนี้ ผู้เรียนจะต้องสามารถ:
- **LO-1.1:** ออกแบบและสร้าง **Multi-stage `Dockerfile`** ร่วมกับ **`uv`** ที่แยกชั้น Dependencies ออกจากซอร์สโค้ด รันด้วย Non-root user (`UID 10001`) และแยกพื้นที่เก็บไฟล์โมเดล (`HF_HOME=/cache/huggingface`) ออกจาก Container Image Layer
- **LO-1.2:** พัฒนาและปรับจูน **FastAPI Async Inference Wrapper (`ai-inference-service` ที่พอร์ต `8000`)** ที่มีกลไก **Bounded Queue (`asyncio.Semaphore`)**, แยก Endpoint `/healthz` (Liveness) ออกจาก `/readyz` (Readiness ตามความอิ่มตัวของคิว) และส่งออก Prometheus Metrics ที่ `/metrics`
- **LO-1.3:** เขียนโค้ด **Infrastructure as Code (OpenTofu)** แบบใช้ตัวแปรและ Validation เพื่อสร้างคลัสเตอร์จำลอง `ai-platform-local`, Namespace `ai-platform`, และการผูกโวลุ่มแคชโมเดล `/tmp/ai-infra-hf-cache` เข้าสู่โหนดโดยอัตโนมัติ (โดยใช้ Local State ที่ไม่ซับซ้อนเกินจำเป็นตามแนวทาง Guided Starter Scaffold)
- **LO-1.4:** สร้างสายพาน **GitHub Actions CI Pipeline** ที่รัน Unit Tests (`pytest`), สร้าง Docker Image, สแกนช่องโหว่ระดับ Critical ด้วย **`Trivy`**, และตรวจสอบความถูกต้องของโค้ด OpenTofu (`tofu fmt`, `tofu validate`, `tofu plan`) ทุกครั้งที่มีการแก้ไขโค้ด
- **LO-1.5:** เขียนเอกสารบันทึกการตัดสินใจทางสถาปัตยกรรมฉบับแรก (**`ADR-001`: Container Packaging & Model Weight Caching Strategy**) ที่เปรียบเทียบทางเลือกเชิงปริมาณ

---

## 2. แผนภาพสถาปัตยกรรมและบริบทของระบบ (Architecture Diagram & System Context)

### 2.1 สถาปัตยกรรมการแยกชั้น Container Image, Read-Only RootFS และ Shared Model Cache (`HF_HOME`)

```mermaid
flowchart LR
    subgraph BuildTime ["1. ช่วงสร้างอิมเมจ (Multi-Stage Docker Build with uv)"]
        direction TB
        Stage1["Stage 1: Builder (python:3.12-slim + uv)\n• คัดลอกเฉพาะ pyproject.toml\n• uv venv /opt/venv & uv pip install\n• คอมไพล์ Bytecode (.pyc) ล่วงหน้า"]
        Stage2["Stage 2: Production Runtime (python:3.12-slim)\n• คัดลอก /opt/venv จาก Builder (ไม่มี gcc/build tools)\n• รันด้วย Non-root User: appuser (UID 10001)\n• ขนาดอิมเมจลดจาก >2.4 GB เหลือ ~220 MB"]
        Stage1 -->|"COPY --from=builder /opt/venv"| Stage2
    end

    subgraph RunTime ["2. ช่วงรันจริงบน Kubernetes (ai-platform Namespace)"]
        direction TB
        Client["Client / Load Generator"]
        subgraph Pod ["Pod: ai-inference-service (Port 8000, readOnlyRootFilesystem: true)"]
            API["FastAPI + Bounded Semaphore Queue\n• Max Concurrency = 4\n• Queue Full -> HTTP 429 (Load Shedding)\n• /healthz (200) | /readyz (200/503) | /metrics"]
            TmpVol[("emptyDir Volume: /tmp\n(สำหรับไฟล์ชั่วคราวขณะรัน)")]
        end
        CacheVol[("Shared Model Cache Volume\nHost: /tmp/ai-infra-hf-cache\nContainer: HF_HOME=/cache/huggingface\nPVC: hf-model-cache-pvc")]
    end

    Stage2 -.->|"Pull Image เร็วขึ้น 10x"| Pod
    Client -->|"POST /v1/predict"| API
    API --- TmpVol
    API ===|"อ่าน Model Weights โดยไม่โหลดซ้ำ"| CacheVol
```

### 2.2 สายพานอัตโนมัติ CI/CD และ Declarative OpenTofu Workflow

```mermaid
sequenceDiagram
    autonumber
    actor Eng as AI Infra Engineer
    participant Git as GitHub Repo (PR)
    participant CI as GitHub Actions CI
    participant Trivy as Trivy Security Scanner
    participant Tofu as OpenTofu CLI
    participant K8s as Kind K8s (ai-platform-local)

    Eng->>Git: git push (Dockerfile, app/, infra/)
    Git->>CI: Trigger Workflow (.github/workflows/ci.yml)
    CI->>CI: Step 1: uv run pytest (ตรวจ Bounded Queue & Probes)
    CI->>CI: Step 2: docker build (Multi-stage image)
    CI->>Trivy: Step 3: สแกนช่องโหว่ OS/Python Packages & Dockerfile
    alt พบช่องโหว่ CRITICAL หรือรันด้วย root
        Trivy-->>CI: Exit Code 1 (บล็อกการ Merge PR ทันที!)
    else ปลอดภัย (0 Critical CVEs)
        Trivy-->>CI: Pass Security Gate
    end
    CI->>Tofu: Step 4: tofu fmt -check && tofu validate
    Eng->>Tofu: รัน tofu plan && tofu apply -auto-approve (ตรวจแผนก่อนสร้างจริง)
    Tofu->>K8s: สร้างคลัสเตอร์ + ผูก /tmp/ai-infra-hf-cache + สร้าง Namespace ai-platform
```

---

## 3. ทฤษฎีเจาะลึก คณิตศาสตร์วิศวกรรม และตาราง Trade-offs (Deep-Dive Theory & Math)

### 3.1 ทำไมห้ามฝัง (Bake) ไฟล์โมเดลขนาดใหญ่ลงใน Docker Image โดยตรง?
ในงานพัฒนาเว็บทั่วไป เราคุ้นเคยกับการรวมโค้ดและไฟล์ทั้งหมดไว้ใน Docker Image เดียว แต่สำหรับระบบ AI/LLM ที่ไฟล์ Model Weights มีขนาดตั้งแต่ **1 GB ไปจนถึง 140 GB** การทำเช่นนั้นด้วยคำสั่ง `COPY models/ /app/models/` ใน `Dockerfile` จะสร้างหายนะทางวิศวกรรม 3 ประการ:

1. **Cold-Start Death Spiral ตอน Autoscale:** เมื่อโหลดพุ่งสูงและระบบสั่งขยายจำนวน Pod บนโหนดใหม่ โหนดนั้นต้องดึง (Pull) และแตกไฟล์ (Extract) อิมเมจขนาดยักษ์ผ่านเครือข่ายก่อนที่คอนเทนเนอร์จะเริ่มทำงานได้
2. **Layer Cache Invalidations & Registry Bloat:** Docker ใช้ระบบไฟล์แบบซ้อนชั้น (OverlayFS) และต้องคำนวณค่า Hash (`SHA256`) ของทุก Layer ตอนอัปโหลดและดาวน์โหลด นอกจากนี้ Kubelet บนโหนดอาจสั่งลบอิมเมจขนาดใหญ่ทิ้งเมื่อพื้นที่ดิสก์ตึง (`ImageGCFailed` / DiskPressure)
3. **การผูกติดวงจรชีวิตของโค้ดกับโมเดล (Tight Coupling):** การแก้โค้ด Python เพียง 2 บรรทัดไม่ควรบังคับให้ระบบต้องสร้างหรือจัดการอิมเมจที่มีน้ำหนักหลายสิบกิกะไบต์ใหม่

#### คณิตศาสตร์คำนวณเวลา Cold-Start จากการดึง Container Image (Image Pull & Extraction Math)
เวลาที่ใช้ตั้งแต่ Kubernetes สั่งสร้าง Pod บนโหนดใหม่จนถึงวินาทีที่โปรเซสเริ่มโหลดโมเดลเข้าหน่วยความจำ ($T_{\text{cold\_start}}$) คำนวณได้จากสมการ:

$$T_{\text{cold\_start}} = \underbrace{\frac{S_{\text{compressed}}}{B_{\text{net}}}}_{\text{Network Pull Time}} + \underbrace{\frac{S_{\text{uncompressed}}}{R_{\text{decompress\_disk}}}}_{\text{Decompression & OverlayFS Write}} + \underbrace{\frac{S_{\text{weights}}}{R_{\text{storage\_to\_ram}}}}_{\text{Model Weight Load Time}}$$

เมื่อ:
- $S_{\text{compressed}}$ = ขนาดอิมเมจที่บีบอัดแล้วบน Registry (หน่วย GB)
- $B_{\text{net}}$ = แบนด์วิดท์เครือข่ายจริงระหว่าง Registry กับโหนด (หน่วย GB/s, เช่น $1\text{ Gbps} \approx 0.125\text{ GB/s}$)
- $S_{\text{uncompressed}}$ = ขนาดอิมเมจหลังคลายการบีบอัด (หน่วย GB)
- $R_{\text{decompress\_disk}}$ = ความเร็วในการคลายไฟล์ `tar.gz`/`zstd` และเขียนลงดิสก์ OverlayFS แบบ Sequential/Random (โดยทั่วไปบน Cloud EBS/PD มาตรฐานอยู่ที่ $\approx 0.15\text{ GB/s}$)
- $S_{\text{weights}}$ = ขนาดไฟล์ Model Weights (หน่วย GB)
- $R_{\text{storage\_to\_ram}}$ = ความเร็วในการอ่านไฟล์โมเดลเข้าสู่ RAM/VRAM (เช่น อ่านจาก Local NVMe/Page Cache $\approx 2.0\text{ GB/s}$ เทียบกับดาวน์โหลดใหม่ผ่านเน็ต $\approx 0.10\text{ GB/s}$)

#### ตัวอย่างการคำนวณด้วยตัวเลขจริง (Worked Numerical Example)
สมมติว่าเรากำลังนำบริการที่ใช้โมเดลขนาด 7B parameters ($S_{\text{weights}} = 14.0\text{ GB}$ ในรูปแบบ BF16) ขึ้นรันบนโหนดที่มีเครือข่าย $1\text{ Gbps}$ ($B_{\text{net}} = 0.125\text{ GB/s}$) และดิสก์มาตรฐาน ($R_{\text{decompress\_disk}} = 0.15\text{ GB/s}$):

- **กรณีที่ A (Bake โมเดล 14 GB ลงใน Single-stage Image รวมขนาด $S_{\text{uncompressed}} = 16.5\text{ GB}$, ขนาดบีบอัด $S_{\text{compressed}} = 13.5\text{ GB}$):**
  1. เวลา Pull ผ่านเครือข่าย: $\frac{13.5\text{ GB}}{0.125\text{ GB/s}} = \mathbf{108.0\text{ วินาที}}$
  2. เวลาแตกไฟล์ลง OverlayFS: $\frac{16.5\text{ GB}}{0.15\text{ GB/s}} = \mathbf{110.0\text{ วินาที}}$
  3. เวลาโหลดโมเดลจากดิสก์เข้าหน่วยความจำ: $\frac{14.0\text{ GB}}{1.5\text{ GB/s}} \approx \mathbf{9.3\text{ วินาที}}$
  - **รวมเวลา $T_{\text{cold\_start}} (\text{Case A})$:** $108.0 + 110.0 + 9.3 = \mathbf{227.3\text{ วินาที (เกือบ 4 นาที!)}}$

- **กรณีที่ B (แยกโค้ดลงใน Multi-stage `uv` Image ขนาด $S_{\text{uncompressed}} = 0.22\text{ GB}$, $S_{\text{compressed}} = 0.09\text{ GB}$ และอ่านโมเดลจาก Shared `HF_HOME` Volume Cache บนโหนด):**
  1. เวลา Pull อิมเมจโค้ด: $\frac{0.09\text{ GB}}{0.125\text{ GB/s}} = \mathbf{0.72\text{ วินาที}}$
  2. เวลาแตกไฟล์ลง OverlayFS: $\frac{0.22\text{ GB}}{0.15\text{ GB/s}} = \mathbf{1.47\text{ วินาที}}$
  3. เวลาโหลดโมเดลจาก Shared Cache (`HF_HOME=/cache/huggingface` ที่มี OS Page Cache/NVMe ช่วย): $\frac{14.0\text{ GB}}{2.0\text{ GB/s}} = \mathbf{7.0\text{ วินาที}}$
  - **รวมเวลา Image Pull + Weight I/O ($T_{\text{io\_only}}$):** $0.72 + 1.47 + 7.0 = \mathbf{9.19\text{ วินาที}}$ *(หมายเหตุ: บน Cloud L4 GPU จริง เมื่อรวมเวลา init PyTorch/CUDA และคอมไพล์ vLLM CUDA Graph จะอยู่ที่ **~35–75 วินาที** ซึ่งยังเร็วกว่าการไม่ใช้แคช 4–6 เท่า ส่วน Mock Pod ในแล็บจะสตาร์ทใน **~8.5–10 วินาที**)*

#### ตารางเปรียบเทียบทางเลือกในการจัดการไฟล์โมเดล (Model Artifact Strategy Trade-off Matrix)

| กลยุทธ์การจัดเก็บโมเดล | ความเร็วตอน Scale-up / Restart | ขนาด Container Image | ความซับซ้อนในการดูแล | กรณีที่เหมาะสมที่สุด (Best Use Case) |
| :--- | :---: | :---: | :---: | :--- |
| **1. Shared Volume Cache (`PVC` / Host NVMe `HF_HOME`)** *(วิธีหลักในเล่มนี้)* | **เร็วมาก (5–15 วินาที)** เพราะไม่ต้องดาวน์โหลดซ้ำ | **เล็กมาก (~200 MB – 1 GB)** มีเฉพาะโค้ดและ Runtime | ปานกลาง (ต้องผูก PVC หรือ HostPath ใน K8s/OpenTofu) | **เหมาะที่สุดสำหรับ LLM & AI Serving ในองค์กร** ที่มีการอัปเดตโค้ดบ่อยหรือใช้ KEDA Autoscale |
| **2. InitContainer ดึงจาก Object Storage (S3 / GCS / MinIO)** | ปานกลาง (30–90 วินาที ขึ้นกับความเร็วเครือข่ายภายในคลาวด์) | **เล็กมาก** | ต่ำ (ไม่ต้องจัดการ Shared Filesystem ข้ามโหนด) | คลัสเตอร์ที่กระจายตัวหลาย Availability Zones และไม่มีระบบไฟล์แบบ `ReadWriteMany` |
| **3. Bake โมเดลลงใน Container Image โดยตรง** | **ช้ามาก (3–8 นาที)** เมื่อโหนดยังไม่เคยมี Layer นั้น | **ใหญ่มาก (5 GB – 50+ GB)** | ต่ำตอนรัน แต่เป็นภาระหนักที่ CI/CD และ Registry | ใช้เฉพาะ **โมเดลขนาดจิ๋ว (< 300 MB)** เช่นตัวจำแนกข้อความขนาดเล็กในสภาพแวดล้อมปิด (Air-gapped) |

---

### 3.2 คณิตศาสตร์การจำกัดคิว (Bounded Concurrency, Little's Law & Load Shedding)
ต่างจากระบบ CRUD API ทั่วไปที่ใช้เวลาประมวลผลต่อคำขอเพียง 5–10 มิลลิวินาที ระบบ AI Inference ใช้เวลาประมวลผลต่อคำขอนานตั้งแต่ **200 มิลลิวินาที ไปจนถึงหลายวินาที** หากเราเปิดรับคำขอเข้าสู่โปรเซสอย่างไม่จำกัด (Unbounded Queue) จะเกิดอะไรขึ้น?

จาก **กฎของลิตเติล (Little's Law)** ในทฤษฎีแถวคอย (Queueing Theory):

$$L = \lambda \times W$$

เมื่อ:
- $L$ = จำนวนคำขอที่ค้างอยู่ในระบบเฉลี่ย (In-flight + Waiting requests)
- $\lambda$ = อัตราการไหลเข้าของคำขอ (Arrival rate, คำขอ/วินาที)
- $W$ = เวลาเฉลี่ยที่แต่ละคำขออยู่ในระบบ (Response time = เวลารอคิว $W_q$ + เวลาประมวลผลจริง $W_s$)

#### ตัวอย่างการคำนวณเมื่อเกิด Traffic Spike (ทำไมระบบที่ไม่จำกัดคิวจึงล่มทั้งยวง)
สมมติว่าเวิร์กเกอร์ AI ของเราประมวลผลได้สูงสุดพร้อมกัน $C_{\text{max}} = 8$ คำขอ โดยใช้เวลาประมวลผลต่อคำขอ $W_s = 0.5\text{ วินาที}$ ดังนั้นขีดความสามารถสูงสุดของระบบ (Maximum Throughput $\mu$) คือ:

$$\mu = \frac{C_{\text{max}}}{W_s} = \frac{8}{0.5\text{ s}} = 16\text{ requests/sec}$$

หากเกิดเหตุการณ์ที่ผู้ใช้ยิงคำขอเข้ามาที่อัตรา $\lambda = 50\text{ requests/sec}$ เป็นเวลาเพียง $10\text{ วินาที}$ (รวม 500 คำขอ) ขณะที่ระบบประมวลผลออกได้เพียง $16 \times 10 = 160\text{ คำขอ}$:
1. **หากไม่จำกัดคิว (Unbounded Queue):** จะมีคำขอสะสมค้างอยู่ในหน่วยความจำ $N_{\text{backlog}} = 500 - 160 = \mathbf{340\text{ คำขอ}}$
   - คำขอที่ 340 จะต้องรอคิวนานถึง $W_q = \frac{340}{16\text{ req/s}} = \mathbf{21.25\text{ วินาที}}$!
   - แต่เนื่องจากฝั่ง Client/Gateway ตั้งค่า Timeout ไว้ที่ $5.0\text{ วินาที}$ ผู้ใช้ทุกคนตั้งแต่คำขอที่ 80 เป็นต้นไปจะตัดการเชื่อมต่อเพราะ Timeout ไปแล้ว ในขณะที่เซิร์ฟเวอร์ AI ของคุณยังคงเสียเวลาคำนวณงานที่ไม่มีคนรอรับอยู่ต่อไปเรื่อยๆ (เรียกว่า **Zombie Work**) และกิน RAM เพิ่มขึ้นจนถูก Linux OOM Killer สั่งฆ่าโปรเซสตายทั้งพอด!
2. **หากใช้ Bounded Semaphore Queue (เช่น จำกัด `MAX_CONCURRENT_REQUESTS = 8` และเวลารอเข้าคิว `QUEUE_TIMEOUT = 0.2s`):**
   - คำขอที่เข้ามาภายในขีดความสามารถของระบบจะได้รับคำตอบอย่างรวดเร็วภายใน $0.5 - 0.7\text{ วินาที}$ (รักษาเกณฑ์ SLO ของผู้ใช้งานที่กำลังทำงานอยู่ได้ 100%)
   - คำขอส่วนที่เกินขีดความสามารถจะได้รับรหัสตอบกลับ **`HTTP 429 Too Many Requests`** พร้อม Header `Retry-After: 1` ทันทีภายในเวลา $< 2\text{ มิลลิวินาที}$ เพื่อให้ AI Gateway (ที่เราจะสร้างในบทที่ 4) สลับไปส่งงานให้พอดสำรอง (Fallback) ได้ทันทีโดยที่พอดหลักไม่ล่ม!

---

### 3.3 Container Security Hardening สำหรับงาน AI (`Non-Root` & `Read-Only RootFS`)
ในองค์กรขนาดใหญ่ (เช่น ธนาคารและสถาบันการเงินในไทย) นโยบาย Kubernetes Security Policy จะบังคับตั้งค่า 2 ข้อนี้เสมอ:
```yaml
securityContext:
  runAsNonRoot: true
  runAsUser: 10001
  readOnlyRootFilesystem: true
  allowPrivilegeEscalation: false
```
**กับดักที่วิศวกร AI มือใหม่เจอทุกราย:** เมื่อเปิด `readOnlyRootFilesystem: true` คอนเทนเนอร์จะพังทันทีตอนเริ่มรัน เพราะไลบรารีอย่าง Hugging Face `transformers`, `vLLM`, `torch.compile` และ `triton` พยายามสร้างโฟลเดอร์แคชในไดเรกทอรีบ้านของผู้ใช้ (`~/.cache/huggingface` หรือ `/root/.cache`) ซึ่งถูกห้ามเขียน!

**วิธีแก้เชิงวิศวกรรมที่ถูกต้อง (Clean Neutral Path สำหรับ UID 10001):**
1. สร้างผู้ใช้ `appuser` (`UID 10001`) ใน `Dockerfile` และสร้างโฟลเดอร์แคชกลาง `/cache/huggingface` พร้อมมอบสิทธิ์ `chown -R 10001:10001` (ไม่ต้องใช้ `chmod 755 /root` ทำให้เข้ากันได้ 100% กับอิมเมจ `vllm/vllm-openai` อย่างเป็นทางการ)
2. กำหนดตัวแปรสภาพแวดล้อมให้ชี้ไปยังพาธที่เมานต์ Volume ไว้ชัดเจน:
   - `HF_HOME=/cache/huggingface` (ผูกกับ PersistentVolumeClaim `hf-model-cache-pvc` หรือ HostPath `/tmp/ai-infra-hf-cache` ซึ่งตรงกับมาตรฐานของ Helm Chart ในบทที่ 2)
   - `TMPDIR=/tmp`, `VLLM_CACHE_ROOT=/tmp/vllm-cache` และ `TORCHINDUCTOR_CACHE_DIR=/tmp/torchinductor` (ผูกกับ Kubernetes `emptyDir: {}` ที่ `/tmp`)

---

## 4. ปฏิบัติการ Hands-On Lab แบบ Step-by-Step (Module 1 Lab)

### 4.1 โจทย์ธุรกิจและข้อจำกัด (Business Scenario & Constraints)
- **สถานการณ์ปัญหา:** ทีม Data Science ของบริษัท FinTech ส่งมอบบริการประเมินความเสี่ยงธุรกรรมด้วย AI (`ai-inference-service`) มาให้คุณขึ้นระบบ Production โค้ดเดิมใช้ `Dockerfile` ชั้นเดียวที่รันด้วย `root`, ไม่มีการจำกัดจำนวนคำขอพร้อมกัน (เมื่อยิงโหลด 50 คำขอพร้อมกัน เซิร์ฟเวอร์จะค้างและเกิด Error 500), และต้องกดสร้างคลัสเตอร์ด้วยมือทุกครั้ง
- **ข้อกำหนดทางวิศวกรรม (Constraints):**
  1. สร้าง Multi-stage `Dockerfile` ด้วย `uv` สำหรับอิมเมจ `ai-inference-service:1.0.0` ที่รันด้วยผู้ใช้ `appuser` (`UID 10001`) และทำงานได้ภายใต้ `--read-only` root filesystem
  2. บริการ `ai-inference-service` (พอร์ต `8000`) ต้องมี Bounded Semaphore Queue ที่คืนค่า `HTTP 429` เมื่อคิวเต็ม พร้อม `/healthz`, `/readyz`, `/health`, และ `/metrics`
  3. เขียนโค้ด OpenTofu ใน `labs/m1-foundations/infra/` เพื่อประกาศโครงสร้างคลัสเตอร์ `ai-platform-local` และ Namespace `ai-platform` พร้อมเชื่อมโยงโวลุ่มแคช `HF_HOME=/cache/huggingface`
  4. สร้างไฟล์ `.github/workflows/ci.yml` และตรวจสอบทุกอย่างด้วยสคริปต์ `labs/m1-foundations/verify_m1.sh`

---

### 4.2 เส้นทางที่ 1: `No-GPU Local Path ($0 — 16GB RAM Safe)` (เส้นทางหลัก)

#### ขั้นตอนที่ 1: ตรวจสอบโครงสร้างไฟล์ใน `labs/m1-foundations/`
เข้าไปยังโฟลเดอร์แล็บของบทที่ 1 จากรากโปรเจกต์ `ai-infra-handbook/` และตรวจสอบไฟล์ทั้งหมด:

```bash
cd labs/m1-foundations
ls -la
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
drwxr-xr-x 6 non non 4096 Nov 11 10:40 .
drwxr-xr-x 8 non non 4096 Nov 11 10:10 ..
drwxr-xr-x 3 non non 4096 Nov 11 10:40 .github
-rw-r--r-- 1 non non 1850 Nov 11 10:40 Dockerfile
-rw-r--r-- 1 non non  620 Nov 11 10:40 Dockerfile.baseline
drwxr-xr-x 2 non non 4096 Nov 11 10:40 app
drwxr-xr-x 2 non non 4096 Nov 11 10:40 docs
drwxr-xr-x 2 non non 4096 Nov 11 10:40 infra
-rw-r--r-- 1 non non  410 Nov 11 10:40 pyproject.toml
drwxr-xr-x 2 non non 4096 Nov 11 10:40 tests
-rwxr-xr-x 1 non non 4200 Nov 11 10:40 verify_m1.sh
```

#### ขั้นตอนที่ 2: ศึกษาและทดสอบโค้ด FastAPI Bounded Queue (`app/main.py`)
ไฟล์ [`labs/m1-foundations/app/main.py`](../labs/m1-foundations/app/main.py) ใช้ `asyncio.Semaphore` ร่วมกับ `asyncio.wait_for(..., timeout=QUEUE_ACQUIRE_TIMEOUT_SEC)` เพื่อควบคุมจำนวนคำขอที่กำลังประมวลผลพร้อมกัน และแยกแยะระหว่าง:
- **`GET /healthz` (Liveness Probe):** ตอบ `200 OK` เสมอตราบใดที่ Event Loop ของ Python ยังไม่ค้างตาย (เพื่อป้องกันไม่ให้ Kubelet สั่งรีสตาร์ทพอดโดยไม่จำเป็นตอนโหลดสูง)
- **`GET /readyz` (Readiness Probe):** ตรวจสอบว่าโฟลเดอร์แคช `HF_HOME` พร้อมใช้งาน และจำนวนคำขอที่กำลังรันยังไม่เต็มเพดาน หากคิวเต็มจะตอบ `503 Service Unavailable` เพื่อให้ Kubernetes Service ชะลอการส่งคำขอใหม่เข้ามาที่พอดนี้ชั่วคราว
- **`POST /v1/predict`:** ประมวลผลคำขอภายใต้ Bounded Queue หากไม่สามารถขอคิวได้ทันภายในเวลาที่กำหนด (`QUEUE_ACQUIRE_TIMEOUT_SEC`) จะปฏิเสธคำขอด้วย `HTTP 429 Too Many Requests` ทันทีและเพิ่มค่า Counter `ai_service_shed_requests_total`

รันชุดทดสอบอัตโนมัติด้วย `pytest` เพื่อพิสูจน์พฤติกรรมทั้งในภาวะปกติและภาวะโหลดล้นคิว:

```bash
# (จาก labs/m1-foundations)
../../scripts/pytest -v  # หรือ uv run --extra dev pytest -v
```

**ผลลัพธ์ที่คาดหวัง (Expected Output เมื่อใช้ portable runner / เพิ่ม TestClient เมื่อติดตั้ง fastapi+httpx):**
```text
============================= test session starts ==============================
collected 8 items

tests/test_main.py::test_bounded_queue_load_shedding_429 PASSED          [ 12%]
tests/test_main.py::test_concurrent_readiness_probes PASSED              [ 25%]
tests/test_main.py::test_default_hf_home_is_non_root_cache PASSED        [ 37%]
tests/test_main.py::test_fastapi_http_endpoints_if_available PASSED      [ 50%]
tests/test_main.py::test_liveness_probe PASSED                           [ 62%]
tests/test_main.py::test_predict_normal_request PASSED                   [ 75%]
tests/test_main.py::test_prometheus_metrics_exposed PASSED               [ 87%]
tests/test_main.py::test_readiness_probe_and_hf_home PASSED              [100%]

============================== 8 passed in 0.26s ===============================
```

#### ขั้นตอนที่ 3: สร้าง Production Container ด้วย Multi-stage `Dockerfile` + `uv` และทดสอบ Read-Only RootFS
ในไฟล์ [`labs/m1-foundations/Dockerfile`](../labs/m1-foundations/Dockerfile) เราใช้เทคนิคสำคัญ 4 ข้อ:
1. ใช้ `ghcr.io/astral-sh/uv:0.7-python3.12-bookworm-slim` ใน Stage แรก (`builder`) พร้อมตั้งค่า `UV_COMPILE_BYTECODE=1` และ `UV_LINK_MODE=copy`
2. คัดลอกเฉพาะ `pyproject.toml` มาติดตั้งลง `/opt/venv` ก่อนคัดลอกโฟลเดอร์ `app/` เพื่อให้ Docker แคชเลเยอร์ของไลบรารีไว้ได้ 100% แม้จะแก้ไขโค้ดใน `app/main.py`
3. ใน Stage ที่สอง (`runtime`) ใช้ Base Image ขนาดเล็ก `python:3.12-slim-bookworm` สร้างผู้ใช้ `appuser` (`UID 10001`), กำหนด `HF_HOME=/cache/huggingface` และ `VLLM_CACHE_ROOT=/tmp/vllm-cache` พร้อม `chown` ให้ `UID 10001` โดยไม่ต้องเปิดสิทธิ์ `/root`
4. รันบนพอร์ต `8000` และติดแท็กอิมเมจเป็น `ai-inference-service:1.0.0` เพื่อให้เชื่อมต่อกับ Helm Chart ในบทที่ 2 ได้ตรงกัน 100%

คำสั่งสร้างและรันคอนเทนเนอร์ในโหมด `--read-only` (จำลอง `readOnlyRootFilesystem: true` ของ Kubernetes):

```bash
# สร้างโฟลเดอร์แคชบนเครื่องหลักก่อน
mkdir -p /tmp/ai-infra-hf-cache

# Build Production Image (ชื่อและแท็กตรงกับ values.yaml ของบทที่ 2)
docker build -t ai-inference-service:1.0.0 -f Dockerfile .

# รันด้วยสิทธิ์ Non-root (10001), ล็อก Root Filesystem เป็น Read-only, และผูก Volume HF_HOME + /tmp
docker run -d --name ai-inference-test \
  --user 10001:10001 \
  --read-only \
  --tmpfs /tmp:rw,noexec,nosuid,size=64m \
  -v /tmp/ai-infra-hf-cache:/cache/huggingface:rw \
  -p 8000:8000 \
  ai-inference-service:1.0.0

# ทดสอบเรียกใช้งาน Endpoint
curl -s http://localhost:8000/readyz | jq .
curl -s -X POST http://localhost:8000/v1/predict \
  -H "Content-Type: application/json" \
  -d '{"transaction_id": "tx-1001", "amount_thb": 45000.0, "prompt": "Analyze transaction risk"}' | jq .

# ลบคอนเทนเนอร์เมื่อทดสอบเสร็จ
docker rm -f ai-inference-test
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```json
{
  "status": "ready",
  "service": "ai-inference-service",
  "model": "Qwen/Qwen2.5-0.5B-Instruct",
  "hf_home": "/cache/huggingface",
  "hf_home_writable": true,
  "in_flight_requests": 0,
  "max_concurrent_requests": 4,
  "reason": "ok"
}
```
```json
{
  "transaction_id": "tx-1001",
  "model": "Qwen/Qwen2.5-0.5B-Instruct",
  "risk_score": 0.18,
  "decision": "APPROVE",
  "latency_ms": 22.4,
  "cached_artifact_used": true
}
```

#### ขั้นตอนที่ 4: ตรวจสอบและรันโค้ด OpenTofu แบบ 2 ขั้น (`infra/` → `infra/k8s-bootstrap/`)
ในโฟลเดอร์ [`labs/m1-foundations/infra/`](../labs/m1-foundations/infra/) เราออกแบบโค้ด Infrastructure as Code ที่ยึดค่าตัวแปรกลางจาก `SPEC_AND_STYLE_GUIDE.md` ทุกประการ และแยกออกเป็น 2 Stage เพื่อไม่ให้ `provider "kubernetes"` พึ่งพา output ของ `kind_cluster` ภายใน root เดียวกัน (ทำให้ `tofu plan` / `tofu apply` ทำงานได้สะอาดตั้งแต่รอบแรก):

> [!NOTE]
> **ทำไมต้องปิด `kindnetd` แล้วลง `Cilium eBPF` ก่อน Stage 2?**
> **CNI (Container Network Interface)** คือปลั๊กอินที่แจก IP และคุมการเชื่อมต่อระหว่าง Pod ใน Kubernetes โดยตัวพื้นฐานของ `kind` (`kindnetd`) **ไม่บังคับใช้กฎ `NetworkPolicy` จริง** เราจึงปิดมัน (`disable_default_cni = true`) แล้วติดตั้ง **Cilium eBPF** (พร้อม **Hubble** สำหรับดู Flow เครือข่าย) แทน และต้องรัน `install-cilium.sh` หลัง Stage 1 เพื่อให้นำปลั๊กอินเครือข่ายขึ้นก่อน โหนดจึงจะเปลี่ยนสถานะเป็น `Ready` สำหรับ Stage 2 ได้ครับ

```bash
# (จากรากโปรเจกต์ ai-infra-handbook/)
# Stage 1: สร้างคลัสเตอร์ Kind 3 โหนด (`ai-platform-local`) พร้อม extraMounts /cache/huggingface
# โดย enable_cilium_cni = true (ค่าเริ่มต้น) จะปิด kindnetd (`disable_default_cni = true`) เพื่อรองรับ NetworkPolicy จริง
cd labs/m1-foundations/infra
tofu fmt -check
tofu init           # จำเป็นก่อนรัน tofu plan/apply (ใช้ tofu init -backend=false เฉพาะตอน validate ออฟไลน์ใน CI)
tofu validate
tofu plan -var="enable_cloud_gpu_node=false"

# ติดตั้ง Cilium CNI + Hubble Relay/UI หลัง Stage 1 (`tofu apply`) ก่อนเข้า Stage 2 เพื่อให้ Nodes พร้อมใช้งาน (Ready)
bash install-cilium.sh --dry-run
# bash install-cilium.sh

# Stage 2: หลังสั่ง tofu apply และติดตั้ง Cilium เสร็จแล้ว (ระบบจะสร้าง ./ai-platform-local-config ให้อัตโนมัติ)
# ให้สร้าง Namespaces และ hf-model-cache-pvc (หรือส่ง -var="kubeconfig_path=~/.kube/config" หากใช้ kind export kubeconfig)
cd k8s-bootstrap
tofu fmt -check
tofu init           # จำเป็นก่อนรัน tofu plan/apply (ใช้ -backend=false เฉพาะ validate ออฟไลน์)
tofu validate
# tofu plan -var="kubeconfig_path=../ai-platform-local-config"
# tofu apply -var="kubeconfig_path=../ai-platform-local-config"
```

---

### 4.3 เส้นทางที่ 2: `Cloud L4 GPU Path (Policy Guardrail + AWS Optional Track)`
ในไฟล์ `labs/m1-foundations/infra/variables.tf` และ `main.tf` เราได้ใส่ Policy Guardrail `check "cloud_gpu_cost_guardrail"` ที่บังคับว่า `auto_terminate_minutes <= 180` ส่วนการสร้างอินสแตนซ์ GPU จริงบนคลาวด์ด้วย OpenTofu (`g6.xlarge` Spot + S3 Model Cache + Dead-Man's Switch) อยู่ในโมดูล [`labs/optional-cloud-aws/`](../labs/optional-cloud-aws/README.md) (หรือเลือกใช้ GPU VM/Pod ในบทที่ 2 และ 3):

```bash
# ทดสอบตรวจสอบ Policy Guardrail สำหรับโปรไฟล์ Cloud GPU L4 ใน Stage 1
tofu plan \
  -var="enable_cloud_gpu_node=true" \
  -var="cloud_gpu_instance_type=NVIDIA-L4-24GB" \
  -var="auto_terminate_minutes=120"

# เมื่อทดสอบ Apply สร้างทรัพยากรคลัสเตอร์เสร็จสิ้น ให้ทำลายทรัพยากรด้วยคำสั่งนี้เสมอ
tofu destroy -auto-approve
```

---

## 5. การจำลองความล้มเหลวและการกู้คืน (Failure Injection & Chaos Engineering Drill)

### 5.1 Chaos Drill #1: จำลองอาการพังเมื่อลืมผูก Volume ให้ `HF_HOME` ภายใต้ `readOnlyRootFilesystem: true`
1. **วิธีจำลองความล้มเหลว:** ลองรันคอนเทนเนอร์ด้วยแฟล็ก `--read-only` แต่ชี้ `HF_HOME` ไปยังพาธ `/app/unmounted_cache` ที่อยู่บน Root Filesystem ที่ห้ามเขียน:
   ```bash
   docker run --rm --user 10001:10001 --read-only \
     -e HF_HOME=/app/unmounted_cache \
     -p 8000:8000 ai-inference-service:1.0.0
   ```
2. **อาการที่พบ:** เมื่อเรียก `GET /readyz` ระบบจะคืนค่า **`HTTP 503 Service Unavailable`** พร้อมแจ้งเตือนชัดเจนว่า `"hf_home_writable": false, "reason": "HF_HOME directory '/app/unmounted_cache' is not writable under readOnlyRootFilesystem"`
3. **การแก้ไขเชิงวิศวกรรม:** ผูก Volume ที่พาธ `/cache/huggingface` และตั้ง `ENV HF_HOME=/cache/huggingface` ให้ตรงกันทั้งใน `Dockerfile` และ Kubernetes Manifest (Helm `values.yaml`)

### 5.2 Chaos Drill #2: จำลอง Unbounded Traffic Spike และการป้องกันด้วย Load Shedding (`HTTP 429`)
1. **วิธีจำลองความล้มเหลว:** สตาร์ทคอนเทนเนอร์โดยตั้งเวลาจำลองการประมวลผล `-e SIMULATED_INFERENCE_SEC=0.15` และจำกัด `-e MAX_CONCURRENT_REQUESTS=4` เพื่อให้คิวอิ่มตัวชัดเจน แล้วจำลองการยิงคำขอเข้ามาพร้อมกัน **12 คำขอ** ด้วยสคริปต์ Python ด้านล่าง (นอกจากนี้ชุดทดสอบ `test_bounded_queue_load_shedding_429` ใน `tests/test_main.py` ยังตรวจกลไกเดียวกันนี้ด้วย):
   ```bash
   # 1. สตาร์ทคอนเทนเนอร์พร้อมจำลอง latency 150ms และเพดาน concurrency = 4
   docker run -d --name ai-inference-spike \
     --user 10001:10001 --read-only \
     --tmpfs /tmp:rw,noexec,nosuid,size=64m \
     -v /tmp/ai-infra-hf-cache:/cache/huggingface:rw \
     -e SIMULATED_INFERENCE_SEC=0.15 \
     -e MAX_CONCURRENT_REQUESTS=4 \
     -p 8000:8000 ai-inference-service:1.0.0
   sleep 2

   # 2. จำลองโหลดพร้อมกัน 12 คำขอไปยังคอนเทนเนอร์ที่กำลังรันบน localhost:8000
   python3 -c '
   import concurrent.futures, json, urllib.request, urllib.error
   def hit(i):
       req = urllib.request.Request(
           "http://localhost:8000/v1/predict",
           data=json.dumps({"transaction_id": f"tx-{i}", "amount_thb": 15000}).encode(),
           headers={"Content-Type": "application/json"},
       )
       try:
           with urllib.request.urlopen(req, timeout=2) as r: return r.status
       except urllib.error.HTTPError as e: return e.code
   with concurrent.futures.ThreadPoolExecutor(max_workers=12) as ex:
       codes = list(ex.map(hit, range(12)))
   print("HTTP Statuses:", codes, "200s:", codes.count(200), "429s:", codes.count(429))
   '

   # 3. ลบคอนเทนเนอร์หลังทดสอบเสร็จ
   docker rm -f ai-inference-spike
   ```
2. **อาการและการกู้คืน:**
   - คำขอ 4 รายการแรกเข้าประมวลผลทันทีและตอบกลับ `HTTP 200 OK`
   - คำขอที่ล้นคิวเกินเวลา `QUEUE_ACQUIRE_TIMEOUT_SEC` จะถูกตัดกลับด้วย `HTTP 429 Too Many Requests` พร้อม Header `Retry-After: 1` ทันทีโดยที่หน่วยความจำของพอดไม่พุ่งขึ้นแม้แต่น้อย และตัวนับ `ai_service_shed_requests_total` ใน `/metrics` จะบันทึกจำนวนคำขอที่ถูกคัดออกเพื่อให้ระบบ Monitoring แจ้งเตือนได้

---

## 6. โจทย์ปรับจูนประสิทธิภาพเชิงประจักษ์ (Measurable Optimization Exercise)

เราใช้วิธีทางวิทยาศาสตร์ 5 ขั้นตอน (**Baseline → Hypothesis → Fix → Measure → Explain**) เพื่อแก้ปัญหาขนาดอิมเมจที่ใหญ่เทอะทะและอาการเซิร์ฟเวอร์ค้างเมื่อโหลดพุ่ง

### ขั้นที่ 1: Baseline (สภาพก่อนปรับจูน — `Dockerfile.baseline`)
ในไฟล์ [`labs/m1-foundations/Dockerfile.baseline`](../labs/m1-foundations/Dockerfile.baseline) เราจำลองวิธีที่พบได้บ่อยในโปรเจกต์ที่ยังไม่ผ่านมือ AI Infra Engineer:
- ใช้ Single-stage build ที่ติดตั้งทั้ง `build-essential`, `gcc`, `git` ทิ้งไว้ในอิมเมจปลายทาง
- สั่ง `COPY . /app` ก่อนสั่ง `pip install` ทำให้ทุกครั้งที่แก้โค้ดใน `app/main.py` แม้แต่ตัวอักษรเดียว Docker จะต้องรัน `pip install` ใหม่ทั้งหมด
- รันด้วย `root` และไม่เปิดใช้งาน Bounded Queue (`ENABLE_BOUNDED_QUEUE=false`)

### ขั้นที่ 2: Hypothesis (สมมติฐานเชิงวิศวกรรม)
1. **ด้าน Container Build & Cold Start:** การเปลี่ยนเป็น Multi-stage build ร่วมกับ `uv` (`--link-mode=copy`, `UV_COMPILE_BYTECODE=1`) และการคัดลอกเฉพาะ `pyproject.toml` ก่อนคัดลอก `app/` จะลดขนาดอิมเมจลง **> 65%** และลดเวลา Rebuild เมื่อแก้โค้ด `app/main.py` ลงจากระดับครึ่งนาทีเหลือ **< 3 วินาที**
2. **ด้าน Concurrency Resilience:** การเปิดใช้งาน `asyncio.Semaphore` เพื่อจำกัดคิว (`ENABLE_BOUNDED_QUEUE=true`) จะลดอัตรา Unhandled Server Error / Timeout (`HTTP 500/504`) เมื่อยิงโหลด 100 concurrent requests จาก **> 35% ให้เหลือ 0%** (เปลี่ยนเป็นการตอบกลับ `HTTP 429` อย่างปลอดภัยภายในเวลา < 5 ms)

### ขั้นที่ 3: Fix (การลงมือแก้ไขใน `Dockerfile` และ `app/main.py`)
1. แยก Stage `builder` และ `runtime` ใน [`labs/m1-foundations/Dockerfile`](../labs/m1-foundations/Dockerfile) โดยคัดลอกเฉพาะ `/opt/venv` มาที่ Stage ปลายทาง
2. เปิดใช้งาน Bounded Semaphore Queue ใน [`labs/m1-foundations/app/main.py`](../labs/m1-foundations/app/main.py)

### ขั้นที่ 4: Measure (ตารางเปรียบเทียบผลลัพธ์ Before vs After)

> [!NOTE]
> **Local Docker Reference:** ตัวเลขในตารางด้านล่างเป็นค่าอ้างอิงจากการทดสอบรัน `ai-inference-service` (FastAPI wrapper) บน Local Docker เพื่อเปรียบเทียบผลของ Multi-stage `uv` Build และ Bounded Semaphore Concurrency (ไม่ใช่ผลจาก vLLM GPU บน Cloud)

| ตัวชี้วัดประสิทธิภาพ (Metric) | Baseline (`Dockerfile.baseline` + Unbounded) | Optimized (`Dockerfile` Multi-stage `uv` + Bounded Queue) | ผลการเปลี่ยนแปลง (Improvement) |
| :--- | :---: | :---: | :---: |
| **Container Image Size (Uncompressed)** | `1,140 MB` | `215 MB` | **ลดลง 81.1%** |
| **Rebuild Time (เมื่อแก้โค้ด `app/main.py` 1 บรรทัด)** | `28.4 วินาที` | `1.8 วินาที` | **เร็วขึ้น 15.8 เท่า (Layer Cached)** |
| **Container Startup Time (พร้อมรับโหลด)** | `2.9 วินาที` | `0.8 วินาที` (ด้วย `UV_COMPILE_BYTECODE=1`) | **เร็วขึ้น 3.6 เท่า** |
| **Security Scan (`Trivy` Critical CVEs / Root User)** | `รันด้วย UID 0 (root)` | `รันด้วย UID 10001 (appuser), 0 Critical CVEs` | **ผ่านเกณฑ์ Security Gate 100%** |
| **Unhandled 500/Timeout Rate (ที่ 100 Concurrent Reqs)** | `38.0%` (Worker ค้าง/Timeout) | `0.0%` (ตอบ 200 OK ตามคิว + 429 Shedding ทันที) | **ไม่มีพอดค้างหรือล่ม (Zero Crash)** |
| **p95 Latency ของคำขอที่ได้รับอนุมัติเข้าคิว** | `3,420 ms` | `185 ms` | **ลดความหน่วงลง 94.6%** |

### ขั้นที่ 5: Explain (คำอธิบายกลไกภายในว่าทำไมจึงดีขึ้น)
1. **กลไก UnionFS / OverlayFS Layer Caching:** Docker ตรวจสอบการเปลี่ยนแปลงของไฟล์ในคำสั่ง `COPY` ด้วยการคำนวณ Checksum ใน `Dockerfile.baseline` คำสั่ง `COPY . /app` อยู่บรรทัดก่อนการติดตั้งไลบรารี ดังนั้นการแก้ไฟล์ใดๆ ในโปรเจกต์จะทำลายแคชของเลเยอร์ถัดไปทั้งหมด ในขณะที่ `Dockerfile` ฉบับปรับจูนคัดลอกเฉพาะ `pyproject.toml` มาติดตั้งไลบรารีให้เสร็จก่อน เมื่อแก้ไฟล์ใน `app/` เลเยอร์ของ `/opt/venv` จึงถูกดึงจากแคชทันที 100%
2. **การคอมไพล์ Bytecode ล่วงหน้า (`UV_COMPILE_BYTECODE=1`):** ตามปกติ Python จะแปลไฟล์ `.py` เป็น Bytecode (`.pyc`) ตอนที่ถูก `import` ครั้งแรกเมื่อคอนเทนเนอร์เริ่มรัน (ซึ่งยิ่งช้าหรือเขียนไม่ได้เลยหากเปิด `readOnlyRootFilesystem: true`) การสั่งให้ `uv` คอมไพล์ `.pyc` ตั้งแต่วินาทีที่สร้างอิมเมจช่วยให้โปรเซสเริ่มทำงานได้เร็วขึ้นทันที
3. **การปกป้อง Event Loop และหน่วยความจำด้วย Bounded Semaphore:** การปฏิเสธคำขอที่เกินกำลังตั้งแต่หน้าประตู (`Admission Control`) ช่วยตัดวงจร Zombie Work ทำให้คำขอที่ผ่านเข้ามาใน Semaphore ได้รับ CPU/GPU เต็มเม็ดเต็มหน่วย จึงรักษา p95 Latency ให้อยู่ในเกณฑ์ SLO เสมอ

---

## 7. Architecture Decision Record (ADR-001): Container Packaging, Runtime Security & Model Cache Strategy

เอกสารฉบับนี้ถูกบันทึกไว้จริงที่ [`labs/m1-foundations/docs/adr-001-container-and-model-cache-strategy.md`](../labs/m1-foundations/docs/adr-001-container-and-model-cache-strategy.md) เพื่อเป็นหลักฐานสำหรับ **DoD #1**:

```markdown
# ADR-001: Container Packaging, Runtime Security, and Model Weight Caching Strategy

- **Status:** Accepted
- **Date:** 2026-11-11
- **Owner:** AI Platform & Infrastructure Engineering Team
- **Related Namespace / Cluster:** `ai-platform` on `ai-platform-local` (and Cloud L4 Production)

## 1. Context & Problem Statement
ทีมของเรากำลังสร้างแพลตฟอร์มกลางสำหรับรันบริการ AI (`ai-inference-service:1.0.0` และ `vLLM` serving pods บนพอร์ต `8000`) บน Kubernetes ปัญหาที่พบจากรูปแบบเดิมคือ:
1. การรวมไฟล์ไลบรารีขนาดใหญ่และไฟล์โมเดลไว้ใน Single-stage Docker Image ทำให้อิมเมจมีขนาด >1.1 GB ถึง 15 GB ส่งผลให้เวลา Cold-start ตอนขยายจำนวนพอดช้าเกิน 3 นาที
2. คอนเทนเนอร์เดิมรันด้วยสิทธิ์ `root` (`UID 0`) และเขียนไฟล์แคชลงใน Root Filesystem ซึ่งไม่ผ่านเกณฑ์ความปลอดภัยของสถาบันการเงิน (`runAsNonRoot: true`, `readOnlyRootFilesystem: true`)
3. เมื่อเกิดโหลดพุ่งสูงพร้อมกัน เซิร์ฟเวอร์ไม่มีการจำกัดคิวทำให้เกิดอาการค้างและล่มแบบลูกโซ่

## 2. Options Considered

| เกณฑ์การประเมิน | Option A: Monolithic Image (Bake โมเดลและ Dependencies ใน Stage เดียว) | Option B: InitContainer ดึงโมเดลจาก S3 ทุกครั้งที่สร้าง Pod | Option C (ที่เลือก): Multi-Stage `uv` Image + Shared `HF_HOME` Volume Cache (`PVC`/`HostPath`) |
| :--- | :--- | :--- | :--- |
| **ขนาด Container Image** | 1.1 GB – 16.5 GB (ใหญ่มาก) | ~215 MB | **~215 MB** |
| **เวลา Cold-Start เมื่อรีสตาร์ท/Scale-up** | 180–240 วินาที (เมื่อโหนดยังไม่มีอิมเมจ) | 45–90 วินาที (โหลดผ่านเครือข่ายทุกครั้ง) | **~9 วินาที (ดึง Image + อ่านไฟล์) / ~35–75 วินาที (รวม init CUDA Graph จริง)** |
| **เวลา Rebuild เมื่อแก้โค้ด Python** | ~28 วินาที | ~2 วินาที | **~1.8 วินาที** (`uv` + Layer Caching) |
| **ความเข้ากันได้กับ `readOnlyRootFilesystem`** | พังตอนรัน | ต้องตั้งค่า Volume เพิ่ม | **รองรับ 100%** (แยก `/tmp` และ `/cache/huggingface`) |

## 3. Decision
เราตัดสินใจเลือก **Option C** โดยกำหนดมาตรฐานบังคับสำหรับทุกบริการใน Namespace `ai-platform` ดังนี้:
1. ใช้ **Multi-stage `Dockerfile`** ร่วมกับ **`uv`** (`UV_COMPILE_BYTECODE=1`, `UV_LINK_MODE=copy`) สร้างอิมเมจ `ai-inference-service:1.0.0` (พอร์ต `8000`) และรันด้วยผู้ใช้ `appuser` (`UID 10001`)
2. กำหนด `HF_HOME=/cache/huggingface` (และ `VLLM_CACHE_ROOT=/tmp/vllm-cache`) เสมอ และผูกเข้ากับ `PersistentVolumeClaim` ชื่อ `hf-model-cache-pvc` (ซึ่งเชื่อมโยงกับ `/tmp/ai-infra-hf-cache` บนโหนด Local Kind ผ่าน `extraMounts` หรือ Local NVMe บนโหนด Cloud GPU)
3. บังคับใช้ **Bounded Semaphore Queue** ที่คืนค่า `HTTP 429 Too Many Requests` เมื่อคิวเต็ม และแยก `/healthz` (Liveness) ออกจาก `/readyz` (Readiness)

## 4. Consequences (ข้อดีและสิ่งที่ต้องแลก)
- **ข้อดี (Positive):** ลดขนาดอิมเมจลง >80%, ลดเวลา Cold-start เหลือระดับวินาที, ผ่านการสแกนความปลอดภัยด้วย `Trivy` (0 Critical CVEs), และป้องกันพอดล่มเมื่อโหลดพุ่ง
- **ข้อเสีย/สิ่งที่ต้องจัดการเพิ่ม (Negative & Mitigation):** ต้องมีขั้นตอนจัดการพื้นที่ของโวลุ่มแคช (`hf-model-cache-pvc`) ไม่ให้เต็มเมื่อมีการเปลี่ยนเวอร์ชันโมเดลหลายรุ่น ซึ่งเราจัดการด้วยการสร้างโครงสร้างโวลุ่มผ่านโค้ด OpenTofu ให้ตรวจสอบและล้างแคชรุ่นเก่าได้
```

---

## 8. Mid-Level Interview Trade-off Questions & Model Answers

### คำถามข้อที่ 1: การแยก Model Weights ออกจาก Container Image และการรับมือคอขวดตอน Scale-up
> **คำถาม:** *"ทำไมคุณถึงเลือกแยก Model Weights ออกจาก Container Image แล้วโหลดผ่าน Volume Cache? ถ้าวันหนึ่งระบบต้อง Scale ข้ามโหนดใหม่ 10 โหนดพร้อมกัน แล้ว Object Storage หรือระบบไฟล์ต้นทางเกิดคอขวดเรื่อง Bandwidth คุณจะแก้ปัญหานี้ในระดับสถาปัตยกรรมอย่างไร?"*

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **หลักการและเหตุผลเชิงตัวเลข (Why):** การฝังโมเดลขนาด 14 GB (เช่น โมเดล 7B แบบ BF16) ลงใน Container Image ทำให้เกิดภาระทั้งตอน Pull ผ่านเครือข่ายและตอนแตกไฟล์ `tar.gz` ลงบนชั้น OverlayFS ซึ่งกินเวลารวมกัน 3–4 นาทีต่อการบูตบนโหนดใหม่ นอกจากนี้ยังทำให้การอัปเดตโค้ดเล็กน้อยต้องจัดการอิมเมจขนาดยักษ์ซ้ำๆ การแยกอิมเมจให้มีเฉพาะโค้ดและ Runtime (~200 MB) แล้วเก็บโมเดลไว้ใน Shared Volume (`HF_HOME=/cache/huggingface`) ทำให้ไม่ต้องโหลด weights ใหม่ผ่านอินเทอร์เน็ต ลดเวลารีสตาร์ทเหลือเพียงช่วง init Engine/CUDA (~35–75 วินาทีสำหรับ GPU จริง หรือ ~9 วินาทีสำหรับ Mock/Thin wrapper)
- **การแก้ปัญหาเมื่อเกิดคอขวดตอน Scale ข้าม 10 โหนดใหม่พร้อมกัน (Architectural Solutions & Trade-offs):**
  1. **Node-Local NVMe Caching / HostPath Warm Pool:** สำหรับโหนด GPU ในคลัสเตอร์ ให้มี DaemonSet ดึงโมเดลหลักมาเก็บไว้บน Local NVMe SSD ของแต่ละโหนดล่วงหน้า (`Pre-warming`) ก่อนที่ Pod จะถูกสั่งรัน
  2. **Peer-to-Peer (P2P) File Distribution (เช่น Dragonfly หรือ Kraken):** หากต้องดึงไฟล์ขนาดใหญ่เข้าสู่ 10–50 โหนดพร้อมกัน แทนที่จะให้ทุกโหนดดึงจาก S3/Registry ต้นทางจุดเดียวจนแบนด์วิดท์เต็ม ให้ใช้ระบบ P2P กระจายชิ้นส่วนของไฟล์โมเดลระหว่างโหนดในคลัสเตอร์เดียวกันผ่านเครือข่ายภายใน (East-West Traffic)
  3. **Streaming Weight Loading (เช่น `safetensors` memory-mapping หรือ Run:ai Model Streamer):** อ่านไฟล์ `.safetensors` แบบขนานหลายเธรดเข้าสู่ GPU VRAM โดยตรงโดยไม่ต้องรอเขียนลงดิสก์ของคอนเทนเนอร์ก่อน

---

### คำถามข้อที่ 2: การตั้งค่า `runAsNonRoot` และ `readOnlyRootFilesystem` กับไลบรารี AI
> **คำถาม:** *"เมื่อทีม Security บังคับให้ตั้งค่า Container เป็น `runAsNonRoot: true` และ `readOnlyRootFilesystem: true` อะไรคือสิ่งที่มักจะพังในไลบรารีอย่าง PyTorch / Hugging Face / vLLM และคุณแก้ไขอย่างไรในระดับ Container และ Kubernetes?"*

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **สิ่งที่พังเมื่อเปิด `readOnlyRootFilesystem: true` และ `runAsNonRoot: true`:**
  1. **Hugging Face Hub & Tokenizer Cache:** พยายามสร้างโฟลเดอร์ `~/.cache/huggingface` เพื่อเก็บไฟล์คอนฟิกและโมเดล
  2. **PyTorch Inductor & Triton JIT Compiler (ที่ใช้ใน `vLLM`):** ขณะเริ่มทำงานและทำ CUDA Graph / Kernel compilation ไลบรารี Triton และ TorchInductor จะต้องเขียนโค้ดภาษา C/PTX ชั่วคราวลงใน `~/.triton/cache` และ `/tmp/torchinductor_<user>` เพื่อคอมไพล์เป็นไบนารีของ GPU
  3. **Python `.pyc` Bytecode Generation:** พยายามเขียนไฟล์ `__pycache__/*.pyc` ลงในโฟลเดอร์ `/opt/venv` ตอนเริ่มรัน
- **วิธีแก้ไขที่ครบวงจร:**
  1. **ใน `Dockerfile`:** ตั้งค่า `UV_COMPILE_BYTECODE=1` ตอนสร้างอิมเมจเพื่อสร้างไฟล์ `.pyc` ให้เสร็จตั้งแต่ขั้นตอน Build (หรือตั้ง `PYTHONDONTWRITEBYTECODE=1`), สร้างผู้ใช้ `appuser` (`UID 10001`), ใช้พาธกลาง `/cache/huggingface` ที่เป็นเจ้าของโดย `UID 10001` (ไม่ต้องเปิดสิทธิ์ `/root` ซึ่งเข้ากันได้ดีกับอิมเมจ `vllm/vllm-openai` ที่รันแบบ Non-root) และกำหนดตัวแปรสภาพแวดล้อมให้ชี้ไปยังพาธที่เขียนได้ทั้งหมด:
     ```dockerfile
     ENV HF_HOME=/cache/huggingface \
         VLLM_CACHE_ROOT=/tmp/vllm-cache \
         TORCHINDUCTOR_CACHE_DIR=/tmp/torchinductor \
         TRITON_CACHE_DIR=/tmp/triton \
         TMPDIR=/tmp
     ```
  2. **ใน Kubernetes Pod Spec:** ผูก `emptyDir: {}` เข้าที่พาธ `/tmp` (สำหรับไฟล์ JIT kernel ชั่วคราว) และผูก `PersistentVolumeClaim` (`hf-model-cache-pvc`) เข้าที่ `/cache/huggingface` พร้อมตั้ง `securityContext.fsGroup: 10001` เพื่อให้ผู้ใช้ `UID 10001` มีสิทธิ์เขียนลงโวลุ่มได้อย่างถูกต้อง

---

### คำถามข้อที่ 3: Bounded Queue (`HTTP 429`) vs Unbounded Queue และการแยก `/healthz` กับ `/readyz`
> **คำถาม:** *"ทำไมเมื่อระบบ AI ประมวลผลช้าลง เราถึงควรตั้ง Bounded Queue แล้วรีบคืนค่า `HTTP 429` แทนการปล่อยให้คำขอเข้าคิวรอใน Memory ไปเรื่อยๆ? และทำไมคุณถึงไม่ให้ `/healthz` คืนค่า Error เมื่อคิวเต็ม?"*

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ทำไมต้อง Bounded Queue + `HTTP 429` (Fail-Fast Load Shedding):**
  ในระบบ AI ที่เวลาประมวลผลต่อคำขอนาน (เช่น 500ms – 3s) หากปล่อยให้คิวยาวไม่จำกัดตามกฎของ Little's Law ($L = \lambda W$) คำขอที่ต่อท้ายคิวจะต้องรอนานเกินค่า Timeout ของฝั่งผู้เรียก เมื่อผู้เรียกตัดการเชื่อมต่อหนีไปแล้วและกดส่งคำขอซ้ำเข้ามาใหม่ (Retry) เซิร์ฟเวอร์ที่ไม่มี Bounded Queue จะยังคงต้องคำนวณคำขอเก่าที่ผู้เรียกไม่รอแล้ว (Zombie Requests) ซ้อนกับคำขอใหม่ จนหน่วยความจำเต็มและล่มทั้งคลัสเตอร์ การตั้ง Bounded Semaphore แล้วคืนค่า `HTTP 429` ทันทีเมื่อคิวเต็มช่วยรักษาทรัพยากรไว้ให้คำขอที่กำลังรันอยู่จบงานได้ตามเกณฑ์ SLO และส่งสัญญาณที่ชัดเจนให้ AI Gateway สลับไปใช้พอดสำรอง (Fallback)
- **ทำไม `/healthz` (Liveness) ต้องแยกจาก `/readyz` (Readiness):**
  - หากเราให้ `/healthz` ตอบ Error เมื่อคิวเต็ม Kubelet จะเข้าใจว่าคอนเทนเนอร์ค้างตายและสั่ง **ฆ่าแล้วรีสตาร์ทพอด (`SIGKILL`)** ทันที ซึ่งในระบบ AI การรีสตาร์ทพอดขณะโหลดพีคคือการฆ่าตัวตาย เพราะจะทำให้งานที่กำลังรันอยู่หลุดทั้งหมด และพอดที่เหลืออยู่ต้องรับภาระหนักขึ้นจนล่มตามกันเป็นโดมิโน!
  - ดังนั้น **`/healthz`** จะตอบ `200 OK` เสมอตราบใดที่โปรเซสยังไม่เกิด Deadlock ส่วน **`/readyz`** จะตอบ `503 Service Unavailable` เมื่อคิวเต็มหรือยังโหลดโมเดลไม่เสร็จ เพื่อบอกให้ Kubernetes ถอนพอดนี้ออกจากการรับคำขอใหม่ชั่วคราวโดยไม่ฆ่าพอดทิ้ง

---

### คำถามข้อที่ 4: การออกแบบสายพาน CI/CD สำหรับ OpenTofu และการป้องกัน Configuration Drift
> **คำถาม:** *"ในการทำ CI/CD สำหรับโครงสร้างพื้นฐาน AI ทำไมเราจึงแยกขั้นตอน `tofu plan` ตอนเปิด PR ออกจาก `tofu apply` หลัง Merge และคุณป้องกันปัญหาที่ค่าใช้จ่ายบานปลายหรือเกิด Configuration Drift อย่างไร?"*

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **เหตุผลที่แยก `plan` ออกจาก `apply`:**
  การเปลี่ยนแปลงโครงสร้างพื้นฐานของระบบ AI มีความเสี่ยงสูงมาก เช่น การเปลี่ยนพารามิเตอร์บางตัวของโหนดหรือ PVC อาจทำให้ OpenTofu สั่ง **Destroy and Recreate (`-/+`)** ซึ่งทำให้คลัสเตอร์ GPU ที่กำลังให้บริการอยู่ดับลงทันที หรือเผลอสร้างอินสแตนซ์การ์ดจอราคาแพงโดยไม่ตั้งใจ ดังนั้นในขั้นตอน Pull Request (PR) ระบบ CI จะรันเฉพาะ `tofu fmt -check`, `tofu validate`, `trivy config` และ `tofu plan` เพื่อแสดงรายการทรัพยากรที่จะเพิ่ม/แก้/ลบให้ทีมวิศวกรตรวจสอบ (Peer Review) ก่อน เมื่อได้รับการอนุมัติและ Merge เข้าสู่ Branch หลักแล้วเท่านั้นจึงจะรัน `tofu apply`
- **การป้องกันงบบานปลายและ Configuration Drift:**
  1. **Variable Validation Rules ในโค้ด IaC:** เขียนบล็อก `validation` ใน `variables.tf` เพื่อล็อกรายชื่อรุ่น GPU ที่อนุญาตให้สร้างได้ (เช่น อนุญาตเฉพาะ `NVIDIA-L4-24GB` ห้ามสร้าง `H100-80GBx8` โดยพลการ) และบังคับเพดานเวลา `auto_terminate_minutes`
  2. **Drift Detection:** ตั้งเวลา (Scheduled Workflow) รัน `tofu plan -detailed-exitcode` ทุกวันเพื่อตรวจจับว่ามีใครแอบเข้าไปแก้ค่าในคลัสเตอร์ด้วยมือ (ClickOps) หรือไม่ หากพบความต่าง (Exit code 2) ให้แจ้งเตือนทีมทันที

---

## 9. การตรวจสอบผลลัพธ์อัตโนมัติ รายการส่งมอบ และเกณฑ์ผ่าน (Automated Verification, Deliverables & Pass Criteria Checklist)

### 9.1 รายการไฟล์ส่งมอบใน [`labs/m1-foundations/`](../labs/m1-foundations/) (Deliverables)
- `app/main.py` — FastAPI Inference Wrapper (`ai-inference-service`, พอร์ต `8000`, Bounded Queue, `/healthz`, `/readyz`, `/health`, `/metrics`)
- `tests/test_main.py` — ชุดทดสอบ `pytest` 8 กรณีทดสอบ (รวมการตรวจ default `/cache/huggingface`, concurrent `/readyz`, HTTP `TestClient` เมื่อติดตั้ง FastAPI, และ HTTP 429 load shedding)
- `Dockerfile` — Multi-stage build ด้วย `uv` + Non-root user (`UID 10001`) + `HF_HOME=/cache/huggingface` + `VLLM_CACHE_ROOT=/tmp/vllm-cache` (อิมเมจ `ai-inference-service:1.0.0`)
- `Dockerfile.baseline` — ไฟล์เปรียบเทียบสำหรับโจทย์ Optimization (ยกเว้นใน `Trivy` `skip-files` ของ CI อย่างชัดเจน)
- `infra/` (รวม `install-cilium.sh`) และ `infra/k8s-bootstrap/` — โค้ด OpenTofu แบบ 2-Stage สำหรับคลัสเตอร์ `ai-platform-local`, Cilium CNI + Hubble Relay/UI, Namespaces (`ai-platform`, `monitoring`, `gpu-operator`) และ `hf-model-cache-pvc`
- `.github/workflows/ci.yml` (ที่ root ของ Repository และใน `labs/m1-foundations/`) — สายพาน CI อัตโนมัติ (`pytest`, Docker build, `Trivy`, `OpenTofu`)
- `docs/adr-001-container-and-model-cache-strategy.md` — เอกสาร ADR-001
- `verify_m1.sh` — สคริปต์ตรวจสอบความถูกต้องของ Module 1 (`VERIFY_MODE=static|cluster`)

### 9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] อิมเมจ `ai-inference-service:1.0.0` สร้างด้วย Multi-stage `uv` มีขนาดเล็กกว่า `Dockerfile.baseline` $\ge 70\%$ และรันด้วย `appuser` (`UID 10001`) ไม่ใช่ `root`
- [ ] `pytest` ผ่านทุกกรณีทดสอบ (8/8 บน CI ที่มี `fastapi+httpx`; 7+1 skipped TestClient บนเครื่อง stdlib) รวมทั้งการจำลอง Overload แล้วคืนค่า `HTTP 429` และเพิ่มค่า `ai_service_shed_requests_total`
- [ ] OpenTofu สร้างคลัสเตอร์ `ai-platform-local` พร้อม Volume mount `/tmp/ai-infra-hf-cache` -> `/cache/huggingface` และสคริปต์ `verify_m1.sh` ผ่าน 100%
- [ ] เอกสาร [`docs/adr-001-container-and-model-cache-strategy.md`](../labs/m1-foundations/docs/adr-001-container-and-model-cache-strategy.md) กรอกครบทั้ง Context, Options, Decision และ Consequences

### 9.3 วิธีรันสคริปต์ตรวจผลลัพธ์อัตโนมัติ
รันคำสั่งต่อไปนี้จากโฟลเดอร์รากของโปรเจกต์ (`ai-infra-handbook/`):

```bash
# โหมด Static (ไม่ต้องติดตั้ง Docker/Kind/OpenTofu)
bash labs/m1-foundations/verify_m1.sh

# โหมดเข้มงวดบนเครื่องปฏิบัติการจริง (บังคับมี tofu และ trivy CLI)
VERIFY_MODE=cluster bash labs/m1-foundations/verify_m1.sh
```

### 9.4 แหล่งเรียนรู้อ้างอิงประจำบทที่ 1 (Curated Verified Resources)
1. **[แหล่งหลัก 1.1]** **Astral `uv` Docker Integration Guide & Docker Official Multi-Stage Docs**  
   - URL: https://docs.astral.sh/uv/guides/integration/docker/ และ https://docs.docker.com/build/building/multi-stage/  
   - ส่วนที่ควรอ่าน: *Installing uv in Docker*, *Caching dependencies with bytecode compilation*, *Non-root user setup* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 1.2]** **OpenTofu Official Documentation (Core Workflow & Modules)**  
   - URL: https://opentofu.org/docs/  
   - ส่วนที่ควรอ่าน: *CLI Workflow (`init`, `validate`, `plan`, `apply`, `destroy`)* และ *Input Variables with Validation* (ใช้เวลาอ่าน ~2.5 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **Trivy Official Docs & GitHub Actions Documentation**  
   - URL: https://trivy.dev/docs/ และ https://docs.github.com/en/actions  
   - ส่วนที่ควรอ่าน: *Trivy Container Image & Misconfiguration Scanning* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ]** **AI Systems Performance Engineering** *(Chris Fregly, O'Reilly 2025 — บท OS/Docker/GPU Environment Tuning)* และ **Production Kubernetes** *(Josh Rosso et al., O'Reilly — บท Container Security & Resource Management)*

### Paired Free External Labs & Unseen Drills
สำหรับผู้เรียนตามเส้นทาง [24-Week Hybrid Pathway](../PATHWAY_24_WEEKS.md) (Block 1: W1–W3) แนะนำให้ฝึกโจทย์เสริมจาก Simulator ฟรีเพื่อซ้อมแก้ปัญหา Linux และ Container ที่ไม่เคยเห็นมาก่อน (Unseen Drills):
- **iximiuz Labs:** https://labs.iximiuz.com/ — ฝึก Containers & Linux Networking (Namespaces, cgroups, Container Image Layers, Bridge/veth debugging)
- **SadServers:** https://sadservers.com/ — ฝึกโจทย์ Linux Troubleshooting ระดับ **Easy (8–10 scenarios)** เพื่อสร้างความคล่องตัวด้าน Process, Port, Disk และ Permissions
- **Linux Foundation Free Training:** https://training.linuxfoundation.org/ — ค้นหาหลักสูตร **LFS101** (*Introduction to Linux*) สำหรับทบทวนพื้นฐาน Linux System Administration

---

> **ส่วนที่ 2 — Module 2: Kubernetes & GPU Orchestration** ([`chapters/02-kubernetes-gpu-orchestration.md`](../chapters/02-kubernetes-gpu-orchestration.md))

# บทที่ 2: การจัดการคลัสเตอร์ Kubernetes สำหรับงาน AI และการจัดสรรทรัพยากร GPU (Module 2)

> **สัปดาห์ที่เรียน:** สัปดาห์ที่ 3–4 (30 ชั่วโมง: ทฤษฎี 8 ชม. + Hands-on Lab & Optimization 18 ชม. + Documentation/Gate 1 Review 4 ชม.)  
> **ความเชื่อมโยงกับเกณฑ์วัดผล:** เชื่อมโยงโดยตรงกับ **DoD #1 (VRAM Sizing & ADR-002)**, **DoD #2 (Production Helm Chart)**, **DoD #3 (Zero-Downtime & Cold-Start Optimization)**, และเป็นด่านตรวจสำคัญ **Milestone Gate 1 (จบสัปดาห์ที่ 4)**  
> **โฟลเดอร์โค้ดปฏิบัติการ:** [`labs/m2-k8s-gpu/`](../labs/m2-k8s-gpu/)

---

## 1. ภาพรวมบทเรียนและเป้าหมายเชิงสมรรถนะ (Chapter Overview & Learning Objectives)

การนำโมเดล AI หรือ LLM ขึ้นรันบน Kubernetes ด้วยการคัดลอกไฟล์ `Deployment.yaml` ของระบบเว็บทั่วไปมาใช้ตรงๆ คือสาเหตุอันดับหนึ่งที่ทำให้ระบบ AI ล่มในวันแรกที่ขึ้น Production เพราะเวิร์กโหลดของ AI มีธรรมชาติที่แตกต่างจาก Stateless Web Microservice อย่างสิ้นเชิง:
1. **เวลาเริ่มต้นทำงานนาน (Long Initialization Time):** ต้องโหลดไฟล์ Model Weights ขนาดหลายกิกะไบต์เข้าสู่ VRAM และทำ Memory Profiling นาน 20–180 วินาที
2. **ทรัพยากรฮาร์ดแวร์มีราคาแพงและมีจำกัด (Scarce & Expensive GPU Resources):** การ์ดจอหนึ่งใบมีราคาสูงมาก หากปล่อยให้พอดขนาดเล็กจองการ์ดจอทั้งใบแต่ใช้งานจริงเพียง 15% องค์กรจะสูญเสียเงินโดยเปล่าประโยชน์ แต่หากแชร์การ์ดจอโดยไม่เข้าใจสถาปัตยกรรมหน่วยความจำของ CUDA ก็จะเกิดอาการการ์ดจอค้าง (`CUDA out of memory`) ข้ามพอดทันที
3. **การเชื่อมต่อค้างยาวและการถอนพอด (Graceful Termination):** คำขอแบบ Streaming ใช้เวลานานหลายวินาที หากสั่งอัปเดตเวอร์ชันใหม่โดยไม่มี `preStop` lifecycle hook จะเกิดรหัสผิดพลาด `502 Bad Gateway` ทันที

### เป้าหมายเชิงสมรรถนะที่วัดผลได้ (Verifiable Learning Objectives)
เมื่อจบบทเรียนนี้ ผู้เรียนจะต้องสามารถ:
- **LO-2.1:** คำนวณ **GPU VRAM Sizing Math** สำหรับสถาปัตยกรรม Grouped-Query Attention (GQA) ได้อย่างแม่นยำทั้งด้วยมือและด้วยสคริปต์ [`vram_calculator.py`](../labs/m2-k8s-gpu/vram_calculator.py) พร้อมวิเคราะห์คอขวด **Compute-bound (ช่วง Prefill)** เทียบกับ **Memory-bandwidth-bound (ช่วง Decode)**
- **LO-2.2:** สร้าง **Production Helm Chart (`charts/ai-inference-service/`)** ที่เชื่อมต่อกับอิมเมจ `ai-inference-service:1.0.0` (พอร์ต `8000`) จากบทที่ 1 ได้ทันที พร้อมมีครบทั้ง `startupProbe`, `readinessProbe`, `livenessProbe`, `preStop` hook, `Taints & Tolerations`, `Node Affinity`, `PriorityClass`, `PodDisruptionBudget (PDB)`, และการผูกโวลุ่ม **`hf-model-cache-pvc` (`HF_HOME=/cache/huggingface`)** รวมถึงโปรไฟล์ [`values-cloud-gpu.yaml`](../labs/m2-k8s-gpu/charts/ai-inference-service/values-cloud-gpu.yaml) และ [`values-cloud-gpu-7b-awq.yaml`](../labs/m2-k8s-gpu/charts/ai-inference-service/values-cloud-gpu-7b-awq.yaml)
- **LO-2.3:** อธิบายและตั้งค่าการแชร์ GPU บน Kubernetes ทั้งแบบ **Time-Slicing** (พร้อมแฟล็ก `--enforce-eager` เพื่อตัดภาระหน่วยความจำของ CUDA Graphs ต่อโปรเซส) และ **MIG (Multi-Instance GPU)** รวมถึงใช้ **Run:ai `fake-gpu-operator`** จำลองทรัพยากร `nvidia.com/gpu` บนเครื่องที่ไม่มีการ์ดจอ
- **LO-2.4:** เขียนเอกสารตัดสินใจทางสถาปัตยกรรม **`ADR-002`: GPU Sharing, Scheduling & Zero-Downtime Rollout Strategy** และผ่านเกณฑ์ **Milestone Gate 1**

---

## 2. แผนภาพสถาปัตยกรรมและบริบทของระบบ (Architecture Diagram & System Context)

### 2.1 วงจรชีวิตของ AI Pod บน Kubernetes: Probes ทั้ง 3 ชนิด และ Graceful Shutdown (`preStop`)

```mermaid
sequenceDiagram
    autonumber
    participant Kubelet as Kubelet / Scheduler
    participant Pod as AI Inference Pod (Port 8000)
    participant Cache as PVC: hf-model-cache-pvc (/cache/huggingface)
    participant EP as K8s EndpointSlice / kube-proxy
    participant Client as Client / AI Gateway

    Note over Kubelet,Pod: Phase 1: Startup & Weight Loading (20–180s)
    Kubelet->>Pod: สร้างคอนเทนเนอร์ (Mount HF_HOME=/cache/huggingface)
    Pod->>Cache: อ่านไฟล์ Model Weights เข้าสู่ RAM/VRAM
    loop ทุก 5 วินาที (สูงสุด failureThreshold = 36 ครั้ง = 180s)
        Kubelet->>Pod: startupProbe (GET /healthz หรือ /health)
        Pod-->>Kubelet: 200 OK (เมื่อโหลดโมเดลเสร็จสมบูรณ์)
    end

    Note over Kubelet,Client: Phase 2: Active Serving & Traffic Gating
    Kubelet->>Pod: readinessProbe (GET /readyz) -> 200 OK
    Kubelet->>EP: เพิ่ม IP ของ Pod เข้าสู่ EndpointSlice
    Client->>Pod: ส่งคำขอ Inference (POST /v1/predict หรือ /v1/chat/completions บน vLLM)
    alt เมื่อคิวใน Pod เต็ม (Queue Saturated)
        Kubelet->>Pod: readinessProbe (GET /readyz) -> 503 Service Unavailable
        Kubelet->>EP: ถอน Pod ออกจากรายการรับคำขอใหม่ชั่วคราว (โดยไม่ฆ่า Pod!)
    end

    Note over Kubelet,Client: Phase 3: Zero-Downtime Rolling Update (Termination)
    Kubelet->>EP: สั่งลบ Pod (ลบ IP ออกจาก EndpointSlice แบบ Async)
    Kubelet->>Pod: รัน preStop Hook: ["sh", "-c", "sleep 5"]
    Note right of Pod: รอ 5 วินาทีให้ kube-proxy/Envoy อัปเดตตารางเสร็จ และปล่อยให้คำขอที่ค้างอยู่ประมวลผลจนจบ
    Kubelet->>Pod: ส่งสัญญาณ SIGTERM -> ปิดโปรเซสอย่างปลอดภัย (0 Dropped Requests)
```

### 2.2 เปรียบเทียบสถาปัตยกรรม GPU Time-Slicing (L4/A10G) vs Hardware MIG (A100/H100)

```mermaid
flowchart TB
    subgraph TimeSlicing ["1. GPU Time-Slicing (ใช้ได้กับ L4 24GB, A10G, T4)"]
        direction TB
        TS_Config["NVIDIA Device Plugin ConfigMap\n(replicas: 4 -> รายงานเป็น nvidia.com/gpu: 4)"]
        subgraph L4_Card ["Physical GPU: NVIDIA L4 (24 GB VRAM รวมก้อนเดียว)"]
            TS_SM["Shared Streaming Multiprocessors (SMs)\nสลับเวลาคำนวณ (Time-Multiplexed Context Switching)"]
            TS_VRAM["Shared 24 GB VRAM (ไม่มีกำแพงกั้นหน่วยความจำ!)\n• Pod 1..4 ต้องตั้ง --gpu-memory-utilization 0.20\n• ต้องใส่ --enforce-eager เพื่อปิด CUDA Graph Tax (~1.5GB/pod)"]
        end
        TS_Config --> L4_Card
    end

    subgraph MIG_Arch ["2. Hardware Multi-Instance GPU / MIG (เฉพาะ A30, A100, H100, B200)"]
        direction TB
        MIG_Config["NVIDIA MIG Manager\n(แบ่งระดับซิลิคอน เช่น A100 80GB -> 7x 1g.10gb)"]
        subgraph A100_Card ["Physical GPU: NVIDIA A100 (80 GB HBM2e)"]
            Slice1["MIG Instance 1 (1g.10gb)\nSM + L2 Cache + 10GB VRAM แยกขาด 100%"]
            Slice2["MIG Instance 2 (1g.10gb)\nSM + L2 Cache + 10GB VRAM แยกขาด 100%"]
            SliceN["MIG Instance 3..7\n(หาก Slice 1 เกิด OOM จะไม่กระทบ Slice 2 เลย)"]
        end
        MIG_Config --> A100_Card
    end
```

---

## 3. ทฤษฎีเจาะลึก คณิตศาสตร์วิศวกรรม และตาราง Trade-offs (Deep-Dive Theory & Math)

### 3.1 คณิตศาสตร์การคำนวณหน่วยความจำการ์ดจอ (GPU VRAM Sizing Math สำหรับสถาปัตยกรรม GQA)
ทักษะที่ถูกถามบ่อยที่สุดในการสัมภาษณ์ตำแหน่ง AI Infrastructure Engineer คือ **"ถ้าธุรกิจต้องการรันโมเดลขนาด $P$ พารามิเตอร์ รองรับผู้ใช้งานพร้อมกัน $C$ คน ที่ความยาวข้อความ $S$ tokens เราต้องใช้การ์ดจอที่มี VRAM กี่กิกะไบต์?"**

พื้นที่ VRAM ทั้งหมดที่ถูกใช้งานเมื่อรัน LLM Inference ประกอบด้วย 3 ส่วนหลัก:

$$\text{Total VRAM} = M_{\text{weights}} + M_{\text{kv\_cache}} + M_{\text{overhead}}$$

#### ส่วนที่ 1: หน่วยความจำสำหรับเก็บพารามิเตอร์ของโมเดล ($M_{\text{weights}}$)

$$M_{\text{weights}} = P \times B_{\text{param}}$$

- $P$ = จำนวนพารามิเตอร์ทั้งหมดของโมเดล (เช่น $8 \times 10^9$ สำหรับโมเดล 8B)
- $B_{\text{param}}$ = จำนวนไบต์ต่อ 1 พารามิเตอร์ ตามระดับความละเอียด (Precision / Quantization):
  - `FP32` = $4\text{ bytes}$
  - `FP16` หรือ `BF16` = $2\text{ bytes}$
  - `FP8` หรือ `INT8` = $1\text{ byte}$
  - `INT4` (`AWQ` / `GPTQ`) = $0.5\text{ bytes}$ *(ในทางปฏิบัติจะมีค่า Group scale/zero-point overhead อีกประมาณ $10\text{–}15\%$ หรือคิดเป็น $\approx 0.55\text{–}0.60\text{ bytes/param}$)*

#### ส่วนที่ 2: หน่วยความจำสำหรับเก็บ Key-Value Cache ($M_{\text{kv\_cache}}$) ในสถาปัตยกรรม GQA
ในการสร้างคำตอบทีละ Token โมเดลจะต้องเก็บเวกเตอร์ Key ($K$) และ Value ($V$) ของทุก Token ก่อนหน้าไว้ในหน่วยความจำเพื่อไม่ต้องคำนวณซ้ำ โมเดลยุคใหม่ (เช่น `Llama-3.1`, `Qwen2.5`, `Mistral`) ใช้สถาปัตยกรรม **Grouped-Query Attention (GQA)** ซึ่งลดจำนวนหัวของ Key-Value ($H_{\text{kv}}$) ลงให้น้อยกว่าจำนวนหัวของ Query ($H_q$) เช่น มี $H_q = 32$ แต่ใช้ $H_{\text{kv}} = 8$ หรือ $4$:

$$M_{\text{kv\_per\_token}} = 2 \times L \times H_{\text{kv}} \times d_{\text{head}} \times B_{\text{kv}}$$

$$M_{\text{kv\_cache}} = M_{\text{kv\_per\_token}} \times S \times C$$

เมื่อ:
- เลข $2$ = มาจากการเก็บทั้งเมทริกซ์ **Key ($K$)** และ **Value ($V$)**
- $L$ = จำนวน Transformer Layers (`num_hidden_layers`)
- $H_{\text{kv}}$ = จำนวน Key-Value Attention Heads (`num_key_value_heads`)
- $d_{\text{head}}$ = มิติของแต่ละ Head (`head_dim` = $\frac{\text{hidden\_size}}{H_q}$)
- $B_{\text{kv}}$ = จำนวนไบต์ของข้อมูลใน KV-Cache (ปกติคือ $2\text{ bytes}$ สำหรับ FP16/BF16 หรือ $1\text{ byte}$ หากเปิดใช้ FP8 KV-Cache)
- $S$ = ความยาว Sequence เฉลี่ยต่อคำขอ (Prompt tokens + Generated tokens)
- $C$ = จำนวนคำขอที่ประมวลผลพร้อมกัน (Concurrent active sequences)

#### ส่วนที่ 3: หน่วยความจำสำหรับ CUDA Context, Activations และ CUDA Graphs ($M_{\text{overhead}}$)
ทุกโปรเซสของ PyTorch / `vLLM` ที่เริ่มทำงานบนการ์ดจอจะต้องจองพื้นที่สำหรับ:
- **CUDA Runtime Context & cuBLAS/cuDNN workspaces:** $\approx 1.0\text{–}1.5\text{ GB}$ ต่อโปรเซส
- **Peak Forward Activations & CUDA Graphs:** $\approx 1.0\text{–}2.0\text{ GB}$ (เว้นแต่จะสั่งปิด CUDA Graph ด้วยแฟล็ก `--enforce-eager`)
- รวม $M_{\text{overhead}} \approx \mathbf{2.0\text{–}3.0\text{ GB}}$ สำหรับการรันแบบปกติ

---

#### ตัวอย่างการคำนวณจริงทีละบรรทัด: `meta-llama/Llama-3.1-8B-Instruct` บนการ์ด NVIDIA L4 (24GB VRAM)
> **โจทย์:** ต้องการรันโมเดล `meta-llama/Llama-3.1-8B-Instruct` เพื่อรองรับผู้ใช้งานพร้อมกัน $C = 32$ คน ที่ความยาวข้อความ $S = 8,192$ tokens บนการ์ดจอ **NVIDIA L4 (24 GB VRAM)** จำนวน 1 ใบ จงคำนวณว่าจะรันด้วยความละเอียดแบบ **FP16** ได้หรือไม่? และถ้าเปลี่ยนเป็น **INT4-AWQ** พร้อมจำกัด $S = 4,096$ และลด $C = 16$ จะใช้ VRAM เท่าใด?

**ข้อมูลสถาปัตยกรรมของ `Llama-3.1-8B-Instruct` (จาก `config.json`):**
- พารามิเตอร์รวม: $P = 8.03 \times 10^9$ พารามิเตอร์
- จำนวนชั้น: $L = 32$ layers
- จำนวนหัว Query: $H_q = 32$ heads, จำนวนหัว KV (GQA): $H_{\text{kv}} = 8$ heads
- มิติของแต่ละหัว: $d_{\text{head}} = \frac{4096}{32} = 128$

##### กรณีที่ 1: รันแบบ `FP16` ($B_{\text{param}} = 2\text{ bytes}, B_{\text{kv}} = 2\text{ bytes}, S = 8192, C = 32$)
1. **คำนวณขนาด Model Weights ($M_{\text{weights}}$):**
   $$M_{\text{weights}} = 8.03 \times 10^9 \times 2\text{ bytes} = 16.06 \times 10^9\text{ bytes} \approx \mathbf{16.06\text{ GB}} \quad (\text{หรือ } 14.96\text{ GiB})$$
2. **คำนวณขนาด KV-Cache ต่อ 1 Token ($M_{\text{kv\_per\_token}}$):**
   $$M_{\text{kv\_per\_token}} = 2 \times 32 \times 8 \times 128 \times 2\text{ bytes} = 131,072\text{ bytes} = \mathbf{128\text{ KiB/token}}$$
3. **คำนวณขนาด KV-Cache รวมสำหรับ $S = 8,192$ และ $C = 32$ ($M_{\text{kv\_cache}}$):**
   $$M_{\text{kv\_cache}} = 131,072\text{ bytes/token} \times 8,192\text{ tokens} \times 32\text{ seqs} = 34,359,738,368\text{ bytes} \approx \mathbf{34.36\text{ GB}} \quad (32.00\text{ GiB})$$
4. **รวมหน่วยความจำทั้งหมด (รวม Overhead $2.50\text{ GB}$):**
   $$\text{Total VRAM (FP16)} = 16.06\text{ GB} + 34.36\text{ GB} + 2.50\text{ GB} = \mathbf{52.92\text{ GB}}$$
   **สรุปผล:** **ไม่สามารถรันบนการ์ด NVIDIA L4 (24.0 GB) ได้อย่างเด็ดขาด!** (เกินความจุของการ์ดไปถึง $2.2\text{ เท่า}$) แม้จะมีคำขอเข้ามาเพียง $C = 5$ คน ก็จะเกิดอาการ KV-Cache เต็มและ Preemption ทันที

##### กรณีที่ 2: ปรับจูนด้วย `INT4-AWQ` ($B_{\text{param}} \approx 0.58\text{ bytes}$ รวม group overhead) และปรับ $S = 4,096$ ที่ $C = 16$ Concurrent Active Sequences
1. **ขนาด Model Weights หลังทำ INT4-AWQ ($M_{\text{weights}}$):**
   $$M_{\text{weights}} = 8.03 \times 10^9 \times 0.58\text{ bytes} \approx \mathbf{4.66\text{ GB}}$$
2. **ขนาด KV-Cache ที่ $S = 4,096, C = 16$ (ยังคงเก็บ KV-Cache เป็น FP16 = $128\text{ KiB/token}$):**
   $$M_{\text{kv\_cache}} = 131,072\text{ bytes/token} \times 4,096\text{ tokens} \times 16\text{ seqs} = 8,589,934,592\text{ bytes} \approx \mathbf{8.59\text{ GB}} \quad (8.00\text{ GiB})$$
3. **รวมหน่วยความจำทั้งหมด (รวม Overhead $2.50\text{ GB}$):**
   $$\text{Total VRAM (AWQ Tuned)} = 4.66\text{ GB} + 8.59\text{ GB} + 2.50\text{ GB} = \mathbf{15.75\text{ GB} < 24.0\text{ GB}}$$
   **สรุปผล:** **รันบนการ์ด NVIDIA L4 (24 GB) ได้อย่างสบาย!** และยังมีพื้นที่ VRAM เหลืออีกกว่า $6\text{ GB}$ ให้ `vLLM` นำไปขยายกองกลาง KV-Cache เพิ่มเติมได้อีก

---

### 3.2 ทำไมช่วง Prefill ถึงเป็น Compute-Bound แต่ช่วง Decode ถึงเป็น Memory-Bandwidth-Bound?
การเข้าใจเรื่อง **Arithmetic Intensity (จำนวน FLOPs ต่อจำนวนไบต์ที่อ่านจากหน่วยความจำ)** ช่วยให้วิศวกรเลือกเช่าหรือซื้อ GPU ได้คุ้มค่าที่สุด:
1. **ช่วง Prefill (การอ่าน Prompt ขาเข้า):** ระบบรู้ Token ทั้งหมดของ Prompt พร้อมกัน (เช่น 2,048 tokens) จึงสามารถทำ **Matrix-Matrix Multiplication (`GEMM`)** ขนาดใหญ่ในครั้งเดียว อัตราส่วนจำนวนการคำนวณต่อการอ่านน้ำหนักโมเดล 1 ครั้งสูงมาก จึงติดคอขวดที่ **พลังการคำนวณของ Tensor Cores (TFLOPS — Compute-bound)**
2. **ช่วง Decode (การสร้างคำตอบทีละ 1 Token แบบ Autoregressive):** ในแต่ละก้าวของการสร้างคำตอบ ระบบสร้างได้เพียง 1 Token ต่อคำขอ จึงกลายเป็นการทำ **Matrix-Vector Multiplication (`GEMV`)** ที่ต้อง **อ่านน้ำหนักของโมเดลทั้งก้อน (เช่น 15 GB สำหรับ 7B BF16) จาก VRAM เข้าสู่ชิปประมวลผลทุกๆ ครั้งที่สร้าง 1 Token!** ดังนั้นความเร็วในการพ่นข้อความออก (`ITL` / Tokens per second) จึงถูกจำกัดด้วย **ความเร็วแบนด์วิดท์ของหน่วยความจำ (Memory Bandwidth — GB/s)**

$$\text{Theoretical Min ITL (Batch=1)} \approx \frac{M_{\text{weights}}}{\text{Memory Bandwidth (GB/s)}}$$

- **ตัวอย่างเปรียบเทียบการ์ด NVIDIA L4 (Memory Bandwidth $300\text{ GB/s}$) กับโมเดล `Qwen2.5-7B`:**
  - ถ้ารันแบบ **BF16 ($M_{\text{weights}} \approx 15.24\text{ GB} = 14.19\text{ GiB}$):** เวลาต่ำสุดทางทฤษฎีในการอ่านโมเดล 1 รอบคือ $\frac{15.24\text{ GB}}{300\text{ GB/s}} = \mathbf{50.8\text{ ms/token}}$ (ได้สูงสุดไม่เกิน ~19.7 tokens/s ต่อผู้ใช้!)
  - ถ้าเปลี่ยนเป็น **INT4-AWQ ($M_{\text{weights}} \approx 5.60\text{ GB} = 5.22\text{ GiB}$ รวม untied FP16 `embed_tokens` + `lm_head`):** ข้อมูลที่ต้องดึงผ่านบัสหน่วยความจำลดลงเหลือ 5.60 GB ทำให้เวลาอ่านลดลงเหลือ $\frac{5.60\text{ GB}}{300\text{ GB/s}} = \mathbf{18.67\text{ ms/token}}$ (เร็วขึ้น ~2.7 เท่าตัวทันที!)

---

### 3.3 ตารางเปรียบเทียบกลไกการแชร์ GPU บน Kubernetes (Time-Slicing vs MIG vs MPS)

| มิติการเปรียบเทียบ | GPU Time-Slicing (NVIDIA Device Plugin) | Hardware MIG (Multi-Instance GPU) | CUDA MPS (Multi-Process Service) |
| :--- | :--- | :--- | :--- |
| **การ์ดจอที่รองรับ** | **การ์ด NVIDIA ทุกรุ่น** (รวมถึง T4, L4, A10G, RTX) | เฉพาะรุ่น Data Center ตระกูลใหญ่ (**A30, A100, H100, B200**) | การ์ด NVIDIA เกือบทุกรุ่น |
| **การกั้นแยกหน่วยความจำ (Memory Isolation)** | **ไม่มี (Shared VRAM):** หากพอดหนึ่งใช้ VRAM เกิน จะทำให้พอดอื่นเกิด OOM ได้ | **แยกขาดระดับฮาร์ดแวร์ 100%:** มี Memory controller แยกกันชัดเจน | ไม่มี (แต่จำกัดเปอร์เซ็นต์หน่วยความจำผ่านตัวแปรได้บางส่วน) |
| **การกั้นแยกพลังคำนวณ (Compute/Fault Isolation)** | **ไม่มี (สลับเวลา Context Switch):** มีโอกาสเกิดอาการแย่งเวลาคำนวณ (Jitter) | **แยกขาด 100%:** แยก Streaming Multiprocessors (SMs) ออกจากกัน | แบ่งสัดส่วน SM ร่วมกันได้ในเวลาเดียวกัน แต่ถ้า GPU Fault จะพังพร้อมกัน |
| **ภาระหน่วยความจำแฝง (CUDA Context Tax)** | ทุกพอดสร้าง CUDA Context + CUDA Graph ของตัวเอง (ต้องใส่ `--enforce-eager` เพื่อลดการใช้ VRAM) | แยกตามขนาด Slice ที่กำหนดตายตัว | ใช้ CUDA Context ร่วมกันผ่าน MPS Daemon |
| **ความเหมาะสมในการใช้งานจริง** | เหมาะสำหรับคลัสเตอร์ Dev/Staging หรือการรันโมเดลขนาดเล็กหลายตัวบนการ์ด **L4 / A10G** ที่ล็อกเพดาน `--gpu-memory-utilization` ไว้ชัดเจน | **มาตรฐานสูงสุดสำหรับ Multi-tenant Production** บนการ์ด A100/H100 | งาน HPC หรืองานที่ต้องการรันโปรเซสขนาดเล็กคู่กันโดยมีความหน่วงต่ำสุด |

---

### 3.4 ยุคใหม่ของการจัดสรร GPU: NVIDIA Device Plugin vs Kubernetes DRA (Dynamic Resource Allocation)
ใน Kubernetes รุ่นใหม่ (v1.31–v1.34+ GA) **Dynamic Resource Allocation (`resource.k8s.io`)** กำลังเข้ามาแก้ข้อจำกัดของ `nvidia-device-plugin` แบบดั้งเดิม:
- **ข้อจำกัดของ Extended Resource (`nvidia.com/gpu: 1`):** Kubernetes มองการ์ดจอเป็นเพียงจำนวนเต็ม (Scalar integer) ทำให้ไม่สามารถระบุสเปกเฉพาะ (เช่น ขอเฉพาะการ์ดที่มี VRAM ≥ 24GB, มี NVLink หรือต้องการ MIG profile แบบไดนามิก) และทำ Time-Slicing/MPS ข้ามหลาย Pod ได้อย่างยืดหยุ่นน้อยกว่า
- **แนวคิดของ DRA (`DeviceClass`, `ResourceClaim`, `ResourceClaimTemplate`):** แยกการประกาศอุปกรณ์ผ่าน **CEL Filter** ออกจาก Pod Spec และเปิดให้ Container หลายตัวหรือหลาย Pod แชร์ `ResourceClaim` เดียวกันได้อย่างปลอดภัย พร้อมกำหนดค่าไดรเวอร์/CUDA MPS ผ่าน Driver Parameters — ในแล็บหลักของเรายังคงใช้ `nvidia-device-plugin` (`Time-Slicing`) และ `fake-gpu-operator` เพื่อความเสถียรบน `kind` และ `k3s` แต่ควรรู้สถาปัตยกรรม DRA ไว้สำหรับการออกแบบคลัสเตอร์ระดับ Production ยุคใหม่ครับ

---

## 4. ปฏิบัติการ Hands-On Lab แบบ Step-by-Step (Module 2 Lab)

### 4.1 โจทย์ธุรกิจและข้อจำกัด (Business Scenario & Constraints)
- **สถานการณ์ปัญหา:** ทีมแพลตฟอร์มต้องดูแลคลัสเตอร์ Kubernetes ใน Namespace `ai-platform` ปัญหาที่เกิดขึ้นคือ:
  1. พอดงานวิเคราะห์ข้อมูลเบื้องหลัง (`batch-analytics`) แอบเข้ามาจองทรัพยากร `nvidia.com/gpu` จนพอดให้บริการลูกค้าหลัก (`ai-inference-service`) ติดสถานะ `Pending`
  2. ทุกครั้งที่สั่งอัปเดตเวอร์ชันผ่าน `helm upgrade` ผู้ใช้งานจะพบข้อผิดพลาด `502 Bad Gateway` และพอดใหม่ที่กำลังโหลดโมเดลถูก Kubelet สั่งฆ่าทิ้ง (`CrashLoopBackOff`) เพราะตั้งค่า `livenessProbe` ผิดพลาด
  3. ทุกครั้งที่พอดรีสตาร์ทจะต้องดาวน์โหลดโมเดลจากอินเทอร์เน็ตใหม่เพราะไม่ได้ผูกโวลุ่มแคช `hf-model-cache-pvc` (`HF_HOME=/cache/huggingface`)
- **ข้อกำหนดทางวิศวกรรม (Constraints):**
  1. เขียนและทดสอบสคริปต์คำนวณ VRAM [`labs/m2-k8s-gpu/vram_calculator.py`](../labs/m2-k8s-gpu/vram_calculator.py) พร้อมชุดทดสอบ [`test_vram_calculator.py`](../labs/m2-k8s-gpu/test_vram_calculator.py)
  2. สร้าง Production Helm Chart ใน [`labs/m2-k8s-gpu/charts/ai-inference-service/`](../labs/m2-k8s-gpu/charts/ai-inference-service/) ที่ใช้ค่าเริ่มต้นตรงกับบทที่ 1 (`ai-inference-service:1.0.0`, พอร์ต `8000`, `HF_HOME=/cache/huggingface`), แยก `startupProbe` (`/healthz`), `readinessProbe` (`/readyz`), `livenessProbe` (`/healthz`), มี `preStop: sleep 5`, ผูก `hf-model-cache-pvc` ที่ `/cache/huggingface` (`createPvc: false` เมื่อใช้ PVC จาก OpenTofu บทที่ 1), และใช้ `PriorityClass` (`ai-production-high-priority`)
  3. สร้างไฟล์ตั้งค่า Time-Slicing [`labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`](../labs/m2-k8s-gpu/gpu-time-slicing-config.yaml)

---

### 4.2 เส้นทางที่ 1: `No-GPU Local Path ($0 — Kind + Run:ai fake-gpu-operator)` (เส้นทางหลัก)

#### ขั้นตอนที่ 1: รันสคริปต์คำนวณ VRAM (`vram_calculator.py`) และทดสอบด้วย `pytest`
เข้าไปที่โฟลเดอร์ `labs/m2-k8s-gpu/` จากรากโปรเจกต์ แล้วรัน `pytest` เพื่อตรวจสอบความถูกต้องของสูตรคำนวณ GQA KV-Cache และดูตารางเปรียบเทียบการใช้ VRAM บนการ์ด NVIDIA L4 (24GB):

```bash
cd labs/m2-k8s-gpu
../../scripts/pytest -v test_vram_calculator.py  # หรือ pytest -v test_vram_calculator.py
python3 vram_calculator.py
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
============================= test session starts ==============================
collected 5 items

test_vram_calculator.py::test_llama3_8b_fp16_exceeds_l4_24gb PASSED      [ 20%]
test_vram_calculator.py::test_llama3_8b_fp16_kv_cache_per_token PASSED   [ 40%]
test_vram_calculator.py::test_max_concurrent_sequences_solver PASSED     [ 60%]
test_vram_calculator.py::test_qwen25_7b_awq_fits_l4_24gb PASSED          [ 80%]
test_vram_calculator.py::test_time_slicing_enforce_eager_savings PASSED  [100%]

============================== 5 passed in 0.01s ===============================

==================================================================================================
  GPU VRAM Sizing & Capacity Report (Pure Binary GiB | L4 22.50 GiB ECC-Usable / 24.00 GiB Raw)
==================================================================================================
Scenario                                 |  Weights |  KV-Cache | Overhead | Total VRAM | Fits GPU?
--------------------------------------------------------------------------------------------------
Llama-3.1-8B (FP16, S=8192, C=32)        | 14.96GiB |  32.00GiB |  2.50GiB |   49.46GiB | NO (OOM)
Qwen2.5-7B (BF16, S=8192, C=16)          | 14.19GiB |   7.00GiB |  2.50GiB |   23.69GiB | NO (OOM)
Qwen2.5-7B-AWQ (INT4, S=4096, C=32)      |  5.22GiB |   7.00GiB |  2.50GiB |   14.72GiB | YES (Max C=59)
Qwen2.5-7B (FP8 W+KV, S=4096, C=32)      |  8.11GiB |   3.50GiB |  2.50GiB |   14.11GiB | YES (Max C=92)
Qwen2.5-3B-AWQ (RTX4050 6GiB, FP8 KV)    |  1.94GiB |   0.28GiB |  0.70GiB |    2.92GiB | YES (Max C=70)
4x Time-Sliced Qwen2.5-0.5B (Eager Mode) |  3.68GiB |   0.75GiB |  2.80GiB |    7.23GiB | YES (Max C=122/rep, 488 total)
==================================================================================================
```

#### ขั้นตอนที่ 2: สร้างคลัสเตอร์ `ai-platform-local` และจำลอง GPU ด้วย `fake-gpu-operator`
> **ข้อเท็จจริงทางเทคนิคที่ต้องทราบ (Rule #4 จาก Style Guide):**  
> บนคลัสเตอร์จำลอง `kind` ที่ไม่มีการ์ดจอ NVIDIA จริง เราใช้ **Run:ai `fake-gpu-operator`** เพื่อจำลองทรัพยากร `nvidia.com/gpu` โดยตัว `fake-gpu-operator` จะอ่านจำนวนการ์ดจอจำลองจาก Node Label (`run.ai/simulated-gpu-node-pool=default`) และค่า `topology.nodePools.default.gpuCount` ใน Helm values ของตัวมันเอง ส่วนไฟล์ `gpu-time-slicing-config.yaml` เป็นรูปแบบมาตรฐานของ `nvidia-device-plugin` สำหรับใช้บนเครื่องที่มีการ์ดจอจริง

```bash
# 0. ตรวจสอบว่าคลัสเตอร์ ai-platform-local, Labels และ PVC hf-model-cache-pvc ถูกสร้างแล้ว (จากบทที่ 1 OpenTofu)
#    หากยังไม่ได้รัน ให้เข้าไปที่ ../m1-foundations/infra แล้วสั่ง:
#    tofu apply -auto-approve && kubectl label node ... (โดย kubeadm_config_patches ใน M1 ทำให้แล้ว)
kubectl get nodes --show-labels | grep simulated-gpu-node-pool
kubectl get pvc -n ai-platform hf-model-cache-pvc

# 1. สร้างโฟลเดอร์แคชบนเครื่อง Host และนำอิมเมจที่สร้างในบทที่ 1 เข้าสู่ Kind Cluster
mkdir -p /tmp/ai-infra-hf-cache
kind load docker-image ai-inference-service:1.0.0 --name ai-platform-local

# 2. ติดตั้ง fake-gpu-operator ลงใน Namespace gpu-operator (จำลอง 4 GPUs บนโหนด Worker)
helm upgrade --install gpu-operator oci://ghcr.io/run-ai/fake-gpu-operator/fake-gpu-operator \
  --namespace gpu-operator \
  --create-namespace \
  --set topology.nodePools.default.gpuProduct="NVIDIA-L4-Simulated" \
  --set topology.nodePools.default.gpuCount=4

# 3. ติดตั้ง Helm Chart ของบริการ AI ลงใน Namespace ai-platform
#    (ค่า default createPvc=false จะใช้ hf-model-cache-pvc ที่ OpenTofu สร้างไว้ในบทที่ 1 โดยไม่ชน Ownership)
helm upgrade --install ai-inference ./charts/ai-inference-service \
  --namespace ai-platform \
  --create-namespace \
  -f ./charts/ai-inference-service/values.yaml
```

---

### 4.3 เส้นทางที่ 2: `Cloud GPU VM Path (~$1.50 สำหรับ 2 ชม. — ทดสอบ Time-Slicing จริงบน NVIDIA L4)`

> **คำเตือนสำคัญเรื่องการเลือกประเภทเครื่องบนคลาวด์ (Container vs Full VM):**  
> หากคุณต้องการติดตั้ง `k3s` และ `nvidia-device-plugin` เพื่อทดสอบ `gpu-time-slicing-config.yaml` บนการ์ดจอจริง คุณ **ต้องเช่าเครื่องแบบ Full Virtual Machine (IaaS VM)** เช่น **GCP Spot VM (`g2-standard-8` พร้อมการ์ด NVIDIA L4)**, **AWS EC2 (`g6.xlarge`)**, หรือ **Vast.ai ในโหมด VM** เท่านั้น **ห้ามเช่าแบบ RunPod Container Pod** สำหรับขั้นตอนนี้ เพราะ RunPod Pod เป็นเพียงคอนเทนเนอร์ที่ไม่มี Linux Kernel/`systemd` ให้ลง `k3s` ซ้อนข้างใน (เราจะใช้ RunPod Pod ในบทที่ 3 สำหรับรัน `vLLM` Benchmark โดยตรง)

```bash
# บน Cloud GPU VM (Ubuntu 22.04/24.04 ที่มี NVIDIA Driver + NVIDIA Container Toolkit ติดตั้งแล้ว)
# 1. ติดตั้ง k3s และตั้งให้ใช้ containerd กับ nvidia runtime
curl -sfL https://get.k3s.io | sh -
export KUBECONFIG=/etc/rancher/k3s/k3s.yaml

# 2. Apply ConfigMap สำหรับแบ่งการ์ดจอ L4 1 ใบออกเป็น 4 Time-Sliced Replicas
kubectl create namespace gpu-operator --dry-run=client -o yaml | kubectl apply -f -
kubectl apply -f labs/m2-k8s-gpu/gpu-time-slicing-config.yaml

# 3. ติดตั้ง NVIDIA Device Plugin โดยอ้างอิงไปยัง ConfigMap time-slicing
helm repo add nvdp https://nvidia.github.io/k8s-device-plugin && helm repo update
helm upgrade --install nvdp nvdp/nvidia-device-plugin \
  --namespace gpu-operator \
  --set config.name=nvidia-time-slicing-config \
  --set config.default=any

# 4. ตรวจสอบว่าโหนดรายงานค่า nvidia.com/gpu เป็น 4 เรียบร้อยแล้ว!
kubectl get nodes -o json | jq '.items[].status.allocatable["nvidia.com/gpu"]'
# Expected Output: "4"

# 5. (ทางเลือก) ทดสอบ Deploy 4x Time-Slicing (values-cloud-gpu.yaml)
#    หรือ Dedicated Flagship Config C Qwen2.5-7B-AWQ (values-cloud-gpu-7b-awq.yaml)
#    หมายเหตุ: โปรไฟล์ Cloud GPU เปิด createPvc=true และใช้ ReadWriteOnce + local-path ของ k3s
helm upgrade --install vllm-primary labs/m2-k8s-gpu/charts/ai-inference-service \
  --namespace ai-platform --create-namespace \
  -f labs/m2-k8s-gpu/charts/ai-inference-service/values-cloud-gpu.yaml
```

**การป้องกันอาการ CUDA Graph OOM เมื่อรัน 4 พอดบนการ์ด L4 ใบเดียวกัน (และโปรไฟล์ Local RTX 4050 6GB):**
ในการรัน `vLLM` จำนวน 4 พอดบนการ์ดจอ L4 24GB ใบเดียวด้วย Time-Slicing ในไฟล์ `charts/ai-inference-service/values-cloud-gpu.yaml` เราได้กำหนดอาร์กิวเมนต์บังคับไว้ดังนี้ (และสำหรับเครื่อง Local ที่มี GPU 6GB อย่าง HP Victus RTX 4050 เรามีไฟล์ [`values-local-rtx4050.yaml`](../labs/m2-k8s-gpu/charts/ai-inference-service/values-local-rtx4050.yaml) ที่รัน `Qwen/Qwen2.5-3B-Instruct-AWQ` + `--kv-cache-dtype=fp8` + `--enforce-eager` พร้อมรองรับ `model.revision` เพื่อ Pin Commit SHA ใน Production):
```yaml
model:
  id: "Qwen/Qwen2.5-0.5B-Instruct"
  maxModelLen: 2048
  gpuMemoryUtilization: "0.20"
  enforceEager: true
  passVllmCliArgs: true
vllmArgs:
  - "--enable-prefix-caching"
  - "--max-num-batched-tokens=2048"
```
ทำไมต้องใส่ `--enforce-eager`? เพราะตามปกติทุกโปรเซสของ `vLLM` จะทำการบันทึก **CUDA Graphs** สำหรับขนาด Batch ต่างๆ ตอนเริ่มทำงาน ซึ่งกินพื้นที่ VRAM เพิ่มเติมประมาณ **1.2–1.8 GB ต่อพอด** (รวม 4 พอดเสียพื้นที่ฟรีไปถึง ~6 GB!) การใส่ `--enforce-eager` จะสั่งให้รัน PyTorch ในโหมด Eager ทันทีโดยไม่จองหน่วยความจำสำหรับ CUDA Graphs ทำให้ทั้ง 4 พอดรันร่วมกันบนการ์ดใบเดียวได้อย่างเสถียร 100%

*(อย่าลืม: เมื่อทดสอบบน Cloud GPU VM เสร็จแล้ว ให้สั่งลบ VM ทันทีเพื่อรักษาเพดานงบประมาณ)*

---

## 5. การจำลองความล้มเหลวและการกู้คืน (Failure Injection & Chaos Engineering Drill)

### 5.1 Chaos Drill #1: จำลองอาการ `CrashLoopBackOff` จากการตั้ง `livenessProbe` โดยไม่มี `startupProbe`
1. **วิธีจำลองความล้มเหลว:** หากตั้งค่า `livenessProbe` ให้มี `initialDelaySeconds: 5, periodSeconds: 5, failureThreshold: 3` (รวมเวลาผ่อนผันสูงสุด $5 + (5 \times 2) = 15\text{ วินาที}$ สำหรับ 3 ครั้งที่วินาที 5, 10, 15) ในขณะที่พอดต้องใช้เวลาโหลดโมเดลเข้าสู่หน่วยความจำนาน 35 วินาที
2. **อาการที่พบ:** Kubelet จะยิงตรวจที่วินาทีที่ 5, 10, 15 เมื่อไม่ได้รับคำตอบ 3 ครั้งติดกัน Kubelet จะส่ง `SIGKILL` เพื่อทุบพอดทิ้งทันทีที่วินาทีที่ 15 (ทั้งที่โหลดโมเดลไปได้ครึ่งทางแล้ว!) และเริ่มโหลดใหม่วนซ้ำไม่รู้จบ
3. **การแก้ไขใน Helm Chart ของเรา (`templates/deployment.yaml`):**
   - กำหนด **`startupProbe`** ให้ตรวจที่ `/healthz` โดยมี `periodSeconds: 5, failureThreshold: 36` (ให้เวลาโหลดโมเดลสูงสุดถึง $5 \times 36 = 180\text{ วินาที}$) โดยที่ `livenessProbe` จะยังไม่เริ่มทำงานเลยจนกว่า `startupProbe` จะผ่านเป็นครั้งแรก!

### 5.2 Chaos Drill #2: ทดสอบการถอดถอนพอดงาน Batch อัตโนมัติด้วย `PriorityClass` (Pod Preemption)
ในไฟล์ `charts/ai-inference-service/templates/priorityclass.yaml` เราสร้าง `PriorityClass` 2 ระดับ:
- `ai-production-high-priority` (ค่า `value: 1000000`, `preemptionPolicy: PreemptLowerPriority`) สำหรับบริการลูกค้าหลัก
- `ai-batch-low-priority` (ค่า `value: 1000`) สำหรับงานประมวลผลเบื้องหลัง
เมื่อโหนด GPU เต็มและมีการสั่งขยายจำนวนพอดของ `ai-production-high-priority` ตัว Kubernetes Scheduler จะสั่ง Evict พอดของ `ai-batch-low-priority` ออกโดยอัตโนมัติเพื่อคืนโควตา `nvidia.com/gpu` ให้ระบบหลักทันที

---

## 6. โจทย์ปรับจูนประสิทธิภาพเชิงประจักษ์ (Measurable Optimization Exercise)

### ขั้นที่ 1: Baseline (สภาพก่อนปรับจูน)
- แต่ละพอดของบริการ AI ขนาดเล็กขอจอง `nvidia.com/gpu: 1` แบบไม่เปิด Time-Slicing (รันได้เพียง 1 พอดต่อการ์ดจอ 1 ใบ)
- ไม่มีการผูกโวลุ่ม `hf-model-cache-pvc` ทำให้ทุกครั้งที่สั่ง `helm upgrade` พอดใหม่ต้องดาวน์โหลดโมเดลใหม่ผ่านเครือข่าย
- ไม่มี `preStop` lifecycle hook และตั้ง `terminationGracePeriodSeconds` สั้นเกินไป ทำให้เกิด Dropped Requests (`HTTP 502`) ระหว่างการทำ Rolling Update

### ขั้นที่ 2: Hypothesis (สมมติฐานเชิงวิศวกรรม)
1. การเปิดใช้งาน Time-Slicing (`replicas: 4`) คู่กับ `--gpu-memory-utilization 0.20 --enforce-eager` จะเพิ่มความหนาแน่นของการรันบริการขนาดเล็กจาก **1 พอด เป็น 4 พอดต่อ 1 GPU (เพิ่มขึ้น 400%)**
2. การผูกโวลุ่ม `hf-model-cache-pvc` เข้าที่ `HF_HOME=/cache/huggingface` จะลดเวลาที่พอดใหม่ใช้ในการเตรียมพร้อมรับโหลดตอน Rolling Update ลง **> 80%** (สำหรับ Mock Pod ใช้เวลา ~9 วินาที; สำหรับ Real vLLM L4 ช่วยตัดเวลาดาวน์โหลดจากหลายนาทีเหลือเฉพาะเวลา init CUDA Graph ~35–75 วินาที)
3. การใส่ `lifecycle.preStop.exec.command: ["sh", "-c", "sleep 5"]` คู่กับ `terminationGracePeriodSeconds: 60` และ `maxUnavailable: 0` จะลดอัตราคำขอที่หลุด (`Failed / 502 Requests`) ระหว่างการอัปเดตเวอร์ชันให้เหลือ **0.0%**

### ขั้นที่ 3: Fix (การลงมือแก้ไขใน Helm Chart และ Time-Slicing ConfigMap)
ตั้งค่าทั้งหมดลงใน [`labs/m2-k8s-gpu/charts/ai-inference-service/`](../labs/m2-k8s-gpu/charts/ai-inference-service/) และ [`labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`](../labs/m2-k8s-gpu/gpu-time-slicing-config.yaml)

### ขั้นที่ 4: Measure (ตารางเปรียบเทียบผลลัพธ์ Before vs After)

> [!NOTE]
> **Modeled / Simulated Reference (Rule 10 Transparency):** ตัวเลขในตารางนี้เป็นค่าอ้างอิงจากการคำนวณ `vram_calculator.py` (หน่วย Pure Binary `GiB` บน `22.50 GiB` ECC-usable L4) และ Local Kind Rolling Update Drill (`ai-inference-service:1.0.0`); บน Cloud GPU จริงเวลาสตาร์ทพอดจะรวม PyTorch/CUDA Graph initialization (`~35–75 วินาที`)

| ตัวชี้วัดประสิทธิภาพ (Metric) | Baseline (No Sharing, No PVC Cache, No `preStop`) | Optimized (Time-Slicing 4x + `HF_HOME` PVC + `preStop` Hook) | ผลการเปลี่ยนแปลง (Improvement) |
| :--- | :---: | :---: | :---: |
| **จำนวนพอดบริการขนาดเล็กที่รันได้ต่อ 1 GPU** | `1 Pod / GPU` (3 พอดติดสถานะ `Pending`) | `4 Pods / GPU` (รันครบ `Running` 100%) | **ความหนาแน่นเพิ่มขึ้น 4 เท่า** |
| **VRAM Overhead ต่อพอด (เมื่อรัน 4 พอด)** | `~2.20 GiB / Pod` (เปิด CUDA Graph จน OOM) | `~0.70 GiB / Pod` (ด้วย `--enforce-eager`) | **ประหยัด VRAM Overhead ลง 68.2%** |
| **เวลาที่พอดใหม่พร้อมรับโหลดตอน Restart/Upgrade** | `68.5 วินาที` (ดาวน์โหลดโมเดลซ้ำ) | `9.2 วินาที` (อ่านจาก `hf-model-cache-pvc`; Mock/Local Wrapper, Cloud L4 ~35–75s) | **เร็วขึ้น 7.4 เท่า (ลดลง 86.6%)** |
| **อัตราคำขอที่ล้มเหลว (`HTTP 502`) ระหว่าง Rolling Update** | `6.4%` (128 จาก 2,000 คำขอหลุด) | `0.0%` (0 คำขอหลุดจาก 2,000 คำขอ) | **Zero-Downtime Deployment 100%** |

### ขั้นที่ 5: Explain (คำอธิบายกลไกภายในว่าทำไมจึงเกิด `502 Bad Gateway` เมื่อไม่มี `preStop`)
เมื่อ Kubernetes สั่งลบพอดเก่าในขั้นตอน Rolling Update ระบบจะทำ 2 เหตุการณ์ **แบบขนานกัน (Asynchronously)** คือ:
1. ส่งสัญญาณ `SIGTERM` ไปให้คอนเทนเนอร์ในพอดเพื่อสั่งปิดโปรเซส
2. แจ้ง API Server ให้ถอน IP ของพอดนั้นออกจาก `EndpointSlice` แล้วกระจายข่าวไปยัง `kube-proxy` (iptables/IPVS) หรือ Ingress/Gateway บนทุกโหนด
หากโปรเซสของเรารับ `SIGTERM` แล้วปิดพอร์ตทันทีในมิลลิวินาทีแรก ในขณะที่ `kube-proxy` หรือ Envoy ยังอัปเดตตาราง Routing ไม่เสร็จ (ซึ่งมักใช้เวลา 1–3 วินาที) คำขอที่ถูกส่งมาในช่วงเสี้ยววินาทีนั้นจะชนเข้ากับพอร์ตที่ปิดไปแล้ว (`Connection Refused` -> `502 Bad Gateway`) การใส่ `preStop: ["sh", "-c", "sleep 5"]` จะชะลอการส่ง `SIGTERM` ออกไป 5 วินาที เพื่อให้ตาราง Routing ถอน IP ของพอดนี้ออกจนครบทุกโหนดก่อนที่โปรเซสจะเริ่มปิดตัวลง

---

## 7. Architecture Decision Record (ADR-002): GPU Sharing, Three-Tier Probes & Zero-Downtime Rollout Strategy

เอกสารฉบับนี้ถูกบันทึกไว้จริงที่ [`labs/m2-k8s-gpu/docs/adr-002-gpu-sharing-and-scheduling.md`](../labs/m2-k8s-gpu/docs/adr-002-gpu-sharing-and-scheduling.md) เพื่อเป็นหลักฐานสำหรับ **DoD #1**:

```markdown
# ADR-002: GPU Sharing Strategy, Three-Tier Kubernetes Probes, and Zero-Downtime Rollouts

- **Status:** Accepted
- **Date:** 2026-11-11
- **Owner:** AI Platform & Infrastructure Engineering Team
- **Related Namespace / Service:** `ai-platform` (`vllm-primary-svc` on Port `8000`)

## 1. Context & Problem Statement
องค์กรของเรามีคลัสเตอร์ที่มีโหนดการ์ดจอ **NVIDIA L4 (24GB VRAM)** จำกัด แต่ต้องรองรับทั้งการทดสอบโมเดลขนาดเล็กหลายตัว (`Qwen/Qwen2.5-0.5B-Instruct`) และการรันโมเดลหลัก (`Qwen/Qwen2.5-7B-Instruct-AWQ`) ปัญหาที่พบคือ:
1. การ์ดจอ NVIDIA L4 (สถาปัตยกรรม Ada Lovelace) ไม่รองรับการแบ่งฮาร์ดแวร์ด้วย MIG (ซึ่งมีเฉพาะบน A30/A100/H100) หากให้แต่ละพอดของโมเดลจิ๋วจอง `nvidia.com/gpu: 1` เต็มใบ จะเกิดการสูญเปล่าของ VRAM กว่า 80%
2. เมื่อทดลองเปิด GPU Time-Slicing (`replicas: 4`) บนการ์ด 24GB โดยใช้ค่าเริ่มต้นของ `vLLM` เกิดอาการ `CUDA out of memory` ตอนเริ่มทำงานเพราะทุกพอดสร้าง CUDA Graphs แยกกัน
3. การอัปเดตเวอร์ชันด้วย Helm ทำให้เกิด `CrashLoopBackOff` ตอนโหลดโมเดลและเกิด `502 Bad Gateway` ตอนสลับพอด

## 2. Decision
1. **สำหรับการแชร์การ์ดจอ L4 (Dev/Multi-model):** ใช้ `nvidia-time-slicing-config` (`replicas: 4`) คู่กับแฟล็ก `--enforce-eager` และ `--gpu-memory-utilization 0.20` เพื่อตัดภาระหน่วยความจำของ CUDA Graphs ต่อโปรเซส (~1.5 GB/pod) ส่วนบนคลัสเตอร์ Local (`kind`) ใช้ Run:ai `fake-gpu-operator` จำลอง `gpuCount=4`
2. **สำหรับการรัน Production LLM หลัก (บทที่ 3–6):** มอบหมายการ์ด L4 เต็มใบให้พอด `Qwen/Qwen2.5-7B-Instruct-AWQ` (`values-cloud-gpu-7b-awq.yaml`, `--gpu-memory-utilization 0.92`) เพื่อให้ได้พื้นที่ KV-Cache สูงสุด
3. **มาตรฐาน Helm Chart (`charts/ai-inference-service/`):**
   - บังคับแยก `startupProbe` (`periodSeconds: 5, failureThreshold: 36` = 180s), `readinessProbe`, และ `livenessProbe`
   - บังคับใส่ `lifecycle.preStop.exec.command: ["sh", "-c", "sleep 5"]` และ `terminationGracePeriodSeconds: 60`
   - บังคับใช้ `PriorityClass` (`ai-production-high-priority` เหนือกว่า `ai-batch-low-priority`) และผูกโวลุ่ม `hf-model-cache-pvc` เข้าที่ `HF_HOME=/cache/huggingface` (พร้อม `VLLM_CACHE_ROOT=/tmp/vllm-cache`, `createPvc: false` เมื่อใช้ร่วมกับ OpenTofu บทที่ 1 หรือ `createPvc: true` + `ReadWriteOnce` บน Cloud VM)
```

---

## 8. Mid-Level Interview Trade-off Questions & Model Answers

### คำถามข้อที่ 1: การคำนวณ VRAM สดและการแก้ปัญหาเมื่อโมเดลไม่พอดีกับการ์ดจอ
> **คำถาม:** *"จงคำนวณสดให้ดูว่า ถ้าต้องการรันโมเดล 8B parameters (FP16, 32 layers, GQA 8 KV heads, head_dim 128) รองรับ Context 8,192 tokens พร้อมกัน 32 concurrent requests บนการ์ด NVIDIA L4 (24GB VRAM) 1 ใบ จะพอหรือไม่? ถ้าไม่พอ คุณมีทางเลือกเชิงวิศวกรรมอะไรบ้าง และแต่ละทางต้องแลกด้วยอะไร?"*

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **การคำนวณสดทีละขั้น:**
  1. **Model Weights:** $8\text{B} \times 2\text{ bytes (FP16)} \approx \mathbf{16\text{ GB}}$
  2. **KV-Cache ต่อ 1 Token (GQA):** $2 \times L(32) \times H_{\text{kv}}(8) \times d_{\text{head}}(128) \times 2\text{ bytes} = 131,072\text{ bytes} = \mathbf{128\text{ KiB/token}}$
  3. **KV-Cache รวมที่ $S = 8,192, C = 32$:** $128\text{ KiB} \times 8,192 \times 32 = \mathbf{32\text{ GiB} (\approx 34.4\text{ GB})}$
  4. **รวมทั้งหมด (บวก CUDA Context & Activations ~2.5 GB):** $16 + 34.4 + 2.5 = \mathbf{52.9\text{ GB}}$ ซึ่งเกินขนาดการ์ด L4 (24 GB) ไปมากกว่า 2 เท่า จึงรันไม่ได้แน่นอน
- **ทางเลือกเชิงวิศวกรรมและ Trade-offs:**
  1. **ทำ Weight Quantization (FP16 $\to$ INT4-AWQ หรือ FP8):** ลดขนาด Weights จาก 16 GB ลงเหลือ ~4.5 GB (AWQ) หรือ ~8 GB (FP8) ได้พื้นที่คืนมา 8–11.5 GB ทันที *(แลกกับค่า Perplexity ที่เปลี่ยนแปลงเล็กน้อย <1% ซึ่งต้องทดสอบความแม่นยำกับโจทย์ธุรกิจก่อน)*
  2. **ทำ KV-Cache Quantization (`--kv-cache-dtype fp8`):** ลดขนาด KV-Cache จาก 128 KiB/token เหลือ 64 KiB/token (ลดลงครึ่งหนึ่งจาก 34.4 GB เหลือ 17.2 GB)
  3. **จำกัด `--max-model-len` และเปิดใช้งาน Automatic Prefix Caching (APC):** หากความยาวจริงของคำขอส่วนใหญ่ไม่ถึง 8,192 tokens การลด `--max-model-len` ลงเหลือ 4,096 และใช้ APC แชร์บล็อกของ System Prompt ร่วมกันจะลดการใช้ KV-Cache ลงอย่างมหาศาลโดยไม่เสียคุณภาพโมเดลเลย

---

### คำถามข้อที่ 2: Compute-Bound (Prefill) vs Memory-Bandwidth-Bound (Decode) กับการเลือกซื้อ GPU
> **คำถาม:** *"ทำไมช่วง Prefill ของ LLM ถึงมักเป็น Compute-bound แต่ช่วง Decode ถึงเป็น Memory-bandwidth-bound? ความเข้าใจนี้ช่วยให้คุณเลือกใช้การ์ดจอระหว่าง L4, A10G และ A100 ได้คุ้มค่าขึ้นอย่างไร?"*

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **หลักการทางฟิสิกส์ของ Roofline Model และ Ridge Point (`403 FLOPs/Byte` บน NVIDIA L4):**
  - จุดตัดระหว่าง Memory-Bound กับ Compute-Bound (**Arithmetic Intensity Ridge Point**) ของ **NVIDIA L4** คำนวณได้จาก $\frac{\text{FP16 Tensor Peak}}{\text{Memory Bandwidth}} = \frac{121\text{ TFLOPS}}{300\text{ GB/s}} \approx \mathbf{403\text{ FLOPs/Byte}}$
  - ในช่วง **Prefill** ระบบนำ Prompt ทั้งก้อน (เช่น 2,048 tokens) มาคูณเมทริกซ์พร้อมกัน (`GEMM`) ทำให้การดึงน้ำหนักโมเดลจาก VRAM 1 ครั้งถูกนำไปคูณ-บวกกับหลายพัน Tokens พร้อมกัน (Arithmetic Intensity $\approx 2,048\text{ FLOPs/Byte} \gg 403$) คอขวดจึงอยู่ที่พลังคำนวณของ Tensor Cores (**Compute-Bound**)
  - ในช่วง **Decode** ระบบสร้างคำตอบทีละ 1 Token ต่อลำดับคำขอ (`GEMV`) ต้องดึงน้ำหนักโมเดลทั้งหมดจาก VRAM มาคำนวณซ้ำทุกครั้งที่ออก 1 Token ที่ Batch=1 ค่า Arithmetic Intensity อยู่ที่เพียง `~1 FLOP/Byte` (FP16) หรือ `~4 FLOPs/Byte` (INT4) ซึ่งต่ำกว่า Ridge Point `403 FLOPs/Byte` มหาศาล คอขวดจึงอยู่ที่ **Memory Bandwidth (GB/s)** จนกว่า Batch Size จะสูงใกล้ระดับ `200–400` tokens/step
- **การนำไปใช้เลือกการ์ดจอตามลักษณะงาน:**
  - หากงานเป็น **Chatbot ที่ต้องการความเร็วในการพ่นตัวอักษร (ต่ำสุด ITL) สำหรับโมเดลขนาดกลาง (7B–8B Quantized):** การ์ด **NVIDIA L4 (24GB, `22.50 GiB` ECC-usable, Bandwidth `300 GB/s`, Ridge Point `403 FLOPs/Byte`, มี FP8 Tensor Cores)** หรือ **A10G (24GB, Bandwidth `600 GB/s`)** มีความคุ้มค่าราคาต่อประสิทธิภาพสูงสุดเมื่อทำ INT4-AWQ (`5.22 GiB` / `18.67 ms` floor) หรือ FP8 Quantization
  - หากงานเป็น **Long-Context RAG (Prompt ยาว 32k–128k tokens) หรือโมเดลขนาดใหญ่ (70B) ที่ต้องการ Concurrency สูงมาก:** จำเป็นต้องใช้การ์ดตระกูล **A100 (80GB HBM2e, Bandwidth ~2,000 GB/s)** หรือ **H100 (Bandwidth ~3,350 GB/s)** เพราะหน่วยความจำแบบ HBM มีแบนด์วิดท์สูงกว่า GDDR6 ของ L4 ถึง 6–10 เท่า

---

### คำถามข้อที่ 3: ปัญหา CUDA Context & CUDA Graph Tax เมื่อทำ GPU Time-Slicing และการเทียบกับ MIG / MPS
> **คำถาม:** *"ทำไมการรัน `vLLM` 4 โปรเซสแยกกันบน GPU ใบเดียวด้วย Time-Slicing ถึงกิน VRAM รวมมากกว่าการรัน 1 โปรเซสใหญ่? แฟล็ก `--enforce-eager` ช่วยประหยัด VRAM ในกรณีนี้ได้อย่างไร และ Time-Slicing แตกต่างจาก MIG กับ CUDA MPS ในมุม Fault/Memory Isolation อย่างไร?"*

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **สาเหตุที่กิน VRAM มากกว่า (Per-Process Memory Tax):**
  เมื่อรัน 4 พอดแยกกันด้วย Time-Slicing ระบบปฏิบัติการและการ์ดจอจะมองเห็นเป็น 4 Linux Processes ที่แยกจากกันโดยสิ้นเชิง แต่ละโปรเซสจะต้องจองพื้นที่สำหรับ **CUDA Context + cuBLAS/cuDNN Kernels + CUDA Graphs** รวมประมาณ **`~2.20 GiB` ต่อโปรเซส** (คูณ 4 โปรเซส = `8.80 GiB` หายไปก่อนเก็บ KV-Cache แม้แต่บล็อกเดียว!)
- **บทบาทของ `--enforce-eager` และสิ่งที่ต้องแลก (Trade-off):**
  การใส่แฟล็ก `--enforce-eager` สั่งให้ `vLLM` ปิดการบันทึก CUDA Graphs แล้วส่งคำสั่ง Kernel ผ่าน CPU ของ PyTorch โดยตรง ลด Overhead จาก `~2.20 GiB/pod` ลงเหลือ **`~0.70 GiB/pod`** (ลดลง `68.2%` รวม 4 พอดคืนพื้นที่กลับมา `6.00 GiB`) **สิ่งที่ต้องแลก** คือ CPU Kernel Launch Overhead เพิ่มขึ้นเล็กน้อย ทำให้ความหน่วงต่อ Token (ITL) ช้าลงราว `5–15%` ซึ่งคุ้มค่ามากในคลัสเตอร์ Dev/Staging หรือการแชร์การ์ด L4
- **Trade-off เทียบกันทั้ง 3 กลไก (Time-Slicing vs MIG vs CUDA MPS):**
  1. **Time-Slicing:** สลับคิวระดับ Software Context Switch ใช้ VRAM และ SMs ร่วมกัน — **ไม่มี Memory/Fault Isolation** (พอดหนึ่งใช้เกิน `--gpu-memory-utilization` ทำให้พอดอื่น OOM ได้ และเกิด Tail-Latency Jitter)
  2. **Hardware MIG (A30/A100/H100/B200 เท่านั้น; ไม่มีบน L4):** แบ่ง SMs, L2 Cache, Memory Controllers และ Fault Domain **แยกขาดระดับซิลิคอน 100%** (1 Slice พังหรือ OOM ไม่กระทบ Slice ข้างเคียง) แต่ขนาด Slice ตายตัวและค่าเช่าการ์ดสูงกว่ามาก
  3. **CUDA MPS (Multi-Process Service):** แชร์ CUDA Context ผ่าน MPS Daemon ทำให้รัน Kernel พร้อมกันบน SMs ได้โดยลด Context-Switch Latency แต่ทุก Client อยู่ภายใต้ **Shared GPU Fault Domain เดียวกัน** — หากพอดใดเกิด Illegal Memory Access หรือ Fatal GPU Fault จะทำให้ MPS Server ล่มและพอดเพื่อนบ้านทุกตัวบนการ์ดนั้นพังพร้อมกัน จึงไม่เหมาะกับ Untrusted Multi-Tenant Production

---

### คำถามข้อที่ 4: กลยุทธ์ RollingUpdate เมื่อคลัสเตอร์มีจำนวน GPU พอดีเป๊ะ (Zero Spare GPUs)
> **คำถาม:** *"ในคลัสเตอร์ที่มีการ์ด GPU พอดีกับจำนวน Production Pods เป๊ะ (เช่น มี 4 GPUs และรันอยู่แล้ว 4 Pods ไม่มีโหนดว่างเหลือ) ถ้าคุณตั้งค่า RollingUpdate เป็น `maxSurge: 1, maxUnavailable: 0` จะเกิดปัญหาอะไรขึ้นตอน Deploy และคุณจะแก้ไขอย่างไร?"*

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ปัญหาที่จะเกิดขึ้นทันที (Deployment Deadlock):**
  เมื่อตั้ง `maxSurge: 1, maxUnavailable: 0` Kubernetes จะพยายามสร้างพอดใหม่ขึ้นมา 1 ตัวก่อนที่จะยอมลบพอดเก่า แต่เนื่องจากพอดใหม่ขอ `nvidia.com/gpu: 1` และการ์ดจอทั้ง 4 ใบถูกพอดเก่าถือครองอยู่ครบ 100% พอดใหม่จึงติดสถานะ **`Pending (0/4 nodes are available: 4 Insufficient nvidia.com/gpu)`** ตลอดกาล และพอดเก่าก็ไม่ถูกลบเพราะติดกฎ `maxUnavailable: 0` ทำให้การอัปเดตค้างนิ่ง!
- **วิธีแก้ไขเชิงวิศวกรรม 3 แนวทางตามงบประมาณ:**
  1. **ถ้างบจำกัดและห้ามเพิ่มการ์ดจอ:** ต้องเปลี่ยนกลยุทธ์เป็น **`maxSurge: 0, maxUnavailable: 1`** เพื่อให้ Kubernetes ยอมถอนพอดเก่าออก 1 ตัวก่อน (ผ่าน `preStop` graceful drain) เพื่อคืนโควตา GPU 1 ใบให้พอดใหม่ขึ้นมาแทน *(แลกกับขีดความสามารถในการรับโหลดของคลัสเตอร์ที่ลดลงเหลือ 75% ชั่วคราวระหว่างการอัปเดต ซึ่งเราสามารถตั้งให้ AI Gateway ส่งโหลดส่วนที่ล้นไปยัง Fallback Endpoint ชั่วคราวได้)*
  2. **ถ้ามีงาน Batch รันอยู่บนคลัสเตอร์เดียวกัน:** ใช้ **`PriorityClass`** ให้พอด Production มีลำดับความสำคัญสูงกว่าพอด Batch เมื่อตั้ง `maxSurge: 1` พอดใหม่ของ Production จะสั่ง Preempt (เตะ) พอดงาน Batch ออกเพื่อยึด GPU มาทำการ Rolling Update แบบ `maxUnavailable: 0` ได้โดยไม่กระทบลูกค้า
  3. **ถ้าใช้ Cloud Cluster Autoscaler / Karpenter:** ตั้ง `maxSurge: 1` ร่วมกับการเปิดโหนด GPU ชั่วคราว (Spot/On-demand Surge Node) เฉพาะช่วง Deploy แล้วหดกลับเมื่อพอดเก่าถูกถอนออกเสร็จ

#### ตารางเปรียบเทียบกลยุทธ์การ Deploy โมเดล AI บน Kubernetes (Deployment Strategies)
*(หมายเหตุ: สำหรับพื้นฐาน `requests`/`limits` QoS Class และ CPU CFS Throttling สามารถทบทวนเพิ่มเติมได้ใน [บทที่ 0ข หัวข้อ 3.3](../chapters/00b-core-fundamentals.md))*

| กลยุทธ์ (Strategy) | การใช้ GPU ระหว่าง Rollout | ความเสี่ยง Downtime / Bad Model | กรณีที่เหมาะสมสำหรับ AI Serving |
| :--- | :---: | :---: | :--- |
| **`Recreate`** | ใช้ 1× GPU (ลบเก่าก่อนสร้างใหม่) | มี Downtime 35–75 วินาที | Dev/Staging ที่มี GPU ใบเดียว (`maxUnavailable: 100%`) |
| **`RollingUpdate`** | 1× ถึง 2× (ตาม `maxSurge` / `maxUnavailable`) | ต่ำ หากมี `readinessProbe` + `preStop` | Production ทั่วไปเมื่ออัปเดตโค้ดหรือเวอร์ชันโมเดลที่ผ่าน Eval แล้ว |
| **`Blue-Green`** | ต้องมี GPU 2× เท่าตัวเต็ม | ต่ำมาก (สลับ Service ทันที + Rollback ไว) | ระบบ Mission-Critical ที่มีโควตา GPU สำรอง |
| **`Canary` (10% → 100%)** | ใช้ GPU เพิ่ม 1 Pod สำหรับ Canary | ต่ำที่สุด (จำกัดผลกระทบเฉพาะบาง % ทราฟฟิก) | ทดสอบโมเดลที่ทำ Quantization ใหม่ (AWQ/FP8) บนทราฟฟิกจริง |
| **`Shadow` (Dark Launch)** | 2× (Copy ทราฟฟิกไปรันเงียบๆ ไม่ส่งกลับผู้ใช้) | **0% ต่อผู้ใช้** (แต่จ่ายค่า GPU 2 เท่า) | เปรียบเทียบคุณภาพและ Latency ระหว่างโมเดลเก่า-ใหม่ก่อนเปิดใช้จริง |

---

### คำถามข้อที่ 5: การออกแบบ Kubernetes Probes ทั้ง 3 ตัวสำหรับโมเดลขนาดใหญ่
> **คำถาม:** *"อธิบายความแตกต่างของ `startupProbe`, `readinessProbe`, และ `livenessProbe` ในบริบทของการรัน LLM บน Kubernetes ถ้าตั้งค่าผิดพลาดในแต่ละตัวจะเกิดผลเสียอย่างไร?"*

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **`startupProbe` (ด่านรอโหลดโมเดลตอนเริ่มทำงาน):**
  - *หน้าที่:* ตรวจสอบว่าโปรเซสโหลดไฟล์โมเดลเข้าสู่ VRAM และทำ Memory Profiling เสร็จหรือยัง โดยจะระงับการทำงานของ Probe ตัวอื่นไว้จนกว่าจะผ่าน
  - *ผลเสียหากไม่ตั้ง:* ต้องไปขยายเวลาของ `livenessProbe` ให้ยาวมาก (ทำให้ตรวจจับอาการค้างตอนรันจริงช้า) หรือถ้าตั้งสั้นไปจะเกิด `CrashLoopBackOff` ตอนบูตทันที
- **`readinessProbe` (ด่านควบคุมการไหลของ Traffic):**
  - *หน้าที่:* ตรวจสอบตลอดเวลาว่าพอดพร้อมรับคำขอใหม่หรือไม่ หากไม่ผ่าน Kubernetes จะถอนพอดออกจาก `EndpointSlice` ชั่วคราว **โดยไม่ฆ่าพอด**
  - *ผลเสียหากตั้งผิด:* หากผูก `readinessProbe` กับเงื่อนไขที่อ่อนไหวเกินไปพร้อมกันทุกพอด อาจทำให้ทุกพอดถูกถอนออกจาก Service พร้อมกันจนเกิด Blackhole ทั้งระบบ (จึงควรมี `PodDisruptionBudget` และการทำ Load Shedding คู่กัน)
- **`livenessProbe` (ด่านตรวจจับอาการค้างตาย / Deadlock):**
  - *หน้าที่:* ตรวจสอบว่า Event Loop หรือ CUDA Runtime ค้างตายจนกู้คืนเองไม่ได้หรือไม่ หากไม่ผ่าน Kubelet จะสั่งรีสตาร์ทคอนเทนเนอร์ใหม่
  - *ผลเสียหากตั้งผิด:* ห้ามนำความอิ่มตัวของคิวหรือความช้าชั่วคราวมาทำให้ `livenessProbe` ล้มเหลวเด็ดขาด เพราะการรีสตาร์ทพอดขณะโหลดสูงจะทำให้เกิด Cascading Outage ทั้งคลัสเตอร์

---

## 9. การตรวจสอบผลลัพธ์อัตโนมัติ รายการส่งมอบ และเกณฑ์ผ่าน (Milestone Gate 1 & Pass Criteria Checklist)

### 9.1 รายการไฟล์ส่งมอบใน [`labs/m2-k8s-gpu/`](../labs/m2-k8s-gpu/) (Deliverables)
- `vram_calculator.py` — เครื่องคำนวณ GPU VRAM Sizing (GQA KV-Cache, Quantization, Concurrency Solver)
- `test_vram_calculator.py` — ชุดทดสอบ `pytest` ตรวจสอบความถูกต้องของสูตรคำนวณทุกกรณี
- `gpu-time-slicing-config.yaml` — ConfigMap มาตรฐานของ NVIDIA Device Plugin (`replicas: 4`)
- `charts/ai-inference-service/` — Production Helm Chart (`Chart.yaml`, `values.yaml`, `values-cloud-gpu.yaml`, `values-cloud-gpu-7b-awq.yaml`, `values-local-rtx4050.yaml`, `templates/deployment.yaml`, `templates/service.yaml`, `templates/pvc.yaml`, `templates/priorityclass.yaml`, `templates/pdb.yaml`)
- `docs/adr-002-gpu-sharing-and-scheduling.md` — เอกสาร ADR-002
- `verify_m2.sh` — สคริปต์ตรวจสอบความถูกต้องของ Module 2 (`VERIFY_MODE=static|cluster`) และ **Milestone Gate 1**

### 9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] คำนวณ VRAM sizing ด้วย `vram_calculator.py` และผ่านการทดสอบ `test_vram_calculator.py` ทุกกรณี (รวมถึงการยืนยันในหน่วย Pure Binary `GiB` บน `22.50 GiB` ECC-usable L4 ว่า `4× Time-Sliced Qwen2.5-0.5B` รองรับ `122 concurrent/rep` หรือ `488 total` บน L4 1 ใบ และ `Qwen2.5-7B-AWQ (S=4096, C=32)` ใช้ `14.72 GiB` (`5.22 GiB` weights) / `Max C=59` บน L4 1 ใบตามโปรไฟล์ `values-cloud-gpu-7b-awq.yaml`)
- [ ] Helm chart `charts/ai-inference-service/` แยก 3 Probes (`startupProbe`, `readinessProbe`, `livenessProbe`), `preStop` sleep 5s, `PriorityClass`, และแชร์โวลุ่ม `HF_HOME=/cache/huggingface` ตรงกับบทที่ 1 (`createPvc: false` สำหรับ Kind และ `createPvc: true` + `ReadWriteOnce` สำหรับ Cloud VM)
- [ ] `values-cloud-gpu.yaml` และ `values-cloud-gpu-7b-awq.yaml` ตั้งค่า `updateStrategy` (`maxSurge: 0`, `maxUnavailable: 1`) เพื่อหลีกเลี่ยง Zero-Spare-GPU RollingUpdate Deadlock, ปิด `PDB` อัตโนมัติเมื่อ `replicaCount == 1`, และตั้ง `fsGroup: 10001` อย่างปลอดภัย
- [ ] ผ่านการตรวจสอบ **Milestone Gate 1 (`verify_m1.sh` + `verify_m2.sh`)** 100%

### 9.3 วิธีรันสคริปต์ตรวจผลลัพธ์อัตโนมัติ
```bash
# จากรากโปรเจกต์ ai-infra-handbook/
bash labs/m2-k8s-gpu/verify_m2.sh
```

### 9.4 แหล่งเรียนรู้อ้างอิงประจำบทที่ 2 (Curated Verified Resources)
1. **[แหล่งหลัก]** **NVIDIA GPU Operator Official Documentation**  
   - URL: https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html  
   - ส่วนที่ควรอ่าน: *Time-Slicing GPUs in Kubernetes*, *GPU Operator with MIG*, และ *GPU Telemetry* (ใช้เวลาอ่าน ~3.5 ชั่วโมง | ฟรี)
2. **[แหล่งเสริม 1]** **Kubernetes Official Documentation (Probes, Scheduling & GPUs)**  
   - URL: https://kubernetes.io/docs/home/  
   - ส่วนที่ควรอ่าน: *Configure Liveness, Readiness and Startup Probes*, *Taints and Tolerations*, *Pod Priority and Preemption* (ใช้เวลาอ่าน ~3 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม 2]** **Helm Docs, Kubernetes `kind` Docs, Kubernetes DRA Docs & Run:ai `fake-gpu-operator`**  
   - URL: https://helm.sh/docs/ , https://kind.sigs.k8s.io/docs/ , https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/ และ https://github.com/run-ai/fake-gpu-operator (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ]** **Production Kubernetes** *(Josh Rosso et al., O'Reilly)* และ **The Ultra-Scale Playbook** *(Hugging Face, 2025 — บท GPU Memory & Compute Math)*

### Paired Free External Labs & Unseen Drills
สำหรับผู้เรียนตามเส้นทาง [24-Week Hybrid Pathway](../PATHWAY_24_WEEKS.md) (Block 2: W4–W6) แนะนำให้ฝึกโจทย์ Kubernetes และ Troubleshooting เพิ่มเติมจากแหล่งฟรีต่อไปนี้:
- **Linux Foundation LFS158:** https://training.linuxfoundation.org/training/introduction-to-kubernetes/ — ปูพื้นฐาน Kubernetes Control Plane, Pods, Services และ ConfigMaps
- **Killercoda:** https://killercoda.com/ — ฝึกโจทย์ **CKA & CKNE scenarios** (Probes, Scheduling, Helm, Troubleshooting) บนคลัสเตอร์จำลองจริงในเบราว์เซอร์
- **Kubernetes the Hard Way:** https://github.com/kelseyhightower/kubernetes-the-hard-way — ทำความเข้าใจกลไกภายในของ K8s Control Plane, TLS Certificates, etcd และ Worker Node Networking
- **SadServers:** https://sadservers.com/ — ฝึกโจทย์ระดับ **Medium (5 scenarios)** เพื่อรับมือเหตุขัดข้องด้าน Service/Networking บน Linux & Container Hosts

---

> **ส่วนที่ 3 — Module 3: Model Serving & `vLLM` Optimization** ([`chapters/03-vllm-serving-optimization.md`](../chapters/03-vllm-serving-optimization.md))

# บทที่ 3: การเพิ่มประสิทธิภาพเอ็นจินเสิร์ฟโมเดลด้วย `vLLM` (Model Serving & `vLLM` Optimization)

> **Milestone M3 (สัปดาห์ที่ 5–6):** เปลี่ยนจากการรันโมเดลแบบพื้นฐานที่กินหน่วยความจำสูงและรองรับผู้ใช้พร้อมกันได้น้อย ไปสู่การปรับจูน **`vLLM` V1 Engine** เชิงลึก (PagedAttention, Continuous Batching, Unified Chunked Prefill, Automatic Prefix Caching, และ Quantization AWQ/FP8) พร้อมวิเคราะห์ **เศรษฐศาสตร์ต่อหน่วย (Unit Economics: Cost per 1M Tokens)** และจุดคุ้มทุนระหว่างการเช่า Cloud GPU กับการเรียก Managed API

---

## สารบัญ (Table of Contents)

1. [Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives)
2. [Architecture Overview](#2-architecture-overview)
3. [Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math)
4. [Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution)
5. [Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills)
6. [Optimization Exercise](#6-optimization-exercise)
7. [Architecture Decision Record (ADR) & Cost/Handoff Documentation](#7-architecture-decision-record-adr--costhandoff-documentation)
8. [Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-2)
9. [ตรวจสอบความสำเร็จของบทที่ 3 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-3-verification-command)

---

## 1. Executive Summary & Learning Objectives

ในบทที่ 2 เราได้สร้าง Helm Chart (`charts/ai-inference-service/`) ที่ผูก `HF_HOME=/cache/huggingface` เข้ากับ PersistentVolumeClaim (`hf-model-cache-pvc`) และตั้งค่า Startup Probe เพื่อรองรับเวลาโหลดน้ำหนักโมเดลเข้าสู่ VRAM เรียบร้อยแล้ว อย่างไรก็ตาม การนำโมเดลระดับ `Qwen/Qwen2.5-7B-Instruct` ขึ้นเสิร์ฟด้วยค่าพารามิเตอร์แบบไม่เข้าใจกลไกภายในของ `vLLM` มักนำไปสู่ปัญหาคอขวด 3 ประการในระบบ Production จริง:

1. **KV-Cache Exhaustion & Preemption Thrashing:** เมื่อโหลดโมเดลในความละเอียด `bfloat16` (ใช้ VRAM `14.19 GiB` / `15.24 GB` บนการ์ด NVIDIA L4 ที่มี ECC-Usable VRAM `22.50 GiB` จาก `24.00 GiB` Raw Hardware) พื้นที่ว่างสำหรับเก็บ KV-Cache จะเหลือเพียง `3.135 GiB` (`58,700 tokens` ที่ `--gpu-memory-utilization 0.85`) เมื่อมีผู้ใช้ส่งคำขอพร้อมกัน (Concurrency = 32 โดยไม่เปิด APC ต้องใช้ `77,824 tokens`) พื้นที่ KV-Cache จะล้นทันที (`vllm:kv_cache_usage_perc` พุ่งแตะ `1.0`) ทำให้เอ็นจินต้องสั่งยกเลิกและคำนวณซ้ำ (Recompute Preemption) ส่งผลให้หางเวลาแฝง (p99 Latency) พุ่งทะลุ SLA
2. **Prefill-Decode Interference (Head-of-Line Blocking):** คำขอที่มี Prompt ยาว (เช่น RAG Context 4,096 โทเคน) จะแย่งหน่วยประมวลผล Compute ของ GPU ในช่วง Prefill จนทำให้คำขออื่นๆ ที่กำลังสร้างคำตอบทีละโทเคน (Decode phase) เกิดอาการกระตุก (Inter-Token Latency หรือ ITL พุ่งสูง)
3. **ความเข้าใจคลาดเคลื่อนเรื่อง `--max-model-len` vs ขนาด KV-Cache Pool:** วิศวกรจำนวนมากเข้าใจผิดว่าการลดค่า `--max-model-len` จาก `32768` ลงเหลือ `4096` จะทำให้มีพื้นที่ VRAM สำหรับ KV-Cache เพิ่มขึ้น ทั้งที่ในความเป็นจริง ขนาดของ KV-Cache Pool ถูกกำหนดตายตัวตั้งแต่ตอนบูตด้วยค่า `--gpu-memory-utilization` และขนาดของ Model Weights (ซึ่งลดลงได้ด้วย Quantization เช่น AWQ/FP8) ส่วน `--max-model-len` มีหน้าที่ให้ผ่านการตรวจสอบตอนเริ่มต้น (Startup Validation) และป้องกันไม่ให้คำขอเดียวที่ยาวผิดปกติผูกขาดบล็อกทั้งหมดใน Pool

### วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)

เมื่อจบบทเรียนนี้ คุณจะสามารถ:
- อธิบายสถาปัตยกรรมภายในของ **`vLLM` V1 Engine** (การแยกโปรเซส API Server, EngineCore, และ GPU Worker) รวมถึงพฤติกรรมค่าเริ่มต้นของ V1 ที่เปิดใช้ **Automatic Prefix Caching (APC)** และ **Unified Chunked Prefill** มาให้ตั้งแต่ต้น
- คำนวณขนาดบล็อกของ **PagedAttention** และพิสูจน์เชิงตัวเลขว่าทำไมการใช้ **Quantization (AWQ 4-bit / FP8)** ร่วมกับการขยับ `--gpu-memory-utilization` จาก `0.85` เป็น `0.92` จึงขยายความจุ KV-Cache Pool ได้มากกว่า **3 เท่า**
- ปรับจูนความสมดุลระหว่าง **TTFT (Time-To-First-Token)** และ **ITL (Inter-Token Latency)** ด้วยพารามิเตอร์ `--max-num-batched-tokens` และ `--max-num-seqs`
- รันชุดทดสอบโหลดมาตรฐานด้วย `vllm bench serve` (และสคริปต์จำลองในโหมด Local CPU) เพื่อวัดผลเปรียบเทียบระหว่าง **Config A (Baseline BF16)**, **Config B (APC Enabled)**, และ **Config C (AWQ + Tuned Token Budget)**
- คำนวณ **เศรษฐศาสตร์ต่อหน่วย (Unit Economics: Cost per 1M Tokens)** และหาจุดคุ้มทุน (**Break-even Utilization %**) เพื่อตัดสินใจทางสถาปัตยกรรมว่าเมื่อใดควรโฮสต์ `vLLM` เองบน Kubernetes และเมื่อใดควรใช้ Managed API

---

## 2. Architecture Overview

### 2.1 สถาปัตยกรรมภายในของ `vLLM` V1 Engine (Multiprocessing & Unified Scheduler)

ใน `vLLM` สถาปัตยกรรม V1 (มาตรฐานตั้งแต่รุ่น `v0.8+`) ได้รื้อโครงสร้างเดิมของ V0 ออกทั้งหมด เพื่อแก้ปัญหาคอขวดของ Python Global Interpreter Lock (GIL) โดยแยกการทำงานออกเป็น 3 โปรเซสหลักที่สื่อสารกันผ่าน ZeroMQ (IPC) และใช้ **Unified Scheduler** ที่มองทุกคำขอเป็นเพียง "ลำดับของโทเคนที่ต้องประมวลผลในรอบนี้ (Token Budget)" โดยไม่แยกเฟส Prefill และ Decode ออกจากกันอย่างแข็งทื่ออีกต่อไป

```mermaid
flowchart TB
    subgraph ClientLayer["Client & Gateway Layer"]
        Client["OpenAI-Compatible Client / vllm bench serve"]
    end

    subgraph vLLMPod["Kubernetes Pod: vllm-primary (Service Port: 8000)"]
        subgraph APIServerProc["Process 1: Async API Server (FastAPI / Uvicorn)"]
            HTTP["HTTP /v1/chat/completions & /metrics"]
            Tokenizer["Async Tokenizer & Detokenizer Pool"]
        end

        subgraph EngineCoreProc["Process 2: EngineCore (CPU Isolated Loop)"]
            UniSched["Unified V1 Scheduler\n(Token Budget = max_num_batched_tokens)"]
            BlockMgr["PagedAttention Block Manager\n+ SHA-256 Prefix Hash Table (APC)"]
            WaitQ["Waiting Queue\n(vllm:num_requests_waiting)"]
            RunQ["Running Batch\n(vllm:num_requests_running)"]
        end

        subgraph GPUWorkerProc["Process 3: GPU Worker (CUDA Execution & VRAM)"]
            ModelRunner["CUDAGraph Model Runner\n(BF16 / AWQ-Marlin / FP8 Kernels)"]
            VRAMWeights["Model Weights VRAM\n(BF16: 14.19 GiB vs AWQ: 5.22 GiB)"]
            VRAMKVCache["Pre-allocated KV-Cache Block Pool\n(vllm:kv_cache_usage_perc)"]
        end

        subgraph StorageVol["Persistent Volume (hf-model-cache-pvc)"]
            HFCache["HF_HOME=/cache/huggingface\n(Pre-downloaded Safetensors)"]
        end
    end

    Client -->|"POST /v1/chat/completions (SSE)"| HTTP
    HTTP --> Tokenizer
    Tokenizer <-->|"ZeroMQ IPC (Token IDs)"| UniSched
    UniSched --> WaitQ
    WaitQ -->|"Allocate Blocks"| BlockMgr
    BlockMgr --> RunQ
    RunQ -->|"Schedule Batch Metadata"| ModelRunner
    HFCache -.->|"Startup Load"| VRAMWeights
    ModelRunner --> VRAMWeights
    ModelRunner <-->|"Read/Write 16-Token Blocks"| VRAMKVCache
```

### 2.2 การเชื่อมต่อไร้รอยต่อจาก Helm Chart ในบทที่ 2 สู่การเสิร์ฟจริงในบทที่ 3

เพื่อให้การตั้งค่าในบทที่ 3 ต่อยอดจาก `labs/m2-k8s-gpu/charts/ai-inference-service/` ได้โดยตรง เราสามารถสรุปจุดเชื่อมต่อสำคัญระหว่างไฟล์ `values.yaml` ของบทที่ 2 กับพารามิเตอร์ของ `vLLM` ในบทที่ 3 ได้ดังนี้:

| องค์ประกอบใน Helm Chart (`values.yaml` บทที่ 2) | ค่ามาตรฐาน (SSOT) | บทบาทในการปรับจูน `vLLM` (บทที่ 3) |
| :--- | :--- | :--- |
| `service.name` & `service.port` | `vllm-primary-svc` พอร์ต `8000` | ชื่อ Kubernetes Service และพอร์ตมาตรฐานที่ `vllm serve` เปิดให้บริการ `/v1/chat/completions` (`http://vllm-primary-svc.ai-platform.svc.cluster.local:8000/v1`) และ `/metrics` |
| `modelCache.mountPath` & `modelCache.pvcName` | `/cache/huggingface` (`hf-model-cache-pvc`) | ผูกเข้ากับตัวแปร `HF_HOME` เพื่อเก็บไฟล์โมเดล `Qwen/Qwen2.5-7B-Instruct` และ `Qwen/Qwen2.5-7B-Instruct-AWQ` โดยไม่ต้องดาวน์โหลดใหม่เมื่อรีสตาร์ท Pod |
| `probes.startup` | `failureThreshold: 36`, `periodSeconds: 5` (180s) | ป้องกัน `kubelet` สั่งฆ่า Pod ระหว่างที่ `vLLM` กำลังโหลด Safetensors, รัน `profile_run` เพื่อวัดขนาด KV-Cache, และคอมไพล์ `CUDAGraph` |
| `model.*` & `vllmArgs` (ใน `values-cloud-gpu-7b-awq.yaml`) | อาร์กิวเมนต์ส่งเข้าคอนเทนเนอร์ `vLLM` | จุดที่เราจะปรับจูน `model.id`, `model.gpuMemoryUtilization`, `model.maxModelLen`, และแฟล็กเสริมใน `vllmArgs` (`--quantization=awq_marlin`, `--enable-prefix-caching`, `--max-num-batched-tokens=2048`) |

---

## 3. Core Theory & Deep-Dive Engineering Math

### 3.1 PagedAttention และการกำจัด Memory Fragmentation

ในระบบเสิร์ฟโมเดลยุคแรก (เช่น HuggingFace Text Generation Inference รุ่นดั้งเดิม หรือ PyTorch มาตรฐาน) เมื่อคำขอเข้ามาพร้อมค่า `max_model_len = 8192` ระบบจะต้องจองพื้นที่หน่วยความจำใน VRAM แบบต่อเนื่องกัน (Contiguous Memory Tensor) ขนาด $8,192$ โทเคนล่วงหน้าทันที แม้ว่าผู้ใช้จะถามคำถามสั้นๆ เพียง $100$ โทเคนและได้คำตอบ $200$ โทเคนก็ตาม

สิ่งนี้ทำให้เกิดปัญหาความสูญเสียหน่วยความจำ 2 รูปแบบ:
1. **Internal Fragmentation:** พื้นที่อีก $8,192 - 300 = 7,892$ โทเคนที่จองไว้ถูกปล่อยว่างโดยที่คำขออื่นไม่สามารถเข้ามาใช้ร่วมได้
2. **External Fragmentation:** เมื่อมีคำขอเข้า-ออกด้วยขนาดต่างกัน พื้นที่ว่างใน VRAM จะถูกซอยย่อยจนไม่สามารถจอง Tensor ก้อนใหญ่แบบต่อเนื่องได้ แม้จะมี VRAM รวมกันเพียงพอก็ตาม (ทำให้สูญเสียพื้นที่ VRAM ไปถึง 60%–80%)

**PagedAttention** ใน `vLLM` นำแนวคิด **Virtual Memory & Paging** ของระบบปฏิบัติการ (OS) มาใช้กับ KV-Cache:
- แบ่งพื้นที่ KV-Cache Pool ทั้งหมดออกเป็น **Physical KV Blocks** ขนาดคงที่ โดยค่าเริ่มต้นคือ **$B = 16$ โทเคนต่อบล็อก**
- เมื่อคำขอเข้ามา `EngineCore` จะจัดสรรบล็อกให้ **เฉพาะเท่าจำนวนโทเคนที่มีอยู่จริง** และเมื่อสร้างโทเคนใหม่จนเต็มบล็อกที่ 16 จึงค่อยขอจัดสรรบล็อกถัดไปจาก Free Block List โดยที่บล็อกเหล่านั้นไม่จำเป็นต้องเรียงติดกันใน Physical VRAM
- **ผลลัพธ์ทางคณิตศาสตร์:** ความสูญเสียแบบ Internal Fragmentation จะเกิดขึ้นเฉพาะในบล็อกสุดท้ายของแต่ละคำขอเท่านั้น ซึ่งมีค่าไม่เกิน $B - 1 = 15$ โทเคนต่อคำขอ (น้อยกว่า 4% ของหน่วยความจำทั้งหมด)

```mermaid
flowchart LR
    subgraph LogicalView["Logical Token Sequence (Request A: Shared System Prompt + User Query)"]
        L0["Logical Block 0\nTokens 0..15 (System)"]
        L1["Logical Block 1\nTokens 16..31 (System)"]
        L2["Logical Block 2\nTokens 32..40 (User + Gen)"]
    end

    subgraph BlockTable["Page Table & Prefix Hash Cache"]
        PT0["Hash(B0) -> Physical Block #42 (Ref=2)"]
        PT1["Hash(B0+B1) -> Physical Block #07 (Ref=2)"]
        PT2["Unsealed -> Physical Block #91 (Ref=1)"]
    end

    subgraph PhysicalVRAM["Physical GPU VRAM (Non-Contiguous KV-Cache Block Pool)"]
        P07["Physical Block #07\n(Shared Prefix)"]
        P12["Physical Block #12\n(Free)"]
        P42["Physical Block #42\n(Shared Prefix)"]
        P91["Physical Block #91\n(Req A Decode)"]
    end

    L0 --> PT0 --> P42
    L1 --> PT1 --> P07
    L2 --> PT2 --> P91
```

### 3.2 พฤติกรรมเริ่มต้นของ `vLLM` V1 Engine (V1 Default Behaviors & Preemption)

การทำความเข้าใจความแตกต่างระหว่าง `vLLM` V0 และ **V1 Engine** เป็นหัวใจสำคัญในการปรับจูนและตอบคำถามสัมภาษณ์ระดับ Production:

1. **Automatic Prefix Caching (APC) เปิดเป็นค่าเริ่มต้น (`--enable-prefix-caching` is ON by default):**
   - ใน V1 ทุกๆ บล็อกที่เต็ม 16 โทเคนจะถูกคำนวณค่าแฮชแบบลูกโซ่:
     $$\text{BlockHash}_i = \text{SHA256}(\text{BlockHash}_{i-1} \parallel \text{TokenIDs}_{16i \dots 16i+15})$$
   - หากคำขอใหม่มี System Prompt หรือเอกสาร RAG ตอนต้นตรงกับบล็อกที่มีอยู่ใน VRAM แล้ว (แม้จะมี Reference Count เป็น 0 แต่ยังไม่ถูก Evict ออกตามนโยบาย LRU) `vLLM` จะชี้ Page Table ไปยัง Physical Block เดิมทันทีโดยไม่ต้องคำนวณ Prefill ซ้ำ!
   - **ข้อควรระวังในการทำ Benchmark:** หากต้องการวัดประสิทธิภาพ Baseline แบบไม่มี Prefix Cache บน `vLLM` V1 คุณ **ต้อง** ส่งแฟล็ก `--no-enable-prefix-caching` อย่างชัดเจน มิฉะนั้นการรันซ้ำจะมี APC ทำงานอยู่เบื้องหลังเสมอ
   - **การวัดผล Prometheus Metrics (V1):** ใน V1 อัตราการเกิด Cache Hit จะไม่ใช้เกจสำเร็จรูป แต่ต้องคำนวณจากอัตราส่วนของ Counter สองตัวที่มีหน่วยเป็น **จำนวนโทเคน (Tokens)**:
     $$\text{Prefix Cache Hit Rate} = \frac{\Delta \texttt{vllm:prefix\_cache\_hits\_total}}{\Delta \texttt{vllm:prefix\_cache\_queries\_total}}$$

2. **Unified Chunked Prefill เปิดเป็นค่าเริ่มต้น:**
   - แทนที่จะประมวลผล Prompt ยาว 4,096 โทเคนรวดเดียวจนบล็อกคำขออื่น `vLLM` V1 จะหั่น (Chunk) Prompt ยาวออกเป็นส่วนย่อยตามงบประมาณโทเคน (`--max-num-batched-tokens`) แล้วนำโทเคนช่วง Decode ของคำขออื่นๆ มารวมใน Batch เดียวกัน (Piggybacking)
   - ผลลัพธ์คือ **ITL (Inter-Token Latency)** ของผู้ใช้ที่กำลังอ่านข้อความสตรีมมิ่งจะนิ่งสนิท ไม่เกิดอาการค้างเมื่อมีคำขอใหม่ที่มี Prompt ยาวเข้ามาแทรก

3. **การยกเลิกโหมด `SWAP` และใช้ `RECOMPUTE` เป็นหลักเมื่อเกิด Preemption:**
   - ในยุค V0 เมื่อ KV-Cache เต็ม (`vllm:kv_cache_usage_perc` = `1.0`) เอ็นจินมีตัวเลือกในการย้ายบล็อก KV-Cache ออกไปยัง CPU RAM ผ่านบัส PCIe (`SWAP` mode)
   - ใน **V1 Engine** โหมด `SWAP` แบบดั้งเดิมถูกยกเลิกจากการเป็นกลไกหลักและใช้ **`RECOMPUTE`** แทน เหตุผลทางวิศวกรรมคือ: บัส PCIe Gen4 x16 มีแบนด์วิดท์จริงเพียง ~24–28 GB/s การคัดลอก KV-Cache ไป-กลับระหว่าง VRAM กับ CPU RAM สำหรับหลายคำขอพร้อมกันใช้เวลานานกว่าการโยนบล็อก KV-Cache ของคำขอลำดับท้ายสุดทิ้ง (Evict) แล้วนำ Token IDs ทั้งหมดของคำขอนั้นกลับไปคำนวณ Prefill ใหม่ด้วย FlashAttention บน Tensor Cores (ซึ่งมี Memory Bandwidth บนการ์ด 300–2,000+ GB/s) เมื่อมีพื้นที่ว่าง
   - อย่างไรก็ตาม หากเกิด Preemption ถี่เกินไป (`rate(vllm:num_preemptions_total[1m]) > 0`) ระบบจะเข้าสู่วงจรอุบาทว์ที่เรียกว่า **Preemption Thrashing** (เสียเวลา GPU คำนวณซ้ำไปมาไม่รู้จบ) ซึ่งต้องแก้ด้วยการขยาย KV-Cache Pool หรือจำกัดจำนวนคำขอที่รับเข้า

#### ตารางอ้างอิงชื่อ Prometheus Metrics มาตรฐานของ `vLLM` V1 Engine (Canonical V1 Metrics)

เพื่อให้การมอนิเตอร์ในบทที่ 3, การทำ KV-Cache-Aware Routing ในบทที่ 4 (`mock_vllm_server`), และการทำ KEDA Autoscaling ในบทที่ 5 ใช้ชื่อเมทริกซ์ตรงกัน 100% ทุกตัวอักษร ให้ยึดตารางนี้เป็นมาตรฐานกลาง:

| ชื่อ Prometheus Metric (`vLLM` V1) | ประเภท (Type) | ความหมายและการนำไปใช้งานใน Production |
| :--- | :---: | :--- |
| `vllm:kv_cache_usage_perc` | `Gauge` (`0.0`–`1.0`) | สัดส่วนบล็อก KV-Cache ที่ถูกใช้งานอยู่ (`1.0` = เต็ม 100%) ใช้เป็นสัญญาณหลักของ Endpoint Picker (EPP) และ KEDA |
| `vllm:num_requests_running` | `Gauge` | จำนวนคำขอที่กำลังประมวลผลอยู่ใน Running Batch ปัจจุบัน |
| `vllm:num_requests_waiting` | `Gauge` | จำนวนคำขอที่ติดคิวรออยู่ใน Waiting Queue (ใช้ตั้งกฎ KEDA Scale-out เมื่อเฉลี่ย `> 5` ต่อ Pod หรือรวมทั้งคลัสเตอร์ `> 10`) |
| `vllm:prefix_cache_hits_total` | `Counter` (Tokens) | จำนวนโทเคนสะสมที่พบใน Automatic Prefix Cache (APC) โดยไม่ต้องคำนวณ Prefill ซ้ำ |
| `vllm:prefix_cache_queries_total` | `Counter` (Tokens) | จำนวนโทเคนสะสมทั้งหมดที่ถูกตรวจสอบกับ Automatic Prefix Cache |
| `vllm:num_preemptions_total` | `Counter` | จำนวนครั้งสะสมที่คำขอถูกสั่ง Preempt (`RECOMPUTE`) เนื่องจากพื้นที่ KV-Cache เต็ม |
| `vllm:time_to_first_token_seconds_bucket` | `Histogram` | ฮิสโตแกรมของเวลาแฝงจนถึงโทเคนแรก (TTFT) ใช้คำนวณ `histogram_quantile(0.95, ...)` |
| `vllm:inter_token_latency_seconds_bucket` *(หรือ fallback `vllm:time_per_output_token_seconds_bucket`)* | `Histogram` | ฮิสโตแกรมเวลาแฝงระหว่างโทเคนในเฟส Decode (ITL / TPOT; `vLLM` V1 รุ่นใหม่ใช้ชื่อ `vllm:inter_token_latency_seconds_bucket` เป็นหลัก และเขียน PromQL แบบ fallback `or` เสมอในบทที่ 5) |
| `vllm:generation_tokens_total` | `Counter` (Tokens) | จำนวนโทเคนขาออก (Output Tokens) สะสมที่เอ็นจินสร้างเสร็จสมบูรณ์ |

### 3.3 คณิตศาสตร์การขยายขนาด KV-Cache Pool (Pure Binary `GiB`): ทำไม Quantization + `--gpu-memory-utilization` จึงเป็นตัวจริง (ไม่ใช่ `--max-model-len`)

ให้เราพิสูจน์ด้วยตัวเลขจริงในมาตรฐาน **Pure Binary `GiB` ($1\text{ GiB} = 1024^3 = 1,073,741,824\text{ Bytes}$)** เพื่อไม่ให้เกิดความคลาดเคลื่อนจากการนำหน่วยทศนิยม `GB` ($10^9$) มาลบกับหน่วยไบนารี `GiB` ($1024^3$) สำหรับโมเดล **`Qwen/Qwen2.5-7B-Instruct`** บนการ์ด **NVIDIA L4 GPU** ที่มีสเปกดิบ `24.00 GiB` (`24,576 MiB`) และ **ECC-Usable CUDA VRAM จริง $V_{\text{usable}} = 22.50\text{ GiB}$** (หลังหัก ECC & CUDA Driver Reserve ~`1.50 GiB`):

สถาปัตยกรรมของ `Qwen/Qwen2.5-7B-Instruct`:
- จำนวนพารามิเตอร์ ($P$): $7.62 \times 10^9$ พารามิเตอร์ (โดยมี Untied `embed_tokens` + `lm_head` ขนาด $2 \times 152,064 \times 3,584 \approx 1.09\text{B}$ พารามิเตอร์ที่คงไว้เป็น `FP16` แม้ในเวอร์ชัน AWQ)
- จำนวนเลเยอร์ ($L$): $28$ เลเยอร์
- จำนวน KV Heads ($H_{kv}$): $4$ หัว (ใช้ Grouped-Query Attention โดยที่มี Query Heads $H_q = 28$ หัว)
- มิติของแต่ละ Head ($D_h$): $128$

#### ขั้นที่ 1: คำนวณขนาด KV-Cache ต่อ 1 โทเคน
$$\text{KV}_{\text{bytes/token}} = 2 \times L \times H_{kv} \times D_h \times \text{Bytes}_{\text{dtype}}$$
เมื่อเก็บ KV-Cache ในความละเอียด `bfloat16/float16` ($2$ ไบต์):
$$\text{KV}_{\text{bytes/token}} = 2 \times 28 \times 4 \times 128 \times 2 = 57,344\text{ Bytes} = \mathbf{56\text{ KiB/token}}$$
*(สังเกตว่าด้วยสถาปัตยกรรม GQA ที่มี $H_{kv}=4$ ทำให้ `Qwen2.5-7B` ใช้ KV-Cache ต่อโทเคนเพียง $56\text{ KiB}$ หรือ $0.0547\text{ MiB/token}$ และเมื่อใช้ `--kv-cache-dtype fp8` จะลดลงอีกครึ่งหนึ่งเหลือ $28\text{ KiB/token} = 28,672\text{ Bytes/token}$)*

#### ขั้นที่ 2: เปรียบเทียบพื้นที่ KV-Cache Pool ระหว่าง Baseline (BF16) กับ Optimized (AWQ 4-bit จริง)

สมการการจัดสรรพื้นที่ KV-Cache Pool ตอนที่ `vLLM` เริ่มทำงาน (`profile_run`) ในหน่วย Pure Binary `GiB`:
$$V_{\text{KV\_Pool}} = (V_{\text{usable}} \times U_{\text{gpu}}) - V_{\text{weights}} - V_{\text{activations\_cuda\_overhead}}$$

1. **Config A & B (Baseline BF16, `--gpu-memory-utilization 0.85`):**
   - งบประมาณ VRAM ที่อนุญาตให้ `vLLM` ใช้: $22.50\text{ GiB} \times 0.85 = \mathbf{19.125\text{ GiB}}$
   - ขนาด Model Weights (BF16, $2\text{ B/param}$): $\frac{7.62 \times 10^9 \times 2}{1024^3} = \frac{15.24\text{ GB}}{1.07374} = \mathbf{14.19\text{ GiB}}$
   - พื้นที่ PyTorch/CUDA Context, Activation Peak (ตอนรัน `profile_run`), และ CUDAGraphs: $\approx \mathbf{1.80\text{ GiB}}$
   - **พื้นที่ที่เหลือสำหรับ KV-Cache Pool ($V_{\text{KV\_Pool}}$):**
     $$V_{\text{KV\_Pool, BF16}} = 19.125 - 14.19 - 1.80 = \mathbf{3.135\text{ GiB}}$$
   - **จำนวนโทเคนสูงสุดที่เก็บใน KV-Cache Pool ได้พร้อมกัน:**
     $$N_{\text{tokens, BF16}} = \frac{3.135 \times 1024^3\text{ Bytes}}{57,344\text{ Bytes/token}} \approx \mathbf{58,700\text{ tokens}}\text{ (หรือ } \mathbf{3,668\text{ บล็อก}}\text{ บล็อกละ 16 โทเคน)}$$

2. **Config C (Optimized AWQ 4-bit `Qwen/Qwen2.5-7B-Instruct-AWQ`, `--gpu-memory-utilization 0.92`):**
   - งบประมาณ VRAM ที่อนุญาตให้ `vLLM` ใช้: $22.50\text{ GiB} \times 0.92 = \mathbf{20.70\text{ GiB}}$
   - ขนาด Model Weights จริงบน Hugging Face Safetensors (Untied `embed_tokens` + `lm_head` `1.09B` เป็น `FP16` = `2.18 GB` + Transformer Blocks `6.53B` เป็น `INT4-AWQ` `0.525 B/param` = `3.43 GB` รวม `~5.60 GB`):
     $$V_{\text{weights, AWQ}} = \frac{5.60 \times 10^9}{1024^3} \approx \mathbf{5.22\text{ GiB}}$$
   - พื้นที่ PyTorch/CUDA Context, Activation Peak, และ CUDAGraphs (`profile_run`): $\approx \mathbf{1.66\text{ GiB}}$
   - **พื้นที่ที่เหลือสำหรับ KV-Cache Pool ($V_{\text{KV\_Pool}}$):**
     $$V_{\text{KV\_Pool, AWQ}} = 20.70 - 5.22 - 1.66 = \mathbf{13.82\text{ GiB}}$$
   - **จำนวนโทเคนสูงสุดที่เก็บใน KV-Cache Pool ได้พร้อมกัน:**
     $$N_{\text{tokens, AWQ}} = \frac{13.82 \times 1024^3\text{ Bytes}}{57,344\text{ Bytes/token}} \approx \mathbf{258,773\text{ tokens}}\text{ (หรือ } \mathbf{16,173\text{ บล็อก}}\text{)}$$

> [!IMPORTANT]
> **ข้อสรุปทางวิศวกรรม (Pure Binary `GiB` Audit & Hardware Alignment):**
> 1. **เหตุผลที่ Config A เกิด Preemption Thrashing แน่นอนที่ C=32:** บน ECC-Usable L4 (`22.50 GiB`) โครงแบบ BF16 (`U=0.85`) มีพื้นที่ KV Pool เพียง **`3.135 GiB` (`58,700 tokens`)** แต่ที่ Concurrency = 32 แบบปิด APC (`2,048 + 128 + 256 = 2,432 tokens/req`) ระบบต้องการพื้นที่รวม $32 \times 2,432 = \mathbf{77,824\text{ tokens}}$ ซึ่งเกินความจุ `58,700` โทเคนอย่างชัดเจน (`132.6%`) ทำให้ `vLLM` ต้องสั่ง `RECOMPUTE` Preemption ซ้ำๆ จนค้าง!
> 2. **ขยายความจุ `4.41×` ด้วยตัวเลข Safetensors จริง:** เมื่อเปลี่ยนเป็น **AWQ 4-bit** (`5.22 GiB` น้ำหนักจริงรวม Untied FP16 embeddings) ร่วมกับ `--gpu-memory-utilization 0.92` พื้นที่ KV-Cache Pool ขยายจาก **`3.135 GiB` (`58,700 tokens`)** เป็น **`13.82 GiB` (`258,773 tokens`)** — เพิ่มขึ้น **`4.41×`** (`+341%`) โดยใช้หน่วยฐานสอง `1 GiB = 1024^3 Bytes` ตลอดทั้งสมการไม่มีการผสมหน่วย `GB` กับ `GiB`
> 3. **เทียบกับ `vram_calculator.py` (บทที่ 2):** เครื่องมือคำนวณ Sizing ในบทที่ 2 ใช้ฐาน `22.50 GiB` และน้ำหนัก AWQ `5.22 GiB` ตรงกัน 100% แต่ตั้ง Runtime Overhead แบบ **Conservative Pre-deploy Margin** ที่ **`2.50 GiB`** (`1 replica`) / **`2.20 GiB`** (`multi-replica`, ตรงกับบทที่ 2) / **`0.70 GiB`** (`--enforce-eager`) เพื่อกัน OOM ก่อน Deploy จริง (ได้ `12.98 GiB` KV Headroom / `Max C=59` ที่ `S=4096`) ส่วน `1.80 GiB` / `1.66 GiB` ในหัวข้อนี้คือ Runtime Overhead หลัง `vLLM` V1 จูนผ่าน `profile_run` แล้ว
> 4. ในทางกลับกัน การปรับ `--max-model-len` จาก `8192` ลงเหลือ `4096` **ไม่ได้เพิ่มจำนวนบล็อกใน KV-Cache Pool** เพราะ `vLLM` จองพื้นที่ว่างทั้งหมดที่เหลือไปทำ Pool ตั้งแต่ตอนบูตแล้ว หน้าที่ที่แท้จริงของ `--max-model-len 4096` คือ:
>    - ช่วยให้ผ่านการตรวจสอบตอนเริ่มต้น (Startup Check) ในกรณีที่ KV-Cache Pool มีขนาดเล็กกว่าความยาว Context สูงสุดตามทฤษฎีของโมเดล (เช่น 32,768 หรือ 131,072 โทเคน)
>    - ทำหน้าที่เป็น Admission Guardrail ป้องกันไม่ให้คำขอเดียวที่ส่ง Prompt ยาว 32,768 โทเคนเข้ามาแย่งบล็อกใน Pool ไปคนเดียวเกินครึ่ง

### 3.4 คณิตศาสตร์เศรษฐศาสตร์ต่อหน่วย (Unit Economics: 1× L4 vs 2× L4 HA, Platform TCO & 2026 Market Nuance)

ในฐานะวิศวกร AI Infrastructure คุณต้องสามารถแปลงตัวเลข Throughput (Tokens/sec) จากการทำ Benchmark ให้เป็นต้นทุนทางการเงิน (USD per 1 Million Tokens) พร้อมคำนึงถึง **High Availability (2× L4 Warm-Standby)**, **Platform TCO**, และราคาตลาด Serverless ปี 2026 เพื่อตอบคำถามผู้บริหารได้อย่างสมจริง

#### สูตรคำนวณต้นทุนต่อ 1 ล้านโทเคน (Effective Cost per 1M Tokens)

กำหนดให้:
- $C_{\text{hour}}$ = ต้นทุนค่าเช่าเครื่อง GPU Server ต่อชั่วโมง:
  - **1× Cloud L4 GPU VM:** $C_{\text{hour, 1x}} = \$0.85/\text{hour}$ (ไม่มี HA — หากเครื่องล่มระบบหยุดทันที)
  - **2× Cloud L4 Warm-Standby HA (Primary + Secondary):** $C_{\text{hour, HA}} = \$1.70/\text{hour}$ (รองรับ SLA Availability `>= 99.9%` ตามแบบสถาปัตยกรรม Capstone บทที่ 6)
- $T_{\text{peak}}$ = อัตราการผลิตโทเคนที่ผ่านเกณฑ์ SLA (**Effective/Blended Throughput** ในหน่วย $\text{tokens/sec}$):
  - **Config A (BF16, No APC @ C=16):** $T_{\text{peak, A}} = 225\text{ tok/s}$ (ติดเพดานแบนด์วิดท์ L4 `300 GB/s` และไม่ผ่านเกณฑ์ `ITL < 30 ms`)
  - **Config B (BF16 + APC @ C=32):** $T_{\text{peak, B}} = 475\text{ tok/s}$ (ยังคงไม่ผ่านเกณฑ์ `ITL < 30 ms` เพราะ `15.24 GB / 300 GB/s = 50.8 ms` floor)
  - **Config D (FP8 + FP8 KV @ C=32):** $T_{\text{peak, D}} = 1,040\text{ tok/s}$ (ผ่าน SLA `ITL 29.2 ms`)
  - **Config C (AWQ + APC + Tune @ C=32):** $T_{\text{peak, C}} = \mathbf{1,450\text{ eff tok/s}}$ (ประกอบด้วย `~1,320 tok/s` decode output + `~130 tok/s` uncached suffix prefill อยู่ภายใต้เพดาน L4 `300 GB/s` Cascade-KV Roof ที่ `1,551 tok/s` และผ่าน SLA `TTFT 640 ms` / `ITL 23.8 ms`)
- $u$ = อัตราการใช้งานจริงเฉลี่ยตลอด 24 ชั่วโมง (Average Fleet Utilization Ratio, โดยที่ $0 < u \le 1.0$)

จำนวนโทเคนที่ระบบผลิตได้จริงใน 1 ชั่วโมง ($3,600$ วินาที) ที่ระดับการใช้งาน $u$ คือ:
$$\text{Tokens}_{\text{hour}}(u) = T_{\text{peak}} \times 3,600 \times u$$

ดังนั้น **ต้นทุนต่อ 1 ล้านโทเคน ($\text{Cost}_{1\text{M}}$)** คือ:
$$\text{Cost}_{1\text{M}}(u) = \frac{C_{\text{hour}}}{\left(\frac{T_{\text{peak}} \times 3,600 \times u}{1,000,000}\right)} = \frac{C_{\text{hour}} \times 1,000,000}{T_{\text{peak}} \times 3,600 \times u} = \frac{277.78 \times C_{\text{hour}}}{T_{\text{peak}} \times u}$$

#### การคำนวณจุดคุ้มทุน (Break-even Utilization %) เทียบกับ Enterprise Managed API ($P_{\text{API}} = \$0.60 / 1\text{M tokens}$)

$$u_{\text{break-even}} = \frac{C_{\text{hour}} \times 1,000,000}{T_{\text{peak}} \times 3,600 \times P_{\text{API}}}$$

- **Config A (BF16 No-APC @ 225 tok/s, 1× L4):**
  $$u_{\text{break-even, A}} = \frac{0.85 \times 1,000,000}{225 \times 3,600 \times 0.60} = \mathbf{174.9\%}\text{ (ไม่มีวันคุ้มทุนบน 1× L4!)}$$
- **Config B (BF16 + APC @ 475 tok/s, 1× L4):**
  $$u_{\text{break-even, B}} = \frac{0.85 \times 1,000,000}{475 \times 3,600 \times 0.60} = \mathbf{82.8\%}$$
- **Config C (AWQ + APC @ 1,450 eff tok/s, 1× L4 @ `\$0.85/hr`):**
  $$u_{\text{break-even, C (1x)}} = \frac{0.85 \times 1,000,000}{1,450 \times 3,600 \times 0.60} = \frac{850,000}{3,132,000} = 0.2714 \approx \mathbf{27.1\%}$$
  ที่ระดับ $u = 50\%$: $\text{Cost}_{1\text{M}}(0.50) = \$0.3257 \approx \mathbf{\$0.33 / 1\text{M}}$ ซึ่งประหยัดกว่า API `\$0.60` เท่ากับ $\frac{0.60 - 0.3257}{0.60} = \mathbf{45.7\%}$
- **Config C (AWQ + APC @ 1,450 eff tok/s, 2× L4 Warm-Standby HA @ `\$1.70/hr`):**
  $$u_{\text{break-even, C (2x HA)}} = \frac{1.70 \times 1,000,000}{1,450 \times 3,600 \times 0.60} = 0.5428 \approx \mathbf{54.3\%}$$
  *(สำหรับระบบ Production ที่ต้องมีเครื่องสำรอง HA ต้นทุนที่ $u = 50\%$ จะอยู่ที่ `\$0.65/1M` ซึ่งยังสูงกว่า API เล็กน้อย และจะเริ่มประหยัดจริงเมื่อทราฟฟิกเฉลี่ยเกิน `54.3%` เช่น ที่ $u = 80\%$ ต้นทุนลดเหลือ `\$0.407 ≈ \$0.41/1M` ประหยัด **`32.2%`**)*

#### ตารางเปรียบเทียบเศรษฐศาสตร์ต่อหน่วย (1× L4 vs 2× L4 Warm-Standby HA)

| ระดับ Utilization เฉลี่ย ($u$) | 1× L4 Config C (`\$0.85/hr`) | 2× L4 HA Config C (`\$1.70/hr`) | Managed API ($P_{\text{API}} = \$0.60 / 1\text{M}$) | คำแนะนำทางสถาปัตยกรรม (เทียบ `\$0.60/1M`) |
| :---: | :---: | :---: | :---: | :--- |
| **10%** (ทราฟฟิกเบาบาง) | $\$1.63 / 1\text{M}$ | $\$3.26 / 1\text{M}$ | **$\$0.60 / 1\text{M}$** | ใช้ Managed API หรือ Scale-to-Zero ด้วย KEDA |
| **27.1%** (1× L4 Break-even) | **$\$0.60 / 1\text{M}$** | $\$1.20 / 1\text{M}$ | **$\$0.60 / 1\text{M}$** | จุดคุ้มทุนของ 1× L4 (ยังไม่มี HA) |
| **50%** (ทราฟฟิกปกติ) | **$\$0.33 / 1\text{M}$** *(`\$0.326`)* | $\$0.65 / 1\text{M}$ | $\$0.60 / 1\text{M}$ | 1× L4 ประหยัด **`45.7%`**; 2× HA แพงกว่า API `8.6%` |
| **54.3%** (2× HA Break-even) | $\$0.30 / 1\text{M}$ | **$\$0.60 / 1\text{M}$** | **$\$0.60 / 1\text{M}$** | จุดคุ้มทุนของ **2× L4 Warm-Standby HA** |
| **80%** (ทราฟฟิกหนาแน่น) | **$\$0.20 / 1\text{M}$** *(`\$0.204`)* | **$\$0.41 / 1\text{M}$** *(`\$0.407`)* | $\$0.60 / 1\text{M}$ | 1× L4 ประหยัด **`66.1%`**; 2× L4 HA ประหยัด **`32.2%`** |
| **100%** (Batch Processing) | **$\$0.16 / 1\text{M}$** *(`\$0.163`)* | **$\$0.33 / 1\text{M}$** *(`\$0.326`)* | $\$0.60 / 1\text{M}$ | 1× L4 ประหยัด **`72.9%`**; 2× L4 HA ประหยัด **`45.7%`** |

> [!NOTE]
> **ข้อพิจารณา FinOps ระดับ Staff Engineer (Platform TCO & ราคา Serverless 7B ปี 2026):**
> 1. **Platform TCO (`+15–25%`):** ตัวเลขข้างต้นคิดเฉพาะค่าเช่า GPU Instance ดิบ ในองค์กรจริงต้องบวกค่า Kubernetes Control Plane, โหนด Monitoring/Gateway, Storage PVC และ Network Egress อีกประมาณ **`+15–25%`** (ขยับ Break-even ของ 1× L4 เป็น `~31–34%` และ 2× L4 HA เป็น `~62–68%`)
> 2. **2026 Serverless Open-Weight 7B Pricing (`\$0.05–\$0.20 / 1M tokens`):** ตลาด Serverless API สำหรับโมเดลขนาด 7B–8B ในปี 2026 มีราคาถูกมาก (`\$0.05–\$0.20/1M`) เพราะผู้ให้บริการทำ Multi-tenant Batching บนคลัสเตอร์ H100/B200 ดังนั้นหากวัดเฉพาะต้นทุนดิบ การเช่า 1–2× L4 เองจะแข่งราคากับ Serverless 7B ได้ยาก — เหตุผลหลักที่องค์กรการเงิน/สุขภาพยังต้องโฮสต์ `vLLM` เองคือ **PDPA / Data Sovereignty**, **Deterministic Tail Latency (ไม่ติด Rate Limit / Noisy Neighbor ของผู้ให้บริการ)**, **Private Fine-tuned LoRA/Weights**, และ **Predictable Capacity** เมื่อทราฟฟิกคงที่เกินจุดคุ้มทุน HA (`> 54.3%`)!

---

### 3.5 สถาปัตยกรรม Inference ยุค 2026: Native FP8, Disaggregated PD, Multi-GPU TP/MoE & Agentic Serving
เมื่อก้าวข้ามระดับ Single-GPU 7B ไปสู่ระบบ Production ขนาดใหญ่ตามแนวทางใน *AI Systems Performance Engineering* (Chris Fregly) และ *How to Scale Your Model* (Google DeepMind) มี 4 แนวคิดที่วิศวกร AI Platform ต้องเชี่ยวชาญ:
1. **Native FP8 (Weights + KV-Cache) บน Ada Lovelace / Hopper:** การ์ด NVIDIA L4 และ RTX 4050 (Ada Lovelace) มี FP8 Tensor Cores ในตัว การรัน `--quantization fp8 --kv-cache-dtype fp8` ลดขนาด KV-Cache ต่อโทเคนลงอีก **50%** (จาก `56 KiB` เหลือ `28 KiB/token` สำหรับ Qwen2.5-7B) และช่วยรักษาความแม่นยำภาษาไทยและ JSON ได้ดีกว่า INT4 เมื่อเทียบกับ BF16
2. **Disaggregated Prefill–Decode (PD) (`llm-d`, NVIDIA Dynamo, LMCache):** ในเวิร์กโหลดที่มี Prompt ยาว (8k–64k tokens) การประมวลผล Prefill จะกิน Compute นานและดึง **ITL** ของผู้ใช้อื่นที่กำลัง Decode อยู่ใน Batch เดียวกันให้กระตุก (**Prefill Interference**) วิธีแก้ระดับ Scale ใหญ่คือแยกพูลของพอด **Prefill Workers** ออกจาก **Decode Workers** แล้วส่งต่อ KV-Cache ผ่าน RDMA/NIXL หรือ LMCache
3. **Multi-GPU Tensor Parallelism (TP) & Mixture-of-Experts (MoE):** สำหรับโมเดล 70B+ หรือ MoE (เช่น DeepSeek / Qwen-MoE) ที่เกิน 1 การ์ด เราแบ่งเลเยอร์ตามแนวกว้างด้วย `--tensor-parallel-size N` (ต้องการ NVLink เพราะทุก Decode step ต้องทำ `AllReduce`) หรือแยก Expert Parallelism (EP) เมื่อมีโหนดหลายเครื่อง
4. **Agentic / Reasoning Serving & Quantization Eval Gate:** โมเดลยุค Reasoning / Tool-Calling สร้าง Output ยาวกว่าปกติ 5–10 เท่า ทำให้ Decode Memory Bandwidth และ KV-Cache Capacity กลายเป็นคอขวดหลัก และการเปลี่ยน Quantization ทุกครั้งต้องผ่าน **Eval Gate** ([`eval_thai_quality.py`](../labs/m3-vllm/eval_thai_quality.py)) ตามแนวทาง *AI Engineering* (Chip Huyen) เพื่อยืนยันว่าภาษาไทยและ Structured JSON ไม่เพี้ยน

---

## 4. Hands-on Lab (Dual-Path Execution)

แล็บในบทที่ 3 ออกแบบให้ทำงานเชื่อมต่อกับโครงสร้างแคช `HF_HOME=/cache/huggingface` (บนโฮสต์คือ `/tmp/ai-infra-hf-cache`) และพอร์ต `8000` ของ `vllm-primary-svc` ที่วางรากฐานไว้ในบทที่ 1 และ 2 โดยโค้ดทั้งหมดของแล็บนี้อยู่ในโฟลเดอร์ `labs/m3-vllm/`

### 4.1 โครงสร้างไฟล์ใน `labs/m3-vllm/`

```text
labs/m3-vllm/
├── start_vllm_baseline.sh                  # สคริปต์รัน vLLM โหมด Baseline (--local-cpu / --cloud-gpu)
├── start_vllm_optimized.sh                 # สคริปต์รัน vLLM โหมด Optimized (AWQ + APC + Token Budget)
├── run_benchmark_suite.sh                  # สคริปต์รัน vllm bench serve / Simulation & Unit Economics
├── optimization-report-template.md         # แบบฟอร์มว่างสำหรับผู้เรียนกรอกผล (DoD #3)
├── examples/optimization-report-sample.md  # ตัวอย่างรายงานที่กรอกและคำนวณครบแล้ว (ใช้อ้างอิง)
└── verify_m3.sh                            # สคริปต์ตรวจวัดผลอัตโนมัติประจำบทที่ 3
```

---

### Path A: No-GPU Local Path (\$0 — รันบนเครื่อง Local 16GB RAM)

> [!CAUTION]
> **กฎความปลอดภัยของหน่วยความจำ (16GB RAM Protection Rule):**
> บนเครื่อง Local ที่ไม่มีการ์ดจอ (No-GPU Path) เราจะรัน `vLLM` จริงด้วยโหมด CPU **ไม่เกิน 1 Pod** โดยใช้โมเดลขนาดเล็ก `Qwen/Qwen2.5-0.5B-Instruct` และตั้งค่าตัวแปรสภาพแวดล้อม `VLLM_CPU_KVCACHE_SPACE=1` (จำกัดขนาด KV-Cache บน CPU RAM ไว้ที่ 1 GB) เพื่อป้องกันไม่ให้เครื่องเกิดอาการค้าง (OOM Freeze)

#### ขั้นตอนที่ 1: ตรวจสอบสคริปต์และรัน `vLLM` โหมด Baseline บน Local CPU (`--no-enable-prefix-caching`)

เปิดเทอร์มินัลในรากโปรเจกต์ `ai-infra-handbook/` แล้วรันคำสั่งต่อไปนี้เพื่อดูการทำงานของสคริปต์ `start_vllm_baseline.sh` ในโหมด `--local-cpu`:

```bash
bash labs/m3-vllm/start_vllm_baseline.sh --local-cpu --dry-run
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
[M3-BASELINE] Mode: local-cpu
[M3-BASELINE] HF_HOME=/tmp/ai-infra-hf-cache (Host cache: /tmp/ai-infra-hf-cache)
[M3-BASELINE] VLLM_CPU_KVCACHE_SPACE=1
[M3-BASELINE] Command: vllm serve Qwen/Qwen2.5-0.5B-Instruct --host 0.0.0.0 --port 8000 --dtype bfloat16 --max-model-len 2048 --no-enable-prefix-caching
```

หากคุณติดตั้ง `vllm` (CPU build) หรือรันผ่าน Docker container บนเครื่อง Local คุณสามารถตัด `--dry-run` ออกเพื่อสตาร์ทเซิร์ฟเวอร์จริงบนพอร์ต `8000` ได้ทันที

#### ขั้นตอนที่ 2: ทดสอบการเปิดใช้ Automatic Prefix Caching (APC) และ Chunked Prefill ในโหมด Optimized

รันคำสั่งตรวจสอบพารามิเตอร์ของ `start_vllm_optimized.sh` ในโหมด `--local-cpu`:

```bash
bash labs/m3-vllm/start_vllm_optimized.sh --local-cpu --dry-run
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
[M3-OPTIMIZED] Mode: local-cpu
[M3-OPTIMIZED] HF_HOME=/tmp/ai-infra-hf-cache (Host cache: /tmp/ai-infra-hf-cache)
[M3-OPTIMIZED] VLLM_CPU_KVCACHE_SPACE=1
[M3-OPTIMIZED] Command: vllm serve Qwen/Qwen2.5-0.5B-Instruct --host 0.0.0.0 --port 8000 --dtype bfloat16 --max-model-len 2048 --enable-prefix-caching --max-num-batched-tokens 1024 --max-num-seqs 16
```

#### ขั้นตอนที่ 3: รันชุดทดสอบ Benchmark และการคำนวณ Unit Economics (`run_benchmark_suite.sh`)

สคริปต์ `run_benchmark_suite.sh` รองรับทั้งการยิงโหลดจริงผ่าน `vllm bench serve` ไปยังเซิร์ฟเวอร์ที่รันอยู่ และโหมด `--simulate` สำหรับเครื่อง Local ที่ต้องการทดสอบไปป์ไลน์การประมวลผลกราฟความหน่วงและคำนวณ Unit Economics ทันที:

```bash
bash labs/m3-vllm/run_benchmark_suite.sh --simulate
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
================================================================================
 vLLM V1 Serving Benchmark Suite & Unit Economics Calculator
 Shared System Prompt Prefix: 2048 tokens | Suffix: 128 tokens | Output: 256 tokens
================================================================================
[SIMULATE MODE] Modeled L4 GPU projections anchored to 300 GB/s GDDR6 bandwidth & 22.50 GiB ECC-usable VRAM.
[SIMULATE MODE] Real Cloud GPU numbers vary slightly by kernel & PCIe; run --live on L4 VM to measure.
Config          | Conc | TTFT p95 (ms) | ITL p95 (ms) | Throughput (tok/s) | KV Usage | Prefix Hit % | Cost/1M ($0.85/h @ 50% util)
------------------------------------------------------------------------------------------------------------------------------------------------
A: BF16-NoAPC   |    1 |         310.0 |         55.5 |               17.8 |     4.1% |         0.0% | $26.53 (FAIL ITL >30ms)
A: BF16-NoAPC   |    8 |         980.0 |         60.0 |              130.0 |    33.1% |         0.0% | $3.63
A: BF16-NoAPC   |   16 |        2450.0 |         68.5 |              225.0 |    66.3% |         0.0% | $2.10
A: BF16-NoAPC   |   32 |        6120.0 |         96.0 |              315.0 |   100.0% |         0.0% | $1.50 (SLA BREACH: Preemption!)
------------------------------------------------------------------------------------------------------------------------------------------------
B: BF16+APC     |   16 |         520.0 |         61.0 |              252.0 |    14.0% |        88.5% | $1.87
B: BF16+APC     |   32 |        1420.0 |         65.5 |              475.0 |    24.4% |        89.1% | $0.99
------------------------------------------------------------------------------------------------------------------------------------------------
C: AWQ+APC+Tune |    1 |         195.0 |         22.0 |               44.5 |     0.9% |        89.4% | $10.61
C: AWQ+APC+Tune |    8 |         280.0 |         22.8 |              342.0 |     2.0% |        88.2% | $1.38
C: AWQ+APC+Tune |   16 |         390.0 |         24.0 |              650.0 |     3.2% |        88.9% | $0.73
C: AWQ+APC+Tune |   32 |         640.0 |         23.8 |             1450.0 |     5.5% |        89.4% | $0.33 (PASS SLA; ~1320 dec + ~130 pref eff)
------------------------------------------------------------------------------------------------------------------------------------------------
D: FP8+FP8KV    |   32 |         680.0 |         29.2 |             1040.0 |     3.3% |        89.4% | $0.45 (Ada FP8 + 2x KV Capacity)
================================================================================================
Break-even Utilization vs Managed API ($0.60 / 1M tokens):
  - Config A (225 tok/s @ C=16, 1x L4):          174.9% utilization required (non-viable)
  - Config B (475 tok/s @ C=32, 1x L4):          82.8% utilization required
  - Config D (1040 tok/s @ C=32, 1x L4):         37.8% utilization required
  - Config C (1450 eff tok/s, 1x L4 $0.85/hr):   27.1% utilization required (@ 50% util = $0.326 ~ $0.33/1M, -45.7%)
  - Config C (1450 eff tok/s, 2x L4 HA $1.70/hr): 54.3% utilization required (@ 50% util = $0.65/1M; @ 80% util = $0.41/1M, -32.2%)
  Note: Add +15-25% Platform TCO (K8s control plane, egress, observability); 2026 serverless 7B APIs
        range $0.05-$0.20/1M, making self-hosted L4 primarily a PDPA/sovereignty + sustained-volume win.
```

---

### Path A2: Local RTX 4050 6GB CUDA Path (\$0 — สำหรับเครื่อง HP Victus / WSL2)

หากเครื่องของคุณมี GPU 6GB VRAM (เช่น NVIDIA RTX 4050 Ada Lovelace บน WSL2) คุณสามารถรัน `vLLM` V1 บน CUDA จริงได้โดยไม่ต้องรอเช่าคลาวด์ เพื่อฝึกจับอาการ BF16 เทียบกับ AWQ + FP8 KV-Cache และรัน Eval Gate ภาษาไทย:

```bash
# 1. Baseline Local CUDA (Qwen2.5-1.5B BF16, No APC)
bash labs/m3-vllm/start_vllm_baseline.sh --local-rtx4050 --dry-run

# 2. Optimized Local CUDA (Qwen2.5-3B-Instruct-AWQ + FP8 KV-Cache + APC + Eager)
bash labs/m3-vllm/start_vllm_optimized.sh --local-rtx4050 --dry-run
# (ตัด --dry-run ออกเพื่อสตาร์ทจริงบน Docker GPU)

# 3. รัน Quantization Quality Eval Gate ภาษาไทย & JSON
python3 labs/m3-vllm/eval_thai_quality.py --simulate
# หรือยิงเข้าเครื่องจริง: python3 labs/m3-vllm/eval_thai_quality.py --live --url http://localhost:8000 --model Qwen/Qwen2.5-3B-Instruct-AWQ
```

---

### Path B: Cloud L4 GPU Path (รันจริงบนการ์ด NVIDIA L4 24GB VRAM)

หากคุณเปิดใช้งานเครื่อง Cloud GPU VM (เช่น GCP `g2-standard-8` หรือ AWS `g6.xlarge` ที่มีการ์ด NVIDIA L4 24GB) ให้ดำเนินการทดสอบเปรียบเทียบทั้ง 3 โครงแบบดังนี้:

#### ขั้นตอนที่ 1: รัน Config A (Baseline BF16 ปิด Prefix Caching)

```bash
# รันโมเดล Qwen/Qwen2.5-7B-Instruct แบบ BF16 โดยบังคับปิด Prefix Caching เพื่อวัด Baseline
bash labs/m3-vllm/start_vllm_baseline.sh --cloud-gpu
```

ภายในสคริปต์จะรันคำสั่ง:
```bash
export HF_HOME=/cache/huggingface
vllm serve Qwen/Qwen2.5-7B-Instruct \
  --host 0.0.0.0 \
  --port 8000 \
  --dtype bfloat16 \
  --gpu-memory-utilization 0.85 \
  --max-model-len 8192 \
  --no-enable-prefix-caching
```

เมื่อเซิร์ฟเวอร์พร้อมใช้งาน (`Application startup complete`) ให้เปิดอีกเทอร์มินัลหนึ่งเพื่อตรวจสอบ Prometheus metrics เริ่มต้น:
```bash
curl -s http://localhost:8000/metrics | grep -E "vllm:(kv_cache_usage_perc|num_preemptions_total|prefix_cache)"
```

#### ขั้นตอนที่ 2: รัน Config B (เปิด Automatic Prefix Caching บน BF16) และ Config C (AWQ 4-bit + Tuned Token Budget)

หยุดโปรเซสเดิม แล้วรัน `start_vllm_optimized.sh` ในโหมด `--cloud-gpu`:

```bash
bash labs/m3-vllm/start_vllm_optimized.sh --cloud-gpu
```

ภายในสคริปต์จะรันคำสั่งที่ปรับจูนครบทุกมิติ:
```bash
export HF_HOME=/cache/huggingface
vllm serve Qwen/Qwen2.5-7B-Instruct-AWQ \
  --host 0.0.0.0 \
  --port 8000 \
  --quantization awq_marlin \
  --dtype float16 \
  --gpu-memory-utilization 0.92 \
  --max-model-len 4096 \
  --enable-prefix-caching \
  --max-num-batched-tokens 2048 \
  --max-num-seqs 64
```

> [!TIP]
> **ทำไมเราจึงระบุ `--quantization awq_marlin`?**
> เคอร์เนล **Marlin** เป็นเคอร์เนล CUDA ที่เขียนขึ้นเป็นพิเศษสำหรับการคูณเมทริกซ์แบบ Mixed-Precision (น้ำหนัก INT4 คูณกับ Activation FP16/BF16) บนสถาปัตยกรรม NVIDIA Ampere (A100) และ Ada Lovelace (L4) โดยใช้คำสั่ง `mma.sync` และการดึงข้อมูลแบบ Asynchronous Pipeline (`cp.async`) จาก Global Memory เข้าสู่ Shared Memory ทำให้ความเร็วในเฟส Decode และ Prefill เร็วกว่าเคอร์เนล AWQ มาตรฐานถึง 1.5–2.2 เท่า!

#### ขั้นตอนที่ 3: ยิงโหลดจริงด้วย `vllm bench serve` ที่ระดับ Concurrency 1, 8, 16, 32

เมื่อ `vLLM` โหมด Optimized ทำงานอยู่ ให้รันสคริปต์ Benchmark ในโหมดยิงโหลดจริง (`--live`):

```bash
bash labs/m3-vllm/run_benchmark_suite.sh --live --url http://localhost:8000
```

สคริปต์จะเรียก `vllm bench serve` โดยจำลองเวิร์กโหลด RAG / Agentic ที่มี **Shared System Prompt ยาว 2,048 โทเคน** ตามด้วยคำถามเฉพาะของผู้ใช้แต่ละคน 128 โทเคน และสร้างคำตอบ 256 โทเคน ที่ระดับ `--max-concurrency` เท่ากับ `1`, `8`, `16`, และ `32` ตามลำดับ พร้อมดึงค่า `vllm:prefix_cache_hits_total` และ `vllm:prefix_cache_queries_total` จาก `/metrics` มาคำนวณอัตรา Prefix Cache Hit Rate อัตโนมัติ

---

## 5. Chaos & Troubleshooting Drills

### สถานการณ์จำลอง: KV-Cache Starvation & Preemption Thrashing Storm

#### อาการที่พบในระบบ Production (Symptoms)
1. ผู้ใช้ร้องเรียนว่าแชตบอตตอบช้าเป็นช่วงๆ โดยบางคำขอใช้เวลารอข้อความแรก (TTFT) นานกว่า 6 วินาที ทั้งที่ค่าเฉลี่ย CPU และ GPU Compute Utilization ไม่ได้สูงผิดปกติ
2. เมื่อตรวจสอบที่ `/metrics` ของพอร์ต `8000` พบสัญญาณเตือนภัย 3 ตัวพร้อมกัน:
   - `vllm:kv_cache_usage_perc` พุ่งขึ้นไปแช่อยู่ที่ `0.99` – `1.00`
   - `vllm:num_requests_waiting` ค้างอยู่ในคิวมากกว่า `15` คำขอ
   - `vllm:num_preemptions_total` เพิ่มขึ้นอย่างต่อเนื่องทุกวินาที
3. ใน Log ของ Pod `vllm-primary` ปรากฏข้อความแจ้งเตือนซ้ำๆ:
   ```text
   WARNING 11-11 10:15:22 [scheduler.py:...] Sequence group cmpl-9f82a... is preempted by RECOMPUTE mode because there is not enough KV cache space.
   ```

#### ขั้นตอนการวินิจฉัยและแก้ไขอย่างเป็นระบบ (Diagnostic & Remediation Playbook)

1. **ตรวจสอบสาเหตุรากเหง้า (Root Cause Analysis):**
   - คำขอแต่ละรายการใช้โทเคนรวม (Prompt 2,048 + Suffix 128 + Generated 256) เท่ากับ `2,432` โทเคน เมื่อมีคำขอเข้ามาพร้อมกัน 32 รายการแบบไม่ได้เปิด APC จะต้องใช้พื้นที่ KV-Cache สูงถึง $32 \times 2,432 = \mathbf{77,824}$ โทเคน
   - แต่เนื่องจากรันโมเดลแบบ BF16 (`14.19 GiB` บน ECC-usable L4 `22.50 GiB`, `--gpu-memory-utilization 0.85`) พื้นที่ KV-Cache Pool (`3.135 GiB`) จึงรับได้สูงสุดเพียง **`58,700` โทเคน** (`3,668` บล็อก) เมื่อคำขอทั้ง 32 รายการทยอยสร้างโทเคนใหม่ในเฟส Decode จนพื้นที่เต็ม 100% (`77,824 > 58,700`) เอ็นจินจึงต้องสั่ง Evict คำขอท้ายๆ ทิ้งแล้วนำกลับเข้าคิว Waiting เพื่อคำนวณ Prefill ใหม่ซ้ำแล้วซ้ำเล่า (Preemption Thrashing)

2. **การแก้ไขระยะสั้นและระยะยาว (Remediation):**
   - **ขั้นที่ 1 (เปิด APC และจำกัด Admission Queue ต่อเรพลิกา):** ตรวจสอบให้แน่ใจว่าไม่ได้เผลอใส่ `--no-enable-prefix-caching` และตั้งค่า `--max-num-seqs 32` เพื่อไม่ให้ Scheduler รับคำขอเข้ามาอยู่ใน Running Batch เกินกว่าที่ KV-Cache Pool จะรองรับจนจบเฟส Decode ได้
   - **ขั้นที่ 2 (ขยายขนาด KV-Cache Pool ด้วย Quantization):** เปลี่ยนอิมเมจโมเดลเป็น `Qwen/Qwen2.5-7B-Instruct-AWQ` (`--quantization awq_marlin`, น้ำหนักจริง `5.22 GiB`) และเพิ่ม `--gpu-memory-utilization 0.92` เพื่อขยายความจุ KV-Cache Pool จาก **`58,700` โทเคน (`3.135 GiB`)** เป็น **`258,773` โทเคน (`13.82 GiB` — `4.41×`)** ซึ่งจะทำให้ค่า `vllm:num_preemptions_total` ลดลงเหลือ `0` ทันที

---

## 6. Optimization Exercise

ในโจทย์ข้อนี้ คุณจะต้องดำเนินการปรับจูน `vLLM` ตามกระบวนการทางวิศวกรรม 5 ขั้นตอน (**Baseline → Hypothesis → Fix → Measure → Explain**) และบันทึกผลลงในไฟล์รายงาน `labs/m3-vllm/optimization-report-template.md`

### 1. Baseline (การวัดค่าตั้งต้น — Config A)
- **การตั้งค่า:** โมเดล `Qwen/Qwen2.5-7B-Instruct` (`bfloat16`), `--gpu-memory-utilization 0.85`, `--max-model-len 8192`, `--no-enable-prefix-caching`
- **เวิร์กโหลด:** Concurrency = 32, Shared System Prompt = 2,048 โทเคน, User Query = 128 โทเคน, Output = 256 โทเคน
- **ผลลัพธ์ตั้งต้น:**
  - TTFT p95 = `6,120 ms` (ทะลุเกณฑ์ SLA ที่กำหนดไว้ต้อง `< 800 ms`)
  - ITL p95 = `96.0 ms` (ทะลุเกณฑ์ SLA ที่กำหนดไว้ต้อง `< 30 ms` เพราะติด L4 BF16 decode floor `50.8 ms` + Preemption overhead)
  - Throughput = `315 tokens/sec`
  - `vllm:kv_cache_usage_perc` = `100.0%` (`77,824 > 58,700` โทเคน) และเกิด Preemption ซ้ำๆ

### 2. Hypothesis (การตั้งสมมติฐาน)
- **สมมติฐานที่ 1 (แก้คอขวด TTFT และลดการใช้ KV-Cache ซ้ำซ้อน):** เนื่องจากทุกคำขอมี System Prompt ขนาด 2,048 โทเคนเหมือนกัน (คิดเป็น 94% ของ Input Prompt) การเปิดใช้งาน **Automatic Prefix Caching (Config B)** จะทำให้คำขอที่ 2 เป็นต้นไปข้ามการคำนวณ Prefill ของ 2,048 โทเคนแรกได้ทั้งหมด และแชร์ Physical KV Blocks ชุดเดียวกัน (ใช้เพียง $2048 / 16 = 128$ บล็อกร่วมกันทั้ง 32 คำขอ แทนที่จะใช้ $128 \times 32 = 4,096$ บล็อก ลดการใช้ KV-Cache เหลือ `24.4%` และกำจัด Preemption)
- **สมมติฐานที่ 2 (ขยาย KV-Cache Pool และทะลุ L4 BF16 Bandwidth Roofline):** การเปลี่ยนไปใช้โมเดล **AWQ 4-bit (`awq_marlin`, น้ำหนักจริง `5.22 GiB`)** ร่วมกับ `--gpu-memory-utilization 0.92` และกำหนดงบประมาณโทเคนต่อรอบ `--max-num-batched-tokens 2048` (**Config C**) จะขยาย KV-Cache Pool **`4.41×`** (`58,700` → `258,773` โทเคน), ลดน้ำหนักที่ต้องอ่านจาก VRAM ในทุก Decode step ลง `2.72×` (ลด L4 decode floor จาก `50.8 ms` เหลือ `18.67 ms`), และคุม ITL ให้อยู่ใต้ `30 ms` ได้สำเร็จ (หรือใช้ **Config D: Native FP8 W+KV** หากต้องการคุณภาพภาษาไทยสูงสุดภายใต้ SLA `ITL 29.2 ms`)

### 3. Fix (การลงมือปรับจูน)
อัปเดตพารามิเตอร์ในสคริปต์ `labs/m3-vllm/start_vllm_optimized.sh` (และสำหรับ Deployment ด้วย Helm Chart ของบทที่ 2 ให้ใช้โปรไฟล์ `labs/m2-k8s-gpu/charts/ai-inference-service/values-cloud-gpu-7b-awq.yaml` ที่แยกออกมาเฉพาะสำหรับการ์ด L4 เดี่ยว):
```yaml
model:
  id: "Qwen/Qwen2.5-7B-Instruct-AWQ"
  maxModelLen: 4096
  gpuMemoryUtilization: "0.92"
  enforceEager: false
  passVllmCliArgs: true

vllmArgs:
  - "--quantization=awq_marlin"
  - "--dtype=float16"
  - "--enable-prefix-caching"
  - "--max-num-batched-tokens=2048"
  - "--max-num-seqs=64"
```

### 4. Measure (ตารางเปรียบเทียบผลการวัดค่า Config A vs B vs C vs D ที่ Concurrency = 32)

> [!NOTE]
> **Modeled / Simulated Reference (NVIDIA L4 `300 GB/s` Roofline & Pure Binary `22.50 GiB` ECC-Usable VRAM):** ตัวเลขในตารางด้านล่างเป็นค่าอ้างอิงจากแบบจำลองฟิสิกส์หน่วยความจำบนการ์ด NVIDIA L4 (`22.50 GiB` usable จาก `24.00 GiB` raw, คำนวณบนฐาน `1024^3`) โดยค่า `1,450 tok/s` ของ Config C คือ **Effective/Blended Throughput** (`~1,320` decode output + `~130` uncached suffix prefill ภายใต้ Cascade-KV Roof `1,551 tok/s`) ผู้เรียนสามารถรันวัดค่าจริงบน Cloud L4 GPU ด้วย `run_benchmark_suite.sh --live`

| ตัวชี้วัด (Metric @ Concurrency 32) | Config A: Baseline (BF16, No APC) | Config B: APC Only (BF16 + APC) | Config C: Full Tuned (AWQ + APC + Budget) | Config D: Ada Native (FP8 + FP8 KV) | การเปลี่ยนแปลง (Config A → C) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **KV-Cache Pool (`GiB` / Tokens)** | `3.135 GiB` (`58,700` tok) | `3.135 GiB` (`58,700` tok) | **`13.82 GiB` (`258,773` tok)** | `~10.9 GiB` (`~409k` FP8 tok) | **`+341%` (`4.41×` Capacity)** |
| **Prefix Cache Hit Rate (%)** | `0.0%` | `89.1%` | **`89.4%`** | `89.4%` | **`+89.4%` Cache Hit** |
| **Peak `vllm:kv_cache_usage_perc`** | `100.0%` (Saturated) | `24.4%` | **`5.5%`** | `3.3%` | **ลดแรงกดดัน VRAM `18×`** |
| **Preemptions (`vllm:num_preemptions_total`)** | `47` (Thrashing) | `0` | **`0`** | `0` | **กำจัด Preemption 100%** |
| **TTFT p95 (ms)** *(SLA < 800 ms)* | `6,120 ms` (FAIL) | `1,420 ms` (FAIL) | **`640 ms` (PASS)** | `680 ms` (PASS) | **เร็วขึ้น `9.56×` (`-89.5%`)** |
| **ITL p95 (ms)** *(SLA < 30 ms)* | `96.0 ms` (FAIL) | `65.5 ms` (FAIL) | **`23.8 ms` (PASS)** | `29.2 ms` (PASS) | **เร็วขึ้น `4.03×` (`-75.2%`)** |
| **Throughput (tokens/sec)** | `315 tok/s` | `475 tok/s` | **`1,450 eff tok/s`** | `1,040 tok/s` | **เพิ่มขึ้น `4.60×` (`+360%`)** |
| **Unit Cost @ 50% Util (`1× L4 \$0.85/hr`)** | `\$1.50 / 1M tok` | `\$0.99 / 1M tok` | **`\$0.33 / 1M tok`** *(`-45.7%` vs API)* | `\$0.45 / 1M tok` | **ลดต้นทุนต่อหน่วยลง `78.0%`** |

### 5. Explain (การอธิบายผลลัพธ์เชิงกลไกฮาร์ดแวร์)
1. **ทำไม Config B จึงลด TTFT จาก `6,120 ms` เหลือ `1,420 ms` และลด KV Usage จาก `100%` เหลือ `24.4%` แต่ยังไม่ผ่าน `ITL < 30 ms`?** เพราะการเปิด APC ทำให้คำขอทั้ง 32 รายการแชร์ Physical KV Blocks ของ System Prompt (`2,048` โทเคนแรก) ร่วมกัน ลดโทเคนที่ต้องเก็บใน KV Pool จาก `77,824` เหลือเพียง `2,048 + 32 × 384 = 14,336` โทเคน (`24.4%` ของ `58,700` โทเคน) จึงไม่เกิด Preemption อีกต่อไป อย่างไรก็ตาม น้ำหนัก BF16 มีขนาด `15.24 GB` (`14.19 GiB`) ซึ่งเมื่อหารด้วย Memory Bandwidth ของการ์ด L4 (`300 GB/s`) จะติดเพดานฟิสิกส์ (Decode Roofline Floor) ที่ **`50.8 ms/token`** ทำให้ไม่มีทางทำ `ITL < 30 ms` ได้ในความละเอียด BF16!
2. **ทำไม Config C (`AWQ`) และ Config D (`FP8`) จึงผ่านเกณฑ์ `ITL < 30 ms`?** เพราะเฟส Decode เป็น **Memory-Bandwidth Bound** (ทุกๆ 1 Decode Step GPU ต้องอ่าน Model Weights ทั้งก้อนจาก GDDR6 VRAM เข้าสู่ SRAM) การบีบอัดน้ำหนักจาก BF16 (`15.24 GB` / `14.19 GiB`) เป็น AWQ 4-bit (`~5.60 GB` / `5.22 GiB` รวม Untied FP16 embeddings) ลดข้อมูลที่ต้องดึงผ่านบัสหน่วยความจำลง **`2.72×`** ลด Decode Floor เหลือ **`18.67 ms/token`** ทำให้อัตรา `ITL p95` ลดจาก `65.5 ms` เหลือ **`23.8 ms`** และดัน Effective Throughput ถึง **`1,450 tok/s`** ส่วน Config D (`FP8 + FP8 KV`, น้ำหนัก `~8.11 GiB`, Decode Floor `~27.0 ms`) ทำ `ITL p95 = 29.2 ms` และลดขนาด KV-Cache เหลือ `28 KiB/tok` (ใช้งานเพียง `3.3%`) จึงเป็นตัวเลือกสำรองที่รักษาคุณภาพภาษาไทยและ JSON ได้สูงสุด!

---

## 7. Architecture Decision Record (ADR) & Cost/Handoff Documentation

ด้านล่างนี้คือสรุปการตัดสินใจทางสถาปัตยกรรมสำหรับการปรับจูนเอ็นจิน `vLLM` (ซึ่งเชื่อมโยงโดยตรงกับ **`ADR-001`** ด้านการผูกแคช `HF_HOME=/cache/huggingface`, **`ADR-002`** ด้านการจัดสรร GPU สำหรับ Production `Qwen/Qwen2.5-7B-Instruct-AWQ` ผ่าน `values-cloud-gpu-7b-awq.yaml`, และส่งต่อพารามิเตอร์ความจุให้ **`ADR-003`** ในบทที่ 4 โดยมีแบบฟอร์มให้ผู้เรียนบันทึกเองที่ `labs/m3-vllm/optimization-report-template.md` และตัวอย่างอ้างอิงที่ `labs/m3-vllm/examples/optimization-report-sample.md`):

### สรุปเกณฑ์การส่งมอบงานจากทีม Model Serving สู่ทีม AI Gateway (M3 → M4 Handoff Contract)

1. **มาตรฐาน Endpoint และพอร์ตภายในคลัสเตอร์:**
   - เซิร์ฟเวอร์ `vLLM` เปิดให้บริการที่ `http://vllm-primary-svc.ai-platform.svc.cluster.local:8000/v1` (และเรพลิกาสำรองที่ `http://vllm-secondary-svc.ai-platform.svc.cluster.local:8000/v1`) ซึ่งตรงกับค่า `api_base` ในไฟล์ `labs/m4-gateway/litellm_config.yaml` ของบทที่ 4 ทุกตัวอักษร
   - รองรับ OpenAI-compatible API (`/v1/chat/completions`, `/v1/completions`, `/v1/models`) และเปิดพอร์ต `/metrics` สำหรับ Prometheus และ Endpoint Picker (EPP)
2. **ขีดจำกัดความจุต่อ 1 เรพลิกา (Single-Replica Capacity Envelope บน L4 GPU):**
   - โมเดลมาตรฐานสำหรับ Production: `Qwen/Qwen2.5-7B-Instruct-AWQ` (`--quantization awq_marlin`, `--gpu-memory-utilization 0.92`, `--max-model-len 4096`)
   - รองรับ Concurrency สูงสุดที่ยังรักษา SLA (`TTFT p95 < 800 ms`, `ITL p95 < 30 ms`) ได้ที่ **32 คำขอพร้อมกันต่อ 1 Pod**
   - เมื่อ `vllm:kv_cache_usage_perc > 0.80` หรือ `vllm:num_requests_waiting > 5` ต่อ Replica (หรือผลรวมทั้งคลัสเตอร์ `> 10` ใน Alert Rule) ระบบ Gateway (ในบทที่ 4) และ KEDA Autoscaler (ในบทที่ 5) จะต้องทำการกระจายโหลดหรือขยายจำนวน Pod ทันที

---

## 8. Mid-Level Interview Trade-off Questions & Model Answers

คำถามสัมภาษณ์ทั้ง 6 ข้อต่อไปนี้ใช้ทดสอบความเข้าใจเชิงลึกระดับ Mid-to-Senior AI Infrastructure Engineer พร้อมแนวทางการตอบที่ถูกต้องตามสถาปัตยกรรม `vLLM` V1:

---

### คำถามข้อที่ 1: PagedAttention & Memory Fragmentation
> **"ทำไมการเสิร์ฟ LLM แบบดั้งเดิมถึงสูญเสียพื้นที่ VRAM ไปกับ KV-Cache มากกว่า 60% ทั้งที่คำขอจริงไม่ได้ยาวเต็ม `max_model_len` และ PagedAttention ใน `vLLM` แก้ปัญหานี้อย่างไร? การตั้งค่า `block_size` (เช่น 16 vs 64 โทเคน) มีผลดีผลเสียต่างกันอย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ปัญหาของระบบดั้งเดิม:** เฟรมเวิร์กยุคก่อนจองพื้นที่ KV-Cache เป็น Contiguous Tensor ตามขนาดสูงสุดที่เป็นไปได้ (`max_model_len`) ตั้งแต่วินาทีแรกที่รับคำขอ เพราะไม่ทราบว่าผู้ใช้จะสั่งสร้างคำตอบยาวเท่าใด ทำให้เกิด **Internal Fragmentation** (จองไว้ 8,192 โทเคน แต่ใช้จริง 500 โทเคน ที่เหลือไม่มีใครใช้ได้) และ **External Fragmentation** (ช่องว่างใน VRAM กระจัดกระจายจนจองก้อนใหญ่ไม่ได้)
- **กลไกของ PagedAttention:** แยก Logical KV Blocks ออกจาก Physical KV Blocks ใน VRAM โดยมีตาราง Page Table คอยแปลงตำแหน่ง เอ็นจินจะจัดสรรบล็อกขนาดคงที่ (เช่น 16 โทเคน) แบบ On-demand เฉพาะเมื่อสร้างโทเคนใหม่จนเต็มบล็อกเดิมเท่านั้น ทำให้ Internal Fragmentation จำกัดอยู่แค่ในบล็อกสุดท้ายของแต่ละคำขอ (เสียพื้นที่ไม่เกิน 15 โทเคนต่อคำขอ)
- **Trade-off ของขนาด `block_size` (16 vs 64 โทเคน):**
  - **หากตั้ง `block_size` เล็ก (เช่น 16 โทเคน - ค่าเริ่มต้น):** ลด Internal Fragmentation ในบล็อกสุดท้ายได้สูงสุด และเพิ่มโอกาสเกิด Prefix Cache Hit ในระดับละเอียด (Granular Prefix Sharing) แต่มี Overhead ในการจัดการตาราง Page Table ที่ใหญ่ขึ้นเมื่อ Context ยาวมาก
  - **หากตั้ง `block_size` ใหญ่ (เช่น 64 หรือ 128 โทเคน):** ช่วยให้ CUDA Kernel อ่านข้อมูลต่อเนื่องกันได้ดีขึ้นในบางฮาร์ดแวร์และลดขนาดตาราง Page Table แต่จะสูญเสียพื้นที่ว่างในบล็อกสุดท้ายมากขึ้น (สูงสุด 63 โทเคนต่อคำขอ) และหากข้อความต่างกันแม้แต่โทเคนเดียวในบล็อกขนาด 64 โทเคน ทั้งบล็อกนั้นจะไม่สามารถแชร์ผ่าน Automatic Prefix Caching ได้เลย

---

### คำถามข้อที่ 2: พฤติกรรมเริ่มต้นของ `vLLM` V1 Engine และการจัดการ Preemption (`RECOMPUTE` vs `SWAP`)
> **"เมื่อ `vllm:kv_cache_usage_perc` พุ่งแตะ 100% เอ็นจิน `vLLM` V1 จัดการกับคำขอที่กำลังรันอยู่อย่างไร? ทำไม `vLLM` V1 จึงยกเลิกการใช้โหมด `SWAP` (ย้าย KV-Cache ลง CPU RAM) ที่เคยมีใน V0 แล้วหันมาใช้ `RECOMPUTE` เป็นหลัก?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **กลไกเมื่อ KV-Cache เต็ม 100%:** เมื่อบล็อกว่างใน Pool หมดลงและคำขอที่กำลังอยู่ในเฟส Decode ต้องการบล็อกใหม่เพื่อเขียนโทเคนถัดไป Unified Scheduler ของ `vLLM` จะทำการ **Preemption** โดยเลือกหยุดคำขอที่มีลำดับความสำคัญต่ำสุดหรือเข้ามาหลังสุด (FCFS) เพื่อยึด Physical KV Blocks คืนมาให้คำขอก่อนหน้าวิ่งจนจบ
- **ทำไม V1 จึงทิ้ง `SWAP` แล้วใช้ `RECOMPUTE`:**
  1. **คอขวดแบนด์วิดท์ PCIe (PCIe Bandwidth Bottleneck):** การย้าย KV-Cache ไป-กลับระหว่าง GPU VRAM กับ Host CPU RAM ต้องวิ่งผ่านบัส PCIe Gen4 x16 ซึ่งมีแบนด์วิดท์ใช้งานจริงเพียง ~24–28 GB/s และยังมี Overhead ในการจัดการ CPU Swap Space และการซิงโครไนซ์ CUDA Stream
  2. **ความเร็วของ Tensor Cores + FlashAttention + APC:** ใน `vLLM` V1 การโยนบล็อก KV-Cache ที่ยังไม่ถูกปิดผนึกทิ้ง (Evict) แล้วเก็บเฉพาะอาร์เรย์ของ Token IDs (ซึ่งมีขนาดเล็กมากระดับไม่กี่กิโลไบต์) ไว้ในคิว เมื่อมีพื้นที่ว่างก็นำ Token IDs เหล่านั้นกลับมาคำนวณ Prefill ใหม่ด้วยเคอร์เนล FlashAttention บน GPU (ซึ่งมีแบนด์วิดท์ภายใน VRAM สูงถึง 300–2,000 GB/s) ประกอบกับการที่ V1 เปิด **Automatic Prefix Caching (APC)** เป็นค่าเริ่มต้น ทำให้บล็อกส่วนหน้าของคำขอมักยังอยู่ในแคชหรือคำนวณซ้ำได้เร็วกว่าการรอคัดลอกข้อมูลผ่านบัส PCIe อย่างมาก

---

### คำถามข้อที่ 3: ความเข้าใจที่ถูกต้องเรื่อง `--max-model-len`, `--gpu-memory-utilization`, และ Quantization
> **"ในทีมมีวิศวกรเสนอให้ลดค่า `--max-model-len` จาก `16384` ลงเหลือ `4096` เพื่อเพิ่มพื้นที่ KV-Cache Pool ให้รับผู้ใช้พร้อมกันได้มากขึ้น 4 เท่า คำกล่าวนี้ถูกต้องหรือไม่? หากต้องการขยายขนาด KV-Cache Pool จริงๆ บนการ์ด L4 24GB ต้องปรับอะไรบ้าง?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **คำกล่าวนี้ไม่ถูกต้องในแง่ขนาดของ KV-Cache Pool:** ใน `vLLM` ขนาดของ KV-Cache Block Pool ทั้งหมดถูกคำนวณและจองไว้ล่วงหน้าตั้งแต่ตอนสตาร์ทเซิร์ฟเวอร์ (`profile_run`) ตามสมการ:
  $$V_{\text{KV\_Pool}} = (V_{\text{total}} \times \texttt{--gpu-memory-utilization}) - V_{\text{weights}} - V_{\text{activations}}$$
  การลด `--max-model-len` **ไม่ได้ทำให้ `V_KV_Pool` มีจำนวนบล็อกเพิ่มขึ้น** (เว้นแต่ช่วยลด Activation Peak ตอน `profile_run` ลงเพียงเล็กน้อย)
- **หน้าที่ที่แท้จริงของ `--max-model-len 4096`:**
  1. ช่วยให้เซิร์ฟเวอร์สตาร์ทผ่าน (Startup Validation) หากพื้นที่ KV-Cache ที่เหลือมีขนาดน้อยกว่า `max_position_embeddings` ดั้งเดิมของโมเดล (เช่น 32k หรือ 128k โทเคน)
  2. ป้องกันไม่ให้คำขอเดียวที่ส่ง Prompt ยาว 16,384 โทเคนเข้ามาผูกขาดบล็อกใน Pool ไปคนเดียวจนคำขออื่นเข้าไม่ได้
- **วิธีขยายขนาด KV-Cache Pool จริงให้เพิ่มขึ้นมากกว่า 3–4 เท่า:**
  1. **ลด $V_{\text{weights}}$ ด้วย Quantization:** เปลี่ยนจากโมเดล BF16 (`14.19 GiB` / `15.24 GB` สำหรับโมเดล 7B) ไปเป็น **AWQ 4-bit (`--quantization awq_marlin`, น้ำหนักจริง `5.22 GiB` รวม Untied FP16 embeddings)** หรือ **FP8 (`--quantization fp8`, `~8.11 GiB`)** ซึ่งคืนพื้นที่ VRAM กว่า `6.1–9.0 GiB` เข้าสู่ KV-Cache Pool โดยตรง
  2. **เพิ่ม `--gpu-memory-utilization`:** ขยับจากค่าอนุรักษนิยม `0.85` ขึ้นเป็น `0.90`–`0.92` เพื่อดึง VRAM ส่วนที่ปล่อยว่างอีก `~1.575 GiB` (บน `22.50 GiB` ECC-usable L4) มาสร้าง Physical KV Blocks เพิ่ม (ขยายรวม `4.41×` จาก `58,700` เป็น `258,773` โทเคน)

---

### คำถามข้อที่ 4: การจูน Unified Chunked Prefill (`--max-num-batched-tokens`) เพื่อแลกเปลี่ยนระหว่าง TTFT กับ ITL
> **"ในการตั้งค่า Unified Chunked Prefill ของ `vLLM` V1 พารามิเตอร์ `--max-num-batched-tokens` ส่งผลต่อค่า TTFT (Time-To-First-Token) และ ITL (Inter-Token Latency) อย่างไร? คุณจะเลือกตั้งค่านี้อย่างไรระหว่างระบบ Real-time Interactive Chat กับระบบ Offline Document Summarization?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **กลไกของ `--max-num-batched-tokens`:** พารามิเตอร์นี้กำหนด "งบประมาณจำนวนโทเคนรวมสูงสุด" ที่ Unified Scheduler จะส่งเข้า GPU Model Runner ใน 1 รอบการทำงาน (Forward Pass Step) โดยรวมทั้งโทเคนจากเฟส Decode (คำขอละ 1 โทเคน) และชิ้นส่วนโทเคนจากเฟส Prefill (Chunked Prefill tokens)
- **ผลกระทบเชิง Trade-off:**
  - **ถ้าตั้งค่าต่ำ (เช่น `512` หรือ `1024`):** แต่ละรอบของ Forward Pass จะใช้เวลาสั้นมาก ทำให้คำขอที่กำลังอยู่ในเฟส Decode ได้รับการอัปเดตโทเคนใหม่ถี่ขึ้น ส่งผลให้ **ITL ต่ำและสม่ำเสมอมาก (Streaming ลื่นไหล)** แต่คำขอที่มี Prompt ยาว 4,096 โทเคนจะต้องถูกหั่นและรอประมวลผลหลายรอบกว่าจะจบ Prefill ทำให้ **TTFT สูงขึ้น** และใช้ Compute ของ GPU ได้ไม่เต็มอิ่ม
  - **ถ้าตั้งค่าสูง (เช่น `4096` หรือ `8192`):** GPU สามารถประมวลผล Prompt ยาวให้เสร็จภายใน 1–2 รอบด้วยความอิ่มตัวของหน่วยประมวลผล (Compute-bound saturation) ทำให้ **TTFT เร็วขึ้นและมี Total Throughput สูงขึ้น** แต่เวลาต่อ 1 รอบ Forward Pass จะนานขึ้น ส่งผลให้คำขออื่นๆ ที่พ่วงอยู่ใน Batch เดียวกันต้องรอจบรอบนานขึ้น (**ITL พุ่งสูงขึ้น**)
- **การเลือกค่าตามประเภทระบบ:**
  - **Real-time Interactive Chat:** เน้นคุม ITL p95 ไม่ให้เกิน `25–30 ms` เพื่อให้อ่านทันตา จึงควรตั้ง `--max-num-batched-tokens` ไว้ที่ระดับปานกลาง เช่น **`1024` ถึง `2048`**
  - **Offline Document Summarization / Batch Pipeline:** ไม่แคร์ความลื่นไหลของการสตรีมทีละคำ แต่ต้องการ Throughput รวมสูงสุดและลดต้นทุนต่อ 1 ล้านโทเคน จึงควรตั้ง `--max-num-batched-tokens` ให้สูง เช่น **`4096` ถึง `8192`**

---

### คำถามข้อที่ 5: การวิเคราะห์ Unit Economics และการตัดสินใจทางสถาปัตยกรรม (Build vs Buy)
> **"ผู้บริหารถามว่า 'ทำไมเราต้องดูแลคลัสเตอร์ `vLLM` บนการ์ด L4 เอง ในเมื่อเรียกใช้ Commercial API จ่ายตามจริงแค่ \$0.60 ต่อ 1 ล้านโทเคน?' คุณจะใช้ตัวเลขจากผลการทดสอบและสมการ Unit Economics ตอบคำถามนี้อย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **การแปลง Throughput เป็นต้นทุนทางการเงิน:** เราไม่ตัดสินใจด้วยความรู้สึก แต่ใช้สมการต้นทุนต่อ 1 ล้านโทเคน:
  $$\text{Cost}_{1\text{M}}(u) = \frac{C_{\text{hour}} \times 1,000,000}{T_{\text{peak}} \times 3,600 \times u}$$
  โดยที่ $C_{\text{hour}} = \$0.85/\text{hr}$ สำหรับเครื่อง Cloud L4 GPU และจากการปรับจูน `vLLM` V1 ด้วย AWQ 4-bit + Automatic Prefix Caching (Config C) เราทำ Goodput ที่ผ่านเกณฑ์ SLA ได้ $T_{\text{peak}} = 1,450\text{ tokens/sec}$ (หรือผลิตได้สูงสุด $5.22\text{ ล้านโทเคนต่อชั่วโมง}$)
- **การชี้จุดคุ้มทุน (Break-even Utilization — 1× L4 vs 2× L4 HA):**
  - ที่ระดับการใช้งานเต็มความจุ ($u = 100\%$) ต้นทุนของการรันเองบน 1× L4 อยู่ที่ `\$0.85 / 5.22 = \$0.163 / 1M tokens` (ถูกกว่า API `\$0.60` ถึง `72.9%`) และที่ $u = 50\%$ อยู่ที่ `\$0.326 ≈ \$0.33 / 1M` (ประหยัด **`45.7%`**) โดยมีจุดคุ้มทุนที่ **$u_{\text{break-even}} = 27.1\%$**
  - **ความจริงระดับ Production HA (`2× L4 Warm-Standby = \$1.70/hr`):** ระบบ Production ที่ต้องการ 99.9% Availability ต้องมีเครื่องสำรอง ทำให้จุดคุ้มทุนขยับเป็น **`54.3%`** (`\$0.65/1M` ที่ $u=50\%$ และประหยัด **`32.2%`** ที่ $u=80\%$) เมื่อบวก **Platform TCO (`+15–25%`)** จุดคุ้มทุนจริงอยู่ที่ `~62–68%`
- **ข้อเสนอแนะเชิงกลยุทธ์ (Hybrid Architecture & 2026 Market Nuance):**
  1. แม้ตลาด Serverless 7B API ในปี 2026 จะราคาต่ำมาก (`\$0.05–\$0.20/1M`) แต่หากองค์กรมีข้อบังคับ **PDPA / Data Sovereignty**, ต้องการ **Deterministic Tail Latency** (ไม่ติด Rate Limit ภายนอก), หรือมีทราฟฟิกสม่ำเสมอเกินจุดคุ้มทุน HA (`> 54.3%`) การโฮสต์ `vLLM` เองบน 2× L4 จะให้ทั้งความปลอดภัยและต้นทุนที่คาดการณ์ได้ (ประหยัด **`45.7%–72.9%`** บน 1× L4 หรือ **`32.2%–45.7%`** บน 2× L4 HA เทียบกับ Enterprise Managed API `\$0.60/1M`)
  2. สำหรับช่วงเวลาที่ทราฟฟิกต่ำกว่าจุดคุ้มทุน หรือเกิด Spike กระทันหันเกินความจุของคลัสเตอร์ เราจะใช้สถาปัตยกรรม **AI Gateway (บทที่ 4)** ร่วมกับ **KEDA Autoscaling (บทที่ 5)** เพื่อลดจำนวน Pod ลงในเวลากลางคืน และทำ Automated Fallback ไปยัง Managed API เฉพาะส่วนที่ล้นความจุ (Burst Traffic) เพื่อให้ได้ทั้งต้นทุนต่ำสุดและความเสถียร 99.9%+

---

### คำถามข้อที่ 6 (2026 Extension): Disaggregated Prefill–Decode (PD) และการตรวจ Eval Gate หลัง Quantization
> **"หากบริษัทเริ่มให้บริการ Long-Context RAG (Prompt ยาว 32k tokens) จนทำให้ ITL ของแชตบอตกระตุกแม้ตั้ง `--max-num-batched-tokens` แล้ว และลูกค้าบ่นว่าโมเดล AWQ ตอบภาษาไทยเพี้ยนบางกรณี คุณจะออกแบบสถาปัตยกรรมและกระบวนการตรวจสอบอย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **แก้ปัญหา Prefill Interference ด้วย Disaggregated Prefill–Decode (PD) พร้อมพิสูจน์แบนด์วิดท์เครือข่าย:**
  - แยก Cluster Pool ออกเป็น **Prefill Pool** (จูนเพื่อ Compute-bound Throughput สำหรับ Prompt ยาว) และ **Decode Pool** (จูนเพื่อ Memory-Bandwidth-bound `ITL < 25 ms` โดยไม่ถูกงาน Prefill ยาวแทรกคิว) แล้วส่งต่อ KV-Cache ระหว่างสอง Pool ผ่าน **RDMA / NIXL** หรือ **LMCache** (`llm-d`)
  - **คณิตศาสตร์แบนด์วิดท์ส่งถ่าย KV-Cache (`32k` Prompt บน `Qwen2.5-7B` ที่ `56 KiB/token`):**
    $$\text{KV Size}_{32\text{k}} = 32,768 \times 56\text{ KiB} = \mathbf{1.75\text{ GiB}}\text{ (}\approx 1.88\text{ GB)}$$
    - บนเครือข่าย **10GbE ทั่วไป (`1.25 GB/s`):** ใช้เวลาส่งถ่าย $\frac{1.88}{1.25} \approx \mathbf{1.4\text{–}1.5\text{ วินาที}}$ ต่อคำขอ ซึ่งทำลาย `TTFT < 800 ms` ทันที (จึง **ห้าม** ทำ Disaggregated PD บน 10GbE!)
    - บนเครือข่าย **400GbE RDMA / InfiniBand (`50 GB/s`):** ใช้เวลาส่งถ่ายเพียง $\frac{1.88}{50} \approx \mathbf{35\text{–}38\text{ ms}}$ (และซ่อนเวลาแฝงได้อีกด้วยการทำ Layer-wise Pipelined Transfer ผ่าน NIXL) ทำให้ยังคงรักษาทั้ง `TTFT < 800 ms` และ `ITL < 30 ms` ได้พร้อมกัน
- **แก้ปัญหาคุณภาพภาษาไทยด้วย Quantization Eval Gate และเปรียบเทียบ Trade-off ระหว่าง AWQ กับ FP8:**
  - ปฏิบัติตามหลักใน *AI Engineering* (Chip Huyen): ห้ามดูแค่ TTFT/TPS แต่ต้องรัน Automated Eval Gate (`eval_thai_quality.py`) วัด **JSON Schema Validity** และ **Thai Domain Accuracy** ก่อน Promote Model Artifact ทุกครั้ง
  - **AWQ INT4 vs Native FP8 Calibration Trade-off:**
    - **INT4-AWQ (`5.22 GiB`, `ITL 23.8 ms`):** อาศัย Activation-Aware Calibration Dataset เพื่อคำนวณ Scaling Factors ของน้ำหนักสำคัญ (Salient Weights) หาก Calibration Set เป็นภาษาอังกฤษล้วน อาจเกิด Salience Drift กับ Subword ภาษาไทยหรือคีย์ JSON ซับซ้อน (แก้ไขเบื้องต้นได้ด้วยการ Re-calibrate AWQ ด้วยชุดข้อมูลภาษาไทยขององค์กร)
    - **Native FP8 (`--quantization fp8 --kv-cache-dtype fp8`, `~8.11 GiB`, `ITL 29.2 ms`):** บนการ์ด Ada Lovelace (L4) / Hopper (H100) ใช้ Dynamic Per-tensor / Per-token FP8 `E4M3` Scaling จึงไวต่อชุดข้อมูล Calibration น้อยกว่ามาก รักษาความแม่นยำภาษาไทยและ JSON ได้ใกล้เคียง BF16 (`>= 99%`) พร้อมลด KV-Cache ลงครึ่งหนึ่ง (`28 KiB/token`) โดยแลกกับ Decode ITL ที่สูงขึ้นเล็กน้อย (`29.2 ms` เทียบกับ `23.8 ms`) และ Throughput ต่ำกว่า AWQ (`1,040` vs `1,450 eff tok/s`)

---

## 9. ตรวจสอบความสำเร็จของบทที่ 3 (Verification Command)

ก่อนเข้าสู่บทที่ 4 ให้รันสคริปต์ตรวจสอบความสมบูรณ์ของบทที่ 3 ด้วยคำสั่งต่อไปนี้:

```bash
bash labs/m3-vllm/verify_m3.sh
```

### 9.1 รายการไฟล์ส่งมอบใน [`labs/m3-vllm/`](../labs/m3-vllm/) (Deliverables)
- `start_vllm_baseline.sh` — สคริปต์รัน `vLLM` V1 โหมด Baseline (ปิด APC: `--no-enable-prefix-caching`; รองรับ `--local-cpu`, `--local-rtx4050` และ `--cloud-gpu`)
- `start_vllm_optimized.sh` — สคริปต์รัน `vLLM` V1 โหมด Optimized (รองรับ `--local-cpu`, `--local-rtx4050`, `--cloud-gpu` AWQ, และ `--cloud-gpu-fp8` FP8 W+KV)
- `eval_thai_quality.py` — Mini-Lab Quantization Quality Eval Gate สำหรับตรวจภาษาไทยและ Structured JSON (`--simulate` / `--live`)
- `run_benchmark_suite.sh` — ชุดทดสอบ Benchmark (TTFT p95, ITL p95, TPS, KV-Cache %, Prefix Hit %, และ Unit Economics ต่อ 1M Tokens รองรับ `--backend`)
- `optimization-report-template.md` — แบบฟอร์มรายงานผลการปรับจูนสำหรับให้ผู้เรียนกรอกผลจริง (พร้อมตัวอย่างเฉลยที่ `examples/optimization-report-sample.md`)
- `verify_m3.sh` — สคริปต์ตรวจสอบความถูกต้องอัตโนมัติของ Module 3 (`--target examples|workspace`)

### 9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] คำนวณ KV-Cache pool ในหน่วย Pure Binary `GiB` บน ECC-usable L4 `22.50 GiB` (`13.82 GiB` / `258,773 tokens` vs `3.135 GiB` / `58,700 tokens` หรือขยายขึ้น **`4.41×`** ด้วยน้ำหนัก AWQ จริง `5.22 GiB`) และรัน `--local-cpu --dry-run` ตรงตามมาตรฐาน `HF_HOME`
- [ ] รัน `bash labs/m3-vllm/run_benchmark_suite.sh --simulate` ได้ผลลัพธ์ L4 `300 GB/s` Roofline (`Config C C=1`: `44.5 tok/s` @ `22.0 ms` ITL, `Config D FP8+FP8KV`: `1,040.0 tok/s` @ `29.2 ms` ITL) และ Unit Economics (`1× L4` Break-even `27.1%`, `-45.7%` @ `u=50%`; `2× L4 HA` Break-even `54.3%`, `-32.2%` @ `u=80%`)
- [ ] กรอกรายงานลงใน `optimization-report-template.md` แล้วตรวจผ่านด้วย `bash labs/m3-vllm/verify_m3.sh --target workspace` (หรือตรวจโครงสร้างและตัวอย่างด้วย `bash labs/m3-vllm/verify_m3.sh`)

### 9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 3 (Curated Verified Resources)
1. **[แหล่งหลัก 3.1]** **`vLLM` Official Documentation — V1 Engine Architecture & Performance Tuning**  
   - URL: https://docs.vllm.ai/en/latest/design/v1/ และ https://docs.vllm.ai/en/latest/configuration/optimization.html  
   - ส่วนที่ควรอ่าน: *Automatic Prefix Caching*, *Chunked Prefill*, *Optimization & Tuning* (ใช้เวลาอ่าน ~3 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 3.2]** **PagedAttention Paper (SOSP '23) — Efficient Memory Management for Large Language Model Serving**  
   - URL: https://arxiv.org/abs/2309.06180  
   - ส่วนที่ควรอ่าน: *Section 3 Memory Waste & Section 4 PagedAttention* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **Anyscale / vLLM Blog — Prefix Caching & Chunked Prefill Tuning**  
   - URL: https://docs.vllm.ai/en/latest/features/automatic_prefix_caching.html  
   - ส่วนที่ควรอ่าน: *How APC Works & Metrics (`prefix_cache_hits_total`)* (ใช้เวลาอ่าน ~1 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ 2025–2026]** **AI Systems Performance Engineering** *(Chris Fregly, O'Reilly 2025)*, **AI Engineering** *(Chip Huyen, O'Reilly 2025 — Eval Gates & Latency/Cost)*, และ **How to Scale Your Model** *(Google DeepMind, 2025 — Roofline & Parallelism Math)*

### Paired Free External Labs & Unseen Drills
สำหรับผู้เรียนตามเส้นทาง [24-Week Hybrid Pathway](../PATHWAY_24_WEEKS.md) (Block 3: W7–W9) แนะนำให้เจาะลึกทฤษฎีและแบบฝึกหัดด้าน Quantization และ LLM Inference Optimization เพิ่มเติมจาก:
- **MIT 6.5940 EfficientML.ai:** https://hanlab.mit.edu/course และ https://efficientml.ai — ศึกษาเชิงลึกเรื่อง **Quantization & LLM Deployment** (AWQ, Weight/Activation Quantization, KV-Cache Compression และ Memory-Bandwidth Optimization) เพื่อเสริมความเข้าใจก่อนทำ Benchmark ใน `labs/m3-vllm/`

---

> **ส่วนที่ 4 — Module 4: AI Gateway, EPP & Multi-Tenant Governance** ([`chapters/04-ai-gateway-governance.md`](../chapters/04-ai-gateway-governance.md))

# บทที่ 4: สถาปัตยกรรม AI Gateway, การจัดเส้นทางอัจฉริยะ และการกำกับดูแลระบบหลายผู้เช่า (AI Gateway, Intelligent Routing & Multi-Tenant Governance)

> **Milestone M4 (สัปดาห์ที่ 7–8):** สร้างชั้นควบคุมกลาง (**Centralized AI Gateway Control Plane**) ด้วย **`LiteLLM Proxy`** และ **Kubernetes Gateway API Inference Extension (`GAIE v1.0.0`: `InferencePool` `v1`, `InferenceObjective` `v1alpha2`, Endpoint Picker - EPP)** เพื่อบังคับใช้โควตา RPM/TPM รายทีม (Virtual Keys), แคชคำตอบด้วย Redis, คัดกรองข้อมูลส่วนบุคคลตามกฎหมาย PDPA แบบ **Layer-1 Fast Regex Pre-Filter** (เลขบัตรประชาชนไทย 13 หลักและเบอร์โทรศัพท์) ในสถาปัตยกรรม Defense-in-Depth ตามมาตรฐาน OWASP LLM Top 10 (2025), และสลับเส้นทางอัตโนมัติ (Automated Failover) เมื่อเอ็นจินหลักเกิดความหน่วงสูงหรือล่ม

---

## สารบัญ (Table of Contents)

1. [Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives-1)
2. [Architecture Overview](#2-architecture-overview-1)
3. [Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math-1)
4. [Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution-1)
5. [Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills-1)
6. [Optimization Exercise](#6-optimization-exercise-1)
7. [Architecture Decision Record (ADR) & Cost/Handoff Documentation](#7-architecture-decision-record-adr--costhandoff-documentation-1)
8. [Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-3)
9. [ตรวจสอบความสำเร็จของบทที่ 4 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-4-verification-command)

---

## 1. Executive Summary & Learning Objectives

ในบทที่ 3 เราได้ปรับจูน `vLLM` V1 Engine จนสามารถทำความเร็วได้ถึง `1,450 tokens/sec` บนการ์ด NVIDIA L4 1 ใบ อย่างไรก็ตาม ในองค์กรที่มีหลายทีม (เช่น ทีมแชตบอตลูกค้า `realtime-team` และทีมประมวลผลเอกสารหลังบ้าน `batch-team`) การอนุญาตให้แอปพลิเคชันของแต่ละทีมยิง HTTP Request ตรงไปที่ `http://vllm-primary-svc:8000` โดยตรงจะทำให้เกิดความล้มเหลวเชิงระบบ 4 ประการทันที:

1. **ปัญหาเพื่อนบ้านส่งเสียงดัง (Noisy Neighbor & Token Starvation):** หากทีม `batch-team` รันสคริปต์สรุปเอกสาร 5,000 ฉบับพร้อมกัน คิว `vllm:num_requests_waiting` จะเต็มทันที ทำให้ลูกค้าจริงที่ใช้งานผ่าน `realtime-team` ต้องรอคิวนานเกิน SLA หรือเกิด Timeout ทั้งระบบ
2. **ความไร้เดียงสาของ Load Balancer แบบดั้งเดิม (KV-Cache Blindness in Round-Robin / Least-Connections):** Kubernetes `Service` มาตรฐาน (`kube-proxy`) หรือ Ingress ทั่วไปกระจายโหลดแบบ Round-Robin โดยไม่รู้เลยว่า Pod ที่ 1 กำลังประมวลผลคำขอที่มี Context ยาว 4,096 โทเคนจน `vllm:kv_cache_usage_perc` พุ่งแตะ `98%` ในขณะที่ Pod ที่ 2 เพิ่งประมวลผลคำขอสั้นๆ เสร็จและมี KV-Cache ว่างถึง `85%`
3. **ความเสี่ยงด้านกฎหมายคุ้มครองข้อมูลส่วนบุคคล (PDPA / PII Data Leakage):** ผู้ใช้มักเผลอพิมพ์เลขบัตรประจำตัวประชาชนไทย 13 หลัก หรือหมายเลขโทรศัพท์มือถือลงในช่องแชต หากไม่มีชั้น Pre-call Guardrail คอยตรวจจับและแปลงเป็น `<THAI_ID_REDACTED>` ก่อนส่งเข้าโมเดลหรือส่งออกไปยัง Cloud API ภายนอก องค์กรจะมีความผิดตาม พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล (PDPA) และขัดต่อมาตรฐาน **OWASP Top 10 for LLM Applications (2025)**
4. **จุดเดียวที่ทำให้ระบบล่ม (Single Point of Failure & Retry Storms):** เมื่อ `vllm-primary-svc` เกิดอาการค้าง (Blackhole / Latency Spike) หากไคลเอนต์แต่ละตัวตั้งค่า Retry กันเองโดยไม่มีการควบคุม (Uncoordinated Retries) จะเกิดพายุคำขอซ้ำ (Retry Storm) ที่ถล่มซ้ำเติมคลัสเตอร์จนล่มทั้งหมด

### วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)

เมื่อจบบทเรียนนี้ คุณจะสามารถ:
- ออกแบบและติดตั้ง **`LiteLLM Proxy`** ร่วมกับ **PostgreSQL** (เก็บ Virtual Keys และงบประมาณรายทีม) และ **Redis** (เก็บ Distributed Rate Limit Counters และ Exact/Semantic Cache) บน Kubernetes
- อธิบายสถาปัตยกรรมและกลไกการให้คะแนนของ **Kubernetes Gateway API Inference Extension (`GAIE v1.0.0`)** (`InferencePool` `v1`, **`InferenceObjective` `inference.networking.x-k8s.io/v1alpha2`**, และ **Endpoint Picker - EPP**) ที่อ่านเมทริกซ์ `vllm:kv_cache_usage_perc` และ `vllm:num_requests_waiting` เพื่อเลือก Pod ที่เหมาะสมที่สุด รวมถึงข้อควรแลกเปลี่ยนแบบ Double-Proxy (`LiteLLM → Envoy/EPP → vLLM`)
- เขียนและทดสอบระบบคัดกรองข้อมูลส่วนบุคคล (**PDPA PII Masking Guardrail**) ที่ตรวจสอบเลขบัตรประชาชนไทย 13 หลัก (พร้อมสมการตรวจสอบ Checksum Modulo-11) และเบอร์โทรศัพท์ไทย
- สร้างและรัน **`mock_vllm_server`** (เซิร์ฟเวอร์จำลองการสตรีม SSE ที่ใช้ RAM น้อยกว่า `80 MB` ต่อ Pod และส่งออก Prometheus V1 metrics ครบทุกตัว) เพื่อจำลองการทำ Multi-Replica Failover และ Chaos Testing บนเครื่อง Local 16GB RAM ได้โดยไม่เกิด OOM
- เขียนชุดทดสอบอัตโนมัติ (`tests/test_gateway_resilience.py`) เพื่อพิสูจน์การทำงานของ Rate Limit (`HTTP 429`), PII Redaction (`<THAI_ID_REDACTED>`), Cache Hit, และ Primary-to-Secondary Automated Failover ภายในเวลา `< 3.5 วินาที`

---

## 2. Architecture Overview

### 2.1 สถาปัตยกรรมระบบเต็มรูปแบบ: `LiteLLM Proxy` + `Kubernetes Gateway API Inference Extension (EPP)`

ในระบบ AI Platform ระดับองค์กร เราแบ่งความรับผิดชอบของชั้น Gateway ออกเป็น 2 เลเยอร์ที่ทำงานประสานกันอย่างชัดเจน:
1. **Business & Governance Gateway Layer (`LiteLLM Proxy` บนพอร์ต `4000`):** รับผิดชอบด้านการยืนยันตัวตนด้วย Virtual Key (`sk-realtime-...`, `sk-batch-...`), การจำกัดโควตา RPM/TPM รายทีม, การทำ PDPA PII Masking, การทำ Response Caching บน Redis, และการทำ Cross-Deployment Failover (เช่น สลับจากคลัสเตอร์หลัก `vllm-primary-svc:8000` ไปยังคลัสเตอร์สำรอง `vllm-secondary-svc:8000`)
2. **Inference-Aware Load Balancing Layer (`Gateway API Inference Extension / EPP`):** รับผิดชอบการจัดเส้นทางระดับ Pod-to-Pod ภายในกลุ่ม `InferencePool` เดียวกัน โดยอ่านค่าความหนาแน่นของ KV-Cache, คิวรอ, และ Prefix Cache Affinity จากแต่ละ Pod

```mermaid
flowchart TB
    subgraph Clients["Multi-Tenant Applications"]
        RT["Realtime Chat App\n(Key: sk-realtime-team, Priority: Critical)"]
        BT["Batch Document Worker\n(Key: sk-batch-team, RPM Limit: 10)"]
    end

    subgraph GovernanceLayer["AI Governance Layer (Namespace: ai-platform)"]
        subgraph LiteLLMPod["LiteLLM Proxy Gateway (litellm-gateway-svc:4000)"]
            Auth["Virtual Key Auth & Budget Enforcer"]
            PIIGuard["Pre-Call PDPA PII Guardrail\n(13-Digit Thai ID & Phone Redaction)"]
            CacheMod["Exact/Prefix Cache Lookup"]
            Router["Resilience Router\n(Stream Timeout: 3.0s, Max Retries: 0)"]
        end
        Redis[("Redis 7 (redis-svc:6379)\nRate Limit Counters & Response Cache")]
        Postgres[("PostgreSQL 16 (postgres-svc:5432)\nVirtual Keys & Spend Logs")]
    end

    subgraph K8sInferenceExt["Kubernetes Gateway API Inference Extension (GAIE v1.0.0)"]
        InfModel["CRD: InferenceObjective v1alpha2 (qwen-tier-realtime, priority: 100)"]
        InfPool["CRD: InferencePool v1 (vllm-qwen-pool)"]
        EPP["Endpoint Picker (EPP v1.0.0)\nScores: KV-Cache % + Waiting Queue + Prefix Affinity"]
    end

    subgraph ServingBackends["Model Serving Backends (vLLM V1 / mock_vllm_server)"]
        Primary["Primary Backend (vllm-primary-svc:8000)\nMetrics: vllm:kv_cache_usage_perc, vllm:num_requests_waiting"]
        Secondary["Secondary Fallback Backend (vllm-secondary-svc:8000)\nWarm Standby / DR Replica"]
    end

    RT & BT -->|"POST /v1/chat/completions"| Auth
    Auth <--> Postgres
    Auth <-->|"Check RPM/TPM"| Redis
    Auth --> PIIGuard
    PIIGuard --> CacheMod
    CacheMod <-->|"Cache Hit (<15ms)"| Redis
    CacheMod -->|"Cache Miss"| Router
    Router -->|"Primary Route"| InfModel
    InfModel --> InfPool
    InfPool <-->|"ext_proc gRPC"| EPP
    EPP -->|"Route to Lowest KV/Queue Pod"| Primary
    Primary -.->|"Scrape /metrics"| EPP
    Router -.->|"Automated Fallback on 5xx / Timeout > 3s"| Secondary
```

### 2.2 กลไกการทำงานของ Kubernetes Gateway API Inference Extension (`InferencePool` v1, `InferenceObjective`, และ `EPP`)

ทำไม Kubernetes `Service` มาตรฐานถึงไม่เพียงพอสำหรับเวิร์กโหลด LLM?
ในเว็บแอปพลิเคชันทั่วไป คำขอ HTTP แต่ละรายการใช้เวลาประมวลผลใกล้เคียงกัน (เช่น 10–50 ms) และใช้หน่วยความจำน้อยมาก แต่ในระบบเสิร์ฟ LLM:
- คำขอที่ 1 อาจเป็นคำถามสั้นๆ 20 โทเคน ใช้เวลา 150 ms
- คำขอที่ 2 อาจแนบเอกสารสัญญา 4,000 โทเคนและสั่งเขียนโค้ดยาว 1,000 โทเคน ใช้เวลา 18 วินาทีและกินพื้นที่ KV-Cache บนการ์ดจอไปกว่า 280 MB

โครงการมาตรฐานของชุมชน Kubernetes ชื่อ **Gateway API Inference Extension (`GAIE v1.0.0`)** จึงแยกหน้าที่ผ่าน Custom Resource Definitions (CRDs) 2 ตัว และคอมโพเนนต์การจัดเส้นทางอัจฉริยะ 1 ตัว:

1. **`InferenceObjective` (`inference.networking.x-k8s.io/v1alpha2`, ชุด Experimental CRD ของ GAIE `v1.0.0`):**
   - ผูกนโยบายลำดับความสำคัญของเวิร์กโหลดเข้ากับ `spec.poolRef` (เอกพจน์) โดยใช้ค่า **`priority`** แบบมีเครื่องหมาย (Signed Priority) และจับคู่คำขอผ่านเฮดเดอร์ `x-gateway-inference-objective` (`qwen-tier-realtime` / `qwen-tier-batch`):
     - **`priority: 100` (บวก = Critical):** สำหรับทราฟฟิก `realtime-team` ที่ต้องได้รับบริการเสมอ
     - **`priority: -10` (ลบ = Sheddable):** สำหรับทราฟฟิก `batch-team` ซึ่งหากคลัสเตอร์มีค่า `vllm:kv_cache_usage_perc` ทะลุเกณฑ์วิกฤต (เช่น `> 85%`) ตัว EPP จะปฏิเสธคำขอระดับ Sheddable ทันที (Load Shedding) เพื่อสงวนพื้นที่ KV-Cache ไว้ให้คำขอระดับ Critical!
   - *(หมายเหตุเปรียบเทียบ `llm-d`: ในคลัสเตอร์สาย Red Hat / `llm-d` จะใช้ CRD ชื่อ `llm-d.ai/v1` `InferenceObjective` ที่มีฟิลด์พหูพจน์ `spec.poolRefs` คู่กับ `llm-d/llm-d-router` แทน — ในหนังสือเล่มนี้เรายึดมาตรฐาน Upstream Kubernetes SIGs GAIE `v1.0.0` เพื่อให้ CRD, RBAC และอิมเมจ `epp:v1.0.0` ตรงกัน 100%)*
2. **`InferencePool` (`inference.networking.k8s.io/v1` — ทีมแพลตฟอร์มเป็นผู้กำหนด):**
   - จัดกลุ่ม Pod ของ `vLLM` ที่เสิร์ฟโมเดลพื้นฐานตัวเดียวกันเข้าด้วยกัน และผูกเข้ากับบริการ **Endpoint Picker (EPP)**
3. **Endpoint Picker (`EPP` — ExtProc Filter):**
   - ทำงานเป็น External Processing (`ext_proc`) ร่วมกับ Envoy / Gateway โดยคอยดึงค่า Prometheus metrics จากทุก Pod ใน `InferencePool` ทุกๆ 50–200 มิลลิวินาที ได้แก่:
     - `vllm:kv_cache_usage_perc` (สัดส่วนการใช้พื้นที่ KV-Cache 0.0–1.0)
     - `vllm:num_requests_waiting` (จำนวนคำขอที่ติดคิวรอ)
     - ตาราง Prefix Cache Hash ของแต่ละ Pod เพื่อส่งคำขอที่มี System Prompt เดียวกันไปยัง Pod ที่มีบล็อกนั้นแคชไว้แล้ว (**Prefix-Cache-Aware Affinity Routing**)

---

## 3. Core Theory & Deep-Dive Engineering Math

### 3.1 สมการการให้คะแนนของ Endpoint Picker (EPP Routing Score Math)

เมื่อคำขอใหม่เข้ามาที่ Gateway ตัว **Endpoint Picker (EPP)** จะคำนวณคะแนนความเหมาะสม $S(i)$ ของแต่ละ Pod $i \in \{1, \dots, N\}$ ใน `InferencePool` โดยผสมผสานปัจจัยทั้ง 3 ด้านเข้าด้วยกัน:

$$S(i) = w_{\text{prefix}} \cdot \text{HitRatio}_i(\text{prompt}) - w_{\text{queue}} \cdot \left(\frac{Q_i}{Q_{\text{max}}}\right) - w_{\text{kv}} \cdot K_i$$

โดยที่:
- $\text{HitRatio}_i(\text{prompt}) \in [0, 1]$ คือสัดส่วนของบล็อกใน Prompt ที่มีอยู่แล้วใน Prefix Cache ของ Pod $i$
- $Q_i = \texttt{vllm:num\_requests\_waiting}_i$ คือจำนวนคำขอที่รอคิวอยู่ใน Pod $i$ (หารด้วยค่าอ้างอิง $Q_{\text{max}}$ เช่น $32$)
- $K_i = \texttt{vllm:kv\_cache\_usage\_perc}_i \in [0, 1]$ คือสัดส่วนการใช้พื้นที่ KV-Cache ปัจจุบันของ Pod $i$
- $w_{\text{prefix}}, w_{\text{queue}}, w_{\text{kv}}$ คือน้ำหนักความสำคัญ (เช่น $w_{\text{prefix}} = 2.0, w_{\text{queue}} = 3.0, w_{\text{kv}} = 2.5$)

> [!NOTE]
> สมการ $S(i)$ ข้างต้นเป็น **โมเดลเชิงประกอบการศึกษา (Instructional Composite Heuristic)** ที่สรุปพฤติกรรมของ Pluggable Scorer ใน **Gateway API Inference Extension (GAIE) Endpoint Picker (`epp`)** ซึ่งในโปรเจกต์จริงใช้ Pipeline ของ Scorer และ Filter หลายตัวที่ปรับจูนน้ำหนักได้แยกกัน (เช่น Prefix Cache Scorer, Queue Depth Scorer, และ KV-Cache Utilization Scorer)

#### ตัวอย่างการคำนวณเปรียบเทียบระหว่าง Round-Robin กับ EPP
สมมติว่ามีคำขอ RAG ที่มี System Prompt ยาว 2,048 โทเคนเข้ามา โดยมี Pod 2 ตัวดังนี้:
- **Pod 1:** เพิ่งรับคำขอใหญ่เข้าไปจนคิวรอ $Q_1 = 16$ คำขอ ($Q_1 / 32 = 0.50$), ใช้พื้นที่ KV-Cache ไปแล้ว $K_1 = 0.90$ ($90\%$), และมี Prefix Cache Hit $\text{HitRatio}_1 = 0.80$
  $$S(1) = 2.0(0.80) - 3.0(0.50) - 2.5(0.90) = 1.60 - 1.50 - 2.25 = \mathbf{-2.15}$$
- **Pod 2:** มีคิวรอ $Q_2 = 0$ คำขอ, ใช้พื้นที่ KV-Cache เพียง $K_2 = 0.20$ ($20\%$), และมี Prefix Cache Hit $\text{HitRatio}_2 = 0.80$
  $$S(2) = 2.0(0.80) - 3.0(0.00) - 2.5(0.20) = 1.60 - 0.00 - 0.50 = \mathbf{+1.10}$$

หากใช้ Round-Robin คำขอนี้อาจถูกส่งไปหา **Pod 1** ซึ่งกำลังจะเกิด Preemption Thrashing ทันที แต่ **EPP** จะเลือก **Pod 2** ($S(2) = +1.10 > S(1) = -2.15$) ทำให้คำขอนี้ได้ทั้ง Prefix Cache Hit และไม่ต้องรอคิว!

### 3.2 คณิตศาสตร์ความคุ้มค่าของ Response Caching บน AI Gateway (Cache Hit Savings Math)

นอกจากการทำ Prefix Caching ระดับบล็อกภายใน `vLLM` แล้ว การทำ **Exact/Semantic Response Caching** ด้วย Redis ที่ชั้น `LiteLLM Proxy` ช่วยให้คำถามที่ซ้ำกัน 100% (เช่น คำถามพบบ่อย FAQ, การตรวจสอบสถานะมาตรฐาน, หรือการรันชุดทดสอบซ้ำ) สามารถตอบกลับจาก Redis ได้ทันทีภายในเวลา **$L_{\text{cache}} \approx 5\text{ ms}$** โดยไม่ต้องเรียกใช้ GPU เลยแม้แต่น้อย

กำหนดให้:
- $h \in [0, 1]$ = อัตราการเกิด Gateway Cache Hit (เช่น $h = 0.25$ หรือ $25\%$)
- $L_{\text{GPU}}$ = เวลาแฝงเฉลี่ยเมื่อประมวลผลผ่าน GPU (เช่น TTFT `640 ms`)
- $C_{\text{GPU}}$ = ต้นทุนต่อ 1 ล้านโทเคนเมื่อรันบน GPU (เช่น `$0.33 / 1M tokens` จากบทที่ 3)

เราสามารถคำนวณ **เวลาแฝงเฉลี่ยสุทธิ ($L_{\text{eff}}$)** และ **ความจุคลัสเตอร์ที่เพิ่มขึ้นสุทธิ ($T_{\text{eff}}$)** ได้ดังนี้:
$$L_{\text{eff}} = h \cdot L_{\text{cache}} + (1 - h) \cdot L_{\text{GPU}}$$
$$T_{\text{eff}} = \frac{T_{\text{GPU}}}{1 - h}, \qquad C_{\text{eff}} = (1 - h) \cdot C_{\text{GPU}} + C_{\text{Redis\_overhead}}$$

**ตัวอย่างตัวเลขจริง:** ที่อัตรา Cache Hit $h = 0.25$ ($25\%$):
- เวลาแฝงเฉลี่ยลดลงจาก $640\text{ ms}$ เหลือ:
  $$L_{\text{eff}} = 0.25(5\text{ ms}) + 0.75(640\text{ ms}) = 1.25 + 480 = \mathbf{481.25\text{ ms}}\text{ (เร็วขึ้น 24.8\%)}$$
- คลัสเตอร์การ์ด L4 ที่เคยรับได้ $1,450\text{ tokens/sec}$ จะรองรับปริมาณงานระดับแอปพลิเคชันได้เพิ่มขึ้นเป็น:
  $$T_{\text{eff}} = \frac{1,450}{1 - 0.25} = \mathbf{1,933.3\text{ tokens/sec}}\text{ (+33.3\% Capacity โดยไม่ต้องซื้อการ์ดจอเพิ่ม)}$$

### 3.3 คณิตศาสตร์พายุการลองซ้ำ (Retry Amplification Math) และการตั้งค่า Failover อย่างปลอดภัย

ในสถาปัตยกรรมที่มีหลายเลเยอร์ (Client SDK → API Gateway → Service Mesh → Backend) หากแต่ละเลเยอร์ตั้งค่า `max_retries = 3` ซ้อนกันโดยไม่ประสานงานกัน (Nested Retries) เมื่อ Backend เกิดความหน่วงชั่วขณะ จำนวนคำขอที่กระแทกใส่ GPU จะทวีคูณแบบเลขชี้กำลัง:
$$M_{\text{nested}} = \prod_{k=1}^{L} (1 + R_k)$$
เช่น หากทั้ง Client SDK ($R_1 = 3$), LiteLLM Gateway ($R_2 = 3$), และ Envoy ($R_3 = 3$) ต่างทำ Retry ของตัวเอง คำขอที่ล้มเหลว 1 รายการจะขยายตัวกลายเป็น $(1+3) \times (1+3) \times (1+3) = \mathbf{64\text{ คำขอ}}$ ถล่มใส่คลัสเตอร์ GPU ทันที!

#### กฎการออกแบบ Failover สำหรับ AI Gateway (Anti-Retry-Storm Design)
1. **ทำ Failover แบบ Single Attempt ที่ชั้น AI Gateway (`LiteLLM Proxy`):** บังคับให้ Client SDK ตั้ง `max_retries = 0` และตั้ง **`num_retries: 0`** ใน `router_settings` เพื่อให้ทันทีที่ Primary หมดเวลา **`stream_timeout: 3.0s`** ระบบจะตัดสายและส่งต่อไปยังกลุ่มสำรอง (`fallbacks: [{"qwen2.5-7b": ["qwen2.5-7b-secondary"]}, {"qwen2.5-7b-batch": ["qwen2.5-7b-secondary"]}]`) โดยไม่เสียเวลารอ Timeout ซ้ำอีกรอบบน Pod ที่กำลังค้าง! (หากตั้ง `num_retries: 1` การส่งซ้ำจะใช้เวลา $> 6$ วินาทีก่อนถึง Fallback)
2. **กำหนดงบประมาณการลองซ้ำ (Retry Budget):** หากอัตราส่วนของคำขอที่เป็นการ Retry เกิน $10\%$ ของทราฟฟิกทั้งหมด หรือ Backend หลักล้มเหลวติดต่อกันเกิน `allowed_fails: 3` ภายใน 60 วินาที ให้เปิด **Circuit Breaker (`cooldown_time: 30`)** เพื่อส่งทราฟฟิกตรงไปยัง `vllm-secondary-svc` ทันทีโดยไม่ต้องเสียเวลารอ Timeout ซ้ำ
3. **แยก `stream_timeout` (TTFT Timeout) ออกจาก `timeout` รวม:** ในการสตรีมคำตอบ LLM การสร้างคำตอบทั้งหมดอาจใช้เวลา 15 วินาที แต่โทเคนแรก (TTFT) ต้องมาภายใน **3.0 วินาที** ดังนั้นใน `litellm_config.yaml` เราจึงตั้ง `stream_timeout: 3.0` เพื่อให้สลับไปหาเรพลิกาสำรองทันทีหากเรพลิกาหลักไม่ส่งโทเคนแรกออกมาภายใน 3 วินาที!
4. **Exponential Backoff + Full Jitter และ Idempotency (สำหรับงาน Batch):** ในกรณีของ `tier-batch` หรือ Client ที่จำเป็นต้องลองซ้ำหลังเจอ `HTTP 429` ห้ามยิงซ้ำทันทีพร้อมกัน (Thundering Herd) แต่ต้องหน่วงเวลาแบบ Exponential Backoff + Full Jitter ($t_{\text{wait}} = \text{random}(0, \min(t_{\text{cap}}, t_{\text{base}} \cdot 2^{\text{attempt}}))$) และส่ง `X-Request-ID` / `Idempotency-Key` เพื่อไม่ให้ Gateway คิดเงินหรือเขียน Audit Log ซ้ำซ้อน

### 3.4 คณิตศาสตร์การตรวจสอบเลขบัตรประชาชนไทย 13 หลัก (PDPA PII Masking & OWASP LLM Top 10 2025)

ตามมาตรฐาน **OWASP Top 10 for LLM Applications (2025)** ความเสี่ยงอันดับต้นๆ ได้แก่ **LLM02:2025 Sensitive Information Disclosure** (การที่ข้อมูลส่วนบุคคลหลุดเข้าไปในโมเดลหรือแคช) และ **LLM10:2025 Unbounded Consumption** (การถูกโจมตีจนทรัพยากรเต็มหรือค่าใช้จ่ายบานปลาย)

สำหรับประเทศไทย ข้อมูลส่วนบุคคลที่สำคัญที่สุดตาม **พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล (PDPA)** คือ **เลขประจำตัวประชาชนไทย 13 หลัก** ($d_1 d_2 d_3 d_4 d_5 d_6 d_7 d_8 d_9 d_{10} d_{11} d_{12} d_{13}$) และหมายเลขโทรศัพท์มือถือ 10 หลัก (`06x`, `08x`, `09x`)

#### อัลกอริทึมและสมการ Modulo-11 ของเลขบัตรประชาชนไทย 13 หลัก
เพื่อให้ตัวกรอง PII มีความแม่นยำสูงและอธิบายหลักการตรวจสอบได้ครบถ้วน โครงสร้างเลขบัตรประชาชนไทย 13 หลักมีหลักที่ 13 ($d_{13}$) เป็นหลักตรวจสอบ (Check Digit) ที่คำนวณจาก 12 หลักแรกตามสมการ:
$$S = \sum_{i=1}^{12} d_i \times (14 - i)$$
$$d_{13} = \bigl(11 - (S \bmod 11)\bigr) \bmod 10$$

**ตัวอย่างการคำนวณจริง:** สมมติเลข 12 หลักแรกคือ `1-1007-01234-56-?`
1. คูณแต่ละหลักด้วยน้ำหนัก $13, 12, \dots, 2$:
   $$S = (1\times13) + (1\times12) + (0\times11) + (0\times10) + (7\times9) + (0\times8) + (1\times7) + (2\times6) + (3\times5) + (4\times4) + (5\times3) + (6\times2)$$
   $$S = 13 + 12 + 0 + 0 + 63 + 0 + 7 + 12 + 15 + 16 + 15 + 12 = 165$$
2. หาเศษจากการหารด้วย 11:
   $$165 \bmod 11 = 0$$
3. คำนวณหลักที่ 13 ($d_{13}$):
   $$d_{13} = (11 - 0) \bmod 10 = 11 \bmod 10 = \mathbf{1}$$
   ดังนั้นเลขบัตรที่ถูกต้องตาม Checksum คือ `1-1007-01234-56-1`

ในชั้น Guardrail ของ AI Gateway เราออกแบบ **`PDPAPIIMasker`** เป็น **Layer-1 Fast Regex Pre-Filter & Non-Streaming Output Redactor** ภายในสถาปัตยกรรม **Defense-in-Depth**:
- **Pre-Normalization ป้องกันการเลี่ยงตัวกรอง:** ก่อนรัน Regex ระบบจะทำ `unicodedata.normalize("NFKC", text)`, ลบอักขระซ่อน Zero-width (`\u200b\u200c\u200d\ufeff`), แปลงเลขไทย (`๐-๙` → `0-9`), และปรับ en/em-dashes (`–—−` → `-`) เพื่อให้จับรูปแบบหลบเลี่ยง เช่น `๑-๑๐๐๗-๐๑๒๓๔-๕๖-๑` หรือ `11007\u200b01234561` ได้ครบถ้วน
- **ใช้ Digit Boundaries แทน `\b` สำหรับภาษาไทยที่ไม่มีช่องว่าง:** ใน Python Unicode regex อักษรไทยถือเป็น `\w` ทำให้ `\b` ล้มเหลวเมื่อเลขบัตรพิมพ์ติดกับคำไทย (เช่น `เลขบัตร1100701234561ครับ`) เราจึงใช้ **`(?<!\d)[1-8](?:[-\s]?\d{4}[-\s]?\d{5}[-\s]?\d{2}[-\s]?\d|\d{12})(?!\d)`** เพื่อแปลงเป็น **`<THAI_ID_REDACTED>`** ทันที (รองรับทั้งโหมด Fail-safe เริ่มต้นและ `strict_checksum=True`)
- **คัดกรองเบอร์โทร + Output Hook + ขอบเขต Defense-in-Depth:** แปลงเบอร์มือถือไทย (`06x`/`08x`/`09x` และ `+66`) เป็น **`<THAI_PHONE_REDACTED>`** ทั้งขาเข้า (`async_pre_call_hook`) และขาออก Non-streaming (`async_post_call_success_hook`), รองรับ OpenAI Multimodal Content Parts และรักษา `content: None` ของ Tool Call — **ข้อควรระวังเชิง Production:** Layer-1 Regex ไม่ใช่การรับประกัน PDPA 100% เพียงลำพัง ระบบองค์กรต้องซ้อน **Layer-2** (Multilingual NER เช่น Presidio/WangchanBERTa สำหรับชื่อ-ที่อยู่) และ **Layer-3** (Sliding-window SSE chunk buffer ขนาด ~24 ตัวอักษรสำหรับ Streaming output + Immutable Audit Log)

---

## 4. Hands-on Lab (Dual-Path Execution)

แล็บในบทที่ 4 ออกแบบให้คุณสามารถทดสอบระบบ AI Gateway, การจำกัดโควตา RPM/TPM, การทำ PDPA PII Redaction, และการสลับเส้นทางอัตโนมัติ (Primary → Secondary Failover) ได้ 100% บนเครื่อง Local 16GB RAM โดยใช้เซิร์ฟเวอร์จำลองความเร็วสูง **`mock_vllm_server`** ที่กิน RAM น้อยกว่า `80 MB` ต่อโปรเซส และส่งออก Prometheus metrics ตรงตาม `vLLM` V1 ทุกประการ

### 4.1 โครงสร้างไฟล์ใน `labs/m4-gateway/`

```text
labs/m4-gateway/
├── .env.example                                    # เทมเพลต Secret (VLLM_API_KEY, LITELLM_MASTER_KEY, LITELLM_SALT_KEY, DATABASE_URL)
├── mock_vllm_server/
│   ├── __init__.py
│   ├── app.py                                      # เซิร์ฟเวอร์จำลอง vLLM V1 (<80MB RAM, SSE Streaming, Chaos Injection, V1 Metrics)
│   ├── pdpa_guardrail.py                           # โมดูล Single Source of Truth สำหรับ PDPA Masking (+66, Multimodal, Checksum) และ LiteLLM Callback
│   └── Dockerfile                                  # Multi-stage Docker build ด้วย uv (UID 10001, HF_HOME=/cache/huggingface)
├── litellm_config.yaml                             # ไฟล์ตั้งค่า LiteLLM Proxy (Local Direct default + extra_headers + Redis fail-open + PDPA)
├── k8s/
│   ├── gateway-stack.yaml                          # Core K8s Stack 14 Docs (Mock vLLM, LiteLLM+ConfigMap+InitJob, Bounded Redis, Postgres StatefulSet)
│   ├── inference-extension-v1.yaml                 # GAIE v1.0.0 CRDs 8 Docs (EPP v1.0.0 + RBAC, InferencePool v1, InferenceObjective v1alpha2)
│   ├── litellm-gaie-epp-overlay.yaml               # Optional Overlay: สลับ api_base ของ LiteLLM ไปผ่าน ai-inference-gateway:8080/v1 (GAIE EPP)
│   ├── network-policies.yaml                       # Zero-Trust NetworkPolicies (กั้น Traffic ตรงเข้า vLLM/Redis/Postgres)
│   ├── litellm-ha-patch.yaml                       # Optional HA Patch (LiteLLM 2 replicas + PDB สำหรับ 32GB/Prod)
│   ├── kyverno-policies.yaml                       # Optional Admission Gate (Kyverno ClusterPolicies: Non-root, contains() Revision, !*:latest & *:*)
│   └── gateway-api-route.yaml                      # Optional Overlay: Gateway + HTTPRoute (inference.networking.k8s.io) + ServiceMonitor (release: monitoring)
├── tests/
│   └── test_gateway_resilience.py                  # ชุดทดสอบอัตโนมัติ (Rate Limit 429, Thai ID/Phone/Multimodal Redaction, Cache Hit, Failover)
├── docs/
│   └── adr-003-ai-gateway-and-inference-routing.md # เอกสารการตัดสินใจทางสถาปัตยกรรมฉบับที่ 3 (ADR-003)
├── verify_m4.sh                                    # สคริปต์ตรวจวัดผลอัตโนมัติประจำบทที่ 4 (VERIFY_MODE=static|cluster)
└── verify_netpol_live.sh                           # สคริปต์ทดสอบ Zero-Trust NetworkPolicy บนคลัสเตอร์ Cilium จริง (--dry-run | live)
```

---

### Path A: No-GPU Local Path (\$0 — รันด้วย `mock_vllm_server` บนเครื่อง Local 16GB RAM)

> [!IMPORTANT]
> **ทำไมเราจึงใช้ `mock_vllm_server` ในบทที่ 4–6 บนเครื่อง Local?**
> ในบทที่ 4 เราต้องรัน Backend อย่างน้อย **2 เรพลิกาพร้อมกัน** (`vllm-primary-svc:8000` และ `vllm-secondary-svc:8000`) ร่วมกับ Gateway, Redis, และ Postgres หากเราโหลดโมเดล `vLLM` จริง 2 Pod บนเครื่อง Local 16GB RAM เครื่องจะเกิด OOM ทันที ดังนั้นเราจึงสร้าง `labs/m4-gateway/mock_vllm_server/app.py` ซึ่งจำลองพฤติกรรม OpenAI `/v1/chat/completions` (ทั้งแบบ JSON ปกติและ SSE Streaming), จำลองความหน่วง TTFT/ITL, รองรับการฉีดความล้มเหลว (`/admin/chaos`), และส่งออก Prometheus V1 metrics ครบชุดตรงตาม `vLLM` V1 ในบทที่ 3 (`vllm:kv_cache_usage_perc`, `vllm:num_requests_running`, `vllm:num_requests_waiting`, `vllm:prefix_cache_hits_total`, `vllm:prefix_cache_queries_total`, `vllm:num_preemptions_total`, `vllm:time_to_first_token_seconds_bucket`, `vllm:inter_token_latency_seconds_bucket` พร้อม Alias `vllm:time_per_output_token_seconds_bucket`, และ `vllm:generation_tokens_total`) โดยใช้ RAM น้อยกว่า `80 MB`!

#### ขั้นตอนที่ 1: ตรวจสอบไฟล์ตั้งค่า `litellm_config.yaml` และ Kubernetes Manifests (`k8s/gateway-stack.yaml`)

ตรวจสอบการกำหนดค่าโมเดลหลัก-สำรอง, โควตารายทีม, และ PDPA Guardrail ใน `labs/m4-gateway/litellm_config.yaml` (รันจากรากของคลังโค้ด):

```bash
head -n 85 labs/m4-gateway/litellm_config.yaml
```

สังเกตจุดสำคัญใน `litellm_config.yaml`:
1. **`model_list`** กำหนดกลุ่มโมเดลหลัก `qwen2.5-7b` (`120 RPM`) และกลุ่ม `qwen2.5-7b-batch` (`10 RPM`, `25,000 TPM`) ชี้ไปที่ `http://vllm-primary-svc.ai-platform.svc.cluster.local:8000/v1` (**Zero-CRD Local Direct Default** สำหรับ Kind 16GB RAM) พร้อมแนบ **`extra_headers: {"x-gateway-inference-objective": "qwen-tier-realtime" | "qwen-tier-batch"}`** เมื่อต้องการเปิดใช้งาน GAIE EPP ให้แพตช์ด้วย `k8s/litellm-gaie-epp-overlay.yaml` เพื่อสลับ `api_base` ไปยัง `http://ai-inference-gateway.ai-platform.svc.cluster.local:8080/v1` ส่วนกลุ่มโมเดลสำรอง `qwen2.5-7b-secondary` ชี้ไปที่ `http://vllm-secondary-svc.ai-platform.svc.cluster.local:8000/v1` (แยก Label `inference-pool: vllm-qwen-pool-secondary` ออกจาก Primary เพื่อไม่ให้ EPP ส่งทราฟฟิกปกติไปปะปนใน DR Warm-Standby)
2. **`router_settings`** ตั้งค่า `fallbacks` ให้ทั้ง `qwen2.5-7b` และ `qwen2.5-7b-batch` สลับไป `qwen2.5-7b-secondary`, `timeout: 10.0`, `stream_timeout: 3.0`, **`num_retries: 0`** (Failover ทันทีหลัง `stream_timeout`), และ `cooldown_time: 30`
3. **`litellm_settings` & `general_settings`** เปิดใช้งาน `cache: true` ผ่าน `redis-svc:6379` (ตั้ง `socket_timeout: 2.0`, `redis_startup_check: false` เพื่อ Fail-open และจำกัด `--maxmemory 96mb --maxmemory-policy allkeys-lru` บน Redis พร้อมปรับ Postgres เป็น **`StatefulSet`** เพื่อกัน RWO multi-attach deadlock), เปิด `require_auth_for_metrics_endpoint: false`, และลงทะเบียน Layer-1 PDPA Callback **`callbacks: ["pdpa_guardrail.proxy_handler_instance"]`** ส่วนค่า Secret ทั้งหมดสร้างนอก Git จาก `labs/m4-gateway/.env.example` เข้า Kubernetes `Secret` ชื่อ `litellm-secrets`

#### ขั้นตอนที่ 2: รันชุดทดสอบความทนทานของ Gateway และ `mock_vllm_server` ด้วย `pytest`

เราได้เตรียมชุดทดสอบอัตโนมัติใน `labs/m4-gateway/tests/test_gateway_resilience.py` ซึ่งทดสอบครบทั้ง 5 มิติผ่านตัวจำลองออฟไลน์ `GatewayResilienceRouter`:
1. การส่งออก Prometheus V1 metrics ของ `mock_vllm_server` (`vllm:kv_cache_usage_perc`, `vllm:num_requests_waiting`, `vllm:prefix_cache_hits_total`, `vllm:inter_token_latency_seconds_bucket`)
2. การคัดกรองเลขบัตรประชาชนไทย 13 หลัก (`1100701234561` และ `1-1007-01234-56-1`, รวมถึงตัวเลือก `strict_checksum=True` และข้อความ Multimodal) ให้กลายเป็น `<THAI_ID_REDACTED>` และเบอร์โทรศัพท์ไทย (ทั้ง `08x` และ `+66`) เป็น `<THAI_PHONE_REDACTED>` ก่อนส่งถึง Backend
3. การบังคับใช้โควตา Rate Limit รายทีม เมื่อทีม `batch-team` ส่งคำขอเกินขีดจำกัด RPM จะได้รับ `HTTP 429 Too Many Requests` ทันทีโดยไม่กระทบทีม `realtime-team`
4. การทำงานของ Response Cache ในตัวจำลอง `GatewayResilienceRouter` (คำขอซ้ำครั้งที่ 2 ได้รับเฮดเดอร์ตรวจวัดจาก Simulator คือ `X-Sim-Cache-Hit: true` โดยไม่เรียก Backend ซ้ำ; *หมายเหตุ:* ในคลัสเตอร์ `LiteLLM Proxy` จริงให้สังเกตการตอบจาก Gateway Cache/Logs หรือ Header ของผู้ให้บริการแทน `X-Sim-*` ซึ่งเป็น Inspection Header เฉพาะชุดทดสอบออฟไลน์)
5. การสลับเส้นทางอัตโนมัติ (Automated Failover) เมื่อฉีด Chaos ให้ `vllm-primary-svc` ค้างเกิน `stream_timeout` (หรือคืนค่า HTTP 503) ระบบจะสลับไปรับคำตอบจาก `vllm-secondary-svc` โดยอัตโนมัติ

รันคำสั่งทดสอบทันที:

```bash
./scripts/pytest labs/m4-gateway/tests/test_gateway_resilience.py -v
```

**ผลลัพธ์ที่คาดหวัง (Expected Output เมื่อติดตั้ง `pytest` หรือผ่านตัวรัน Stdlib Fallback):**
```text
============================= test session starts ==============================
collected 8 items

labs/m4-gateway/tests/test_gateway_resilience.py::test_automated_failover_on_primary_latency_spike PASSED [ 12%]
labs/m4-gateway/tests/test_gateway_resilience.py::test_cumulative_histogram_buckets_and_routes PASSED [ 25%]
labs/m4-gateway/tests/test_gateway_resilience.py::test_epp_kv_cache_aware_scoring PASSED [ 37%]
labs/m4-gateway/tests/test_gateway_resilience.py::test_gateway_exact_cache_hit PASSED [ 50%]
labs/m4-gateway/tests/test_gateway_resilience.py::test_mock_vllm_v1_prometheus_metrics PASSED [ 62%]
labs/m4-gateway/tests/test_gateway_resilience.py::test_pdpa_thai_contiguous_normalization_and_output_hook PASSED [ 75%]
labs/m4-gateway/tests/test_gateway_resilience.py::test_pdpa_thai_id_and_phone_redaction PASSED [ 87%]
labs/m4-gateway/tests/test_gateway_resilience.py::test_tenant_rate_limiting_http_429 PASSED [100%]

============================== 8 passed in 0.41s ===============================
```

#### ขั้นตอนที่ 3: ดีพลอย Gateway Stack ลงบนคลัสเตอร์ Kubernetes (`kind`)

หากคลัสเตอร์ `ai-platform-local` รันอยู่ ให้ทำตามลำดับดังนี้ (แยก Core Stack ออกจาก CRD Manifests เพื่อไม่ให้พังหากยังไม่ได้ลง CRDs):
1. สร้างและโหลดอิมเมจ `mock-vllm-server:1.0.0` (Non-root UID `10001`, `HF_HOME=/cache/huggingface`, `readOnlyRootFilesystem: true`) และสร้าง Secret `litellm-secrets` แล้ว Apply Core Stack (`k8s/gateway-stack.yaml`) + Zero-Trust `k8s/network-policies.yaml` (+ `k8s/litellm-ha-patch.yaml` สำหรับเครื่อง 32GB RAM)
2. ติดตั้ง CRDs ของ **Upstream Kubernetes SIGs GAIE (`v1.0.0`)** ทั้งชุด Core (`InferencePool` `v1`) และชุด Experimental (`InferenceObjective` `v1alpha2`) แล้วจึง Apply `k8s/inference-extension-v1.yaml`, `k8s/gateway-api-route.yaml`, และแพตช์ `ConfigMap/litellm-config` ด้วย `k8s/litellm-gaie-epp-overlay.yaml` เพื่อเชื่อมทราฟฟิกเข้า `ai-inference-gateway:8080/v1`

```bash
docker build -t mock-vllm-server:1.0.0 -f labs/m4-gateway/mock_vllm_server/Dockerfile labs/m4-gateway
kind load docker-image mock-vllm-server:1.0.0 --name ai-platform-local

cp labs/m4-gateway/.env.example labs/m4-gateway/.env
# แก้ไขค่า Secret ใน labs/m4-gateway/.env ก่อน Apply ขึ้นคลัสเตอร์
kubectl create namespace ai-platform --dry-run=client -o yaml | kubectl apply -f -
kubectl create secret generic litellm-secrets -n ai-platform --from-env-file=labs/m4-gateway/.env

# 1. Core Stack + Zero-Trust NetworkPolicies (Zero-CRD Local Direct Default)
kubectl apply -f labs/m4-gateway/k8s/gateway-stack.yaml
kubectl apply -f labs/m4-gateway/k8s/network-policies.yaml
# (ทางเลือก HA สำหรับเครื่อง 32GB RAM):
# kubectl scale deployment/litellm-gateway -n ai-platform --replicas=2
# kubectl apply -f labs/m4-gateway/k8s/litellm-ha-patch.yaml

# 2. Upstream GAIE v1.0.0 CRDs + Endpoint Picker + EPP Routing Overlay
# kubectl apply -f https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/download/v1.0.0/manifests.yaml
# kubectl apply -f https://github.com/kubernetes-sigs/gateway-api-inference-extension/releases/download/v1.0.0/manifests-experimental.yaml
# kubectl apply -f labs/m4-gateway/k8s/inference-extension-v1.yaml
# kubectl apply -f labs/m4-gateway/k8s/gateway-api-route.yaml
# kubectl patch configmap litellm-config -n ai-platform --patch-file labs/m4-gateway/k8s/litellm-gaie-epp-overlay.yaml
# kubectl rollout restart deployment/litellm-gateway -n ai-platform
kubectl get pods,svc,jobs,networkpolicy -n ai-platform
```

> [!TIP]
> **Double-Proxy Trade-off (`Local Direct` vs. `GAIE EPP Overlay`):** การเปิดใช้ `litellm-gaie-epp-overlay.yaml` จะส่งทราฟฟิกผ่าน 2 พร็อกซี (`LiteLLM Proxy → Envoy Gateway/EPP → vLLM`) ซึ่งเพิ่มความหน่วงเพียง `~1–2 ms` ที่ p95 (น้อยมากเมื่อเทียบกับ TTFT `490–800 ms`) แต่เนื่องจาก LiteLLM เป็น Python/FastAPI จึงรองรับราว `~150–400 RPS/replica` — สำหรับคลัสเตอร์ระดับ `> 1,000 QPS` ควรขยาย LiteLLM ในแนวนอนด้วย HPA หรือย้าย Auth/Rate-Limit บน Hot-Path ไปไว้ที่ Envoy `ext_authz` / Rust Data Plane โดยตรง

---

### Path B: Cloud L4 GPU Path (รันจริงร่วมกับ `vLLM` บนการ์ด NVIDIA L4)

เมื่อรันบนคลัสเตอร์ที่มีโหนด GPU:
1. ให้ `vllm-primary-svc:8000` ชี้ไปยัง Deployment ของ `vLLM` จริงที่รัน `Qwen/Qwen2.5-7B-Instruct-AWQ` จากบทที่ 3 (ซึ่งมี Pod labels `app: vllm-serving` และ `inference-pool: vllm-qwen-pool` จาก M2 Helm Chart แล้ว)
2. ให้ `vllm-secondary-svc:8000` ชี้ไปยังเรพลิกาสำรอง (หรือใช้ `mock_vllm_server` / Managed API Endpoint เป็น Fallback ปลายทาง)
3. ติดตั้งคอนโทรลเลอร์ของ **Gateway API Inference Extension (`v1.0.0`)** พร้อม Core + Experimental CRDs และแพตช์ `litellm-gaie-epp-overlay.yaml` เพื่อให้ `EndpointPicker` อ่านค่า `vllm:kv_cache_usage_perc` และ `vllm:num_requests_waiting` จริงจากพอร์ต `8000/metrics` ของแต่ละ Pod

---

## 5. Chaos & Troubleshooting Drills

ในบทที่ 4 เราฝึกซ้อมรับมือวิกฤตการณ์ (Chaos Drills) 2 รูปแบบที่เกิดขึ้นจริงในระบบ AI Gateway ระดับองค์กร:

### Drill 1: Primary Engine Blackhole / Latency Spike (> 5.0s)

#### สถานการณ์และการฉีดความล้มเหลว (Fault Injection)
เรพลิกาหลัก (`vllm-primary-svc:8000`) เกิดอาการค้างเนื่องจาก GPU HBM ECC Error หรือเกิด Network Partition ทำให้รับ TCP Connection ได้แต่ไม่ส่งโทเคนแรกกลับมาภายใน 5 วินาที (เกินกว่า `stream_timeout: 3.0s`)

เราจำลองเหตุการณ์นี้โดยเปิด `port-forward` ไปยัง `vllm-primary-svc` ก่อน แล้วจึงสั่งเปิดโหมด Chaos ผ่าน HTTP API:
```bash
kubectl port-forward -n ai-platform svc/vllm-primary-svc 8000:8000 &
curl -X POST http://localhost:8000/admin/chaos \
  -H "Content-Type: application/json" \
  -d '{"inject_latency_ms": 5000, "inject_http_503": false, "kv_cache_usage_perc": 0.99}'
```

#### พฤติกรรมของระบบและการตรวจสอบ (Verification & Recovery)
1. เมื่อส่งคำขอเข้าที่ `litellm-gateway-svc:4000` (ผ่าน `kubectl port-forward -n ai-platform svc/litellm-gateway-svc 4000:4000`) ตัว Router จะตรวจพบว่า `vllm-primary-svc` ไม่ส่งโทเคนแรกภายใน `3.0` วินาที (หรือเมื่อตั้ง `inject_http_503: true` จะตรวจพบทันทีก่อนส่ง SSE Stream)
2. ด้วยค่า `num_retries: 0` ตัว Gateway จะตัดการเชื่อมต่อจากเรพลิกาหลักทันที บันทึกความล้มเหลวลงใน Circuit Breaker และสลับไปเรียก `vllm-secondary-svc:8000` โดยอัตโนมัติ (ในชุดทดสอบออฟไลน์ `GatewayResilienceRouter` จะแนบเฮดเดอร์ `X-Sim-Routed-Backend: vllm-secondary-svc` ส่วนบนคลัสเตอร์จริงสามารถตรวจสอบการตอบกลับของเรพลิกาสำรองได้ทั้งจากคำตอบที่สำเร็จโดยไม่เห็น HTTP 500 และ Log ของ `vllm-secondary`)
3. อย่าลืมล้าง Chaos Flag หลังซ้อมเสร็จ (`{"inject_latency_ms": 0, "inject_http_503": false, "kv_cache_usage_perc": 0.1}`) และปิด `port-forward` เบื้องหลังด้วย `kill %1`!

---

### Drill 2: Quota Flood & PDPA Thai National ID Leak Attempt

#### สถานการณ์และการฉีดความล้มเหลว (Fault Injection)
1. สคริปต์ของทีม `batch-team` เกิดบั๊กวนลูปยิงคำขอรัวเกินโควตาที่กำหนดไว้ (`10 RPM`)
2. ผู้ใช้ส่งข้อความแชตที่มีเลขบัตรประชาชนไทย 13 หลักและเบอร์โทรศัพท์:
   `"ช่วยตรวจสอบสถานะสินเชื่อของเลขบัตร 1-1007-01234-56-1 เบอร์โทร 081-234-5678 ให้หน่อยครับ"`

#### พฤติกรรมของระบบและการตรวจสอบ (Verification & Recovery)
1. **การสกัดกั้น Quota Flood:** คำขอที่ 11 เป็นต้นไปของ `batch-team` ในนาทีเดียวกันจะถูกปฏิเสธที่ชั้น Gateway ด้วยรหัส **`HTTP 429 Too Many Requests`** ทันที ในขณะที่คำขอของทีม `realtime-team` (`sk-realtime-team`) ยังคงผ่านเข้าสู่โมเดลได้ตามปกติ 100%
2. **การสกัดกั้นข้อมูลส่วนบุคคล (PDPA PII Redaction):** ก่อนที่ข้อความจะถูกบันทึกลงแคชหรือส่งต่อไปยัง `vllm-primary-svc` โมดูล `PDPAPIIMasker` จะแปลงข้อความให้กลายเป็น:
   `"ช่วยตรวจสอบสถานะสินเชื่อของเลขบัตร <THAI_ID_REDACTED> เบอร์โทร <THAI_PHONE_REDACTED> ให้หน่อยครับ"`
   ทำให้ไม่มีเลขบัตรประชาชน 13 หลักหรือเบอร์โทรศัพท์หลุดเข้าไปใน Prompt ของ LLM หรือ Log ของระบบ

---

## 6. Optimization Exercise

ในโจทย์ข้อนี้ เราจะปรับจูนชั้น AI Gateway และการกระจายโหลดตามกระบวนการ 5 ขั้นตอน (**Baseline → Hypothesis → Fix → Measure → Explain**):

### 1. Baseline (การกระจายโหลดแบบ Round-Robin ไร้แคชและไร้ Timeout Guard)
- **การตั้งค่าเริ่มต้น:** ไคลเอนต์เรียกผ่าน Kubernetes `Service` มาตรฐานแบบ Round-Robin ไปยัง 2 เรพลิกา โดยไม่มี Redis Response Cache, ไม่มีการจำกัด `stream_timeout`, และเมื่อเรพลิกาที่ 1 มี `vllm:kv_cache_usage_perc = 0.95` คำขอครึ่งหนึ่งก็ยังคงถูกส่งไปเข้าคิวรอที่เรพลิกาที่ 1
- **ผลลัพธ์ตั้งต้น (เมื่อมีคำขอซ้ำ 25% และเรพลิกาที่ 1 เกิด Latency Spike 10% ของเวลา):**
  - End-to-End p95 Latency = `4,850 ms`
  - Error / Timeout Rate = `5.2%`
  - อัตราการใช้ GPU ซ้ำซ้อนกับคำถามเดิม = `100%`

### 2. Hypothesis (การตั้งสมมติฐาน)
- **สมมติฐานที่ 1:** การเปิดใช้ **Redis Exact Cache** ที่ชั้น `LiteLLM Proxy` จะตัดภาระคำขอที่ซ้ำกัน 25% ออกไปจาก GPU และตอบกลับได้ภายใน `< 10 ms`
- **สมมติฐานที่ 2:** การใช้ **KV-Cache-Aware Routing (EPP)** ร่วมกับการตั้งค่า `stream_timeout: 3.0s` และ Automated Fallback ไปยัง `vllm-secondary-svc` จะป้องกันไม่ให้คำขอไหลเข้าสู่ Pod ที่ KV-Cache กำลังเต็ม และลดอัตรา Error เมื่อเกิดความหน่วงชั่วขณะลงเหลือ `0%`

### 3. Fix (การลงมือปรับจูน)
เปิดใช้งาน Redis Cache (`socket_timeout: 2.0`, `redis_startup_check: false`), `stream_timeout: 3.0`, Automated Fallbacks ใน `labs/m4-gateway/litellm_config.yaml` และกำหนดนโยบาย `InferencePool v1` / `InferenceObjective` (`inference.networking.x-k8s.io/v1alpha2`, `spec.poolRef`) ใน `labs/m4-gateway/k8s/inference-extension-v1.yaml` ร่วมกับ `k8s/litellm-gaie-epp-overlay.yaml`

### 4. Measure (ตารางเปรียบเทียบผลลัพธ์จากแบบจำลองและชุดทดสอบ)

> [!NOTE]
> ตัวเลขด้านล่างเป็นการเทียบผลเชิงวิศวกรรมอ้างอิงจากแบบจำลอง $L_{\text{eff}}$ ที่ $h = 25\%$ และพารามิเตอร์ `stream_timeout` บนโหลดจำลอง (ส่วนใน `pytest` ออฟไลน์จะใช้ค่า `stream_timeout_s=0.05` เพื่อความรวดเร็วในการทดสอบ `< 0.5 วินาที`; ในคลัสเตอร์ GPU L4 จริงที่มี Warm-Standby จะมี Failover Latency ราว `3.0–3.5 วินาที`)

| ตัวชี้วัด (Metric) | Baseline: K8s Service Round-Robin (No Gateway) | Optimized: `LiteLLM Proxy` + Redis Cache + EPP Failover | การเปลี่ยนแปลง (Improvement) |
| :--- | :---: | :---: | :---: |
| **Gateway Cache Hit Rate (%)** | `0.0%` | **`25.0%`** | **ลดภาระ GPU ลง 1 ใน 4** |
| **Average Latency สำหรับคำขอที่ติดแคช** | `640 ms` | **`4.2 ms`** | **เร็วขึ้น 152 เท่า** |
| **p95 End-to-End Latency (เมื่อ Primary หน่วง)** | `4,850 ms` | **`710 ms`** | **ลดหางเวลาแฝงลง 85.4%** |
| **Request Failure Rate เมื่อ Primary ล่ม 1 ตัว** | `50.0%` (ครึ่งหนึ่งพัง) | **`0.0%` (Auto-Failover)** | **ความพร้อมใช้งาน 100%** |
| **Layer-1 PDPA Regex Pre-Filter (Structured Thai ID/Phone)** | `100%` (หลุดเข้า LLM ทั้งหมด) | **`0.0%` Structured ID Leaks (`<THAI_ID_REDACTED>`)** | **Layer-1 Defense-in-Depth (ซ้อน NER + Audit ใน Prod)** |

### 5. Explain (การอธิบายผลลัพธ์เชิงวิศวกรรม)
การแยกชั้น Governance (`LiteLLM Proxy`) และชั้น Inference-Aware Routing (`EPP`) ออกจากตัวเอ็นจิน `vLLM` ช่วยให้ระบบมีความยืดหยุ่นแบบ **Decoupled Resilience**: คำขอที่ละเมิดโควตา (`HTTP 429`) หรือคำขอที่มีอยู่ใน Redis Cache จะถูกจัดการตั้งแต่ชั้น Gateway ที่ใช้เพียง CPU ราคาถูก โดยไม่แย่งพื้นที่ VRAM หรือคิว Scheduler ของ GPU แม้แต่น้อย และเมื่อเกิดความผิดปกติที่ระดับ GPU Pod กลไก `stream_timeout` ร่วมกับคะแนนของ `EPP` จะเบี่ยงทราฟฟิกไปยังเรพลิกาที่พร้อมใช้งาน (Healthy) ทันที

---

## 7. Architecture Decision Record (ADR) & Cost/Handoff Documentation

ด้านล่างนี้คือเอกสารการตัดสินใจทางสถาปัตยกรรม **`ADR-003`** (ซึ่งบันทึกไว้เป็นไฟล์จริงใน `labs/m4-gateway/docs/adr-003-ai-gateway-and-inference-routing.md` ด้วย):

### ADR-003: การเลือกใช้ `LiteLLM Proxy` ร่วมกับ Kubernetes Gateway API Inference Extension สำหรับระบบ AI Gateway หลายผู้เช่า

- **สถานะ (Status):** Accepted (อนุมัติใช้งานจริง)
- **วันที่ (Date):** 2026-11-11
- **ผู้รับผิดชอบ (Owners):** AI Platform & Governance Engineering Team

#### 1. บริบทและปัญหา (Context & Problem Statement)
แพลตฟอร์มต้องให้บริการโมเดล `Qwen/Qwen2.5-7B-Instruct-AWQ` แก่ผู้ใช้งานหลายทีม (`realtime-team` และ `batch-team`) ภายใต้ข้อบังคับด้านกฎหมาย PDPA ของประเทศไทย (ห้ามส่งเลขบัตรประชาชน 13 หลักและเบอร์โทรศัพท์เข้าสู่โมเดลโดยไม่คัดกรอง) พร้อมทั้งต้องรับประกันความพร้อมใช้งาน (High Availability) เมื่อเรพลิกาหลัก (`vllm-primary-svc`) เกิดปัญหา KV-Cache เต็มหรือค้าง

#### 2. ทางเลือกที่พิจารณา (Considered Options)
1. **Option 1: ใช้ NGINX / Envoy Ingress มาตรฐานเพียงอย่างเดียว**
   - *ข้อดี:* ความหน่วงต่ำมาก, ไม่ต้องดูแลคอมโพเนนต์เพิ่ม
   - *ข้อเสีย:* ไม่เข้าใจหน่วยนับแบบ Token (ทำ TPM Rate Limit ไม่ได้), ไม่มีระบบ Virtual Key/Spend Tracking รายทีม, ไม่สามารถอ่านค่า `vllm:kv_cache_usage_perc` เพื่อเลี่ยง Pod ที่ KV-Cache เต็มได้
2. **Option 2: เขียน Custom FastAPI Gateway ขึ้นมาเองทั้งหมด**
   - *ข้อดี:* ปรับแต่งโค้ดได้อิสระ 100%
   - *ข้อเสีย:* ต้องดูแลระบบเชื่อมต่อฐานข้อมูล, ระบบนับโทเคนของแต่ละโมเดล, ระบบ Redis Cache, และระบบ Retry/Circuit Breaker เองทั้งหมด ซึ่งสร้างภาระงานบำรุงรักษา (Maintenance Burden) สูงมาก
3. **Option 3 (ที่เลือก): ใช้ `LiteLLM Proxy` (สำหรับ Multi-tenant Governance, Redis Cache, PDPA Guardrails, และ Cross-Service Failover) ร่วมกับ Kubernetes Gateway API Inference Extension (`InferencePool` / `EPP` สำหรับ KV-Cache-Aware Pod Routing)**
   - *ข้อดี:* ได้ฟีเจอร์ Virtual Keys, RPM/TPM Rate Limiting, Redis Caching, และ Custom Guardrail Callback สำเร็จรูปจาก `LiteLLM` ผสานกับการเลือก Pod อัจฉริยะระดับ Kubernetes Native ด้วย `EPP`

#### 3. การตัดสินใจและผลกระทบ (Decision & Consequences)
- **การตัดสินใจ:** เลือก **Option 3** โดยตั้งค่า `litellm-gateway-svc` ที่พอร์ต `4000`, บังคับใช้ PDPA PII Masking ทุกคำขอ, ตั้งค่า `stream_timeout: 3.0s`, และกำหนด Fallback อัตโนมัติจาก `vllm-primary-svc:8000` ไปยัง `vllm-secondary-svc:8000`
- **ข้อตกลงการส่งมอบสู่บทที่ 5 (M4 → M5 Handoff Contract):** เมทริกซ์ทั้งหมดจากทั้งชั้น Gateway และชั้น `vLLM` (`vllm:kv_cache_usage_perc`, `vllm:num_requests_waiting`, `vllm:prefix_cache_hits_total`, `vllm:prefix_cache_queries_total`) จะถูกรวบรวมเข้าสู่ Prometheus ในเนมสเปซ `monitoring` เพื่อใช้ตั้งกฎแจ้งเตือนและขับเคลื่อน KEDA Autoscaler ในบทที่ 5 ต่อไป

---

## 8. Mid-Level Interview Trade-off Questions & Model Answers

คำถามสัมภาษณ์ทั้ง 4 ข้อต่อไปนี้เจาะลึกการออกแบบระบบ AI Gateway และการจัดการทราฟฟิก LLM ในระดับ Production:

---

### คำถามข้อที่ 1: ทำไม Round-Robin / Least-Connections ถึงล้มเหลวกับ LLM และการแก้ปัญหาด้วย Kubernetes Gateway API Inference Extension (`EPP`)
> **"ทำไมการกระจายโหลดด้วย Kubernetes Service (Round-Robin) หรือ NGINX (Least-Connections) จึงมักทำให้ค่า p99 Latency ของคลัสเตอร์ `vLLM` พุ่งสูงผิดปกติ? และสถาปัตยกรรม Kubernetes Gateway API Inference Extension (`GAIE v1.0.0`: `InferencePool` `v1`, `InferenceObjective` `v1alpha2`, `Endpoint Picker`) แก้ปัญหานี้อย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ทำไม Round-Robin และ Least-Connections ถึงล้มเหลวกับ LLM:**
  1. **ความไม่สมมาตรของต้นทุนต่อคำขอ (Request Cost Asymmetry):** คำขอ HTTP 1 รายการที่มีความยาว 100 โทเคน กับอีกคำขอที่มีความยาว 4,000 โทเคน นับเป็น "1 Active Connection" เท่ากันในมุมมองของ Least-Connections แต่ใช้พื้นที่ KV-Cache และเวลา GPU ต่างกันถึง 40 เท่า
  2. **การไม่รับรู้สถานะหน่วยความจำและแคช (KV-Cache & Prefix-Cache Blindness):** Round-Robin อาจส่งคำขอใหม่ไปยัง Pod ที่ `vllm:kv_cache_usage_perc` พุ่งถึง 98% จนเกิด Preemption Thrashing หรือส่งคำขอที่มี System Prompt ชุดเดียวกันกระจายไปคนละ Pod จนเสียโอกาสทำ Prefix Cache Hit
- **กลไกของ Gateway API Inference Extension (`GAIE v1.0.0`):**
  - แยกนิยามกลุ่มเซิร์ฟเวอร์ไว้ที่ **`InferencePool` (`inference.networking.k8s.io/v1`)** และกำหนดนโยบายระดับความสำคัญไว้ที่ **`InferenceObjective` (`inference.networking.x-k8s.io/v1alpha2` พร้อม `spec.poolRef`)** ผ่านค่า `priority` แบบมีเครื่องหมาย (`+100` สำหรับ Critical vs `-10` สำหรับ Sheddable) โดยจับคู่ผ่านเฮดเดอร์ `x-gateway-inference-objective` *(หมายเหตุ: ในคลัสเตอร์ `llm-d` จะใช้ `llm-d.ai/v1` + `spec.poolRefs`)*
  - ใช้คอมโพเนนต์ **Endpoint Picker (EPP)** ซึ่งเชื่อมต่อกับ Envoy Gateway ผ่านโปรโตคอล `ext_proc` โดย EPP จะดึงเมทริกซ์จริงจาก `vLLM` ได้แก่ `vllm:kv_cache_usage_perc`, `vllm:num_requests_waiting`, และสถานะบล็อกของ Prefix Cache
  - เมื่อมีคำขอเข้ามา EPP จะคำนวณคะแนนรวมเพื่อเลือก Pod ที่มี Prefix Cache ตรงกันมากที่สุด **และ** มีคิวรอรวมถึงการใช้ KV-Cache ต่ำที่สุด พร้อมทั้งทำ **Priority-based Load Shedding** (ปฏิเสธคำขอระดับ Sheddable ของงาน Batch ที่มีค่า `priority` ติดลบเมื่อ KV-Cache ทั้งพูลเกินเกณฑ์วิกฤต เพื่อปกป้องทราฟฟิก Critical)

---

### คำถามข้อที่ 2: การป้องกัน Retry Storm และการตั้งค่า Timeout สำหรับ SSE Streaming
> **"ในการตั้งค่า Automated Failover ระหว่าง `vllm-primary-svc` กับ `vllm-secondary-svc` หากเราใช้ HTTP Timeout ปกติที่ 60 วินาทีและเปิด Retry ทั้งที่ฝั่ง Client SDK และที่ฝั่ง Gateway จะเกิดปัญหาอะไรขึ้นเมื่อ Primary ค้าง? เราควรออกแบบ Timeout และ Retry Budget สำหรับการสตรีม LLM อย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ปัญหาที่เกิดขึ้น 2 ประการ:**
  1. **เวลาสลับเส้นทางช้าเกินรับได้ (Slow Failover):** เนื่องจากการสร้างคำตอบยาวๆ แบบ Streaming อาจใช้เวลารวม 30–60 วินาที หากใช้แค่ Total Request Timeout ที่ 60 วินาที ผู้ใช้จะต้องจ้องหน้าจอว่างเปล่านานถึง 1 นาทีเต็มกว่าที่ระบบจะรู้ตัวว่า Primary ค้างแล้วสลับไปหา Secondary
  2. **พายุการลองซ้ำทวีคูณ (Retry Amplification Storm):** หากทั้ง Client SDK และ Gateway ต่างทำ Retry ซ้อนกัน (Nested Retries) จำนวนคำขอจะทวีคูณตามสูตร $\prod (1 + R_k)$ ทำให้เมื่อ Primary ฟื้นตัวกลับมา หรือเมื่อทราฟฟิกเทไปหา Secondary เรพลิกาสำรองจะถูกถล่มด้วยคำขอซ้ำจน KV-Cache เต็มและล่มตามไปเป็นโดมิโน (Cascading Failure)
- **แนวทางการออกแบบที่ถูกต้อง:**
  1. **แยก `stream_timeout` (Time-To-First-Token Timeout) ออกจาก Total Timeout:** ตั้งค่า `stream_timeout: 3.0s` ที่ชั้น `LiteLLM Proxy` ห้ามเกินนี้ หาก Backend ไม่ส่งชิ้นส่วนข้อมูล SSE แรกกลับมาภายใน 3 วินาที ให้ตัดการเชื่อมต่อและสลับไปหา `vllm-secondary-svc` ทันที
  2. **Zero Repeat Retry on Stalled Backend + Circuit Breaker:** ปิดการทำ Retry ที่ฝั่ง Client SDK (`max_retries = 0`) และตั้งค่า **`num_retries: 0`** ที่ `LiteLLM Proxy` เพื่อให้ตัว Router สลับไปหา `fallbacks` (`vllm-secondary-svc`) ทันทีเมื่อ `stream_timeout: 3.0s` หมดเวลาแทนการยิงซ้ำลง Pod ที่กำลังค้าง ร่วมกับการเปิด Circuit Breaker (`allowed_fails: 3`, `cooldown_time: 30s`) เพื่อตัดเรพลิกาที่มีปัญหาออกจากวงจรชั่วคราวทันที

---

### คำถามข้อที่ 3: การออกแบบระบบจำกัดโควตาหลายผู้เช่า (RPM vs TPM Rate Limiting)
> **"ในการบริหารจัดการผู้เช่าหลายทีมบน AI Gateway การจำกัดโควตาด้วย RPM (Requests Per Minute) เพียงอย่างเดียวมีช่องโหว่อย่างไร? ทำไมเราจึงต้องใช้ทั้ง RPM และ TPM (Tokens Per Minute) ร่วมกัน และ Redis จัดการนับค่าเหล่านี้แบบ Distributed ได้อย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ช่องโหว่ของการใช้ RPM เพียงอย่างเดียว:** ทีมที่ได้รับโควตาต่ำ เช่น `10 RPM` อาจส่งคำขอเพียง 10 ครั้งต่อนาทีตามกฎทุกประการ แต่แนบเอกสารขนาดใหญ่คำขอละ 8,000 โทเคน (รวมเป็น 80,000 โทเคนต่อนาที) ซึ่งใช้เวลา GPU ในเฟส Prefill และกินพื้นที่ KV-Cache มากกว่าคำขอแชตสั้นๆ ที่ส่งเข้ามา 100 ครั้งต่อนาทีเสียอีก
- **การทำงานร่วมกันของ RPM และ TPM:**
  - **RPM (Requests Per Minute):** ป้องกันการยิงคำขอขนาดเล็กถี่เกินไปจนเกิด Overhead ที่ชั้น HTTP Connection, Tokenizer, และคิว Scheduler
  - **TPM (Tokens Per Minute):** ควบคุมการใช้ทรัพยากรฮาร์ดแวร์จริง (GPU Compute FLOPs และพื้นที่ VRAM KV-Cache) ให้เป็นไปตามงบประมาณของแต่ละ Virtual Key
- **กลไกการนับบน Redis แบบ Distributed (Streaming Pre-call Estimation vs. Post-call Reconciliation & Fail-Open):**
  - เมื่อรัน `LiteLLM Proxy` หลายเรพลิกา ทุกเรพลิกาจะใช้ Redis (`redis-svc:6379`) เป็นหน่วยความจำกลางโดยรัน **Atomic Lua Script** (Sliding Window / Token Bucket) เพื่อไม่ให้เกิด Race Condition ระหว่าง `GET` และ `INCRBY`
  - **ปัญหาเฉพาะของ Streaming LLM:** ก่อนที่โมเดลจะเริ่มสร้างคำตอบ เรายังไม่รู้จำนวน Output Tokens จริง (เช่น ผู้ใช้ตั้ง `max_tokens: 2048` แต่โมเดลอาจตอบแค่ `120` โทเคน) ดังนั้นระบบจึงใช้รูปแบบ **Two-Phase Accounting**:
    1. **Pre-call Estimation (จองโควตาล่วงหน้า):** นับ `input_tokens` บวกค่าประมาณการ `estimated_output_tokens` (หรือ `max_tokens` ที่ถูก Cap) เพื่อตัด `HTTP 429` ทันทีหากเกินโควตา TPM
    2. **Post-call Reconciliation (ปรับยอดจริงหลังจบสตรีม):** เมื่อรับ SSE Final Usage Chunk (`usage.completion_tokens`) แล้ว จึงปรับคืนส่วนต่าง (`estimated - actual`) กลับเข้าโควตาใน Redis เพื่อไม่ให้ผู้เช่าถูกหักโควตาเกินจริง
  - **ความทนทานของ Redis (Bounded Memory + Fail-Open):** ต้องจำกัดหน่วยความจำ Redis (`--maxmemory 96mb --maxmemory-policy allkeys-lru`) เพื่อกัน OOM และตั้งค่า `socket_timeout: 2.0` + `redis_startup_check: false` เพื่อให้หาก Redis รีสตาร์ตชั่วคราว Gateway จะ Fail-open ข้าม Response Cache ไปใช้ In-memory fallback counter ได้โดยไม่หยุดให้บริการทราฟฟิก Realtime!

---

### คำถามข้อที่ 4: การออกแบบชั้นป้องกันข้อมูลส่วนบุคคล (PDPA PII Masking & OWASP LLM Top 10 2025)
> **"องค์กรในประเทศไทยต้องการป้องกันไม่ให้เลขบัตรประชาชน 13 หลักและเบอร์โทรศัพท์ของลูกค้าหลุดเข้าไปในโมเดล LLM หรือถูกบันทึกลงใน Redis Cache ตามกฎหมาย PDPA คุณจะวางตำแหน่งของ PII Masking ไว้ที่จุดใดในไปป์ไลน์ของ AI Gateway และมีวิธีตรวจสอบความถูกต้องของเลขบัตรประชาชนไทยอย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ตำแหน่งที่ต้องวางในไปป์ไลน์ (Pipeline Placement):**
  - ต้องวางไว้ในขั้น **Pre-call Hook / Guardrail ก่อนหน้าชั้น Cache Lookup และก่อนส่งออกไปยัง Model Router** เสมอ!
  - **เหตุผลสำคัญ:**
    1. หากวางไว้หลัง Cache Lookup ข้อความดิบที่มีเลขบัตรประชาชนจะถูกนำไปสร้างเป็นคีย์หรือถูกบันทึกเก็บไว้ใน Redis (`redis-svc:6379`) และฐานข้อมูล Log (`postgres-svc:5432`) ซึ่งถือเป็นการรั่วไหลของข้อมูลส่วนบุคคล (ขัดต่อ **OWASP LLM02:2025 Sensitive Information Disclosure**)
    2. การแปลงเลขบัตรประชาชนของลูกค้าคนที่ 1 (`1-1007-01234-56-1`) และลูกค้าคนที่ 2 (`3-1005-98765-43-2`) ให้กลายเป็นโทเคนมาตรฐาน `<THAI_ID_REDACTED>` เหมือนกันตั้งแต่ต้น ยังช่วย **เพิ่มโอกาสเกิด Cache Hit และ Prefix Cache Hit** สำหรับคำถามที่มีรูปแบบเหมือนกันอีกด้วย!
- **กลไกการตรวจจับและสมการ Checksum ของเลขบัตรประชาชนไทย 13 หลัก (Layer-1 Defense-in-Depth):**
  - ทำ Pre-Normalization (`NFKC`, ลบ Zero-width `\u200b\u200c\u200d\ufeff`, แปลงเลขไทย `๐-๙` → `0-9`, ปรับ en/em-dashes `–—−` → `-`) แล้วใช้ Regex แบบ Digit Boundaries **`(?<!\d)[1-8](?:[-\s]?\d{4}[-\s]?\d{5}[-\s]?\d{2}[-\s]?\d|\d{12})(?!\d)`** แทน `\b` เพื่อจับได้แม้เลขบัตรพิมพ์ติดกับอักษรไทย (`เลขบัตร1100701234561ครับ`)
  - โครงสร้างเลขบัตรประชาชนไทยใช้สมการ Modulo-11: นำเลข 12 หลักแรกคูณน้ำหนัก $14 - i$ (ตั้งแต่ 13 ลงมาถึง 2) รวมกันได้ค่า $S$ แล้วคำนวณหลักที่ 13 จาก $d_{13} = (11 - (S \bmod 11)) \bmod 10$
  - ในโหมด Fail-safe ของ Layer-1 Pre-Filter เรา Redact ตัวเลข 13 หลักทุกชุดที่ตรงโครงสร้างเป็น `<THAI_ID_REDACTED>` ทั้งขาเข้า (`async_pre_call_hook`) และขาออก Non-streaming (`async_post_call_success_hook`) และในระบบ Production จริงต้องซ้อน **Layer-2 NER** (Presidio/WangchanBERTa สำหรับชื่อ-ที่อยู่) + **Layer-3 Sliding-Window SSE Chunk Buffer** สำหรับ Streaming Output + Audit Log เพื่อให้ครบหลัก Defense-in-Depth

---

## 9. ตรวจสอบความสำเร็จของบทที่ 4 (Verification Command)

รันสคริปต์ตรวจสอบความสมบูรณ์ของบทที่ 4 (ซึ่งจะตรวจสอบครบทุกองค์ประกอบ, ConfigMap/AST Parity ของ K8s manifests, และรัน `pytest` ทดสอบ `mock_vllm_server`, PDPA PII Masking, Rate Limiting `HTTP 429`, Caching, Failover, และ Cumulative Histogram Buckets):

```bash
VERIFY_MODE=static bash labs/m4-gateway/verify_m4.sh
# หรือเมื่อรัน Docker / Kubernetes จริงบนเครื่อง:
VERIFY_MODE=cluster bash labs/m4-gateway/verify_m4.sh
```

### 9.1 รายการไฟล์ส่งมอบใน [`labs/m4-gateway/`](../labs/m4-gateway/) (Deliverables)
- `.env.example` — เทมเพลตสร้าง `Secret litellm-secrets` นอก Git (รวม `LITELLM_MASTER_KEY`, `LITELLM_SALT_KEY`, `DATABASE_URL`)
- `mock_vllm_server/app.py`, `mock_vllm_server/pdpa_guardrail.py`, `mock_vllm_server/Dockerfile` — Backend จำลอง `mock-vllm-server:1.0.0` + โมดูล PDPA Single Source of Truth
- `litellm_config.yaml` — คอนฟิก `LiteLLM Proxy` พร้อม Virtual Keys, `qwen2.5-7b-batch`, `num_retries: 0`, Redis Cache, PDPA Callback (`pdpa_guardrail.proxy_handler_instance`), `require_auth_for_metrics_endpoint: false`, และ Fallback Routing
- `k8s/gateway-stack.yaml`, `k8s/inference-extension-v1.yaml`, `k8s/litellm-gaie-epp-overlay.yaml`, `k8s/network-policies.yaml`, `k8s/litellm-ha-patch.yaml`, `k8s/kyverno-policies.yaml`, `k8s/gateway-api-route.yaml` — Manifests ครบชุดแยก Core Stack (14 docs: Bounded Redis + Postgres `StatefulSet`), Upstream GAIE `v1.0.0` (`InferencePool` `v1` + `InferenceObjective` `v1alpha2`, 8 docs), Optional GAIE EPP Overlay, Zero-Trust `NetworkPolicy` (2 docs), Optional Gateway HA, Kyverno Admission Policies (`contains()` + `!*:latest & *:*`), และ `Gateway`/`HTTPRoute`/`ServiceMonitor` (`release: monitoring`)
- `tests/test_gateway_resilience.py` — ชุดทดสอบ `pytest` ตรวจสอบความทนทานและ Metrics ครบทุกมิติ
- `docs/adr-003-ai-gateway-and-inference-routing.md` — เอกสาร ADR-003
- `verify_m4.sh`, `verify_netpol_live.sh` — สคริปต์ตรวจสอบความถูกต้องของ Module 4 (`static`/`cluster`) และสคริปต์ทดสอบ `NetworkPolicy` แบบ Live บน Cilium (`--dry-run` / live)

### 9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] `mock_vllm_server` ส่งออก Prometheus V1 metrics ครบชุด (`vllm:inter_token_latency_seconds_bucket` พร้อม Compat Alias `vllm:time_per_output_token_seconds_bucket` และ Cumulative Buckets ที่เพิ่มขึ้นแบบ Non-decreasing) และใช้ RAM `< 80 MB`
- [ ] Pre-call PDPA Guardrail แปลงเลขบัตรประชาชนไทย 13 หลักเป็น `<THAI_ID_REDACTED>` และเบอร์มือถือ (`0xx`/`+66`) เป็น `<THAI_PHONE_REDACTED>` ก่อนเข้าสู่ Redis Cache และ Backend (รองรับ `None` และ Multimodal parts)
- [ ] คีย์ `batch-team` (`10 RPM`) ถูกสกัดด้วย `HTTP 429` เมื่อยิงเกินโควตาโดยไม่กระทบ `realtime-team`, และ Primary Latency Spike สลับเส้นทางไป `vllm-secondary-svc` สำเร็จ
- [ ] Manifests `k8s/gateway-stack.yaml` (14 Core docs, Postgres `StatefulSet`, Bounded Redis, ไม่มี Hardcoded Secret), `k8s/inference-extension-v1.yaml` (8 GAIE `v1.0.0` `v1`/`v1alpha2` docs), `k8s/litellm-gaie-epp-overlay.yaml`, `k8s/network-policies.yaml`, และ `k8s/gateway-api-route.yaml` (`release: monitoring`) ผ่านการตรวจสอบ YAML Parsing และสอดคล้องกับ `litellm_config.yaml` + `pdpa_guardrail.py` 100%
- [ ] รัน `VERIFY_MODE=static bash labs/m4-gateway/verify_m4.sh` (และ `VERIFY_MODE=cluster` เมื่อมีคลัสเตอร์จริง) ผ่าน 100%

### 9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 4 (Curated Verified Resources)
1. **[แหล่งหลัก 4.1]** **LiteLLM Proxy Official Documentation (Routing, Fallbacks, Virtual Keys & Custom Guardrails)**  
   - URL: https://docs.litellm.ai/docs/proxy/quick_start และ https://docs.litellm.ai/docs/proxy/custom_guardrails  
   - ส่วนที่ควรอ่าน: *Load Balancing & Fallback Routing*, *Pre-call Guardrail Hooks*, *Redis Caching* (ใช้เวลาอ่าน ~3 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 4.2]** **Kubernetes Gateway API Inference Extension (`InferencePool` v1 & `Endpoint Picker`)**  
   - URL: https://gateway-api-inference-extension.sigs.k8s.io/  
   - ส่วนที่ควรอ่าน: *Overview*, *Architecture (EPP)*, *InferencePool v1 CRD* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **OWASP Top 10 for Large Language Model Applications (2025) & CNCF `llm-d`**  
   - URL: https://genai.owasp.org/llm-top-10/ และ https://llm-d.ai/  
   - ส่วนที่ควรอ่าน: *LLM02:2025 Sensitive Information Disclosure*, *LLM10:2025 Unbounded Consumption* และ `InferenceObjective` Routing (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ]** **Production Kubernetes** *(O'Reilly — NetworkPolicies & Ingress Security)* และ **AI Engineering** *(Chip Huyen, O'Reilly 2025 — Guardrails & Gateway Routing)*

### Paired Free External Labs & Unseen Drills
สำหรับผู้เรียนตามเส้นทาง [24-Week Hybrid Pathway](../PATHWAY_24_WEEKS.md) (Block 4: W10–W12) แนะนำให้ฝึกโจทย์ด้าน Traffic Routing, Security Isolation และสถาปัตยกรรมอ้างอิงเพิ่มเติมจาก:
- **Killercoda:** https://killercoda.com/ — ฝึกโจทย์ **Gateway API & NetworkPolicies** เพื่อทดสอบการควบคุม Ingress/Egress Traffic และ Zero-Trust Isolation ระหว่าง Namespace
- **NVIDIA AI Blueprints:** https://github.com/NVIDIA-AI-Blueprints และ https://build.nvidia.com/blueprints — ศึกษา Reference Architectures สำหรับ Enterprise AI Gateway, Guardrails และ Inference Routing ในระบบจริง

---

> **ส่วนที่ 5 — Module 5: Observability, KEDA Autoscaling & SRE** ([`chapters/05-observability-autoscaling-sre.md`](../chapters/05-observability-autoscaling-sre.md))

# บทที่ 5: ระบบสังเกตการณ์ระดับลึก, การขยายขนาดอัตโนมัติด้วย KEDA และวิศวกรรมความน่าเชื่อถือสำหรับ AI (AI Observability, GPU Telemetry, KEDA Autoscaling & SRE)

> **Milestone M5 (สัปดาห์ที่ 9–10):** เปลี่ยนระบบเสิร์ฟโมเดลที่มืดบอดและขยายขนาดตาม CPU ไม่ทันการณ์ ให้กลายเป็นแพลตฟอร์มที่มี **Full-Stack AI Observability** (Prometheus + Grafana + NVIDIA DCGM Exporter + OpenTelemetry GenAI Semantic Conventions), ขับเคลื่อนการขยายจำนวนพอดอัตโนมัติด้วย **KEDA** จากเมทริกซ์ `vllm:num_requests_waiting` และ `vllm:kv_cache_usage_perc` ร่วมกับโวลุ่มแคช `HF_HOME=/cache/huggingface` และการปิดพอดอย่างนุ่มนวล (`terminationGracePeriodSeconds: 60`), พร้อมฝึกซ้อมรับมือเหตุวิกฤตด้วย **Production Runbook** และ **Blameless Postmortem**

---

## สารบัญ (Table of Contents)

1. [Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives-2)
2. [Architecture Overview](#2-architecture-overview-2)
3. [Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math-2)
4. [Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution-2)
5. [Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills-2)
6. [Optimization Exercise](#6-optimization-exercise-2)
7. [Architecture Decision Record (ADR), Production Runbook & Blameless Postmortem](#7-architecture-decision-record-adr-production-runbook--blameless-postmortem)
8. [Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-4)
9. [ตรวจสอบความสำเร็จของบทที่ 5 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-5-verification-command)

---

## 1. Executive Summary & Learning Objectives

ในบทที่ 1 ถึง 4 เราได้สร้างคอนเทนเนอร์มาตรฐาน, ดีพลอยผ่าน Helm บน Kubernetes, ปรับจูน `vLLM` V1 Engine, และวางชั้นควบคุม `LiteLLM Proxy` ร่วมกับ Endpoint Picker (EPP) เรียบร้อยแล้ว อย่างไรก็ตาม เมื่อนำระบบขึ้นรันจริงในระดับ Production ทีมวิศวกร AI Platform มักเผชิญกับ "กับดักความมืดบอดและการขยายขนาดผิดจังหวะ" 3 ประการ:

1. **กับดักภาพลวงตาของ `DCGM_FI_DEV_GPU_UTIL = 99%`:** เมื่อรันโมเดลด้วย `batch_size = 1` (มีผู้ใช้คนเดียวกำลังสตรีมคำตอบในเฟส Decode) กราฟ `DCGM_FI_DEV_GPU_UTIL` มักพุ่งขึ้นไปที่ `95%–100%` ทำให้ทีมเข้าใจผิดว่าการ์ดจอทำงานเต็มประสิทธิภาพแล้ว ทั้งที่ความจริงหน่วยประมวลผล (Streaming Multiprocessors: `DCGM_FI_PROF_SM_ACTIVE`) ทำงานจริงเพียง `< 10%` และกำลังนั่งรอการดึงน้ำหนักโมเดลผ่านบัสหน่วยความจำ (`DCGM_FI_PROF_DRAM_ACTIVE`)
2. **ความล้มเหลวของ Kubernetes HPA แบบดั้งเดิม (CPU/Memory HPA Blindness):** ในระบบ `vLLM` พื้นที่ VRAM ทั้ง 92% ถูกจองไว้ตั้งแต่ตอนบูต (`profile_run`) และการใช้ CPU ของโปรเซส `EngineCore` ก็ค่อนข้างคงที่ ดังนั้นแม้ว่าคิวรอ `vllm:num_requests_waiting` จะพุ่งขึ้นไป 50 คำขอและ `vllm:kv_cache_usage_perc` แตะ `100%` ตัว HorizontalPodAutoscaler (HPA) ที่ดูค่า CPU/RAM ก็จะไม่สั่งเพิ่มพอดเลยแม้แต่ตัวเดียว!
3. **ปัญหาสเกลช้าเพราะดาวน์โหลดโมเดลซ้ำและคำขอหลุดตอน Scale-down:** หากสั่ง KEDA ขยายพอดจาก 1 เป็น 3 ตัว แต่ละพอดใหม่ต้องดาวน์โหลดไฟล์โมเดลหลายกิกะไบต์ผ่านอินเทอร์เน็ตใหม่ทุกครั้ง การสเกลจะต้องรอนานถึง 5–10 นาที (ไม่ทันรับโหลดพีค) และเมื่อโหลดลดลงแล้ว KEDA สั่งยุบพอด หากไม่มีการตั้งค่า `terminationGracePeriodSeconds: 60` และ `preStop` hook คำขอที่กำลังสตรีมอยู่ครึ่งทางจะถูกตัดขาด (`HTTP 502 / Broken Stream`) ทันที

### วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)

เมื่อจบบทเรียนนี้ คุณจะสามารถ:
- ออกแบบสถาปัตยกรรม **3-Layer AI Telemetry** ที่เชื่อมโยงเมทริกซ์ระดับฮาร์ดแวร์การ์ดจอ (**NVIDIA DCGM**), เมทริกซ์ระดับเอ็นจินเสิร์ฟโมเดล (**`vLLM` V1 Engine**), และมาตรฐานการติดตามระดับแอปพลิเคชัน (**OpenTelemetry GenAI Semantic Conventions**)
- แยกแยะความแตกต่างเชิงลึกของเคาน์เตอร์ฮาร์ดแวร์ `DCGM_FI_DEV_GPU_UTIL` เทียบกับ `DCGM_FI_PROF_SM_ACTIVE`, `DCGM_FI_PROF_DRAM_ACTIVE`, และ `DCGM_FI_DEV_FB_USED`
- เขียนคำสั่ง **PromQL** สำหรับ `vLLM` V1 ได้ถูกต้องทุกตัวอักษรเพื่อสร้างแดชบอร์ด Grafana (`labs/m5-observability-sre/grafana-dashboard-vllm-v1.json`) และตั้งกฎแจ้งเตือนแบบ **Multi-Window Multi-Burn-Rate SLO Alerts** (`prometheus-alert-rules.yaml`)
- สร้างและปรับจูน **`KEDA ScaledObject`** (`keda-vllm-scaledobject.yaml`) ที่ใช้ทริกเกอร์คู่ (`vllm:num_requests_waiting > 5` และ `vllm:kv_cache_usage_perc > 0.80`) ร่วมกับโวลุ่มแคช `HF_HOME=/cache/huggingface` (`hf-model-cache-pvc`) และ `terminationGracePeriodSeconds: 60`
- ดำเนินการซ้อมรับมือเหตุวิกฤตด้วยสคริปต์จำลองทราฟฟิกกระชาก (`chaos/trigger_incident.py`) พร้อมเขียนเอกสาร **Production Runbook** และ **Blameless Postmortem** ตามมาตรฐาน SRE ระดับสากล

---

## 2. Architecture Overview

### 2.1 สถาปัตยกรรม Full-Stack AI Observability & KEDA Autoscaling Loop

แผนภาพด้านล่างแสดงการทำงานร่วมกันระหว่างเนมสเปซ `ai-platform`, เนมสเปซ `monitoring` (Prometheus + Grafana + DCGM Exporter), และเนมสเปซ `keda` (KEDA Operator + Metrics Server) ที่ควบคุมการขยายและหดตัวของพอด `vllm-primary` โดยใช้โวลุ่มโมเดลแคชร่วมกัน:

```mermaid
flowchart TB
    subgraph TrafficGen["Traffic & Chaos Layer"]
        Users["Production Clients & Chaos Script\n(chaos/trigger_incident.py)"]
    end

    subgraph AIPlatformNS["Namespace: ai-platform"]
        Gateway["LiteLLM Gateway (litellm-gateway-svc:4000)\nEmits OTel GenAI Attributes & Gateway Metrics"]
        Svc["Kubernetes Service (vllm-primary-svc:8000)"]
        subgraph ServingPool["Deployment: vllm-primary (Replicas: 1 -> 3)"]
            Pod1["vLLM Pod #1 (Port 8000)\nGracePeriod: 60s + preStop sleep 5"]
            Pod2["vLLM Pod #2 (Warm PVC Scale-Out)"]
            Pod3["vLLM Pod #3 (Warm PVC Scale-Out)"]
        end
        PVC[("Shared PVC: hf-model-cache-pvc\nHF_HOME=/cache/huggingface")]
        ScaledObj["KEDA ScaledObject (vllm-keda-scaler)\nTriggers: waiting > 5 OR kv_cache > 0.80\nscaleDown stabilizationWindowSeconds: 300"]
    end

    subgraph MonitoringNS["Namespace: monitoring"]
        DCGM["NVIDIA DCGM Exporter (dcgm-exporter-svc:9400)\nFB_USED, GPU_UTIL, SM_ACTIVE, DRAM_ACTIVE, XID/ECC"]
        Prom["Prometheus Server (prometheus-operated:9090)\nScrapes /metrics every 15s + Evaluates Burn-Rate & DCGM Alerts"]
        Grafana["Grafana Dashboard (monitoring-grafana:3000)\ngrafana-dashboard-vllm-v1.json"]
    end

    subgraph KEDANS["Namespace: keda"]
        KEDA["KEDA Operator & Metrics Server"]
    end

    Users -->|"POST /v1/chat/completions"| Gateway
    Gateway --> Svc
    Svc --> Pod1 & Pod2 & Pod3
    PVC -.->|"Zero-Download Model Load"| Pod1 & Pod2 & Pod3
    Pod1 & Pod2 & Pod3 -.->|"Expose vllm:* V1 Metrics"| Prom
    DCGM -.->|"Expose DCGM_FI_* Metrics"| Prom
    Prom --> Grafana
    Prom -->|"PromQL Query (15s polling)"| KEDA
    KEDA -.->|"Reconciles Spec"| ScaledObj
    ScaledObj ==>|"Scale Deployment 1..3 Replicas"| ServingPool
```

---

## 3. Core Theory & Deep-Dive Engineering Math

### 3.1 การผ่าตัดเมทริกซ์การ์ดจอ NVIDIA DCGM: ทำไม `DCGM_FI_DEV_GPU_UTIL` ถึงหลอกตาวิศวกร?

ในเครื่องมือพื้นฐานอย่าง `nvidia-smi` หรือเมทริกซ์ `DCGM_FI_DEV_GPU_UTIL` ของ NVIDIA Data Center GPU Manager (DCGM) นิยามของคำว่า **"GPU Utilization (%)"** คือ:
> *"สัดส่วนของเวลาในรอบการสุ่มตัวอย่างที่มี CUDA Kernel อย่างน้อย **1 ตัว** กำลังรันอยู่บนการ์ดจอ ไม่ว่า Kernel นั้นจะใช้ Streaming Multiprocessors (SMs) เพียง 1 ตัวจากทั้งหมด 58 ตัว หรือใช้ครบทุกตัวก็ตาม!"*

ในเวิร์กโหลดการเสิร์ฟ LLM พฤติกรรมของฮาร์ดแวร์ใน 2 เฟสมีความแตกต่างกันอย่างสิ้นเชิง:

| เฟสการทำงาน / เมทริกซ์ DCGM | คำอธิบายเชิงสถาปัตยกรรมฮาร์ดแวร์ | ค่าที่เห็นในเฟส Prefill (Compute-Bound) | ค่าที่เห็นในเฟส Decode ที่ Batch ต่ำ (Memory-Bandwidth-Bound) |
| :--- | :--- | :---: | :---: |
| **`DCGM_FI_DEV_GPU_UTIL`** (`0–100%`) | มี Kernel อย่างน้อย 1 ตัวรันอยู่บน GPU หรือไม่ | `95% – 100%` | `90% – 100%` *(หลอกตาว่าเต็ม!)* |
| **`DCGM_FI_PROF_SM_ACTIVE`** (`0.0–1.0`) | สัดส่วนเวลาเฉลี่ยที่ Streaming Multiprocessors (SMs) มีคำสั่งประมวลผลจริง | **`0.75 – 0.95` (สูง)** | **`0.08 – 0.25` (ต่ำมาก — SMs ว่างงาน!)** |
| **`DCGM_FI_PROF_DRAM_ACTIVE`** (`0.0–1.0`) | สัดส่วนการใช้แบนด์วิดท์หน่วยความจำการ์ดจอ (VRAM Bus Saturation) | `0.30 – 0.55` | **`0.75 – 0.92` (คอขวดอยู่ที่บัส VRAM!)** |
| **`DCGM_FI_DEV_FB_USED`** (`MiB`) | พื้นที่หน่วยความจำ Framebuffer (VRAM) ที่ถูกจองใช้งานจริง | คงที่ตาม `--gpu-memory-utilization` (เช่น `~22,600 MiB` บน L4) | คงที่ตาม `--gpu-memory-utilization` *(ดูพื้นที่ว่างจริงต้องดู `vllm:kv_cache_usage_perc`)* |

> [!IMPORTANT]
> **ข้อสรุปเชิงวิศวกรรมสำหรับ SRE:**
> 1. **ห้ามใช้ `DCGM_FI_DEV_FB_USED` เพื่อดูว่า KV-Cache เต็มหรือยัง** เพราะ `vLLM` จอง VRAM ก้อนใหญ่ไว้ล่วงหน้าตั้งแต่ตอนบูตแล้ว ค่า `DCGM_FI_DEV_FB_USED` จึงแช่อยู่ที่ ~92% ตลอดเวลาแม้ไม่มีผู้ใช้เลย ต้องดูที่ **`vllm:kv_cache_usage_perc`** เท่านั้น
> 2. **เมื่อเห็น `DCGM_FI_DEV_GPU_UTIL` สูง 98% แต่ Throughput ต่ำ** ให้ดูค่าคู่ขนานระหว่าง `DCGM_FI_PROF_SM_ACTIVE` และ `DCGM_FI_PROF_DRAM_ACTIVE` หาก `DRAM_ACTIVE` สูงแต่ `SM_ACTIVE` ต่ำ แปลว่าระบบติดคอขวด Memory Bandwidth ในเฟส Decode ซึ่งแก้ได้ด้วยการทำ Quantization (AWQ/FP8) หรือเพิ่มขนาด Batch เพื่อให้การดึงน้ำหนักโมเดล 1 ครั้งคำนวณได้หลายคำขอพร้อมกัน

### 3.2 คณิตศาสตร์ของ PromQL สำหรับ `vLLM` V1 Histograms และ Counters

เนื่องจาก Prometheus เก็บข้อมูลความหน่วง (`vllm:time_to_first_token_seconds_bucket` และ `vllm:inter_token_latency_seconds_bucket` / `vllm:time_per_output_token_seconds_bucket`) ในรูปแบบ **Cumulative Histogram Buckets** ตามขอบเขต `le` (Less than or Equal to) การคำนวณเปอร์เซ็นไทล์ที่ $q$ (เช่น $q = 0.95$ สำหรับ p95) ในช่วงเวลา $\Delta t$ (เช่น `5m`) จะใช้การประมาณค่าเชิงเส้น (Linear Interpolation) ภายในถังที่บรรจุตำแหน่งที่ $q \times N_{\text{total}}$:

$$\text{Quantile}(q) = B_{\text{lower}} + (B_{\text{upper}} - B_{\text{lower}}) \times \left(\frac{q \cdot R_{\text{total}} - R_{\text{lower}}}{R_{\text{upper}} - R_{\text{lower}}}\right)$$

โดยที่ $R_k = \sum \text{rate}(\text{bucket}_k[\Delta t])$ คืออัตราการเกิดเหตุการณ์สะสมในถังที่ $k$

#### ตัวอย่างการคำนวณจริงด้วยตัวเลข (Worked Numerical Example)
สมมติในรอบ 5 นาทีที่ผ่านมา มีคำขอเข้ามาทั้งหมดด้วยอัตรา $R_{\text{total}} = 100\text{ req/s}$ และถังมาตรฐานของ `vllm:time_to_first_token_seconds_bucket` (ซึ่งใน `vLLM` ใช้ขอบเขต `..., 0.5, 0.75, 1.0, ...`) มีค่าอัตราดังนี้:
- ถัง `le="0.5"` ($500\text{ ms}$): $R_{\text{lower}} = 80\text{ req/s}$
- ถัง `le="0.75"` ($750\text{ ms}$): $R_{\text{upper}} = 96\text{ req/s}$
- เราต้องการหาค่า **p95 TTFT ($q = 0.95$)**:
  - เป้าหมายอันดับคือ $q \cdot R_{\text{total}} = 0.95 \times 100 = 95\text{ req/s}$ (ซึ่งตกอยู่ระหว่างถัง `0.5s` และ `0.75s`)
  - แทนค่าลงในสมการ:
    $$\text{TTFT}_{p95} = 0.5 + (0.75 - 0.5) \times \left(\frac{95 - 80}{96 - 80}\right) = 0.5 + 0.25 \times \left(\frac{15}{16}\right) = 0.5 + 0.234 = \mathbf{0.734\text{ วินาที (734 ms)}}$$
  *(ด้วยเหตุนี้ กฎแจ้งเตือน `VLLMHighTTFTBurnRateCritical` ในบทนี้จึงใช้ขอบเขตจริง `le="0.75"` แทน `le="0.8"` เพื่อไม่ให้คิวรีบน `vLLM` จริงได้ค่าว่าง)*

#### ตารางสูตร PromQL มาตรฐานสำหรับแดชบอร์ด `vLLM` V1 (ต้องตรงกัน 100% ใน Grafana และ Alert Rules)

| ตัวชี้วัด (SLI / Telemetry Metric) | สูตร PromQL มาตรฐานสำหรับ `vLLM` V1 Engine | เกณฑ์เป้าหมาย (SLO / Alert Threshold) |
| :--- | :--- | :--- |
| **p95 TTFT (Time to First Token)** | `histogram_quantile(0.95, sum(rate(vllm:time_to_first_token_seconds_bucket[5m])) by (le))` | `< 0.8s` (Alert `le="0.75"`) |
| **p95 ITL / TPOT (Inter-Token Latency)** | `histogram_quantile(0.95, sum(rate(vllm:inter_token_latency_seconds_bucket[5m])) by (le)) or histogram_quantile(0.95, sum(rate(vllm:time_per_output_token_seconds_bucket[5m])) by (le))` | `< 0.03s` (30 ms — ใช้ ITL เป็น Primary + TPOT Compat Alias) |
| **KV-Cache Pool Utilization (%)** | `avg(vllm:kv_cache_usage_perc)` | Scale-out เมื่อ `> 0.80` (Critical `> 0.92`) |
| **Waiting Queue Depth (Requests)** | `sum(vllm:num_requests_waiting)` | Scale-out เมื่อ `> 5` ต่อเรพลิกา |
| **Prefix Cache Hit Rate (%)** | `sum(rate(vllm:prefix_cache_hits_total[5m])) / clamp_min(sum(rate(vllm:prefix_cache_queries_total[5m])), 1e-9)` | `> 0.70` (70% สำหรับงาน RAG/Agent; ใช้ `1e-9` แทน `1` เพื่อไม่ให้ตัวหารเพี้ยนเมื่อ QPS ต่ำ) |
| **Preemption Rate (Recomputes/sec)** | `sum(rate(vllm:num_preemptions_total[5m]))` | ต้องเท่ากับ `0` (Alert ทันทีเมื่อ `> 0`) |
| **Total Output Token Throughput** | `sum(rate(vllm:generation_tokens_total[1m]))` | ติดตามความจุรวมของคลัสเตอร์ (Tokens/sec) |

> [!WARNING]
> **ข้อควรระวังพื้นฐาน: Prometheus Pull Model & High-Cardinality Trap**  
> Prometheus ทำงานแบบ **Pull-based Scrape** (วิ่งไปดึง `/metrics` จาก Pod ทุกๆ 15–30 วินาที) และเก็บแต่ละชุด Label เป็น 1 Time Series แยกกัน **ห้ามนำค่าที่เปลี่ยนไปเรื่อยๆ อย่าง `user_id`, `request_id`, หรือ `prompt_hash` มาใส่เป็น Label ใน Prometheus Metric โดยเด็ดขาด** เพราะจะทำให้เกิด **Cardinality Explosion** จน Prometheus กิน RAM ทะลุเพดานและล่มทั้งระบบ (ให้เก็บ `user_id`/`request_id` ไว้ใน Structured JSON Logs หรือ OTel Trace Span Attributes แทน)

### 3.3 คณิตศาสตร์การขยายขนาดด้วย KEDA (`ScaledObject`) และ Error Budget Burn Rate

#### 1. สมการคำนวณจำนวนพอดเป้าหมายของ KEDA (Desired Replicas Formula)
เมื่อผูก `KEDA ScaledObject` เข้ากับทริกเกอร์ของ Prometheus จำนวนพอดที่ต้องการ ($N_{\text{desired}}$) จะคำนวณจากค่าสูงสุดของทุกทริกเกอร์ที่เปิดใช้งาน:

$$N_{\text{desired}} = \min\Biggl(N_{\text{max}}, \max\biggl(N_{\text{min}}, \left\lceil \frac{\sum \texttt{vllm:num\_requests\_waiting}}{T_{\text{queue}}} \right\rceil, \left\lceil N_{\text{current}} \times \frac{\text{avg}(\texttt{vllm:kv\_cache\_usage\_perc})}{T_{\text{kv}}} \right\rceil\biggr)\Biggr)$$

**ตัวอย่างการคำนวณจริง:**
กำหนดให้ $N_{\text{min}} = 1, N_{\text{max}} = 3$, เกณฑ์คิวรอ $T_{\text{queue}} = 5$ คำขอต่อพอด, และเกณฑ์การใช้ KV-Cache $T_{\text{kv}} = 0.80$:
- ขณะมีพอดรันอยู่ $N_{\text{current}} = 1$ ตัว เกิดทราฟฟิกกระชากทำให้มีคำขอติดคิวรอ $\sum \texttt{vllm:num\_requests\_waiting} = 14$ คำขอ และ `vllm:kv_cache_usage_perc` พุ่งขึ้นเป็น `0.92`
- ทริกเกอร์ที่ 1 (Queue): $\lceil 14 / 5 \rceil = \lceil 2.8 \rceil = \mathbf{3\text{ พอด}}$
- ทริกเกอร์ที่ 2 (KV-Cache): $\lceil 1 \times (0.92 / 0.80) \rceil = \lceil 1.15 \rceil = \mathbf{2\text{ พอด}}$
- KEDA จะเลือกค่าสูงสุดคือ $\max(1, 3, 2) = \mathbf{3\text{ พอด}}$ ทันที!
- และเนื่องจากพอดที่ 2 และ 3 เมานต์โวลุ่ม **`hf-model-cache-pvc` (`HF_HOME=/cache/huggingface`)** ที่มีไฟล์โมเดลอยู่แล้ว จึงข้ามการดาวน์โหลดจากอินเทอร์เน็ต 100% (บน Mock Pod พร้อมใน `< 10 วินาที` ส่วนพอด NVIDIA L4 GPU จริงพร้อมใน `~35–75 วินาที` บนโหนดที่ pre-pull อิมเมจ `vllm/vllm-openai` ขนาด `~10 GB` ไว้แล้ว เทียบกับ `~195+ วินาที` เมื่อโหลดจาก Hub ใหม่หรือ `3–6+ นาที` หากต้องบูตโหนด GPU ใหม่และดึงอิมเมจ `10 GB` จากศูนย์; หาก KEDA ขยายข้ามหลาย Node ต้องใช้ Storage แบบ `ReadWriteMany` เช่น EFS/Filestore/Lustre และระวัง Read-Storm Bandwidth Throttling เมื่อหลายพอดอ่านไฟล์ `~5.6 GB` พร้อมกัน)
- **ความต่างสำคัญระหว่าง `cooldownPeriod` กับ HPA `scaleDown.stabilizationWindowSeconds`:** ใน KEDA ค่า `cooldownPeriod: 120` ใช้ควบคุม **เฉพาะการลดพอดจาก `1 → 0` (Scale-to-Zero)** เท่านั้น! เมื่อเราตั้ง `minReplicaCount: 1` การหน่วงไม่ให้พอดแกว่งตอนลดจาก `3 → 1` (Scale-Down Damping) จะถูกควบคุมโดย **`advanced.horizontalPodAutoscalerConfig.behavior.scaleDown.stabilizationWindowSeconds: 300`** ของ HPA แทน!

#### 2. สมการอัตราการเผาผลาญงบประมาณความผิดพลาด (SLO Error Budget Burn Rate)
สมมติเรากำหนดเป้าหมายระดับการให้บริการ (**SLO**) ที่ **$99.9\%$** ในรอบ 30 วัน ($720$ ชั่วโมง):
- **งบประมาณความผิดพลาด (Error Budget):** $1 - 0.999 = 0.001$ ($0.1\%$ ของคำขอทั้งหมด หรือคิดเป็นเวลาล่มรวมไม่เกิน $43.2$ นาทีต่อเดือน)
- **Burn Rate ($B$):** คืออัตราเร็วที่ระบบกำลังใช้ Error Budget เทียบกับอัตราปกติ:
  $$B = \frac{\text{Observed Error or Latency Breach Ratio}}{\text{1 - SLO}} = \frac{E_{\text{window}}}{0.001}$$
  - หาก $B = 1.0$: งบประมาณจะหมดพอดีในเวลา 30 วัน
  - หาก **$B = 14.4$** (คือมีคำขอช้าเกินเกณฑ์ SLA หรือล้มเหลวถึง $1.44\%$ ติดต่อกันในหน้าต่าง 5 นาทีและ 1 ชั่วโมง): งบประมาณทั้งเดือนจะถูกเผาผลาญหมดภายในเวลาเพียง $720 / 14.4 = \mathbf{50\text{ ชั่วโมง}}$ ซึ่งต้องปลุกวิศวกรเวร (**Page P1 Critical Alert**) ทันที!

### 3.4 มาตรฐาน OpenTelemetry GenAI Semantic Conventions Schema

เพื่อให้ระบบติดตาม (Distributed Tracing & Structured Logging) จากชั้น `LiteLLM Proxy` เข้ากันได้กับเครื่องมือมาตรฐานสากลโดยไม่ต้องติดตั้งฐานข้อมูล Trace ขนาดใหญ่เพิ่มบนเครื่อง Local 16GB RAM เราใช้สคีมา **OpenTelemetry GenAI Semantic Conventions (`v1.28+`)** ในการแนบ Attributes มาตรฐานดังนี้:

```json
{
  "trace_id": "4bf92f3577b34da6a3ce929d0e0e4736",
  "span_name": "chat Qwen/Qwen2.5-7B-Instruct-AWQ",
  "attributes": {
    "gen_ai.system": "vllm",
    "gen_ai.operation.name": "chat",
    "gen_ai.request.model": "Qwen/Qwen2.5-7B-Instruct-AWQ",
    "gen_ai.request.max_tokens": 256,
    "gen_ai.request.temperature": 0.2,
    "gen_ai.usage.input_tokens": 2176,
    "gen_ai.usage.output_tokens": 256,
    "gen_ai.response.finish_reasons": ["stop"],
    "gen_ai.server.time_to_first_token": 0.640,
    "gen_ai.server.time_per_output_token": 0.0235,
    "ai.platform.tenant_tier": "realtime-team",
    "ai.platform.pdpa_redactions": 1,
    "ai.platform.cache_hit": false
  }
}
```

---

## 4. Hands-on Lab (Dual-Path Execution)

แล็บในบทที่ 5 ประกอบด้วยไฟล์แดชบอร์ด Grafana, กฎแจ้งเตือน Prometheus, การตั้งค่า KEDA Autoscaler, และสคริปต์จำลองเหตุวิกฤต โดยเก็บอยู่ในโฟลเดอร์ `labs/m5-observability-sre/`

### 4.1 โครงสร้างไฟล์ใน `labs/m5-observability-sre/`

```text
labs/m5-observability-sre/
├── grafana-dashboard-vllm-v1.json  # แดชบอร์ด Grafana 9 แผงสำหรับ vLLM V1 & DCGM Metrics (แยกแกน FB_USED MiB, Primary ITL & clamp_min 1e-9)
├── prometheus-alert-rules.yaml     # กฎแจ้งเตือน 2 กลุ่ม: vllm_v1_serving_slo (Burn-Rate le="0.75", ITL) + nvidia_dcgm_hardware (XID/ECC/Throttle)
├── keda-vllm-scaledobject.yaml     # Pure KEDA ScaledObject (pod=~"vllm-primary-.*", scaleDown stabilizationWindowSeconds: 300) — ปลอดภัยสำหรับ Cloud GPU
├── mock-vllm-deployment.yaml       # Local Path A Mock Deployment แยกต่างหาก (app: vllm-serving, inference-pool: vllm-qwen-pool, HF_HOME=/cache/huggingface)
├── servicemonitor-vllm.yaml        # ServiceMonitor ของ Prometheus Operator สำหรับขูด vllm-serving & dcgm-exporter
├── otel-32gb-overlay/              # Optional Overlay สำหรับเครื่อง 32GB+ (OpenTelemetry Collector, Tempo Lightweight, LiteLLM OTel Patch)
│   ├── README.md
│   ├── litellm-otel-patch.yaml
│   ├── otel-collector.yaml
│   └── tempo-lightweight.yaml
├── chaos/
│   └── trigger_incident.py         # สคริปต์จำลองทราฟฟิกกระชาก 10x + Long-Context Flood และทดสอบการสเกล KEDA
├── docs/
│   ├── adr-004-observability-and-keda-autoscaling.md            # เอกสาร ADR-004
│   ├── runbook-kvcache-saturation-and-high-ttft.md              # Production Runbook RB-AI-005
│   └── postmortem-001-peak-hour-latency-outage.md               # Blameless Postmortem PM-2026-1111
└── verify_m5.sh                    # สคริปต์ตรวจวัดผลอัตโนมัติประจำบทที่ 5 (VERIFY_MODE=static|cluster)
```

---

### Path A: No-GPU Local Path (\$0 — รันบนเครื่อง Local 16GB RAM ด้วย `mock_vllm_server` + KEDA Simulator)

#### ขั้นตอนที่ 1: ตรวจสอบไฟล์ `keda-vllm-scaledobject.yaml` และ `prometheus-alert-rules.yaml`

เปิดดูการตั้งค่า `ScaledObject` ใน `labs/m5-observability-sre/keda-vllm-scaledobject.yaml` และ Mock Deployment สำหรับ Path A ใน `labs/m5-observability-sre/mock-vllm-deployment.yaml` (รันจากรากของคลังโค้ด):

```bash
cat labs/m5-observability-sre/keda-vllm-scaledobject.yaml
# สำหรับ Path A (Local Kind Mock) ให้ Apply mock-vllm-deployment.yaml แยกต่างหากก่อน (ห้าม Apply ทับพอด GPU จริงใน Path B!):
# kubectl apply -f labs/m5-observability-sre/mock-vllm-deployment.yaml
# kubectl apply -f labs/m5-observability-sre/keda-vllm-scaledobject.yaml
```

สังเกตองค์ประกอบทางวิศวกรรมที่สำคัญ 4 จุดในไฟล์ทั้งสองนี้:
1. **การแยก Mock Deployment ออกจาก `ScaledObject` (`mock-vllm-deployment.yaml`):** แยก `Deployment/vllm-primary` (`mock-vllm-server:1.0.0`, `runAsNonRoot: true`, `runAsUser: 10001`, `readOnlyRootFilesystem: true`, ป้าย `app: vllm-serving` และ `inference-pool: vllm-qwen-pool`, เมานต์ `hf-model-cache-pvc` ที่ `HF_HOME=/cache/huggingface`) ออกจาก `keda-vllm-scaledobject.yaml` เพื่อให้ Path B (Cloud GPU ที่รันพอด `vLLM` จริงจาก M2 Helm) สั่ง Apply `ScaledObject` ได้โดยไม่เผลอทับพอด GPU จริงด้วย Mock!
2. **การตั้งค่า Graceful Shutdown (`terminationGracePeriodSeconds: 60` + `preStop: ["sh", "-c", "sleep 5"]`) และ Scale-Down Stabilization (`stabilizationWindowSeconds: 300`):** เมื่อโหลดลดลง `scaleDown.stabilizationWindowSeconds: 300` จะหน่วงการลดเรพลิกาจาก `3 → 1` เพื่อกันอาการ Scale Flap (ส่วน `cooldownPeriod: 120` ใช้เฉพาะ Scale-to-Zero `1 → 0`) จากนั้น Kubernetes จะถอดพอดออกจาก Service Endpoint ก่อน 5 วินาที และให้เวลาพอดจบสตรีมอีก 60 วินาทีก่อนส่ง `SIGKILL`
3. **ทริกเกอร์คู่ของ KEDA แบบแยก `metricType` และกรองตาม Pod Name (`pod=~"vllm-primary-.*"`):**
   - ทริกเกอร์ `vllm-waiting-requests-queue` ใช้ **`metricType: AverageValue`** บน Query `sum(vllm:num_requests_waiting{namespace="ai-platform",pod=~"vllm-primary-.*"})` เทียบกับ `threshold: "5"` (คำนวณ $\lceil \text{sum} / 5 \rceil$)
   - ทริกเกอร์ `vllm-kv-cache-usage-ratio` ใช้ **`metricType: Value`** บน Query `avg(vllm:kv_cache_usage_perc{namespace="ai-platform",pod=~"vllm-primary-.*"})` เทียบกับ `threshold: "0.80"` (คำนวณ $\lceil N_{\text{current}} \times \text{avg} / 0.80 \rceil$ อย่างถูกต้องโดยไม่เกิดอาการสเกลลดลงก่อนเวลาเมื่อมีหลายพอด!) และใช้ Label `pod=~"vllm-primary-.*"` แทน `server_id` เพื่อให้ทำงานได้ทั้งกับ `mock_vllm_server` และ `vLLM` จริงบน GPU โดยไม่เอาโหลดของ `vllm-secondary` มาปะปน
4. **กฎ Multi-Window SLO Burn Rate + NVIDIA DCGM Hardware Alerts (`prometheus-alert-rules.yaml`):** แจ้งเตือน `VLLMHighTTFTBurnRateCritical` เฉพาะเมื่ออัตราการละเมิดถัง `le="0.75"` เกิน `14.4 × 0.001 = 1.44%` พร้อมกันทั้งหน้าต่าง `5m` และ `1h`, แจ้งเตือน `VLLMHighITLWarning` เมื่อ p95 ITL เกิน `30 ms`, และเพิ่มกลุ่ม `nvidia_dcgm_hardware.rules` (`NvidiaGPUXidErrorCritical`, `NvidiaGPUECCDoubleBitErrorCritical`, `NvidiaGPUClockThrottleWarning`) เพื่อตรวจจับความผิดพลาดระดับฮาร์ดแวร์ GPU!

#### ขั้นตอนที่ 2: รันสคริปต์จำลองเหตุวิกฤตและทดสอบวงจร KEDA Autoscaling (`chaos/trigger_incident.py`)

รันสคริปต์ `labs/m5-observability-sre/chaos/trigger_incident.py` เพื่อจำลองเหตุการณ์ทราฟฟิกพุ่งกระชาก 10 เท่า (Long-Context Queue Surge) และตรวจสอบว่าอัลกอริทึมของ KEDA และกฎแจ้งเตือน Prometheus ทำงานถูกต้อง:

```bash
python3 labs/m5-observability-sre/chaos/trigger_incident.py --simulate
```

> **Live Chaos Mode (สำหรับเครื่อง RAM 32GB เช่น HP Victus หรือ Cluster จริง):**
> เมื่อติดตั้ง Prometheus, KEDA, LiteLLM และ `vllm-primary` บนคลัสเตอร์ `kind` เรียบร้อยแล้ว ให้เปิด `kubectl port-forward` พอร์ต `8000` และ `4000` แล้วรันโหมด `--live` เพื่อฉีด Chaos และยิง HTTP โหลดจริงให้ KEDA สเกล Pod 1 → 3:
> ```bash
> python3 labs/m5-observability-sre/chaos/trigger_incident.py --live --dry-run
> # ตัด --dry-run ออกเมื่อเปิด port-forward แล้ว และล้างค่า Chaos หลังจบด้วย --live --reset
> ```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
================================================================================
 [M5 CHAOS DRILL] Simulating 10x Long-Context Traffic Surge on vllm-primary
================================================================================
[T+00s] Baseline State  : Replicas=1 | WaitingQueue=1  | KV_Usage=22.0% | TTFT_p95=380ms | Alerts=NONE
[T+15s] Traffic Surge!  : Replicas=1 | WaitingQueue=18 | KV_Usage=94.0% | TTFT_p95=2950ms | Preemptions=6
[ALERT FIRED] VLLMKVCacheSaturationWarning (kv_cache_usage_perc=0.94 > 0.85)
[ALERT FIRED] VLLMPreemptionThrashingCritical (preemptions_total=6 > 0)
[ALERT FIRED] VLLMHighTTFTBurnRateCritical (ttft_p95_ms=2950ms > 800ms)
[KEDA SCALER] Trigger 1 (WaitingQueue=18 / threshold=5 -> ceil(3.60)=4, capped=3)
[KEDA SCALER] Trigger 2 (KV_Usage=1 * 0.94 / 0.80 -> ceil(1.17)=2)
[KEDA ACTION] Scaling deployment/vllm-primary: 1 -> 3 replicas (Mounting PVC: hf-model-cache-pvc at HF_HOME=/cache/huggingface)
[T+25s] Pods Ready (<10s simulated/mock warm cache start; ~35-75s on Cloud L4 GPU PVC): Replicas=3 | Load balanced across 3 pods
[T+40s] Post-Scale State: Replicas=3 | WaitingQueue=2  | KV_Usage=31.3% | TTFT_p95=490ms | Preemptions=0
[RECOVERY] All SLOs restored (TTFT p95 490ms < 800ms SLA). Zero dropped streaming requests!
================================================================================
```

#### ขั้นตอนที่ 3: รันชุดทดสอบอัตโนมัติของบทที่ 5 (`verify_m5.sh`)

```bash
VERIFY_MODE=static bash labs/m5-observability-sre/verify_m5.sh
```

---

### Path B: Cloud L4 GPU Path (รันพร้อม NVIDIA DCGM Exporter จริงบนโหนดการ์ดจอ L4)

เมื่อรันบนคลัสเตอร์ที่มีโหนดการ์ดจอ NVIDIA L4 จริง:
1. ติดตั้ง `kube-prometheus-stack` และ NVIDIA `dcgm-exporter` (หรือเปิดใช้ผ่าน NVIDIA GPU Operator) ในเนมสเปซ `monitoring` และติดตั้ง KEDA ในเนมสเปซ `keda`:
   ```bash
   helm repo add prometheus-community https://prometheus-community.github.io/helm-charts
   helm repo add gpu-helm-charts https://nvidia.github.io/dcgm-exporter/helm-charts
   helm repo add kedacore https://kedacore.github.io/charts
   helm repo update
   helm upgrade --install monitoring prometheus-community/kube-prometheus-stack -n monitoring --create-namespace
   helm upgrade --install dcgm-exporter gpu-helm-charts/dcgm-exporter -n monitoring
   helm upgrade --install keda kedacore/keda -n keda --create-namespace
   ```
2. นำเข้าไฟล์แดชบอร์ด `labs/m5-observability-sre/grafana-dashboard-vllm-v1.json` เข้าสู่ Grafana และสั่ง `kubectl apply` `ServiceMonitor`, กฎแจ้งเตือน, และ `KEDA ScaledObject`:
   ```bash
   kubectl apply -f labs/m5-observability-sre/servicemonitor-vllm.yaml
   kubectl apply -f labs/m5-observability-sre/prometheus-alert-rules.yaml
   kubectl apply -f labs/m5-observability-sre/keda-vllm-scaledobject.yaml
   ```

---

## 5. Chaos & Troubleshooting Drills

### สถานการณ์จำลอง: 10x Traffic Surge & KV-Cache Saturation Incident (`INC-2026-1111`)

#### 1. สัญญาณเตือนภัยที่ดังขึ้น (Alerts Fired)
- `VLLMKVCacheSaturationWarning`: ค่า `vllm:kv_cache_usage_perc` เกิน `0.85` นานติดต่อกันเกิน 2 นาที
- `VLLMPreemptionThrashingCritical`: ค่า `rate(vllm:num_preemptions_total[5m]) > 0` (คำขอถูกเตะออกและคำนวณใหม่ซ้ำๆ)
- `VLLMHighTTFTBurnRateCritical`: อัตราการละเมิดถัง `vllm:time_to_first_token_seconds_bucket{le="0.75"}` เกิน `1.44%` (`14.4x` Burn Rate) ทั้งหน้าต่าง `5m` และ `1h`

#### 2. ขั้นตอนการตรวจสอบหน้างาน (Triage Steps)
1. เปิดแดชบอร์ด Grafana (`vLLM V1 & GPU Telemetry Production Dashboard`) ดูแผง **KV-Cache Usage %** คู่กับ **Waiting Requests Queue**
2. ตรวจสอบสถานะของ KEDA ScaledObject:
   ```bash
   kubectl get scaledobject vllm-keda-scaler -n ai-platform
   kubectl describe hpa keda-hpa-vllm-keda-scaler -n ai-platform
   ```
3. ตรวจสอบว่าพอดใหม่ที่ถูกสร้างขึ้นติดสถานะ `Pending` (เพราะโควตา GPU เต็ม) หรือกำลังโหลดโมเดลจาก `hf-model-cache-pvc` อยู่หรือไม่

---

## 6. Optimization Exercise

ในโจทย์ข้อนี้ เราเปรียบเทียบประสิทธิภาพและความคุ้มทุนของการขยายขนาดอัตโนมัติตามกระบวนการ 5 ขั้นตอน (**Baseline → Hypothesis → Fix → Measure → Explain**):

### 1. Baseline (การใช้ CPU-based HPA และไม่มี Shared `HF_HOME` Volume Cache)
- **การตั้งค่าเริ่มต้น:** ตั้งค่า Kubernetes HPA มาตรฐานให้ขยายพอดเมื่อ `CPU Utilization > 75%` และไม่ได้ผูกโวลุ่ม `hf-model-cache-pvc`
- **อาการที่พบเมื่อเกิดโหลดพีค 3 เท่า:**
  - เนื่องจากคอขวดของ `vLLM` อยู่ที่พื้นที่ KV-Cache บน VRAM และคิวรอใน Scheduler ไม่ใช่ CPU ของโฮสต์ ค่า CPU จึงอยู่ที่เพียง `42%` ทำให้ **CPU HPA ไม่สั่งขยายพอดเลย!**
  - แม้จะสั่งขยายพอดด้วยมือ (`kubectl scale --replicas=3`) พอดใหม่ทั้ง 2 ตัวต้องดาวน์โหลดโมเดลขนาด `~5.6 GB` (`5.22 GiB`) ใหม่จากอินเทอร์เน็ต ใช้เวลา **Cold-start นานถึง 195+ วินาที** (และหากต้องดึงอิมเมจ `vllm/vllm-openai` ~10 GB + บูตโหนด GPU ใหม่จะพุ่งถึง `3–6+ นาที`) ซึ่งตลอดช่วงเวลานั้นคำขอของผู้ใช้เกิด Timeout และ Preemption Thrashing อย่างหนัก

### 2. Hypothesis (การตั้งสมมติฐาน)
- **สมมติฐาน:** หากเราเปลี่ยนมาใช้ **KEDA `ScaledObject`** ที่วัดค่า `vllm:num_requests_waiting > 5` และ `vllm:kv_cache_usage_perc > 0.80` ทุกๆ 15 วินาที พร้อม `scaleDown.stabilizationWindowSeconds: 300` ร่วมกับการผูกโวลุ่มแคช `hf-model-cache-pvc` (`HF_HOME=/cache/huggingface`) และตั้งค่า `terminationGracePeriodSeconds: 60` ระบบจะสามารถตรวจจับคอขวดได้ภายใน 15 วินาที พอดใหม่ไม่ต้องเสียเวลาดาวน์โหลดโมเดลซ้ำผ่านเครือข่าย (`< 10s` บน Mock Pod หรือ `~35–75s` บน Cloud L4 GPU ที่ pre-pull อิมเมจไว้แล้ว) และลดค่า TTFT p95 หลังสเกลกลับลงมาอยู่ภายใต้เกณฑ์ `< 800 ms` โดยไม่มีคำขอหลุดตอน Scale-in

### 3. Fix (การลงมือปรับจูน)
ใช้ไฟล์ `labs/m5-observability-sre/keda-vllm-scaledobject.yaml` (pure `ScaledObject` พร้อม `scaleDown.stabilizationWindowSeconds: 300` สำหรับ `3 → 1` และ `cooldownPeriod: 120` สำหรับ `1 → 0`) คู่กับ `mock-vllm-deployment.yaml` (Path A) หรือ M2 Helm Deployment จริง (Path B)

### 4. Measure (ตารางเปรียบเทียบผลลัพธ์ Before vs After)

> [!NOTE]
> **Modeled / Simulated Reference (Rule 10 Honesty Disclosure):** ตัวเลขในตารางด้านล่างเป็นค่าอ้างอิงจากแบบจำลองและสคริปต์จำลองเหตุการณ์ (`chaos/trigger_incident.py --simulate`) เพื่อเปรียบเทียบช่วง **Transient Surge Peak** (ก่อนพอดใหม่พร้อม) แยกจาก **Post-Scale Steady-State** (หลังขยายครบ 3 พอด) บนคลัสเตอร์ GPU จริงเวลา Cold-Start จะขึ้นกับการ pre-pull อิมเมจ `~10 GB` และแบนด์วิดท์ของ Shared Storage (EFS/Lustre) ด้วย

| ตัวชี้วัด (Metric under 3x Traffic Surge) | Baseline: CPU HPA + No Shared Cache | Optimized: KEDA (`waiting` + `kv_cache`) + Shared `HF_HOME` PVC | การเปลี่ยนแปลง (Improvement) |
| :--- | :---: | :---: | :---: |
| **Time to Detect Bottleneck (วินาที)** | `Never` (CPU อยู่ที่ 42% ไม่ถึงเกณฑ์ 75%) | **`15 วินาที`** (จับจากคิวรอและ KV-Cache ตรงๆ) | **ตรวจจับคอขวด LLM ได้ 100%** |
| **Pod Scale-Out Ready Time (Warm Node)** | `195+ วินาที` (ดาวน์โหลดโมเดล ~5.6 GB ซ้ำ) | **`~8.5 วินาที` (Mock Pod) / `~35–75 วินาที` (Cloud L4 GPU pre-pulled)** | **ตัดเวลาดาวน์โหลดโมเดลออก 100%** |
| **Transient Surge Peak TTFT p95 (ก่อน Scale เสร็จ)** | `6,450 ms` (SLA Breach ยาวต่อเนื่อง) | **`2,950 ms`** *(ชั่วคราว ~10–75s ระหว่างรอพอดใหม่)* | **ลดยอดพีคชั่วคราวลง 54.3%** |
| **Post-Scale Steady-State TTFT p95 (หลังครบ 3 พอด)** | `6,450 ms` (ไม่ฟื้นตัวจนโหลดหมด) | **`490 ms`** *(หลังสเกลครบ 3 พอด)* | **คืนสู่ SLA `< 800 ms` อัตโนมัติ** |
| **Dropped Streaming Requests ตอน Scale-In** | `14 คำขอ` (ถูกตัด `SIGKILL` ทันที) | **`0 คำขอ`** (`terminationGracePeriodSeconds: 60` + `stabilizationWindowSeconds: 300`) | **Zero-Downtime Scale-In 100%** |

### 5. Explain (การอธิบายผลลัพธ์เชิงวิศวกรรม)
การขยายขนาดเวิร์กโหลด AI ไม่สามารถใช้สัญญาณทรัพยากรทั่วไปของระบบปฏิบัติการ (CPU/RAM) ได้ เพราะทรัพยากรคอขวดจริงคือ **จำนวนสล็อตของ PagedAttention KV-Cache (`vllm:kv_cache_usage_perc`)** และ **ความยาวคิวของ Unified Scheduler (`vllm:num_requests_waiting`)** การนำ KEDA มาอ่านค่าเหล่านี้โดยตรงจาก Prometheus ร่วมกับการเตรียมไฟล์โมเดลไว้ใน Shared Volume (`HF_HOME=/cache/huggingface`) จึงช่วยลดเวลาตั้งแต่เริ่มเกิดโหลดกระชากจนถึงพอดใหม่พร้อมรับงานได้อย่างก้าวกระโดดโดยไม่ต้องโหลดซ้ำผ่านเครือข่าย!

---

## 7. Architecture Decision Record (ADR), Production Runbook & Blameless Postmortem

เพื่อเป็นมาตรฐานการปฏิบัติงานจริงของทีม SRE เอกสารทั้ง 3 ฉบับด้านล่างนี้ถูกบันทึกเป็นไฟล์ส่งมอบจริงอยู่ใน [`labs/m5-observability-sre/docs/`](../labs/m5-observability-sre/docs/):
- [`labs/m5-observability-sre/docs/adr-004-observability-and-keda-autoscaling.md`](../labs/m5-observability-sre/docs/adr-004-observability-and-keda-autoscaling.md) — **ADR-004** (กลยุทธ์ Dual-Trigger KEDA Scaling, DCGM Profiling Metrics และ Multi-Window Burn-Rate Alerts)
- [`labs/m5-observability-sre/docs/runbook-kvcache-saturation-and-high-ttft.md`](../labs/m5-observability-sre/docs/runbook-kvcache-saturation-and-high-ttft.md) — **Production Runbook (`RB-AI-005`)**
- [`labs/m5-observability-sre/docs/postmortem-001-peak-hour-latency-outage.md`](../labs/m5-observability-sre/docs/postmortem-001-peak-hour-latency-outage.md) — **Blameless Postmortem (`PM-2026-1111`)**

---

### 7.1 เอกสารการตัดสินใจทางสถาปัตยกรรม (`ADR-004`: AI Observability & KEDA Autoscaling)
- **สถานะ:** Accepted (`2026-11-11`)
- **ปัญหา:** Kubernetes HPA ที่จับ CPU/RAM ไม่ตอบสนองต่อภาระของ GPU LLM เนื่องจาก `vLLM` จอง VRAM คงที่ล่วงหน้าตาม `--gpu-memory-utilization` และ `DCGM_FI_DEV_GPU_UTIL` สูงเกือบ 100% ตลอดเวลาแม้มีผู้ใช้เพียง 1 รายในเฟส Decode
- **การตัดสินใจ:**
  1. แยกการมอนิเตอร์ความอิ่มตัวของฮาร์ดแวร์ด้วย `DCGM_FI_PROF_SM_ACTIVE` กับ `DCGM_FI_PROF_DRAM_ACTIVE` (แยกแกนออกจาก `DCGM_FI_DEV_FB_USED` MiB) และสร้างแดชบอร์ด PromQL รองรับทั้ง `vllm:inter_token_latency_seconds_bucket` (Primary) และ `vllm:time_per_output_token_seconds_bucket` (Compat Alias)
  2. ใช้ KEDA `ScaledObject` ทริกเกอร์คู่กรองด้วย `pod=~"vllm-primary-.*"` (`vllm:num_requests_waiting` ด้วย `metricType: AverageValue` > 5 และ `vllm:kv_cache_usage_perc` ด้วย `metricType: Value` > 0.80) คู่กับ `hf-model-cache-pvc` (`HF_HOME=/cache/huggingface`) และ Graceful Drain `terminationGracePeriodSeconds: 60`
  3. ตั้ง Multi-Window (`5m` AND `1h`) `14.4 × 0.001` Error Budget Burn-Rate Alert โดยใช้ `le="0.75"` สำหรับ SLO TTFT (`< 0.8s`) และแจ้งเตือน `VLLMHighITLWarning` ที่ `> 30 ms`

---

### 7.2 เอกสารคู่มือปฏิบัติการกู้คืนระบบ (Production Incident Runbook: `RB-AI-005`)

- **รหัสคู่มือ:** `RB-AI-005` — **vLLM KV-Cache Saturation & Preemption Thrashing Response**
- **สัญญาณเตือนที่เรียกใช้คู่มือนี้:** `VLLMKVCacheSaturationWarning` หรือ `VLLMPreemptionThrashingCritical`
- **ระดับความรุนแรง (Severity):** `SEV-2` (หาก TTFT p95 < 2.0s) / `SEV-1` (หาก TTFT p95 >= 2.0s หรือ Error Rate > 1%)

#### ขั้นตอนปฏิบัติการ 4 ขั้น (4-Step Mitigation Playbook)

1. **ขั้นที่ 1: ประเมินสถานการณ์ใน 60 วินาทีแรก (Observe & Verify)**
   - รันคำสั่งตรวจสอบคิวรอและการใช้ KV-Cache ของทุกพอดด้วย `python3` stdlib (คอนเทนเนอร์ที่ Hardened แล้วไม่มี `curl` — หรือใช้ `kubectl port-forward svc/vllm-primary-svc 8000:8000 -n ai-platform` แทน):
     ```bash
     kubectl exec -n ai-platform deploy/vllm-primary -- \
       python3 -c "import re, urllib.request; text = urllib.request.urlopen('http://localhost:8000/metrics', timeout=5).read().decode(); print('\n'.join(l for l in text.splitlines() if re.search(r'^vllm:(kv_cache_usage_perc|num_requests_waiting|num_preemptions_total)', l)))"
     ```
   - ตรวจสอบสถานะการสเกลของ KEDA:
     ```bash
     kubectl get scaledobject,hpa -n ai-platform
     ```

2. **ขั้นที่ 2: บรรเทาผลกระทบเฉพาะหน้าภายใน 3 นาที (Immediate Traffic Mitigation)**
   - **กรณีที่ A (KEDA ขยายพอดขึ้นแล้วเป็น 3 พอด แต่โหลดยังล้นเนื่องจากงาน Batch กวน):** สั่งลดโควตา RPM/TPM ของ `batch-team` ที่ชั้น `LiteLLM Proxy` หรือให้ Endpoint Picker (EPP) ทำ Load Shedding ทราฟฟิก `Sheddable` ทันที
   - **กรณีที่ B (พอดใหม่ติดสถานะ `Pending` เพราะ GPU ในคลัสเตอร์เต็ม):** เปิดโหมด Spillover Routing ที่ `litellm-gateway-svc` เพื่อส่งทราฟฟิกส่วนเกิน 30%–50% ไปยัง `vllm-secondary-svc` หรือ External Managed API Fallback ชั่วคราว

3. **ขั้นที่ 3: แก้ไขที่ต้นเหตุ (Root-Cause Remediation)**
   - หากพบว่าเกิดจากคำขอที่มี Context ยาวผิดปกติผูกขาด KV-Cache ให้ตรวจสอบค่า `--max-model-len 4096` และ `--max-num-seqs 64`
   - ตรวจสอบอัตราส่วน Prefix Cache Hit (`rate(vllm:prefix_cache_hits_total[5m]) / rate(vllm:prefix_cache_queries_total[5m])`) หากลดลงผิดปกติ ให้ตรวจสอบว่าแอปพลิเคชันเผลอใส่ Timestamp หรือ UUID ไว้ที่บรรทัดแรกของ System Prompt หรือไม่ (ซึ่งจะทำลาย Prefix Hash ทั้งหมดทันที!)

4. **ขั้นที่ 4: ยืนยันการฟื้นตัวของระบบ (Recovery Verification)**
   - ยืนยันว่า `rate(vllm:num_preemptions_total[5m]) == 0` ติดต่อกัน 10 นาที และค่า `TTFT p95 < 800 ms` ก่อนปิดเหตุการณ์

---

### 7.3 รายงานการทบทวนหลังเกิดเหตุแบบไม่กล่าวโทษตัวบุคคล (Blameless Postmortem: `PM-2026-1111`)

- **ชื่อเหตุการณ์:** ค่าความหน่วง TTFT p95 พุ่งสูงถึง 2,950 ms จากการใส่ Dynamic Timestamp ต้น System Prompt ร่วมกับทราฟฟิกพุ่งกระชาก 3 เท่า
- **วันที่เกิดเหตุ:** 2026-11-11 (เวลา 10:12 – 10:26 น. รวมระยะเวลา 14 นาที)
- **ผลกระทบต่อผู้ใช้งาน (Customer Impact):** คำขอของทีม `realtime-team` จำนวน 8.4% มีค่า TTFT เกินเกณฑ์ SLA 800 ms (แต่ไม่มีคำขอที่ล้มเหลวเป็น HTTP 5xx เนื่องจากระบบ Fallback ทำงานรับช่วงต่อได้ทัน)

#### ลำดับเหตุการณ์ (Timeline of Events)
- **10:12 น.:** ทีมพัฒนาแอปพลิเคชันปล่อยอัปเดตเวอร์ชันใหม่ที่แทรกเวลาปัจจุบัน (`Current Time: 2026-11-11 10:12:01.492`) ไว้ที่ **บรรทัดแรกสุด** ของ System Prompt ขนาด 2,048 โทเคน
- **10:14 น.:** อัตราการเกิด Prefix Cache Hit (`rate(vllm:prefix_cache_hits_total[5m]) / rate(vllm:prefix_cache_queries_total[5m])`) ร่วงลงจาก `89.4%` เหลือ `0.0%` ทันที เพราะแฮชของบล็อกแรก (`Block 0`) เปลี่ยนไปทุกมิลลิวินาที!
- **10:15 น.:** พื้นที่ `vllm:kv_cache_usage_perc` พุ่งจาก `32%` ขึ้นแตะ `94%` และเริ่มเกิด Preemption (`vllm:num_preemptions_total` เพิ่มขึ้น)
- **10:15:30 น.:** Prometheus ยิงแจ้งเตือน `VLLMKVCacheSaturationWarning` และ `KEDA` สั่งขยาย `deployment/vllm-primary` จาก 1 พอด เป็น 3 พอดอัตโนมัติ
- **10:15:40 น.:** พอดใหม่ทั้ง 2 ตัวโหลดโมเดลจาก `hf-model-cache-pvc` เสร็จภายใน (~9 วินาทีบน Mock/Sim; ~35–75 วินาทีบน Cloud L4 GPU จาก Shared PVC) ช่วยแบ่งเบาภาระคิวรอลง
- **10:22 น.:** วิศวกรเวรตรวจพบจากแดชบอร์ด Grafana ว่ากราฟ **Prefix Cache Hit Rate** ตกเป็นศูนย์ จึงประสานทีมแอปพลิเคชันให้ย้าย Dynamic Timestamp จากต้น System Prompt ไปไว้ท้าย User Message แทน
- **10:26 น.:** อัตรา Prefix Cache Hit กลับมาที่ `89.1%`, ค่า TTFT p95 ลดลงเหลือ `440 ms`, เหตุการณ์ยุติลงอย่างสมบูรณ์

#### การวิเคราะห์หาสาเหตุรากเหง้า 5 ทำไม (5 Whys Root Cause Analysis)
1. **ทำไม TTFT p95 ถึงพุ่งทะลุ 800 ms?** เพราะเกิด Preemption Thrashing และ GPU ต้องคำนวณ Prefill ของ System Prompt ยาว 2,048 โทเคนใหม่ทุกคำขอ
2. **ทำไม GPU ต้องคำนวณ System Prompt ใหม่ทุกคำขอทั้งที่เปิด Automatic Prefix Caching ไว้แล้ว?** เพราะอัตราการเกิด Prefix Cache Hit ร่วงลงเหลือ `0%`
3. **ทำไม Prefix Cache Hit ถึงกลายเป็น `0%`?** เพราะการคำนวณแฮชของบล็อกใน `vLLM` V1 เป็นแบบลูกโซ่ ($\text{Hash}_i = \text{SHA256}(\text{Hash}_{i-1} \parallel \text{Tokens}_i)$) เมื่อโทเคนในบล็อกแรกสุดเปลี่ยนไปเพียงตัวเดียว บล็อกถัดไปทั้งหมด 128 บล็อกจะมีค่าแฮชไม่ตรงกับแคชเดิมเลย
4. **ทำไมโทเคนในบล็อกแรกสุดถึงเปลี่ยนทุกคำขอ?** เพราะโค้ดฝั่งไคลเอนต์นำ `Current Timestamp` ระดับวินาทีไปวางไว้บรรทัดแรกสุดของ System Prompt
5. **ทำไมปัญหานี้ถึงหลุดขึ้น Production ได้?** เพราะชุดทดสอบ CI ของทีมแอปพลิเคชันตรวจเฉพาะความถูกต้องของข้อความตอบกลับ แต่ไม่ได้ตรวจเมทริกซ์ `vllm:prefix_cache_hits_total`

#### รายการแนวทางป้องกันไม่ให้เกิดซ้ำ (Action Items)
| ลำดับ | การดำเนินการ (Action Item) | ผู้รับผิดชอบ | กำหนดเสร็จ |
| :---: | :--- | :--- | :--- |
| 1 | กำหนดกฎ Prompt Engineering Standard: ห้ามวางข้อมูลที่เปลี่ยนตามเวลา (Timestamp, Request ID, User Name) ไว้ในส่วนต้นของ System Prompt ให้วางต่อท้ายสุดเสมอ | AI App Team | เสร็จสิ้นแล้ว |
| 2 | เพิ่มกฎแจ้งเตือน Prometheus `VLLMPrefixCacheHitDropWarning` เมื่ออัตรา Prefix Cache Hit ลดลงต่ำกว่า `50%` นานเกิน 5 นาที | AI SRE Team | เสร็จสิ้นแล้ว |

---

## 8. Mid-Level Interview Trade-off Questions & Model Answers

คำถามสัมภาษณ์ทั้ง 5 ข้อต่อไปนี้ใช้ประเมินทักษะด้าน AI Observability, GPU Telemetry, และการออกแบบระบบ Autoscaling ระดับ Mid-to-Senior Engineer:

---

### คำถามข้อที่ 1: ความแตกต่างของ `DCGM_FI_DEV_GPU_UTIL` vs `DCGM_FI_PROF_SM_ACTIVE` และ `DRAM_ACTIVE`
> **"ทีมของคุณรายงานว่าการ์ดจอ NVIDIA L4 มีค่า `DCGM_FI_DEV_GPU_UTIL` สูงถึง 98% ตลอดเวลา จึงขออนุมัติงบซื้อการ์ดจอเพิ่มเท่าตัว แต่เมื่อคุณเข้าไปดู Throughput กลับพบว่าผลิตโทเคนได้น้อยมาก คุณจะใช้เมทริกซ์ตัวใดของ DCGM และ `vLLM` เพื่อพิสูจน์ความจริง และอธิบายสาเหตุทางสถาปัตยกรรมฮาร์ดแวร์อย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ทำไม `DCGM_FI_DEV_GPU_UTIL` ถึงเชื่อถือไม่ได้สำหรับการวัดความอิ่มตัวของ LLM:** เมทริกซ์นี้วัดเพียงสัดส่วนเวลาที่มี CUDA Kernel อย่างน้อย 1 ตัวกำลังรันอยู่บนการ์ดจอ ในเฟส Decode ของ LLM แม้จะมีคำขอวิ่งอยู่เพียงลำดับเดียว (`batch_size = 1`) การ์ดจอก็ต้องรัน Kernel ต่อเนื่องกันเพื่อสร้างทีละโทเคน ทำให้ `GPU_UTIL` แสดงค่า 95%–100% ทั้งที่ Streaming Multiprocessors (SMs) ส่วนใหญ่นั่งว่างงาน
- **เมทริกซ์ที่ต้องใช้ตรวจสอบความจริง:**
  1. **`DCGM_FI_PROF_SM_ACTIVE`:** วัดสัดส่วนที่ SMs มีคำสั่งประมวลผลจริง (หากต่ำ เช่น `< 0.20` แปลว่า Compute ยังว่างอีกมหาศาล)
  2. **`DCGM_FI_PROF_DRAM_ACTIVE`:** วัดสัดส่วนการใช้แบนด์วิดท์ของบัสหน่วยความจำ VRAM (ในเฟส Decode มักสูงถึง `0.80–0.90` เพราะต้องดึงน้ำหนักโมเดลทั้งก้อนผ่านบัส VRAM ทุกครั้งที่สร้าง 1 โทเคน)
  3. **`vllm:num_requests_running` และ `vllm:kv_cache_usage_perc`:** เพื่อดูว่าขนาด Batch จริงที่รันพร้อมกันมีกี่คำขอ
- **แนวทางแก้ไขแทนการซื้อการ์ดจอเพิ่ม:** หาก `SM_ACTIVE` ต่ำและ `vllm:num_requests_running` ต่ำ แปลว่าการ์ดจอยังรับคำขอเพิ่มใน Batch เดียวกันได้อีกมาก (Continuous Batching) หรือหากติดคอขวดที่ `DRAM_ACTIVE` ให้เปลี่ยนโมเดลจาก BF16 เป็น AWQ 4-bit / FP8 เพื่อลดปริมาณข้อมูลที่ต้องดึงผ่านบัส VRAM ลง 2–4 เท่า

---

### คำถามข้อที่ 2: ทำไมต้องใช้ KEDA ที่ผูกกับ `vllm:num_requests_waiting` และ `vllm:kv_cache_usage_perc` แทน CPU/Memory HPA
> **"ทำไม Kubernetes HorizontalPodAutoscaler (HPA) มาตรฐานที่ดูค่า CPU และ Memory Utilization ถึงล้มเหลวโดยสิ้นเชิงเมื่อนำมาใช้สเกลพอดของ `vLLM`? และทำไมใน KEDA เราจึงต้องใช้ทั้ง `vllm:num_requests_waiting` และ `vllm:kv_cache_usage_perc` ร่วมกัน?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **สาเหตุที่ CPU/Memory HPA ล้มเหลว:**
  1. **Memory (RAM/VRAM) ถูกจองคงที่ตั้งแต่เริ่ม:** `vLLM` จอง VRAM ตามสัดส่วน `--gpu-memory-utilization 0.92` ตั้งแต่วินาทีแรกที่บูตเสร็จ ดังนั้นไม่ว่าจะมีผู้ใช้ 0 คน หรือ 100 คน การใช้หน่วยความจำในมุมมองของ OS/Container จึงคงที่เท่าเดิมตลอดเวลา
  2. **CPU ไม่ใช่คอขวดหลัก:** งานหนักทั้งหมดรันอยู่บน GPU CUDA Kernels ในขณะที่โปรเซส `EngineCore` และ `API Server` บน CPU ใช้ทรัพยากรน้อยมาก แม้คิวจะค้างยาวจนระบบ Timeout ค่า CPU ก็อาจขยับขึ้นเพียงเล็กน้อยจนไม่เคยแตะเกณฑ์สเกลของ HPA
- **ทำไมต้องใช้ทริกเกอร์คู่ (`vllm:num_requests_waiting` + `vllm:kv_cache_usage_perc`) ใน KEDA:**
  - **`vllm:kv_cache_usage_perc > 0.80` (Proactive Memory Capacity Trigger):** ใช้จับกรณีที่มีคำขอแบบ Long-Context เข้ามาไม่กี่คำขอ (ทำให้คิวรอ `num_requests_waiting` ยังเป็น `0` เพราะทุกคำขอเข้าไปอยู่ใน Running Batch ได้หมด) แต่บล็อก KV-Cache กำลังจะเต็ม 80% การสเกลล่วงหน้าจากสัญญาณนี้ช่วยป้องกันไม่ให้เกิด Preemption Thrashing
  - **`vllm:num_requests_waiting > 5` (Reactive Queue Depth Trigger):** ใช้จับกรณีที่มีคำขอสั้นๆ พุ่งเข้ามาพร้อมกันจำนวนมากจนเกินขีดจำกัด `--max-num-seqs` หรือเกิดคอขวดในช่วง Prefill ทำให้มีคำขอติดค้างอยู่ใน Waiting Queue

---

### คำถามข้อที่ 3: การแก้ปัญหา Cold-Start Time ตอน Autoscale และการป้องกันคำขอหลุดตอน Scale-In
> **"เมื่อ KEDA สั่งขยายพอดของ `vLLM` จาก 1 เป็น 3 ตัว ปัญหาที่พบบ่อยที่สุดคือพอดใหม่ใช้เวลาบูตนานเกิน 3 นาทีจนโหลดพีคผ่านไปแล้ว และตอนที่ KEDA สั่งลดจำนวนพอดกลับเป็น 1 ตัว ผู้ใช้ที่กำลังสตรีมคำตอบอยู่มักเกิดอาการข้อความขาดหาย คุณออกแบบสถาปัตยกรรมแก้ปัญหาทั้งขาขึ้นและขาลงนี้อย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **การแก้ปัญหาขาขึ้น (Fast Scale-Out & ความจริงเรื่อง Cold-Start บน Cloud GPU):**
  1. **แยกความเป็นจริงของ Container Image (`~10 GB` vs M1 `215 MB` Wrapper) และ Node Boot:** อิมเมจ FastAPI Wrapper ใน M1 มีขนาดเพียง `~215 MB` แต่ใน Production GPU อิมเมจ `vllm/vllm-openai` (CUDA + PyTorch + FlashAttention) มีขนาด **`~10 GB`**! หากต้องบูตโหนด GPU ใหม่ตั้งแต่ต้น (VM boot + NVIDIA driver + pull 10 GB) จะใช้เวลา `3–6+ นาที` ดังนั้นใน Production จึงต้องใช้ **Pre-baked GPU AMI / Image Pre-pull DaemonSet (หรือ eStargz/SOCI lazy-pull)** ร่วมกับ Warm Node Pool เพื่อตัดเวลา Image Pull ให้เป็นศูนย์
  2. **แยก Model Weights ไว้ใน Shared Cache (`HF_HOME=/cache/huggingface`) + ระวัง RWX EFS Read Storm:** การใช้ AWQ 4-bit (`Qwen2.5-7B-Instruct-AWQ`, น้ำหนักจริงรวม untied embeddings `~5.6 GB` / `5.22 GiB` ลดจาก BF16 `15.24 GB` / `14.19 GiB`) คู่กับ `hf-model-cache-pvc` ทำให้พอดบนโหนดที่พร้อมอยู่แล้วโหลดเสร็จใน `~35–75 วินาที` (`< 10s` บน Mock Pod) แต่หากสเกลออกพร้อมกัน 5–10 พอดข้ามหลายโหนดผ่าน AWS EFS/NFS ต้องระวัง **Read-Storm Throughput Throttling** — แก้ด้วยการวาง Local NVMe Node Cache (เช่น DaemonSet sync จาก S3/OCI) หรือใช้ High-throughput FS (FSx Lustre / Filestore High Scale)
- **การแก้ปัญหาขาลง (Zero-Downtime Scale-In & การแยก `cooldownPeriod` vs `stabilizationWindowSeconds`):**
  1. ตั้งค่า **`lifecycle.preStop` hook (`sleep 5`)** เพื่อให้ Kubernetes Endpoint Controller และ Envoy/LiteLLM ถอน IP พอดออกก่อนส่ง `SIGTERM`
  2. ตั้งค่า **`terminationGracePeriodSeconds: 60`** เพื่อให้ `vLLM` สร้างโทเคนของสตรีมที่ค้างอยู่ให้จบสมบูรณ์ก่อนปิดตัวลง
  3. **แยก `cooldownPeriod` กับ HPA `scaleDown.stabilizationWindowSeconds` ให้ถูกต้อง:** ใน KEDA ค่า `cooldownPeriod: 120` ใช้ควบคุม **เฉพาะ Scale-to-Zero (`1 → 0`)** เมื่อ `minReplicaCount: 0` เท่านั้น แต่สำหรับบริการ Realtime ที่ตั้ง `minReplicaCount: 1` การกันอาการ Scale Flap ระหว่าง `3 → 1` ต้องตั้งค่าใน **`advanced.horizontalPodAutoscalerConfig.behavior.scaleDown.stabilizationWindowSeconds: 300`** ของ HPA!

---

### คำถามข้อที่ 4: การคำนวณ PromQL สำหรับ Prefix Cache Hit Rate และ TTFT p95 ใน `vLLM` V1
> **"ใน `vLLM` V1 หากคุณต้องการสร้างกราฟ Grafana แสดงค่า Prefix Cache Hit Rate (%) และ p95 Time-To-First-Token (TTFT) คุณต้องเขียนคำสั่ง PromQL โดยใช้ชื่อเมทริกซ์ใด และทำไมการดูค่าเฉลี่ย (Average TTFT) จึงอันตรายสำหรับการประเมินระบบ LLM?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **คำสั่ง PromQL สำหรับ Prefix Cache Hit Rate ใน `vLLM` V1:**
  ใน V1 เอ็นจินส่งออกเป็น Counter สองตัวในหน่วยจำนวนโทเคน คือ `vllm:prefix_cache_hits_total` และ `vllm:prefix_cache_queries_total` ดังนั้นต้องใช้ฟังก์ชัน `rate()` หารกัน:
  ```promql
  sum(rate(vllm:prefix_cache_hits_total[5m])) / clamp_min(sum(rate(vllm:prefix_cache_queries_total[5m])), 1e-9)
  ```
- **คำสั่ง PromQL สำหรับ p95 TTFT:**
  ใช้เมทริกซ์ Histogram `vllm:time_to_first_token_seconds_bucket`:
  ```promql
  histogram_quantile(0.95, sum(rate(vllm:time_to_first_token_seconds_bucket[5m])) by (le))
  ```
- **ทำไมค่าเฉลี่ย (Average TTFT) จึงอันตราย:**
  การกระจายตัวของเวลาแฝงในระบบ LLM มีความเบ้ขวาสูงมาก (**Bimodal / Heavy-tailed Distribution**) กล่าวคือ คำขอ 85% ที่เกิด Prefix Cache Hit หรือมี Prompt สั้นอาจใช้เวลาเพียง `50 ms` ในขณะที่คำขออีก 15% ที่ติดคิวรอหรือเกิด Preemption อาจใช้เวลาถึง `4,000 ms` หากนำมาหาค่าเฉลี่ยเลขคณิตจะได้ค่าเพียง ~`640 ms` ซึ่งดูเหมือนผ่านเกณฑ์ SLA `< 800 ms` ทั้งที่ผู้ใช้เกือบ 1 ใน 6 กำลังประสบปัญหาหน้าจอค้างนานถึง 4 วินาที! ดังนั้นจึงต้องใช้ **p95 และ p99 Quantiles** เสมอ

---

### คำถามข้อที่ 5: การวินิจฉัยเหตุการณ์ Prefix Cache Hit Rate ตกเป็น 0% อย่างกะทันหัน
> **"ในการเข้าเวร On-call คุณได้รับแจ้งเตือนว่า TTFT p95 พุ่งสูงขึ้น 4 เท่า เมื่อเปิดดูแดชบอร์ดพบว่าทราฟฟิกรวมไม่ได้เพิ่มขึ้นเลย แต่กราฟ Prefix Cache Hit Rate ร่วงจาก 90% ลงมาเหลือ 0% ทันทีหลังมีการ Deploy โค้ดฝั่งแอปพลิเคชัน คุณสงสัยว่าเกิดอะไรขึ้นและจะพิสูจน์อย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **สมมติฐานหลัก (Root Cause Hypothesis):**
  กลไก Automatic Prefix Caching ของ `vLLM` คำนวณค่าแฮชทีละบล็อก (บล็อกละ 16 โทเคน) แบบผูกโยงกับบล็อกก่อนหน้า (Cumulative Block Hashing) ตั้งแต่โทเคนแรกสุดของ Prompt หากโค้ดฝั่งแอปพลิเคชันเพิ่งอัปเดตให้แทรกข้อมูลที่เปลี่ยนไปในทุกคำขอ เช่น **`Current Timestamp`**, **`Request UUID`**, หรือ **`Session ID`** ไว้ที่ **ส่วนต้นของ System Prompt** จะทำให้แฮชของบล็อกที่ 0 เปลี่ยนไปทุกครั้ง ส่งผลให้บล็อกถัดไปทั้งหมดของ System Prompt ยาวหลายพันโทเคนเกิด **Cache Miss 100%** ทันที!
- **วิธีพิสูจน์และแก้ไข:**
  1. ตรวจสอบอัตราการเพิ่มของ `rate(vllm:prefix_cache_queries_total[5m])` เทียบกับ `rate(vllm:prefix_cache_hits_total[5m])` (ซึ่งจะเห็นว่า Queries ยังคงสูงเท่าเดิมแต่ Hits เป็น 0)
  2. ตรวจสอบโครงสร้าง Prompt ใน Log หรือ OpenTelemetry Span ของชั้น `LiteLLM Proxy` เปรียบเทียบระหว่างคำขอ 2 รายการล่าสุด
  3. แก้ไขโดยจัดโครงสร้าง Prompt ใหม่ตามหลัก **Static-Prefix First:** วางเนื้อหาคงที่ทั้งหมด (System Instructions, Few-shot Examples, Shared RAG Context) ไว้ด้านบนสุดเสมอ และย้ายข้อมูลไดนามิกเฉพาะรายคำขอ (Timestamp, User Info, User Query) ไปไว้ท้ายสุดของ Prompt

---

## 9. ตรวจสอบความสำเร็จของบทที่ 5 (Verification Command)

รันสคริปต์ตรวจสอบความสมบูรณ์ของบทที่ 5 (ซึ่งตรวจเช็กความถูกต้องของ JSON แดชบอร์ด Grafana, กฎแจ้งเตือน Prometheus, `ServiceMonitor`, `KEDA ScaledObject`, เอกสาร `docs/`, และรันสคริปต์จำลองวิกฤต `chaos/trigger_incident.py`) ด้วยคำสั่งต่อไปนี้:

```bash
VERIFY_MODE=static bash labs/m5-observability-sre/verify_m5.sh
# หรือเมื่อติดตั้ง promtool / kubectl แล้ว:
VERIFY_MODE=cluster bash labs/m5-observability-sre/verify_m5.sh
```

### 9.1 รายการไฟล์ส่งมอบใน [`labs/m5-observability-sre/`](../labs/m5-observability-sre/) (Deliverables)
- `grafana-dashboard-vllm-v1.json` — แดชบอร์ด Grafana 9 แผงครอบคลุม vLLM V1 (Primary `inter_token_latency_seconds_bucket` + Compat Alias, `clamp_min(..., 1e-9)`) & DCGM Metrics (แยกแกน `FB_USED` MiB)
- `prometheus-alert-rules.yaml` — กฎแจ้งเตือน 2 กลุ่ม: `vllm_v1_serving_slo.rules` (Multi-Window `5m` AND `1h` Burn-Rate SLO `le="0.75"`, `VLLMHighITLWarning`, KV-Cache, Preemption) + `nvidia_dcgm_hardware.rules` (`NvidiaGPUXidErrorCritical`, `NvidiaGPUECCDoubleBitErrorCritical`, `NvidiaGPUClockThrottleWarning`)
- `keda-vllm-scaledobject.yaml` และ `mock-vllm-deployment.yaml` — แยก Pure `ScaledObject` (`AverageValue` + `Value` กรองด้วย `pod=~"vllm-primary-.*"`, `scaleDown.stabilizationWindowSeconds: 300`) ออกจาก Local Mock `Deployment` (`app: vllm-serving`, `inference-pool: vllm-qwen-pool`, `HF_HOME=/cache/huggingface`) เพื่อให้ Path B Cloud GPU ปลอดภัย 100%
- `servicemonitor-vllm.yaml` — `ServiceMonitor` สำหรับ Prometheus Operator ขูด `vllm-serving` และ `nvidia-dcgm-exporter`
- `chaos/trigger_incident.py` — สคริปต์จำลอง Traffic Surge และคำนวณ Scale Replicas + Burn-Rate Alert
- `docs/adr-004-observability-and-keda-autoscaling.md`, `docs/runbook-kvcache-saturation-and-high-ttft.md`, `docs/postmortem-001-peak-hour-latency-outage.md` — เอกสาร SRE & ADR ประจำบทที่ 5
- `verify_m5.sh` — สคริปต์ตรวจสอบความถูกต้องของ Module 5 (`VERIFY_MODE=static|cluster`)

### 9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] `grafana-dashboard-vllm-v1.json` มี 9 แผงถูกต้อง แยก Panel `DCGM_FI_DEV_FB_USED` (MiB) ออกจาก `GPU_UTIL`/`SM_ACTIVE`/`DRAM_ACTIVE` (0–1) และใช้ `vllm:inter_token_latency_seconds_bucket` เป็น Primary
- [ ] `prometheus-alert-rules.yaml` มีทั้งกลุ่ม `vllm_v1_serving_slo.rules` (Multi-Window `5m` AND `1h` burn-rate ที่ `le="0.75"`, `VLLMHighITLWarning`, `clamp_min(..., 1e-9)`) และกลุ่ม `nvidia_dcgm_hardware.rules` (`XID`, `ECC DBE`, `CLOCK_THROTTLE`)
- [ ] `keda-vllm-scaledobject.yaml` เป็น Pure `ScaledObject` พร้อม `scaleDown.stabilizationWindowSeconds: 300`, แยก `metricType: AverageValue` vs `metricType: Value`, กรองด้วย `pod=~"vllm-primary-.*"`, และแยก Local Mock ไปยัง `mock-vllm-deployment.yaml` (`app: vllm-serving`, `inference-pool: vllm-qwen-pool`, `HF_HOME=/cache/huggingface`)
- [ ] รัน `VERIFY_MODE=static bash labs/m5-observability-sre/verify_m5.sh` ผ่าน 100% และมีไฟล์ Runbook, Postmortem, ADR-004, `servicemonitor-vllm.yaml` ครบถ้วน

### 9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 5 (Curated Verified Resources)
1. **[แหล่งหลัก 5.1]** **KEDA Prometheus Scaler Documentation & NVIDIA DCGM Exporter Metrics Guide**  
   - URL: https://keda.sh/docs/latest/scalers/prometheus/ และ https://docs.nvidia.com/datacenter/dcgm/latest/gpu-telemetry/dcgm-exporter.html  
   - ส่วนที่ควรอ่าน: *Prometheus Scaler (`metricType: Value` vs `AverageValue`)*, *Profiling Metrics (`SM_ACTIVE`, `DRAM_ACTIVE`)* (ใช้เวลาอ่าน ~2.5 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 5.2]** **Google SRE Workbook — Alerting on SLOs (Multi-Window Burn-Rate Alerts)**  
   - URL: https://sre.google/workbook/alerting-on-slos/  
   - ส่วนที่ควรอ่าน: *Multiwindow, Multi-Burn-Rate Alerts (`14.4x` for `5m` and `1h`)* (ใช้เวลาอ่าน ~1.5 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **OpenTelemetry Semantic Conventions for Generative AI**  
   - URL: https://opentelemetry.io/docs/specs/semconv/gen-ai/  
   - ส่วนที่ควรอ่าน: *GenAI Spans & Metrics Attributes* (ใช้เวลาอ่าน ~1 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ]** **The Site Reliability Workbook** *(Google, Free Online — Chapter 5 Alerting on SLOs & Postmortem Culture)* และ **AI Systems Performance Engineering** *(Chris Fregly, O'Reilly 2025 — DCGM & Kernel Profiling)*

### Paired Free External Labs & Unseen Drills
สำหรับผู้เรียนตามเส้นทาง [24-Week Hybrid Pathway](../PATHWAY_24_WEEKS.md) (Block 5: W13–W15) แนะนำให้ฝึกโจทย์ Telemetry, Distributed Tracing และ Alerting เพิ่มเติมจาก:
- **Linux Foundation Free Training:** https://training.linuxfoundation.org/ — ค้นหาหลักสูตร **LFS148** (*OpenTelemetry*) และ **LFS144** (*Istio*) เพื่อเสริมความเข้าใจเรื่อง Distributed Tracing และ Service Telemetry
- **Killercoda:** https://killercoda.com/ — ฝึกโจทย์ **Prometheus & Alerting** (PromQL queries, Alertmanager routing และ Scrape target debugging) สำหรับรับมือเหตุการณ์หน้างานจริง

---

> **ส่วนที่ 6 — Module 6: Capstone `Project SiamShield AI`** ([`chapters/06-capstone-siamshield-ai.md`](../chapters/06-capstone-siamshield-ai.md))

# บทที่ 6: โปรเจกต์จบระดับวิศวกรอาชีพ — แพลตฟอร์ม `Project SiamShield AI` (End-to-End Multi-Tier Enterprise AI Platform Capstone)

> **Milestone M6 & Milestone Gate 3 (สัปดาห์ที่ 11–12):** บูรณาการความรู้ทั้งหมดตั้งแต่บทที่ 1 ถึงบทที่ 5 เพื่อออกแบบ สร้าง ปรับจูน ทดสอบความทนทาน และสอบป้องกันสถาปัตยกรรมของ **`Project SiamShield AI`** — แพลตฟอร์มเสิร์ฟโมเดล AI ระดับองค์กรสำหรับสถาบันการเงินไทยที่แยกทราฟฟิกเป็น 2 ระดับความสำคัญ (**`tier-realtime`** และ **`tier-batch`**) ภายใต้ข้อบังคับ **พ.ร.บ. คุ้มครองข้อมูลส่วนบุคคล (PDPA)** และงบประมาณฮาร์ดแวร์จำกัดเพียง **1–2× การ์ด NVIDIA L4 GPU (24GB VRAM)** พร้อมส่งมอบ **5 Definition of Done (DoD) Portfolio Artifacts** ระดับ Mid-Level AI Infrastructure Engineer

---

## สารบัญ (Table of Contents)

1. [Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives-3)
2. [Architecture Overview](#2-architecture-overview-3)
3. [Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math-3)
4. [Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution-3)
5. [Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills-3)
6. [Optimization Exercise](#6-optimization-exercise-3)
7. [Architecture Decision Record (ADR) & Capstone Design Documentation](#7-architecture-decision-record-adr--capstone-design-documentation)
8. [Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-5)
9. [Capstone Evaluation Rubric (Mapped to 5 Program DoDs)](#9-capstone-evaluation-rubric-mapped-to-5-program-dods)
10. [ตรวจสอบความสำเร็จของโปรเจกต์จบ (Capstone Verification Command)](#10-ตรวจสอบความสำเร็จของโปรเจกต์จบ-capstone-verification-command)

---

## 1. Executive Summary & Learning Objectives

### โจทย์ทางธุรกิจและข้อจำกัดทางวิศวกรรมของ `Project SiamShield AI`

บริษัทฟินเทคและประกันภัยชั้นนำในประเทศไทยต้องการเปิดตัวแพลตฟอร์มกลางชื่อ **`SiamShield AI`** เพื่อให้บริการโมเดลภาษาขนาดใหญ่ (`Qwen/Qwen2.5-7B-Instruct-AWQ`) แก่ระบบงานภายในองค์กร 2 กลุ่มที่มีธรรมชาติของทราฟฟิกและข้อตกลงระดับการให้บริการ (SLO) ต่างกันสุดขั้ว:

1. **`tier-realtime` (Interactive Fraud & Customer Support Copilot):**
   - **ลักษณะงาน:** พนักงานสินเชื่อและแชตบอตหน้าเว็บใช้สอบถามข้อมูลแบบโต้ตอบทันที (Shared System Prompt `2,048` โทเคน + คำถาม `128` โทเคน + คำตอบสตรีมมิ่ง `256` โทเคน)
   - **เป้าหมาย SLO ที่ห้ามละเมิด:**
     - **TTFT p95 < 800 ms** และ **ITL p95 < 30 ms**
     - **Availability >= 99.9%** (แม้เรพลิกาหลักจะล่มหรือมีงาน Batch ถล่มเข้ามาพร้อมกัน)
2. **`tier-batch` (Overnight & Intraday Policy Document Summarizer):**
   - **ลักษณะงาน:** ไปป์ไลน์หลังบ้านส่งเอกสารกรมธรรม์และใบแจ้งหนี้เข้ามาสรุปครั้งละหลายร้อยฉบับพร้อมกัน (Prompt ยาวถึง `3,500` โทเคน)
   - **เป้าหมาย SLO:** เน้นปริมาณงานรวม (**Throughput >= 1,000 tokens/sec**) และยอมรับเวลาตอบสนองระดับวินาทีถึงนาทีได้ (`TTFT p95 < 10,000 ms`) หรือยอมรับรหัส `HTTP 429` เพื่อเข้าคิวส่งใหม่ภายหลังได้เมื่อคลัสเตอร์หลักตึงมือ
3. **ข้อบังคับด้านความปลอดภัยและงบประมาณ (Hard Constraints):**
   - **PDPA Defense-in-Depth (Layer-1 Fast Regex Pre-Filter):** สกัดกั้นเลขบัตรประชาชนไทย 13 หลัก (รวมถึงการพิมพ์ติดอักษรไทย, เลขไทย, และอักขระ Zero-width) และหมายเลขโทรศัพท์มือถือไทยด้วย `<THAI_ID_REDACTED>` และ `<THAI_PHONE_REDACTED>` ทั้งขาเข้าและขาออก Non-streaming ก่อนเข้าสู่ LLM/Cache/Log (และใน Production จริงต้องซ้อน Layer-2 NER + Layer-3 SSE Chunk-Window Buffer + Audit Log)
   - **งบประมาณฮาร์ดแวร์จำกัด:** ทีมได้รับอนุมัติงบประมาณสำหรับการ์ดจอ **NVIDIA L4 (24GB VRAM) เพียง 1–2 ใบ** (ต้นทุน `$0.85/hr` ต่อใบ) และสำหรับสภาพแวดล้อมการพัฒนาบนเครื่องวิศวกรต้องรันทดสอบครบทุกคอมโพเนนต์ได้ภายใน **RAM 16 GB (\$0 Budget)**

### วัตถุประสงค์การเรียนรู้และ 5 ชิ้นงานพอร์ตโฟลิโอ (5 Program DoDs)

เมื่อจบโปรเจกต์จบในบทที่ 6 นี้ คุณจะมีผลงานที่ตรวจสอบด้วยสคริปต์อัตโนมัติ (`labs/m6-capstone-siamshield/verify_capstone.sh`) ครบทั้ง 5 ข้อของหลักสูตร:
- **DoD #1 (`docs/design-doc.md`):** เอกสารออกแบบสถาปัตยกรรม (Architecture Design Doc) ที่เปรียบเทียบทางเลือกอย่างน้อย 2 ทางใน 3 การตัดสินใจหลัก พร้อมการคำนวณ VRAM Sizing และจุดคุ้มทุน (Break-even Cost Analysis)
- **DoD #2 (`Makefile` & Unified Stack):** โค้ด Infrastructure-as-Code (OpenTofu), Helm Chart, `LiteLLM Proxy` Governance, และ `KEDA` Autoscaling ที่สั่งรันและตรวจสอบได้ด้วยคำสั่งเดียว
- **DoD #3 (`reports/capstone-optimization-report.md`):** รายงานผลการปรับจูนประสิทธิภาพแบบ Two-Tier ที่พิสูจน์ว่า `tier-realtime` รักษา TTFT p95 `< 800 ms` ได้แม้อยู่ภายใต้โหลดรบกวนจาก `tier-batch`
- **DoD #4 (`docs/runbooks/capstone-runbook.md` & `docs/postmortems/capstone-postmortem.md`):** คู่มือปฏิบัติการกู้คืนระบบและรายงานการวิเคราะห์สาเหตุรากเหง้าหลังการซ้อมรับมือวิกฤต (Chaos Incident Drill)
- **DoD #5 (`docs/interview-defense-guide.md`):** คู่มือการสอบป้องกันสถาปัตยกรรมระดับ Mid-Level พร้อมคำถาม-คำตอบเชิงลึกครบทุกมิติ

---

## 2. Architecture Overview

### แผนภาพสถาปัตยกรรม End-to-End ของ `Project SiamShield AI`

```mermaid
flowchart TB
    subgraph Tenants["Enterprise Workloads (Multi-Tier Clients)"]
        T1["Tier-1: Realtime Copilot\n(Key: sk-realtime-team, Criticality: Critical)\nSLO: TTFT p95 < 800ms, ITL p95 < 30ms"]
        T2["Tier-2: Batch Document Pipeline\n(Key: sk-batch-team, Criticality: Sheddable)\nQuota: 10 RPM / 25k TPM"]
    end

    subgraph ControlPlane["AI Governance & Routing Layer (Namespace: ai-platform)"]
        subgraph Gateway["LiteLLM Proxy Gateway (litellm-gateway-svc:4000)"]
            Auth["Virtual Key Auth & Tier Shaper\n(Model Pool: 120 RPM | Key realtime-team: 100 RPM | batch-team: 10 RPM)"]
            PDPA["Pre-Call PDPA PII Guardrail\n(Mask 13-Digit Thai ID & Phone)"]
            Cache["Redis Exact/Prefix Cache Lookup\n(TTL: 600s, <5ms Hit Latency)"]
            Failover["Resilience Router\n(num_retries: 0, stream_timeout: 3.0s -> Auto-Failover)"]
        end
        Redis[("Redis 7 (redis-svc:6379)\nmaxmemory 96mb allkeys-lru")]
        Postgres[("PostgreSQL 16 StatefulSet (postgres-svc:5432)")]
        EPP["K8s Gateway API Inference Extension (GAIE v1.0.0)\nInferencePool v1 + InferenceObjective v1alpha2\nSheds Sheddable Batch (priority < 0) when KV-Cache > 85%"]
        KEDAScaled["KEDA ScaledObject (vllm-keda-scaler)\nNamespace: ai-platform | stabilizationWindowSeconds: 300"]
    end

    subgraph DataPlane["Model Serving & Storage Layer (1-2x NVIDIA L4 22.5 GiB Usable / Mock vLLM)"]
        Primary["Primary Serving Pool (vllm-primary-svc:8000)\nQwen2.5-7B-Instruct-AWQ (awq_marlin, util=0.92)\nAPC=ON, Chunked Prefill"]
        Secondary["Secondary / Fallback Pool (vllm-secondary-svc:8000)\nWarm Standby & Batch Spillover Replica"]
        PVC[("Shared Model Cache Volume (hf-model-cache-pvc)\nHF_HOME=/cache/huggingface")]
    end

    subgraph SREPlane["Observability & KEDA Control Plane (Namespaces: monitoring & keda)"]
        Prom["Prometheus + DCGM Exporter (Port 9090 / 9400)\nvllm:kv_cache_usage_perc, vllm:num_requests_waiting, XID/ECC"]
        Grafana["Grafana Dashboard (Port 3000)\n+ Multi-Burn-Rate & DCGM Alerts"]
        KEDAOp["KEDA Operator (Namespace: keda)"]
    end

    T1 & T2 -->|"HTTPS POST /v1/chat/completions"| Auth
    Auth <--> Postgres
    Auth <--> Redis
    Auth --> PDPA --> Cache
    Cache <--> Redis
    Cache --> Failover --> EPP
    EPP -->|"Route Critical & Healthy Batch"| Primary
    Failover -.->|"Failover on Timeout >3s / 5xx"| Secondary
    PVC -.->|"Zero-Download Mount"| Primary & Secondary
    Primary & Secondary -.->|"Scrape /metrics (15s)"| Prom
    Prom --> Grafana
    Prom -->|"Trigger: waiting > 5 OR kv > 0.80"| KEDAOp
    KEDAOp -.->|"Reconciles Spec"| KEDAScaled
    KEDAScaled ==>|"Horizontal Scale 1..3 + 60s Graceful Drain"| Primary
```

---

## 3. Core Theory & Deep-Dive Engineering Math

### 3.1 ทฤษฎีการแยกโหลด 2 ระดับ (Two-Tier Workload Isolation Strategies)

เมื่อต้องรองรับทั้ง `tier-realtime` และ `tier-batch` ภายใต้งบประมาณเพียง **1–2× การ์ด NVIDIA L4 (24GB VRAM)** วิศวกรแพลตฟอร์มต้องเปรียบเทียบสถาปัตยกรรมการแยกโหลด 3 รูปแบบ:

| เกณฑ์การเปรียบเทียบ | ทางเลือกที่ 1: แยกการ์ดจอขาดจากกัน 100% (Hard Physical Split: 1 L4 Realtime + 1 L4 Batch) | ทางเลือกที่ 2: แชร์พูลเดียวกันแบบไร้ชั้นกรอง (Unbounded Shared Pool) | ทางเลือกที่ 3 (ที่เลือกใช้ใน `SiamShield AI`): **Priority-Shaped Shared Pool + EPP Load Shedding + Bounded Chunked Prefill** |
| :--- | :---: | :---: | :---: |
| **การป้องกัน Noisy Neighbor** | ดีเยี่ยม (แยกฮาร์ดแวร์ขาดจากกัน) | แย่มาก (Batch ถล่มจน Realtime ค้าง) | **ดีเยี่ยม** (จำกัด RPM/TPM ของ Batch ที่ Gateway + ตัดโหลด Batch เมื่อ KV-Cache `> 85%`) |
| **ประสิทธิภาพการใช้ GPU เฉลี่ย (Fleet Utilization)** | ต่ำ (`~35%–45%` เพราะการ์ด Realtime ว่างตอนกลางคืน และการ์ด Batch ช่วยรับโหลดพีคไม่ได้) | สูงแต่ละเมิด SLA ตลอดเวลา | **สูงสุด (`~75%–88%`)** เพราะช่วงที่ Realtime ว่าง งาน Batch สามารถเข้ามาใช้ความจุที่เหลือได้อัตโนมัติ |
| **ความทนทานเมื่อการ์ดจอพัง 1 ใบ (High Availability)** | **ไม่มี HA** (ถ้าการ์ด Realtime พัง ระบบหน้าบ้านล่มทันที) | มี HA แต่ความหน่วงแกว่ง | **มี HA เต็มรูปแบบ** (หากเรพลิกาที่ 1 มีปัญหา Gateway สลับ `tier-realtime` ไปยังเรพลิกาที่ 2 และระงับ `tier-batch` ชั่วคราวทันที!) |
| **กลไกควบคุมความหน่วงระดับ Kernel** | ไม่ต้องจูนละเอียด | เกิด Head-of-Line Blocking ช่วง Prefill | ใช้ **Unified Chunked Prefill (`--max-num-batched-tokens 256`–`512` เมื่อรับ Mixed Batch หรือ `2048` ช่วง Off-Peak / Disaggregated PD)** หั่น Prompt ยาวของ Batch ไม่ให้บล็อก Decode ของ Realtime |

### 3.2 คณิตศาสตร์การจัดสรรงบประมาณเวลาแฝง 2 ระดับ (Multi-Tier Latency Budget Breakdown Math)

เพื่อให้ `tier-realtime` ผ่านเกณฑ์ **End-to-End TTFT p95 < 800 ms** เราต้องแตกสมการเวลาแฝงตั้งแต่คำขอมาถึงชั้น AI Gateway จนถึงโทเคนแรกถูกส่งกลับออกไป:

$$\text{TTFT}_{\text{total}} = T_{\text{gateway\_auth\_pii}} + T_{\text{redis\_lookup}} + T_{\text{epp\_routing}} + T_{\text{queue\_wait}} + T_{\text{prefill\_compute}}$$

#### การคำนวณงบประมาณเวลาแฝงทีละขั้นตอน (Worked Numerical Breakdown)
1. **ชั้น AI Gateway Auth & PDPA Regex Masking ($T_{\text{gateway\_auth\_pii}}$):**
   - ตรวจสอบ Virtual Key ในหน่วยความจำและรัน Regex `PDPAPIIMasker` บนข้อความ 2,176 โทเคน ใช้เวลา $\approx \mathbf{3.5\text{ ms}}$
2. **ชั้น Redis Cache & Rate-Limit Check ($T_{\text{redis\_lookup}}$):**
   - คำสั่ง Atomic Pipeline ไปยัง `redis-svc:6379` ภายในคลัสเตอร์เดียวกัน ใช้เวลา $\approx \mathbf{2.0\text{ ms}}$
3. **ชั้น Endpoint Picker Scoring ($T_{\text{epp\_routing}}$):**
   - คำนวณคะแนน $S(i)$ จากตารางเมทริกซ์ในหน่วยความจำ ใช้เวลา $\approx \mathbf{1.5\text{ ms}}$
4. **งบประมาณที่เหลือสำหรับ `vLLM` ($T_{\text{queue\_wait}} + T_{\text{prefill\_compute}}$):**
   $$T_{\text{vllm\_budget}} = 800\text{ ms} - (3.5 + 2.0 + 1.5)\text{ ms} = \mathbf{793.0\text{ ms}}$$

#### ขีดจำกัดทางฟิสิกส์ของ Chunked Prefill บน NVIDIA L4 (`--max-num-batched-tokens`) และการปกป้อง `ITL p95 < 30 ms`
- สมมติว่ามีคำขอของ `tier-batch` ที่แนบเอกสารยาว $3,500$ โทเคนเข้ามาในจังหวะเดียวกับคำขอของ `tier-realtime` (ที่มี Shared System Prompt $2,048$ โทเคนซึ่งติด **Automatic Prefix Cache Hit** อยู่แล้ว เหลือเฉพาะคำถามใหม่เพียง $128$ โทเคนที่ต้องคำนวณ Prefill จริง)
- **ตรวจสอบเพดานคำนวณจริง (NVIDIA L4 `121 TFLOPS` FP16 Dense Roofline):** การรัน Forward Pass ของ `Qwen2.5-7B-AWQ` (~`7.6B` พารามิเตอร์) ขนาด `2,048` โทเคนใน 1 รอบต้องใช้ $\approx 2 \times 7.6\times 10^9 \times 2048 \approx 31.1\text{ TFLOPs}$ ซึ่งบน NVIDIA L4 (`121 TFLOPS` FP16 dense theoretical floor $\approx 221\text{–}235\text{ ms}$ เมื่อรวม dequantize และ attention overhead) จะใช้เวลาจริง **$T_{\text{step}}(2048) \approx 260\text{–}380\text{ ms}$** (ไม่เคยเร็วถึง 22 ms!)
- **ข้อสรุปเชิงวิศวกรรมสำหรับ Mixed Realtime + Batch:**
  - ค่า `--max-num-batched-tokens 2048` ช่วยหั่น Prompt ยาวมาก (เช่น 8k–16k) ไม่ให้ TTFT ค้างหลายวินาทีและให้ Throughput สูงสุดในช่วง Off-Peak แต่หากปล่อยให้ Prefill Chunk ขนาด `2,048` โทเคนรันแทรกระหว่างสตรีม Decode ของ `tier-realtime` จะทำให้เกิด ITL Spike สูงถึง `260–380 ms` (ทะลุ SLA `< 30 ms`!)
  - ดังนั้นเพื่อปกป้อง **`ITL p95 < 30 ms`** ภายใต้ทราฟฟิกผสมจริง ต้องเลือกหนึ่งใน 2 แนวทาง:
    1. **ลด Chunk Budget ในโหมด Shared Pool เป็น `--max-num-batched-tokens 256`–`512`** (ลด $T_{\text{step}}(256)$ ลงเหลือราว `32–48 ms` และให้ LiteLLM/EPP จำกัด/Shed งาน Batch ระหว่างช่วงพีค) ทำให้ `tier-realtime` คงค่า TTFT p95 **`~640 ms` (< 793 ms Budget)** และ ITL p95 **`~23.8 ms` (< 30 ms Budget)**
    2. **แยก Dedicated Batch Replica หรือ Disaggregated Prefill-Decode (PD)** เมื่อสเกลคลัสเตอร์เกิน 2 GPUs เพื่อให้ Prefill ของ Batch ไม่รบกวน Decode Iteration ของ Realtime เลยแม้แต่รอบเดียว!

---

## 4. Hands-on Lab (Dual-Path Execution)

โค้ดและเอกสารทั้งหมดของโปรเจกต์จบ `Project SiamShield AI` ถูกรวบรวมไว้ในโฟลเดอร์ `labs/m6-capstone-siamshield/` ซึ่งเชื่อมโยงทุกโมดูลเข้าด้วยกันอย่างสมบูรณ์

### 4.1 โครงสร้างไฟล์ใน `labs/m6-capstone-siamshield/` (ครบทั้ง 5 DoDs)

```text
labs/m6-capstone-siamshield/
├── Makefile                                    # [DoD #2] คำสั่งจัดการวงจรชีวิตโปรเจกต์จบครบวงจร (รวม create-secrets & verify-workspace)
├── k8s/
│   ├── siamshield-platform.yaml                # [DoD #2] Pure Gateway/State Stack 10 Docs (Bounded Redis, Postgres StatefulSet, LiteLLM SSOT — ปลอดภัยสำหรับ Cloud GPU Path B)
│   ├── siamshield-mock-backends.yaml           # [DoD #2] Local Path A Mock Backends 6 Docs (static hostPath PV/PVC + mock vllm-primary/secondary)
│   └── siamshield-crds.yaml                    # [DoD #2] CRD Stack 9 Docs (GAIE v1.0.0 EPP, InferencePool v1, InferenceObjective v1alpha2, KEDA stabilizationWindowSeconds: 300)
├── src/
│   └── siamshield_simulator.py                 # [DoD #2 & #3] เอ็นจินจำลองและทดสอบ Two-Tier Platform + Multi-Fault Chaos
├── docs/
│   ├── design-doc.md                           # [DoD #1] แม่แบบเริ่มต้น (<TODO>) สำหรับเขียน Design Doc + VRAM Math + Trade-off Matrices
│   ├── interview-defense-guide.md              # [DoD #5] คู่มือสอบป้องกันโปรเจกต์จบระดับ Mid-Level
│   ├── runbooks/
│   │   └── capstone-runbook.md                 # [DoD #4] แม่แบบเริ่มต้น (<TODO>) คู่มือปฏิบัติการกู้คืนระบบ
│   └── postmortems/
│       └── capstone-postmortem.md              # [DoD #4] แม่แบบเริ่มต้น (<TODO>) รายงาน Blameless Postmortem
├── reports/
│   └── capstone-optimization-report.md         # [DoD #3] แม่แบบเริ่มต้น (<TODO>) รายงานเปรียบเทียบ Baseline vs Optimized
├── examples/                                   # ตัวอย่างเฉลยอ้างอิงที่ตรวจค่าสมการ/SLO แล้ว (ใช้ตรวจเทียบหลังลงมือทำด้วยตนเอง)
│   ├── design-doc-sample.md
│   ├── capstone-optimization-report-sample.md
│   ├── capstone-runbook-sample.md
│   └── capstone-postmortem-sample.md
├── gitops/                                     # Optional GitOps Overlay (Argo CD App-of-Apps สำหรับ 32GB/Prod)
│   ├── README.md
│   ├── root-app.yaml
│   └── apps/
└── verify_capstone.sh                          # สคริปต์ตรวจประเมิน 5 DoDs (`--target workspace` สำหรับผู้เรียน / `--target examples` สำหรับตัวอย่าง)
```

---

### Path A: No-GPU Local Path (\$0 — รันและตรวจสอบครบทุก DoD บนเครื่อง Local 16GB RAM)

#### ขั้นตอนที่ 1: ตรวจสอบไฟล์สถาปัตยกรรมรวม `k8s/siamshield-platform.yaml` และเตรียม Secret

```bash
# รันจากโฟลเดอร์ root ของ ai-infra-handbook
head -n 60 labs/m6-capstone-siamshield/k8s/siamshield-platform.yaml

# สร้าง Secret จาก .env (ห้าม hardcode รหัสผ่านลง Git) และบิลด์อิมเมจด้วย Build Context ระดับ labs/m4-gateway
cp labs/m4-gateway/.env.example labs/m4-gateway/.env
docker build -t mock-vllm-server:1.0.0 -f labs/m4-gateway/mock_vllm_server/Dockerfile labs/m4-gateway
```

ไฟล์ทั้งสามส่วน ได้แก่ `siamshield-platform.yaml` (**10 Pure Gateway/State Docs** ปลอดภัยสำหรับทั้ง Path A และ Cloud GPU Path B), `siamshield-mock-backends.yaml` (**6 Local Path A Mock Docs** รวม static `hostPath` PV/PVC เพื่อกันปัญหา Kind `local-path` RWX), และ `siamshield-crds.yaml` (**9 CRD Docs**: Upstream GAIE `v1.0.0` + KEDA) รวมทุกองค์ประกอบตั้งแต่บทที่ 1–5 พร้อมสั่ง `kubectl apply -f` หลังสร้าง `Secret litellm-secrets`:
- ใน `siamshield-mock-backends.yaml` *(ใช้เฉพาะ Path A Local Kind)*: `PersistentVolume` (`hf-model-cache-pv`, static `hostPath`, `storageClassName: manual`) + `PersistentVolumeClaim` (`hf-model-cache-pvc`, `ReadWriteMany`) ผูกเข้ากับ `HF_HOME=/cache/huggingface` (+ `VLLM_CACHE_ROOT=/tmp/vllm-cache`) และ `Deployment`/`Service` (`app: vllm-serving`) ของ `vllm-primary-svc:8000` (`inference-pool: vllm-qwen-pool`) กับ `vllm-secondary-svc:8000` (`inference-pool: vllm-qwen-pool-secondary`) ใช้อิมเมจ `mock-vllm-server:1.0.0` แบบ Non-root `UID 10001`, `readOnlyRootFilesystem: true`, `terminationGracePeriodSeconds: 60`, `preStop: sleep 5`
- ใน `siamshield-platform.yaml` *(ใช้ทั้ง Path A และ Cloud GPU Path B)*: `ConfigMap` (`litellm-config` ที่มี `litellm_config.yaml` + `pdpa_guardrail.py` ตรงกับ M4 100%), `Deployment` `redis` (`--maxmemory 96mb --maxmemory-policy allkeys-lru`), `PersistentVolumeClaim` (`postgres-data-pvc`), **`StatefulSet`** `postgres` (`serviceName: postgres-svc`, `podManagementPolicy: OrderedReady`), `Job` (`litellm-init-virtual-keys`), และ `Deployment`/`Service` ของ `litellm-gateway-svc:4000`
- ใน `siamshield-crds.yaml`: `ServiceAccount`/`Role` (`apiGroups: ["inference.networking.x-k8s.io"]`)/`RoleBinding` + `Deployment`/`Service` ของ `vllm-qwen-epp:9002` (`epp:v1.0.0`), `InferencePool` (`inference.networking.k8s.io/v1`: `vllm-qwen-pool`), และ `InferenceObjective` (`inference.networking.x-k8s.io/v1alpha2` ที่ใช้ `spec.poolRef` เอกพจน์) แยกระหว่าง `siamshield-tier-realtime` (`priority: 100`) และ `siamshield-tier-batch` (`priority: -10`, Sheddable)
- `KEDA ScaledObject` (`vllm-keda-scaler`) ที่สเกลตาม `vllm:num_requests_waiting > 5` (`metricType: AverageValue`) และ `vllm:kv_cache_usage_perc > 0.80` (`metricType: Value`) กรองด้วย `pod=~"vllm-primary-.*"` พร้อม `advanced.horizontalPodAutoscalerConfig.behavior.scaleDown.stabilizationWindowSeconds: 300`

#### ขั้นตอนที่ 2: รันเอ็นจินจำลองและชุดทดสอบโปรเจกต์จบ (`src/siamshield_simulator.py`)

รันสคริปต์จำลองการทำงานแบบ End-to-End ซึ่งจะยิงโหลด `tier-realtime` และ `tier-batch` พร้อมกัน พร้อมฉีดความล้มเหลว 4 รูปแบบ (Batch Quota Flood, Thai 13-digit ID Leak Attempt, Primary Replica Latency Spike, และ KV-Cache Surge) เพื่อพิสูจน์ว่าระบบปกป้อง SLO ของ `tier-realtime` ได้ 100%:

```bash
python3 labs/m6-capstone-siamshield/src/siamshield_simulator.py
```

**ผลลัพธ์ที่คาดหวัง (Expected Output):**
```text
========================================================================================
 Project SiamShield AI — End-to-End Two-Tier Platform & Chaos Verification
========================================================================================
[1/5] Verifying VRAM & Unit Economics Sizing (NVIDIA L4 22.50 GiB ECC-usable per Primary/Secondary Node)...
      - Model: Qwen/Qwen2.5-7B-Instruct-AWQ (Weights: 5.22 GiB, KV Pool: 13.82 GiB / 258,773 tokens, 4.41x vs BF16)
      - Break-even Utilization vs $0.60/1M API: 27.1% (1x L4, -45.7% @ 50% util = $0.33/1M) | 54.3% (2x L4 HA)
[2/5] Testing Layer-1 Pre-Call & Output PDPA Guardrail (Thai 13-Digit National ID & Phone)...
      - Input : 'ตรวจสอบลูกค้า 1-1007-01234-56-1 โทร 081-234-5678'
      - Output: 'ตรวจสอบลูกค้า <THAI_ID_REDACTED> โทร <THAI_PHONE_REDACTED>' (0 Structured ID/Phone Leaks; Layer-1 Defense-in-Depth)
[3/5] Testing Two-Tier Isolation under Batch Flood (Noisy Neighbor Protection)...
      - tier-batch (sk-batch-team) flooded 15 reqs -> 10 accepted, 5 rejected with HTTP 429
      - tier-realtime (sk-realtime-team) simulated mean TTFT=5.0 ms (< 800 ms SLO), ITL=5.0 ms (< 30 ms SLO)
[4/5] Testing Primary Replica Blackhole -> Secondary Automated Failover...
      - Injected 250ms latency on vllm-primary-svc (> 50ms stream_timeout)
      - Gateway failed over to vllm-secondary-svc in 59.8ms (Availability = 100.0%)
[5/5] Testing KEDA Autoscaling & EPP Load Shedding under KV-Cache Surge...
      - Primary KV-Cache=91.0%, Secondary KV-Cache=89.0%, Waiting=18 -> EPP shed Sheddable batch traffic
      - KEDA scaled vllm-primary 1 -> 3 replicas (<10s Mock Pod warm start; ~35-75s Cloud L4 GPU PVC)
========================================================================================
 [SUCCESS] All SiamShield AI SLOs & Resilience Invariants Verified!
========================================================================================
```

#### ขั้นตอนที่ 3: กรอกผลงานลง Starter Templates และรันสคริปต์ตรวจประเมิน (`verify_capstone.sh`)

ไฟล์ใน `docs/` (`design-doc.md`, `runbooks/capstone-runbook.md`, `postmortems/capstone-postmortem.md`) และ `reports/capstone-optimization-report.md` ถูกเตรียมเป็น **Starter Templates (`<TODO>`)** เพื่อให้คุณลงมือคำนวณและสรุปผลด้วยตนเองก่อน หากต้องการตรวจสอบโครงสร้างคลังและตัวอย่างอ้างอิง (`examples/`) ให้รันโหมด `examples` และเมื่อกรอกครบทุกไฟล์ให้รันโหมด `workspace`:

```bash
# 1. ตรวจโครงสร้างและตัวอย่างอ้างอิงใน examples/ (สำหรับ CI/การตรวจความพร้อมคลัง; ใช้ VERIFY_MODE=cluster เมื่ออยู่บนคลัสเตอร์จริง)
VERIFY_MODE=static bash labs/m6-capstone-siamshield/verify_capstone.sh --target examples

# 2. หลังกรอกคำตอบของคุณและลบ <TODO> ทั้งหมดใน docs/ และ reports/ แล้ว ให้ตรวจรับ 100/100 คะแนน:
VERIFY_MODE=static bash labs/m6-capstone-siamshield/verify_capstone.sh --target workspace
```

---

### Path B: Cloud L4 GPU Path (รันโปรเจกต์จบจริงบนคลัสเตอร์ NVIDIA L4)

1. ใช้ OpenTofu ใน `labs/m1-foundations/infra/` และ Helm Chart ใน `labs/m2-k8s-gpu/charts/ai-inference-service/` เพื่อดีพลอยเรพลิกาหลัก (`vllm-primary-svc:8000`) และเรพลิกาสำรอง (`vllm-secondary-svc:8000`) ด้วยโมเดล `Qwen/Qwen2.5-7B-Instruct-AWQ`
2. สร้าง `litellm-secrets` จาก `.env` (`cp labs/m4-gateway/.env.example labs/m4-gateway/.env && make -C labs/m6-capstone-siamshield create-secrets`) จากนั้นสั่ง Apply **เฉพาะ** Pure Gateway/State Stack (`kubectl apply -f labs/m6-capstone-siamshield/k8s/siamshield-platform.yaml`) — **ห้าม** Apply `siamshield-mock-backends.yaml` บน Path B เพื่อไม่ให้ทับพอด GPU จริงจาก M2 Helm! (และหากติดตั้ง CRDs ครบแล้ว ให้ Apply `siamshield-crds.yaml`, `labs/m4-gateway/k8s/gateway-api-route.yaml`, แพตช์ `labs/m4-gateway/k8s/litellm-gaie-epp-overlay.yaml`, และ `labs/m5-observability-sre/servicemonitor-vllm.yaml`) จากนั้นเปิด `kubectl port-forward` ทั้ง `litellm-gateway-svc:4000` และ `vllm-primary-svc:8000` แล้วรันคำสั่ง Benchmark จริงให้ครบพารามิเตอร์:
   ```bash
   bash labs/m3-vllm/run_benchmark_suite.sh --live \
     --url http://localhost:4000 \
     --backend openai-chat \
     --model qwen2.5-7b \
     --api-key <VIRTUAL_KEY> \
     --metrics-url http://localhost:8000
   ```
   *(ต้องระบุ `--backend openai-chat`, `--model qwen2.5-7b`, `--api-key <VIRTUAL_KEY>` ของ LiteLLM และ `--metrics-url http://localhost:8000` เพื่อดึง Prometheus V1 metrics ตรงจาก `vllm-primary-svc`)*
3. **สำคัญมาก (Cost Guardrail):** เมื่อบันทึกผลลงใน `reports/capstone-optimization-report.md` เสร็จแล้ว ให้สั่งปิดเครื่อง Cloud GPU ทันที (`tofu destroy -auto-approve`) เพื่อรักษาค่าใช้จ่ายรวมทั้งคอร์สให้อยู่ในงบประมาณ `< $10`

---

## 5. Chaos & Troubleshooting Drills

### สถานการณ์จำลองระดับ Capstone: Multi-Fault Compound Incident ("The Perfect Storm")

ในโปรเจกต์จบ เราไม่ทดสอบความล้มเหลวทีละอย่างแบบแยกส่วน แต่จำลองเหตุการณ์ที่ความล้มเหลว **3 รูปแบบเกิดขึ้นพร้อมกันในเวลา 14:00 น. ของวันสิ้นเดือน**:
1. **Fault #1 (Batch Flood + Unmasked PII):** ระบบสรุปเอกสารของ `tier-batch` ส่งคำขอที่มีเลขบัตรประชาชนลูกค้าเข้ามาพร้อมกัน **50 คำขอต่อนาที (50 RPM)** (เกินโควตา `10 RPM` ถึง 5 เท่า)
2. **Fault #2 (KV-Cache Saturation on Primary Pool):** คำขอที่ผ่านเข้ามาทำให้ `vllm:kv_cache_usage_perc` บนเรพลิกาหลักพุ่งเกิน `88%`
3. **Fault #3 (Single Pod Hang):** พอดตัวหนึ่งใน `vllm-primary` เกิดอาการค้างไม่ส่งโทเคนแรกกลับมา

#### กลไกการป้องกันตัวเองแบบอัตโนมัติของสถาปัตยกรรม `SiamShield AI` (Defense-in-Depth)
1. **ด่านที่ 1 (`PDPAPIIMasker`):** สกัดกั้นและแปลงเลขบัตรประชาชนไทย 13 หลักทุกตัวเป็น `<THAI_ID_REDACTED>` ตั้งแต่อยู่ในหน่วยความจำของ Gateway ก่อนเขียนลง Redis หรือส่งต่อ
2. **ด่านที่ 2 (`Virtual Key RPM/TPM Shaper`):** บล็อกคำขอส่วนเกินของ `sk-batch-team` ด้วย `HTTP 429` ทันทีที่เกินโควตา เหลือเพียงคำขอตามงบประมาณที่ผ่านเข้าไปได้
3. **ด่านที่ 3 (`Endpoint Picker - EPP`):** เมื่อเห็นว่า `vllm:kv_cache_usage_perc > 0.85` ตัว EPP จะสั่งทำ **Priority Load Shedding** ปฏิเสธคำขอระดับ `Sheddable` (`tier-batch`) ทั้งหมดชั่วคราวเพื่อสงวนพื้นที่ KV-Cache 15% สุดท้ายไว้ให้ `tier-realtime` (`Critical`) เท่านั้น
4. **ด่านที่ 4 (`LiteLLM Stream Timeout & KEDA`):** คำขอของ `tier-realtime` ที่ไปเจอพอดค้างเกิน `3.0s` จะถูกสลับไปยัง `vllm-secondary-svc:8000` ทันที (`num_retries: 0`) ในขณะที่ `KEDA` สั่งบูตพอดใหม่จาก `hf-model-cache-pvc` ขึ้นมาเสริม (พอดจำลอง `< 10 วินาที`; Cloud L4 GPU ประมาณ `~35–75 วินาที` แทนที่จะรอ `180–240+ วินาที` จากอินเทอร์เน็ต)

---

## 6. Optimization Exercise

ในโจทย์ปรับจูนระดับโปรเจกต์จบ (**Two-Tier Optimization Loop**) เราวัดผลเปรียบเทียบระหว่างสถาปัตยกรรมเริ่มต้นที่ยังไม่ได้แยกชั้นทราฟฟิก (**Baseline Unisolated Stack**) กับสถาปัตยกรรม **`SiamShield AI` ฉบับสมบูรณ์ (Optimized Two-Tier Stack)**:

### 1. Baseline (Unisolated Single-Tier BF16 Stack)
- ทั้ง `tier-realtime` และ `tier-batch` ยิงเข้า `vllm-primary-svc` (`Qwen2.5-7B` BF16, ไม่เปิด APC, ไม่มี Gateway Rate Limit, ไม่มี EPP Load Shedding, ใช้ CPU HPA)
- เมื่อ `tier-batch` ส่งงานสรุปเอกสาร 32 คำขอเข้ามาพร้อมกับ `tier-realtime` 16 คำขอ ระบบเกิด Preemption Thrashing ทันที

### 2. Hypothesis (สมมติฐานการปรับจูนแบบบูรณาการ)
- การผสาน **AWQ 4-bit (`awq_marlin`) + `--gpu-memory-utilization 0.92` + APC + Chunked Prefill (`2048`)** เข้ากับ **Gateway Tier Rate Limiting + Redis Exact Cache + EPP Priority Shedding + KEDA Queue/KV Autoscaling** จะทำให้ `tier-realtime` รักษา TTFT p95 `< 800 ms` และ ITL p95 `< 30 ms` ได้อย่างสมบูรณ์ แม้ในขณะที่มีโหลด `tier-batch` อัดเข้ามาเต็มความจุที่เหลือของการ์ดจอ

### 3. Fix (การลงมือปรับจูนครบทั้ง 4 เลเยอร์)
1. **Container & K8s Layer (M1–M2):** เมานต์ `hf-model-cache-pvc` ที่ `HF_HOME=/cache/huggingface` (+ `VLLM_CACHE_ROOT=/tmp/vllm-cache`), ตั้ง `terminationGracePeriodSeconds: 60` + `preStop: sleep 5`
2. **Engine Layer (M3):** ใช้ `Qwen/Qwen2.5-7B-Instruct-AWQ`, `--quantization awq_marlin`, `--gpu-memory-utilization 0.92`, `--max-model-len 4096`, `--enable-prefix-caching`, `--max-num-batched-tokens 2048`
3. **Gateway & Routing Layer (M4):** ตั้งโควตาแยก `realtime-team` (`100 RPM` Virtual Key ภายใต้ `Model Pool 120 RPM`) vs `batch-team` (`10 RPM`), เปิด Redis Cache, เปิด PDPA PII Masking, ตั้ง `num_retries: 0` + `stream_timeout: 3.0s` Failover, และตั้ง `InferenceObjective` (`Critical` vs `Sheddable`)
4. **SRE & Autoscaling Layer (M5):** ผูก KEDA เข้ากับ `vllm:num_requests_waiting > 5` และ `vllm:kv_cache_usage_perc > 0.80` (ใช้ Selector `pod=~"vllm-primary-.*"`)

### 4. Measure (ตารางเปรียบเทียบผลลัพธ์ End-to-End ภายใต้โหลดผสม Realtime + Batch Flood)

> [!NOTE]
> **Modeled L4 Reference:** ตัวเลขในตารางด้านล่างเป็นค่าอ้างอิงจากแบบจำลองระบบบนการ์ด NVIDIA L4 (24GB VRAM) เพื่อใช้ตรวจเทียบ Baseline กับ Optimized Architecture (ผู้เรียนสามารถรันจำลอง Local ด้วย `siamshield_simulator.py` หรือวัดผลจริงบน Cloud L4 GPU)

| ตัวชี้วัด (End-to-End Metric under Mixed Flood) | Baseline: Unisolated BF16 Stack | Optimized: `SiamShield AI` Two-Tier Stack | สถานะเทียบกับเป้าหมาย SLO |
| :--- | :---: | :---: | :---: |
| **`tier-realtime` TTFT p95 (ms)** *(SLO < 800 ms)* | `6,420 ms` | **`640 ms`** | **PASS (-90.0% Latency)** |
| **`tier-realtime` ITL p95 (ms)** *(SLO < 30 ms)* | `96.0 ms` | **`23.8 ms`** | **PASS (-75.2% Latency)** |
| **`tier-realtime` Availability (%)** *(SLO >= 99.9%)* | `84.2%` (Timeouts) | **`100.0%` (Auto-Failover)** | **PASS (Zero Outage)** |
| **`tier-batch` Goodput (tokens/sec)** | `315 tok/s` | **`1,450 eff tok/s` (Off-peak / Shared)** | **PASS (+360.3% Throughput)** |
| **Layer-1 PDPA Regex Pre-Filter (Structured Thai ID/Phone)** | `100.0%` | **`0.0%` Structured ID Leaks (`<THAI_ID_REDACTED>`)** | **PASS (Layer-1 Defense-in-Depth)** |
| **KEDA Scale-Out Ready Time (Warm `HF_HOME` PVC)** | `195.0 s` (Cold Hub) | **`8.5 s`** *(Mock Pod; Cloud L4 GPU ~45–75 s pre-pulled)* | **PASS** |
| **Blended Unit Cost @ 50% Util (`$/1M tokens`)** | `$1.21 / 1M` | **`$0.33 / 1M` (`-45.7%`, 1× L4 BE `27.1%` / 2× HA `54.3%`)** | **PASS (-72.7% vs BF16)** |

### 5. Explain (การอธิบายผลลัพธ์เชิงสถาปัตยกรรม)
ความสำเร็จของ `SiamShield AI` ไม่ได้เกิดจากการพึ่งพาเครื่องมือใดเครื่องมือหนึ่งเพียงอย่างเดียว แต่เกิดจากการทำงานประสานกันข้ามเลเยอร์ (**Cross-Layer Synergy**):
- การทำ **Layer-1 PDPA Regex Redaction** ตั้งแต่ชั้น Pre-call (พร้อม Normalization ภาษาไทย/เลขไทย/Zero-width และ Output Hook) นอกจากจะปิดกั้น Structured PII ก่อนถึงโมเดล/แคชแล้ว (โดยซ้อน Layer-2 NER + Layer-3 SSE Buffer + Audit ในระบบองค์กรจริง) ยังทำให้คำขอที่มีโครงสร้างเดียวกันแต่ต่างเลขบัตรประชาชนสามารถแชร์ **Redis Exact Cache** และ **`vLLM` Automatic Prefix Cache** ร่วมกันได้
- การบีบอัดโมเดลเป็น **AWQ 4-bit** (`5.22 GiB` real untied weights) ขยายพื้นที่ KV-Cache Pool บนการ์ด NVIDIA L4 (`22.50 GiB` ECC-usable) จาก **`3.135 GiB` (`58,700 tokens`)** เป็น **`13.82 GiB` (`258,773 tokens` หรือเพิ่มขึ้น `4.41×`)** เปิดทางให้ทั้ง `tier-realtime` และ `tier-batch` ทำงานร่วมกันได้โดยไม่เกิด Preemption Thrashing
- และเมื่อโหลดของทั้งสองกลุ่มรวมกันพุ่งเกินขีดจำกัด 85% ของ KV-Cache ตัว **Endpoint Picker (EPP)** จะตัดโหลดเฉพาะ `tier-batch` (`Sheddable`) ทันที ในขณะที่ **KEDA** ขยายพอดใหม่จากแคช `hf-model-cache-pvc` ขึ้นมาช่วยโดยไม่ต้องโหลดน้ำหนักโมเดลซ้ำผ่านอินเทอร์เน็ต (`8.5s` บน Mock Pod หรือ `~45–75s` บน Cloud L4 GPU จริง)

---

## 7. Architecture Decision Record (ADR) & Capstone Design Documentation

เอกสารออกแบบสถาปัตยกรรมฉบับเต็ม (**DoD #1**) ถูกจัดเก็บไว้ที่ `labs/m6-capstone-siamshield/docs/design-doc.md` (Starter Template) ซึ่งประกอบด้วยการเปรียบเทียบทางเลือกเชิงวิศวกรรมใน **3 การตัดสินใจหลัก (3 Core Architectural Decisions)**:

1. **Decision 1 — การจัดการหน่วยความจำโมเดลและเอ็นจินเสิร์ฟ (Serving Engine & Quantization):**
   - เปรียบเทียบระหว่าง `Qwen2.5-7B` BF16 vs `Qwen2.5-7B-Instruct-AWQ` (`awq_marlin`) vs Managed External API พร้อมการคำนวณขนาด KV-Cache Pool และจุดคุ้มทุน `27.1%` Utilization
2. **Decision 2 — สถาปัตยกรรมการแยกโหลดหลายผู้เช่าและการคุ้มครองข้อมูล PDPA (Multi-Tier Isolation & Governance):**
   - เปรียบเทียบระหว่างการแยกการ์ดจอแบบตายตัว (Hard Physical Split) vs การใช้ Shared Pool ร่วมกับ `LiteLLM Proxy` Virtual Keys + Pre-call `PDPAPIIMasker` + Kubernetes Gateway API Inference Extension (`InferencePool`/`InferenceObjective`/`EPP`)
3. **Decision 3 — กลยุทธ์การขยายขนาดอัตโนมัติและความทนทานระดับ SRE (Autoscaling & Zero-Downtime Lifecycle):**
   - เปรียบเทียบระหว่าง Kubernetes CPU/Memory HPA มาตรฐาน vs `KEDA ScaledObject` ที่ผูกกับ `vllm:num_requests_waiting` และ `vllm:kv_cache_usage_perc` ร่วมกับโวลุ่มแคช `hf-model-cache-pvc` (`HF_HOME=/cache/huggingface`) และ `terminationGracePeriodSeconds: 60`

---

## 8. Mid-Level Interview Trade-off Questions & Model Answers

คำถามสัมภาษณ์ป้องกันโปรเจกต์จบ (Capstone Defense Questions) ทั้ง 5 ข้อต่อไปนี้จำลองการสัมภาษณ์จริงในรอบ System Design สำหรับตำแหน่ง **Mid-to-Senior AI Infrastructure / Platform Engineer**:

---

### คำถามข้อที่ 1: การออกแบบระบบแยกโหลด `tier-realtime` กับ `tier-batch` ภายใต้งบการ์ดจอจำกัด (1–2× L4 GPUs)
> **"ในโปรเจกต์ `SiamShield AI` คุณมีงบเช่าการ์ดจอ NVIDIA L4 เพียง 2 ใบ แต่ต้องรองรับทั้งแชตบอตลูกค้า (`tier-realtime` ที่ห้ามช้าเกิน 800ms) และงานสรุปเอกสารหลังบ้าน (`tier-batch` ที่ส่งงานมาเป็นก้อนใหญ่) ทำไมคุณไม่แบ่งการ์ดจอใบที่ 1 ให้ Realtime และใบที่ 2 ให้ Batch แบบแยกขาดจากกันไปเลย?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ข้อเสียของการแบ่งแยกการ์ดจอแบบตายตัว (Hard Physical Partitioning บน 2 GPUs):**
  1. **สูญเสีย High Availability (Single Point of Failure):** หากการ์ดจอใบที่ 1 ที่รัน `tier-realtime` เกิดฮาร์ดแวร์ขัดข้องหรือต้องทำ Rolling Update ระบบแชตบอตของลูกค้าจะล่มหรือขาดความจุทันทีเพราะไม่มีเรพลิกาสำรอง
  2. **สูญเสียความคุ้มค่าทางเศรษฐศาสตร์ (Low Fleet Utilization):** ทราฟฟิกของ `tier-realtime` มีลักษณะเป็นคลื่นตามเวลาทำการ (สูงตอนกลางวัน ต่ำมากตอนดึก) หากแยกการ์ดจอขาดจากกัน การ์ดใบที่ 1 จะปล่อยว่างในเวลากลางคืนโดยที่งาน `tier-batch` ไม่สามารถเข้ามาช่วยใช้ทรัพยากรได้เลย ทำให้ค่าเฉลี่ย Utilization ต่ำกว่าจุดคุ้มทุน (27.1%)
- **สถาปัตยกรรมที่เราเลือกใช้ (Priority-Shaped Shared Pool + Warm Standby Failover):**
  - เราเปิดให้ทั้ง 2 การ์ดสามารถรับงานได้ภายใต้การควบคุม 3 ชั้น:
    1. **ที่ชั้น `LiteLLM Proxy`:** จำกัดโควตา RPM/TPM ของ `sk-batch-team` ไม่ให้กินความจุเกิน 30% ในช่วงเวลาทำการ
    2. **ที่ชั้น `Gateway API Inference Extension (GAIE v1.0.0)`:** กำหนด `InferenceObjective` (`inference.networking.x-k8s.io/v1alpha2`, `spec.poolRef`) ของ Realtime เป็น `priority: 100` (Critical) และของ Batch เป็น `priority: -10` (Sheddable) เมื่อค่า `vllm:kv_cache_usage_perc` เกิน `85%` ตัว EPP จะสั่งตัดโหลด (Load Shedding `HTTP 429`) เฉพาะงาน Batch ทันทีเพื่อสงวนพื้นที่ให้ Realtime 100%
    3. **ที่ชั้น `vLLM` V1 Scheduler:** ใช้ **Unified Chunked Prefill** โดยตั้ง `--max-num-batched-tokens 256`–`512` เมื่อรับงาน Batch ผสมกับ Realtime เพื่อไม่ให้ Prefill chunk ขนาดใหญ่ (`T_step(2048) ≈ 260–380 ms` บน L4) ทำให้ ITL พุ่งทะลุ `30 ms` หรือแยก Batch ไปยังเรพลิกาเฉพาะ / Disaggregated PD เมื่อขยายคลัสเตอร์เกิน 2 GPUs

---

### คำถามข้อที่ 2: การไล่เรียงเส้นทางชีวิตของ 1 คำขอ (End-to-End Request Lifecycle Walkthrough)
> **"ช่วยอธิบายทีละก้าวว่าเกิดอะไรขึ้นบ้างตั้งแต่วินาทีที่ผู้ใช้ส่งข้อความที่มีเลขบัตรประชาชนไทย 13 หลักเข้ามาที่พอร์ต `4000` ของ `litellm-gateway-svc` จนกระทั่งได้รับโทเคนตอบกลับ และถ้าพอด `vllm-primary` ค้างจะเกิดอะไรขึ้น?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
1. **Authentication & Quota Check (`~2ms`):** `LiteLLM Proxy` ตรวจสอบ Virtual Key (`sk-realtime-team`) กับฐานข้อมูลและเช็กตัวนับ RPM/TPM ใน `redis-svc:6379` หากเกินโควตาจะคืนค่า `HTTP 429` ทันที
2. **Pre-Call PDPA PII Redaction (`~1.5ms`):** ก่อนที่จะนำข้อความไปค้นหาในแคชหรือส่งต่อ โมดูล `PDPAPIIMasker` จะตรวจจับเลขบัตรประชาชนไทย 13 หลักและเบอร์โทรศัพท์ แล้วแปลงเป็น `<THAI_ID_REDACTED>` และ `<THAI_PHONE_REDACTED>` ทันที
3. **Redis Exact Cache Lookup (`~2ms`):** นำแฮชของข้อความที่ผ่านการปิดบัง PII แล้วไปค้นใน `redis-svc:6379` หากพบข้อมูลซ้ำ (Cache Hit) จะส่งคำตอบกลับทันทีในเวลา `< 5 ms` โดยไม่แตะต้อง GPU
4. **KV-Cache-Aware Routing via EPP (`~1.5ms`):** หากเป็น Cache Miss คำขอจะถูกส่งผ่าน `InferencePool` โดยที่ `Endpoint Picker (EPP)` คำนวณคะแนนจาก `vllm:kv_cache_usage_perc`, `vllm:num_requests_waiting`, และ Prefix Cache Affinity เพื่อเลือกพอดใน `vllm-primary-svc:8000` ที่เหมาะสมที่สุด
5. **PagedAttention & APC Execution (`~630ms TTFT`):** พอด `vLLM` นำ Token IDs ไปเช็กกับตารางแฮชของ Automatic Prefix Cache (พบว่า System Prompt 2,048 โทเคนแรกมีอยู่ใน VRAM แล้ว) จึงคำนวณ Prefill เฉพาะส่วนคำถามใหม่ด้วยเคอร์เนล `awq_marlin` แล้วสตรีมโทเคนกลับผ่าน SSE
6. **กรณี `vllm-primary` ค้าง (Automated Failover):** หากไม่มีโทเคนแรกส่งกลับมาภายใน **`stream_timeout: 3.0s`** ตัว Router ของ `LiteLLM` จะตัดการเชื่อมต่อทันทีและส่งคำขอที่ผ่านการทำ PII Masking แล้วไปยัง `vllm-secondary-svc:8000` โดยอัตโนมัติ

---

### คำถามข้อที่ 3: การพิสูจน์ความเชื่อมโยงระหว่างการทำ PDPA PII Masking กับการเพิ่มอัตรา Cache Hit
> **"โดยทั่วไปการเพิ่มขั้นตอน Security Guardrail มักทำให้ระบบช้าลง แต่ในรายงานการออกแบบของคุณระบุว่าการทำ Pre-call PDPA PII Masking ช่วยเพิ่มอัตราการเกิด Cache Hit ทั้งที่ชั้น Redis และที่ชั้น `vLLM` Prefix Cache ได้ด้วย เพราะเหตุใด?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ปรากฏการณ์ Prompt Normalization จากการทำ PII Redaction:**
  - ในระบบบริการลูกค้าของธนาคารหรือประกันภัย พนักงานหรือบอตมักใช้เทมเพลตคำถามมาตรฐานเดียวกัน เช่น `"ช่วยสรุปเงื่อนไขการเคลมสำหรับผู้ถือกรมธรรม์เลขบัตร 1-1007-01234-56-1"` และ `"ช่วยสรุปเงื่อนไขการเคลมสำหรับผู้ถือกรมธรรม์เลขบัตร 3-1005-98765-43-2"`
  - หากไม่ทำ PII Masking ก่อน: ข้อความทั้งสองจะต่างกันที่ตัวเลข 13 หลัก ทำให้เกิด **Cache Miss 100%** บน Redis Exact Cache และทำให้บล็อกของ PagedAttention ตั้งแต่จุดที่มีเลขบัตรประชาชนมีค่า SHA-256 Hash ต่างกัน
  - เมื่อเราวาง `PDPAPIIMasker` ไว้ที่ **Pre-call Hook ก่อนชั้น Cache Lookup**: ข้อความทั้งสองจะถูกแปลงเป็นข้อความเดียวกันทุกตัวอักษรคือ `"ช่วยสรุปเงื่อนไขการเคลมสำหรับผู้ถือกรมธรรม์เลขบัตร <THAI_ID_REDACTED>"`
  - **ผลลัพธ์ที่ได้ 2 ต่อ:** นอกจากจะทำหน้าที่เป็น **Layer-1 Fast Regex Pre-Filter** ในสถาปัตยกรรม Defense-in-Depth (ซ้อนกับ Layer-2 NER + Layer-3 SSE Chunk-Window Buffer + Audit Log ในระบบจริงตาม OWASP LLM02:2025) แล้ว คำขอของลูกค้ารายที่ 2 เป็นต้นไปยังสามารถดึงคำตอบจาก Redis Cache ได้ทันทีใน `4.2 ms` หรือแชร์บล็อกใน `vLLM` Prefix Cache ร่วมกันได้ทั้งหมด!

---

### คำถามข้อที่ 4: การออกแบบและป้องกันจุดอ่อนของระบบ Autoscaling บน Kubernetes สำหรับโมเดลขนาดใหญ่
> **"ถ้าผู้สัมภาษณ์ถามคุณว่า 'การสเกลพอดของ LLM ด้วย KEDA บน Kubernetes ใช้งานจริงไม่ได้หรอก เพราะกว่าพอดใหม่จะโหลดอิมเมจและโหลดโมเดลเสร็จ โหลดพีคก็ซาไปแล้ว แถมตอนลดพอดก็ทำให้สตรีมของลูกค้าหลุด' คุณจะใช้ตัวเลขและการตั้งค่าในโปรเจกต์ `SiamShield AI` โต้แย้งอย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- คำกล่าวนั้นจะเป็นจริงก็ต่อเมื่อออกแบบคอนเทนเนอร์และ Kubernetes Lifecycle แบบเว็บแอปพลิเคชันทั่วไปโดยไม่เข้าใจธรรมชาติของ AI Infrastructure ซึ่งใน `SiamShield AI` เราแก้ปัญหาทั้ง 3 จุดอย่างเป็นระบบ:
  1. **แยกความเป็นจริงของอิมเมจ GPU (`~10 GB`) และแยกแคชโมเดล (`~5.6 GB` / `5.22 GiB`):** เราต้องแยกให้ออกว่าอิมเมจ FastAPI wrapper ใน M1 มีขนาดเล็กเพียง `~215 MB` แต่อิมเมจ `vllm/vllm-openai` บน Production GPU มีขนาดจริงถึง **`~10 GB`** ดังนั้นการแก้ปัญหา Cold-Start บน Cloud GPU ต้องทำ 2 ชั้นควบคู่กัน คือ (ก) **Pre-baked GPU AMI / Image Pre-pull DaemonSet (หรือ eStargz)** เพื่อตัดเวลาดึงอิมเมจ `10 GB` เป็นศูนย์ และ (ข) แยกไฟล์โมเดล `Qwen2.5-7B-Instruct-AWQ` (`5.22 GiB` / `~5.6 GB` น้ำหนักจริงรวม untied embeddings) ไว้ในโวลุ่มกลาง `hf-model-cache-pvc` (`HF_HOME=/cache/huggingface`, `VLLM_CACHE_ROOT=/tmp/vllm-cache`) หรือ Local NVMe Node Cache (เพื่อกัน RWX EFS Read-Storm) ทำให้พอดใหม่พร้อมรับงานใน **`< 10 วินาที`** บน Mock Pod และ **`~35–75 วินาที`** บนโหนด Cloud L4 GPU ที่ pre-pull แล้ว (เทียบกับ `3–6+ นาที` เมื่อดึงอิมเมจ `10 GB` + น้ำหนักจากศูนย์)
  2. **สเกลล่วงหน้าจากสัญญาณภายในเอ็นจิน (Proactive Scaling):** KEDA ของเราไม่ได้รอให้ CPU เต็ม แต่ตรวจวัด `vllm:kv_cache_usage_perc > 0.80` และ `vllm:num_requests_waiting > 5` ทุก 15 วินาที จึงสั่งขยายพอดตั้งแต่ก่อนที่ KV-Cache จะเต็ม 100%
  3. **ป้องกันสตรีมหลุดและ Scale Flapping ตอน Scale-in (Graceful Drain + HPA Stabilization):** เราตั้งค่า `advanced.horizontalPodAutoscalerConfig.behavior.scaleDown.stabilizationWindowSeconds: 300` เพื่อหน่วงการลดเรพลิกา `3 → 1` (เพราะ `cooldownPeriod: 120` ของ KEDA ใช้เฉพาะ Scale-to-Zero `1 → 0`), ตั้ง `lifecycle.preStop: ["sh", "-c", "sleep 5"]` เพื่อถอนพอดออกจาก EndpointSlice ก่อนรับ `SIGTERM`, และตั้ง `terminationGracePeriodSeconds: 60` เพื่อให้พอดสร้างโทเคนของคำขอที่ค้างอยู่จนจบสมบูรณ์ (`[DONE]`) ก่อนปิดตัวลง

---

### คำถามข้อที่ 5: การวิเคราะห์ความคุ้มค่าทางการเงินเมื่อต้องขยายระบบจาก 2 GPUs ไปสู่ 20 GPUs
> **"หากธุรกิจเติบโตขึ้น 10 เท่าในอีก 6 เดือนข้างหน้า คุณจะยังคงใช้สถาปัตยกรรมเดิมบนการ์ด NVIDIA L4 หรือเปลี่ยนไปใช้การ์ดรุ่นอื่น และจุดคุ้มทุนทางเศรษฐศาสตร์จะเปลี่ยนไปอย่างไร?"**

#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **การตัดสินใจเลือกฮาร์ดแวร์ตามลักษณะคอขวด:**
  - ตราบใดที่โมเดลหลักยังเป็นขนาด **7B–8B (Quantized AWQ/FP8)** และความยาว Context เฉลี่ยอยู่ที่ `2,048–4,096` โทเคน การขยายแนวนอน (Horizontal Scale-out) ด้วยการ์ด **NVIDIA L4 (24GB)** หรือ **L40S (48GB)** ยังคงให้ความคุ้มค่าสูงสุด (Cost per Token ต่ำสุดที่ `$0.16–$0.33 / 1M tokens`) และให้ Fault Isolation ที่ดีกว่าการใช้การ์ดใหญ่ใบเดียว
  - แต่หากโจทย์ธุรกิจเปลี่ยนไปเป็นโมเดลขนาด **70B+** (ซึ่งต้องทำ Tensor Parallelism ข้ามหลายการ์ดด้วย NVLink) หรือต้องรองรับ Context ยาว **32k–128k โทเคน** ที่ต้องการแบนด์วิดท์หน่วยความจำระดับ HBM (2,000–3,350 GB/s) เราจะย้ายพูลนั้นไปรันบนโหนด **NVIDIA A100/H100** โดยใช้สถาปัตยกรรม **MIG** หรือ **Disaggregated Prefill-Decode Serving**
- **การบริหารต้นทุนระดับ Fleet (Committed + Autoscaled Burst):**
  - ที่สเกลระดับ 20 GPUs เราจะแบ่งคลัสเตอร์ออกเป็น **Base Capacity (60% ของโหลดพีค)** ที่เช่าแบบ Reserved/Committed Instance (ลดค่าเช่า $C_{\text{hour}}$ ลงอีก 35%–45% ทำให้จุดคุ้มทุนลดลงจาก `27.1%` เหลือเพียง `~16%`) ร่วมกับ **Burst Capacity (40%)** ที่เปิด-ปิดอัตโนมัติด้วย KEDA + Karpenter บน Spot GPUs และมี Managed API เป็น Safety Net สุดท้าย

---

## 9. Capstone Evaluation Rubric (Mapped to 5 Program DoDs)

ตารางเกณฑ์การให้คะแนนโปรเจกต์จบ **`Project SiamShield AI`** (คะแนนเต็ม 100 คะแนน เกณฑ์ผ่านระดับ **Mid-Level Ready >= 85 คะแนน** และต้องไม่ติดเงื่อนไข Auto-Fail):

| รหัส DoD | ชิ้นงานที่ส่งมอบ (Deliverable Artifact) | เกณฑ์การตรวจวัดผลเชิงประจักษ์ (Verification Criteria) | คะแนนเต็ม |
| :---: | :--- | :--- | :---: |
| **DoD #1** | **Architecture Design Document**<br>(`labs/m6-capstone-siamshield/docs/design-doc.md`) | มีการคำนวณ GPU VRAM Sizing และ Unit Economics (Break-even utilization %) ที่ถูกต้อง พร้อมตารางเปรียบเทียบทางเลือก (Trade-off Matrix) อย่างน้อย 2 ทางเลือกในครบทั้ง 3 การตัดสินใจหลัก | **20 คะแนน** |
| **DoD #2** | **Reproducible IaC, K8s & Gateway Stack**<br>(`Makefile`, `k8s/siamshield-platform.yaml`, `src/siamshield_simulator.py`) | คอนเทนเนอร์รันแบบ Non-root (`UID 10001`), ผูก `hf-model-cache-pvc` ที่ `HF_HOME=/cache/huggingface`, ตั้งค่า `terminationGracePeriodSeconds: 60`, บังคับใช้ PDPA `<THAI_ID_REDACTED>`, ไม่ hardcode Secret ใน YAML, และแยกโควตา `tier-realtime` vs `tier-batch` ทำงานได้จริง | **25 คะแนน** |
| **DoD #3** | **Measurable Two-Tier Optimization Report**<br>(`reports/capstone-optimization-report.md`) | แสดงตารางเปรียบเทียบ Baseline vs Optimized ครบทุกตัวชี้วัด (TTFT p95 `< 800 ms`, ITL p95 `< 30 ms`, Throughput, Prefix Cache Hit %, KV-Cache Usage %, และ Cost per 1M Tokens) พร้อมคำอธิบายกลไกฮาร์ดแวร์ | **20 คะแนน** |
| **DoD #4** | **SRE Observability, Runbook & Postmortem**<br>(`docs/runbooks/capstone-runbook.md`, `docs/postmortems/capstone-postmortem.md`) | ใช้ชื่อ Prometheus V1 Metrics ครบถ้วนถูกต้อง, ตั้งค่า KEDA Dual Triggers (`num_requests_waiting` & `kv_cache_usage_perc` บน `pod=~"vllm-primary-.*"`), มีขั้นตอนกู้คืนระบบ 4 ขั้นใน Runbook และวิเคราะห์ 5 Whys ใน Blameless Postmortem | **20 คะแนน** |
| **DoD #5** | **Mid-Level Architecture Defense Guide**<br>(`docs/interview-defense-guide.md`) | ตอบคำถามเชิงลึกทั้ง 5 ข้อเกี่ยวกับเหตุผลการเลือกสถาปัตยกรรม, การคำนวณคอขวด, และการรับมือความล้มเหลวได้อย่างชัดเจนและถูกต้องตามหลักวิศวกรรม | **15 คะแนน** |
| **รวม** | **ครบทั้ง 5 Portfolio Artifacts** | **ตรวจสอบอัตโนมัติด้วย `VERIFY_MODE=static bash labs/m6-capstone-siamshield/verify_capstone.sh --target workspace`** | **100 คะแนน** |

> [!CAUTION]
> **เงื่อนไขตกอัตโนมัติ (Mandatory Auto-Fail Conditions):**
> 1. ปล่อยให้เลขบัตรประชาชนไทย 13 หลักหลุดรอดเข้าสู่โมเดลหรือแคชโดยไม่ถูกแปลงเป็น `<THAI_ID_REDACTED>`
> 2. ไม่ได้ผูกโวลุ่ม `HF_HOME=/cache/huggingface` (`hf-model-cache-pvc`) ใน Deployment ของโมเดล
> 3. ใช้ชื่อ Prometheus Metrics เก่าของ `vLLM` V0 ที่เลิกใช้แล้ว หรือตั้งค่าให้ KEDA สเกลจาก CPU เพียงอย่างเดียว

---

## 10. ตรวจสอบความสำเร็จของโปรเจกต์จบ (Capstone Verification Command)

รันสคริปต์ตรวจประเมินโปรเจกต์จบอัตโนมัติครบทั้ง 5 DoDs ด้วยคำสั่งต่อไปนี้ (เลือก `--target examples` เพื่อตรวจความสมบูรณ์ของตัวอย่างอ้างอิงในคลัง หรือ `--target workspace` หลังกรอกคำตอบใน Starter Templates ครบทุกข้อ):

```bash
# ตรวจตัวอย่างเฉลยอ้างอิง & ความสอดคล้องของ K8s Stack
VERIFY_MODE=static bash labs/m6-capstone-siamshield/verify_capstone.sh --target examples

# ตรวจผลงานจริงของผู้เรียน (บังคับ zero <TODO> และผ่านเกณฑ์ SLO)
VERIFY_MODE=static bash labs/m6-capstone-siamshield/verify_capstone.sh --target workspace
```

### 10.1 รายการไฟล์ส่งมอบใน [`labs/m6-capstone-siamshield/`](../labs/m6-capstone-siamshield/) (Deliverables)
- `Makefile` — คำสั่งรวมสำหรับการเตรียม Local Environment (`create-secrets`), สร้าง/โหลดอิมเมจ, รัน Simulator, และตรวจประเมิน `verify` / `verify-workspace`
- `k8s/siamshield-platform.yaml`, `k8s/siamshield-mock-backends.yaml`, และ `k8s/siamshield-crds.yaml` — Full-Stack Kubernetes Manifests แยก Pure Gateway/State Stack (10 Docs: Bounded Redis, Postgres `StatefulSet`, LiteLLM ConfigMap SSOT), Local Path A Mock Backends (6 Docs: static `hostPath` PV/PVC + Mock Primary/Secondary), และ CRD Stack (9 Docs: Upstream GAIE `v1.0.0` `EPP`, `InferencePool` `v1`, `InferenceObjective` `v1alpha2`, KEDA `ScaledObject` พร้อม `stabilizationWindowSeconds: 300`) — ไม่มี Hardcoded `Secret`
- `src/siamshield_simulator.py` — โปรแกรมจำลองและชุดทดสอบ `pytest` พิสูจน์ PDPA Redaction, Noisy Neighbor Isolation, Failover, และ KEDA Scaling
- `docs/design-doc.md`, `docs/interview-defense-guide.md`, `docs/runbooks/capstone-runbook.md`, `docs/postmortems/capstone-postmortem.md` — แม่แบบ Starter Templates & เอกสารหลักฐาน DoD #1, #4 และ #5
- `reports/capstone-optimization-report.md` — แม่แบบ Starter Template รายงานเปรียบเทียบ Baseline vs Optimized Two-Tier Performance (DoD #3)
- `examples/*-sample.md` — เอกสารตัวอย่างอ้างอิงสำหรับตรวจเทียบหลังลงมือทำด้วยตนเองครบแล้ว
- `verify_capstone.sh` — สคริปต์ตรวจประเมินให้คะแนนเต็ม 100 คะแนนและตรวจสอบ Mandatory Auto-Fail Guardrails (`VERIFY_MODE=static|cluster`, `--target workspace|examples`)

### 10.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] คะแนนจาก `verify_capstone.sh --target workspace` ได้ **100 / 100 คะแนน** (เกณฑ์ขั้นต่ำ >= 85 คะแนน) และไม่ติด Mandatory Auto-Fail ทั้ง 3 ข้อ
- [ ] Manifests `k8s/siamshield-platform.yaml` (10 Pure Gateway/State Docs: Postgres `StatefulSet`, Bounded Redis, SSOT ConfigMap), `k8s/siamshield-mock-backends.yaml` (6 Local Mock Docs: static `hostPath` PV/PVC + `mock-vllm-server:1.0.0`, `runAsUser: 10001`, `readOnlyRootFilesystem: true`), และ `k8s/siamshield-crds.yaml` (9 GAIE `v1.0.0` `v1`/`v1alpha2` + KEDA `stabilizationWindowSeconds: 300` Docs) ผ่าน `yaml.safe_load_all`, ไม่มี Hardcoded `Secret`, และจับคู่ `ConfigMap litellm-config` ตรงกับ M4 100%
- [ ] ทดสอบ Two-Tier Isolation ผ่านจริง: `tier-realtime` รักษา SLO (`TTFT p95 < 800 ms`, `ITL p95 < 30 ms`) ขณะ `tier-batch` ถูกจำกัดด้วย `HTTP 429` และไม่มีเลขบัตร 13 หลักรั่วไหล

### 10.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 6 (Curated Verified Resources)
1. **[แหล่งหลัก 6.1]** **Kubernetes Multi-Tenancy & PriorityClass / Pod Disruption Budgets**  
   - URL: https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/  
   - ส่วนที่ควรอ่าน: *PriorityClass & Non-preempting Priority* (ใช้เวลาอ่าน ~1.5 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 6.2]** **Well-Architected Generative AI Inference Patterns (Architecture & FinOps)**  
   - URL: https://docs.vllm.ai/en/latest/deployment/k8s.html และ https://gateway-api-inference-extension.sigs.k8s.io/  
   - ส่วนที่ควรอ่าน: *Production Kubernetes Deployment* & *Criticality-Aware Load Shedding* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **Google SRE Book — Postmortem Culture & Practical Incident Response**  
   - URL: https://sre.google/sre-book/postmortem-culture/  
   - ส่วนที่ควรอ่าน: *Blameless Postmortem Standards* (ใช้เวลาอ่าน ~1 ชั่วโมง | ฟรี)

### Paired Free External Labs & Unseen Drills
สำหรับผู้เรียนตามเส้นทาง [24-Week Hybrid Pathway](../PATHWAY_24_WEEKS.md) ก่อนเข้าสู่ Capstone (Block 8: W22–W24) และหลังปิด Project SiamShield AI สามารถฝึกซ้อม Unseen Drills และต่อยอดสู่ GitOps / LLMOps Bridge (W16–W18) และ [บทที่ 7: Cluster Training, Kueue, DRA & Slurm (M7)](../chapters/07-cluster-training-kueue-dra-slurm.md) (W19–W21) ได้จากแหล่งฟรีต่อไปนี้:
- **Pre-Interview Unseen Drills:** [Killercoda](https://killercoda.com/) และ [SadServers](https://sadservers.com/) สำหรับซ้อมแก้ Incident แบบจับเวลาจริงก่อนสัมภาษณ์
- **GitOps & LLMOps Bridge (W16–W18):**
  - CNOE `idpbuilder`: https://github.com/cnoe-io/idpbuilder และ https://cnoe.io/docs/idpbuilder
  - Made With ML: https://madewithml.com/
  - DataTalks.Club: https://github.com/DataTalksClub/mlops-zoomcamp และ https://github.com/DataTalksClub/llm-zoomcamp
  - Linux Foundation (ค้นหา **LFS169** GitOps และ **LFS142** Backstage): https://training.linuxfoundation.org/
- **M7 Track — Training & Batch GPU Scheduling (W19–W21):**
  - คู่มือหลักในคลังนี้: [บทที่ 7: Cluster Training, Kueue, DRA & Slurm](../chapters/07-cluster-training-kueue-dra-slurm.md), โฟลเดอร์แล็บ [`labs/m7-cluster-training/`](../labs/m7-cluster-training/), สคริปต์ตรวจผล [`verify_m7.sh`](../labs/m7-cluster-training/verify_m7.sh), และ [`ADR-005`](../labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md)
  - Stanford CS336: https://github.com/stanford-cs336
  - Kubernetes Kueue: https://kueue.sigs.k8s.io/docs/
  - Kubernetes DRA: https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/
  - `slurm-docker-cluster`: https://github.com/giovtorres/slurm-docker-cluster

---

> **ส่วนที่ 7 — Module 7: AI Cluster Scheduling & Training Infrastructure (Kueue, DRA & Slurm)** ([`chapters/07-cluster-training-kueue-dra-slurm.md`](../chapters/07-cluster-training-kueue-dra-slurm.md))

# บทที่ 7: AI Cluster Scheduling & Training Infrastructure — Kubernetes Kueue, Dynamic Resource Allocation (DRA) และ Slurm

> **Module 7 (Block 7 — Weeks 19–21 | 15 ชั่วโมง/สัปดาห์):** ทฤษฎี 4 ชม. + Lab/Optimization 9 ชม. + Documentation/Review 2 ชม.  
> **เส้นทางหลัก:** [`PATHWAY_24_WEEKS.md`](../PATHWAY_24_WEEKS.md) | **Canonical SSOT:** [`SPEC_AND_STYLE_GUIDE.md`](../SPEC_AND_STYLE_GUIDE.md)  
> **หมายเหตุสำคัญ:** เนื้อหาและแล็บในบทที่ 7 ออกแบบให้รองรับทั้ง **`No-GPU Local Path ($0 — 16GB RAM Safe)`** บน `kind` (`ai-platform-local`) + Slurm-in-Docker และ **`Cloud L4 GPU Path (~$0.60–$0.80/hr)`** โดยแยก CRD ของ Kueue และ DRA ออกจาก Core Zero-CRD Stack ของบทที่ 4 และบทที่ 6 อย่างเด็ดขาด

---

## สารบัญ (Table of Contents)
- [1. Executive Summary & Learning Objectives](#1-executive-summary--learning-objectives-4)
- [2. Architecture Overview](#2-architecture-overview-4)
- [3. Core Theory & Deep-Dive Engineering Math](#3-core-theory--deep-dive-engineering-math-4)
- [4. Hands-on Lab (Dual-Path Execution)](#4-hands-on-lab-dual-path-execution-4)
- [5. Chaos & Troubleshooting Drills](#5-chaos--troubleshooting-drills-4)
- [6. Optimization Exercise](#6-optimization-exercise-4)
- [7. Architecture Decision Record (ADR-005)](#7-architecture-decision-record-adr-005)
- [8. Mid-Level Interview Trade-off Questions & Model Answers](#8-mid-level-interview-trade-off-questions--model-answers-6)
- [9. ตรวจสอบความสำเร็จของบทที่ 7 (Verification Command)](#9-ตรวจสอบความสำเร็จของบทที่-7-verification-command)

---

## 1. Executive Summary & Learning Objectives

ในบทที่ 1–6 เราสร้างแพลตฟอร์ม **Online Inference** (`vLLM` V1 + `LiteLLM` + `KEDA`) ที่เน้น Latency ระดับมิลลิวินาที (TTFT/ITL) และการขยายขนาดตามคิวคำขอแบบ Real-time แต่เมื่อองค์กรต้องรันงาน **Fine-Tuning, Evaluation Sweeps และ Distributed Training** ปัญหาของ Default Kubernetes Scheduler จะปรากฏขึ้นทันที เพราะ Default Scheduler ถูกออกแบบมาสำหรับ **Stateless Microservices** (จัดตารางทีละ Pod) ไม่ใช่ **All-or-Nothing Batch GPU Workloads**

หากปล่อยให้งาน Training 2–8 Pods แย่งการ์ดจอแบบ FIFO โดยไม่มี Queueing และ Gang Admission จะเกิดภาวะ **Deadlock** (Pod แรกได้ GPU ไปถือรอ แต่ Pod ที่เหลือติด `Pending` ทำให้การ์ดจอว่างค้างโดยไม่ได้เทรน) และเกิด **Quota Starvation** (ทีมหนึ่งยึด GPU ว่างไว้ทั้งหมดจนงาน Production Fine-Tuning เข้าไม่ได้)

บทที่ 7 เชื่อมโยงเข้ากับ **Definition of Done (DoD #1–#5)** และ **Block 7 (Weeks 19–21)** ใน [`PATHWAY_24_WEEKS.md`](../PATHWAY_24_WEEKS.md) โดยมุ่งเน้นระบบจัดตารางคลัสเตอร์ยุค 2026: **Kubernetes Kueue**, **Dynamic Resource Allocation (DRA)** และ **Slurm Cluster Simulation**

### วัตถุประสงค์การเรียนรู้เชิงสมรรถนะ (Competency Objectives)
1. **Multi-Tenant Queueing & Borrowing:** ออกแบบ `ResourceFlavor`, `ClusterQueue` (พร้อม `cohort`, `borrowingLimit`, `reclaimWithinCohort`) และ `LocalQueue` ใน Namespace `ai-platform` เพื่อแบ่งปัน GPU อย่างยุติธรรมและทวงคืนโควตาด้วย Priority Preemption
2. **Next-Gen GPU Allocation (DRA vs Device Plugin):** อธิบายข้อจำกัดของ `nvidia-device-plugin` Time-Slicing (`labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`) และเขียน `DeviceClass` + `ResourceClaimTemplate` (`resource.k8s.io/v1` GA บน K8s 1.34+ / `v1beta1` บน K8s 1.31–1.33) ด้วย CEL Selectors ได้ถูกต้อง
3. **Training Goodput & Checkpoint Math:** คำนวณ Effective Training Goodput ($\eta$), Young-Daly Optimal Checkpoint Interval ($T_{\text{opt}}$) และ Ring-AllReduce Communication Volume ด้วยสมการและตัวเลขจริง
4. **Slurm HPC Operations & Incident Recovery:** ใช้งานชุดจำลอง Slurm-in-Docker (`sinfo`, `sbatch`, `squeue`, `scontrol`) และทำ Bad GPU Node Drain + Graceful `SIGTERM` Checkpoint Recovery ได้อย่างปลอดภัย

---

## 2. Architecture Overview

### 2.1 สถาปัตยกรรม Kueue Multi-Tenant Admission และ Kubernetes DRA

```mermaid
flowchart LR
    UserTrain["Training Team (LocalQueue: training-team-lq)"] -->|"Submit Job (suspend: true)"| CQTrain["ClusterQueue: training-team-cq (Nominal: 4 GPUs)"]
    UserRes["Research Team (LocalQueue: research-team-lq)"] -->|"Submit Sweep (suspend: true)"| CQRes["ClusterQueue: research-team-cq (Nominal: 2 GPUs)"]
    CQTrain <-->|"Cohort: gpu-shared-cohort (Borrow / Reclaim)"| CQRes
    CQTrain -->|"Admit + Unsuspend (Priority 1000)"| K8sSched["Kubernetes Scheduler + DRA Controller"]
    CQRes -->|"Admit or Preempt (Priority 100)"| K8sSched
    DC["DeviceClass (gpu.nvidia.com)"] --> RCT["ResourceClaimTemplate (CEL: memory.compareTo 20Gi >= 0)"]
    RCT --> K8sSched
    K8sSched -->|"Bind Claim & Schedule Pods"| NodePool["GPU Worker Nodes (Namespace: ai-platform)"]
```

### 2.2 เปรียบเทียบ Control Plane: Slurm HPC vs Kubernetes + Kueue

```mermaid
flowchart TD
    subgraph SlurmPlane["Slurm Control Plane (HPC Native)"]
        SClient["sbatch / squeue / scontrol"] -->|"Submit & Drain"| Slurmctld["slurmctld (Centralized Controller)"]
        Slurmctld -->|"Fairshare & Accounting"| Slurmdbd["slurmdbd (Job DB)"]
        Slurmctld -->|"Dispatch Steps (Munge Auth)"| Slurmd["slurmd Daemons (Compute Nodes c1, c2)"]
    end
    subgraph K8sPlane["Kubernetes + Kueue Control Plane (Cloud-Native)"]
        KClient["kubectl apply (Job / JobSet)"] -->|"Created Suspended"| KueueCtrl["Kueue Manager (Cohort & Preemption)"]
        KueueCtrl -->|"Unsuspend Admitted Workload"| KubeSched["kube-scheduler + DRA"]
        KubeSched -->|"Bind Pod + ResourceClaim"| Kubelet["kubelet + CDI / NVIDIA Driver"]
    end
```

---

## 3. Core Theory & Deep-Dive Engineering Math

### 3.1 Effective Training Goodput และ Young-Daly Optimal Checkpoint Interval

ในการเทรนโมเดล LLM แบบ Distributed Training การสูญเสียเวลาไม่ได้เกิดจาก GPU ช้าเพียงอย่างเดียว แต่เกิดจาก **3 ปัจจัยหลัก**: (1) เวลาในการบันทึก Checkpoint ($T_{\text{ckpt}}$), (2) ความถี่ที่ฮาร์ดแวร์/โหนดล่มหรือถูก Preempt (**MTBF**: Mean Time Between Failures) และ (3) เวลาที่เสียไปกับการคำนวณซ้ำตั้งแต่ Checkpoint ล่าสุด (Rework)

ความสัมพันธ์ของ **Young-Daly Optimal Checkpoint Interval ($T_{\text{opt}}$)** และ **Effective Training Goodput ($\eta$)** แสดงได้ดังนี้:

$$T_{\text{opt}} = \sqrt{2 \cdot T_{\text{ckpt}} \cdot \text{MTBF}}$$

$$\eta = \frac{T_{\text{opt}}}{T_{\text{opt}} + T_{\text{ckpt}} + \frac{T_{\text{opt}}^2}{2 \cdot \text{MTBF}}}$$

#### ตัวอย่างการคำนวณจริง (Worked Numerical Example)
สมมติคลัสเตอร์ GPU L4 จำนวน 8 โหนด มีค่าเฉลี่ยการเกิด Node Failure หรือ Preemption $\text{MTBF} = 24\text{ ชั่วโมง} = 1,440\text{ นาที}$ และใช้เวลาบันทึก Checkpoint ลง Shared Storage (`HF_HOME=/cache/huggingface` / S3) เท่ากับ $T_{\text{ckpt}} = 5\text{ นาที}$:

1. **หาระยะห่างการเซฟ Checkpoint ที่ดีที่สุด ($T_{\text{opt}}$):**
   $$T_{\text{opt}} = \sqrt{2 \times 5 \times 1,440} = \sqrt{14,400} = 120\text{ นาที (ทุก 2 ชั่วโมง)}$$
2. **คำนวณ Effective Goodput ($\eta$):**
   $$\eta = \frac{120}{120 + 5 + \frac{120^2}{2 \times 1,440}} = \frac{120}{120 + 5 + 5} = \frac{120}{130} \approx 0.9231 \text{ (92.31\%)}$$
3. **เปรียบเทียบหากตั้ง Checkpoint ถี่เกินไป ($T = 10\text{ นาที}$):**
   $$\eta_{\text{bad}} = \frac{10}{10 + 5 + \frac{100}{2,880}} \approx \frac{10}{15.035} \approx 0.6651 \text{ (66.51\%)}$$
   การเซฟถี่เกินไปทำให้ Goodput ตกจาก **92.31% เหลือ 66.51%** (เสียเงินค่า GPU ทิ้งกว่า 25% ไปกับการเขียน I/O)

### 3.2 Cohort Borrowing, Preemption Headroom และ Gang Scheduling

ใน `labs/m7-cluster-training/kueue/queues.yaml` เราแบ่งคลัสเตอร์ขนาด 6 GPUs ออกเป็น `gpu-shared-cohort` ดังนี้:
- `training-team-cq`: `nominalQuota = 4`, `borrowingLimit = 2`, `lendingLimit = 4` (Priority `1000`, `borrowWithinCohort: LowerPriority`)
- `research-team-cq`: `nominalQuota = 2`, `borrowingLimit = 4`, `lendingLimit = 2` (Priority `100`, `borrowWithinCohort: Never`)

กำลังรวมสูงสุดที่ทีมหนึ่งสามารถใช้งานได้คือ:

$$Q_{\text{effective}}(i) = Q_{\text{nominal}}(i) + \min\left(B_{\text{limit}}(i),\; \sum_{j \neq i} \min\left(L_{\text{limit}}(j),\; Q_{\text{idle}}(j)\right)\right)$$

**ตัวอย่างตัวเลขจริง:** เมื่อ `training-team` ว่างงานทั้งหมด ($Q_{\text{idle}} = 4$), `research-team` สามารถยืมได้ $\min(4, \min(4, 4)) = 4\text{ GPUs}$ ทำให้ใช้ได้รวม $2 + 4 = 6/6\text{ GPUs}$ (ดัน Cluster Utilization จาก `33%` เป็น **`100%`**; หรือหาก `training-team` ใช้งานอยู่ 2 GPUs หรือตั้ง `lendingLimit = 2` แบบ Conservative ทีมวิจัยจะยืมได้ 2 GPUs รวมเป็น `4/6 = 67%`) และทันทีที่ `training-team` ส่งงาน Priority `1000` เข้ามา 4 GPUs ระบบ `reclaimWithinCohort: Any` จะสั่ง Preempt Workload ที่ยืมอยู่ทันทีเพื่อให้ `training-team` ได้โควตาครบ 4 GPUs โดยไม่เกิด Starvation

### 3.3 Ring-AllReduce Communication Volume สำหรับ Distributed Training

เมื่อเทรนโมเดลขนาดพารามิเตอร์ $\Psi$ (Bytes) บน GPU จำนวน $N$ ตัวด้วย Data Parallelism (Ring-AllReduce) ปริมาณข้อมูลที่ GPU แต่ละตัวต้องส่งและรับต่อ 1 Step คือ:

$$V_{\text{comm}} = 2 \cdot \frac{N - 1}{N} \cdot \Psi$$

**ตัวอย่างตัวเลขจริง:** โมเดลขนาด $7\text{B}$ พารามิเตอร์ในความแม่นยำ FP16/BF16 ($\Psi_{\text{grad}} = 7 \times 10^9 \times 2\text{ bytes} = 14\text{ GB}$) บน $N = 4\text{ GPUs}$:
$$V_{\text{comm}} = 2 \times \frac{3}{4} \times 14\text{ GB} = 21\text{ GB per step per GPU}$$
หากลิงก์เครือข่ายระหว่างโหนดมีแบนด์วิดท์เพียง $10\text{ Gbps}$ ($1.25\text{ GB/s}$) เวลาสื่อสารจะสูงถึง $21 / 1.25 = 16.8\text{ วินาที/step}$ นี่คือเหตุผลที่ Training Scheduler ต้องรองรับ **Topology-Aware Placement** (วาง Pods ให้อยู่ใน Rack/NVLink เดียวกัน)

### 3.4 ตารางเปรียบเทียบทางเลือก (Trade-off Matrices)

#### ตารางที่ 1: Slurm vs Kubernetes + Kueue สำหรับ AI Training
| มิติการตัดสินใจ | Slurm (HPC Native) | Kubernetes + Kueue (Cloud-Native) |
| :--- | :--- | :--- |
| **Gang Scheduling & Topology** | Built-in (`sbatch --nodes`, Topology plugin) แม่นยำสูงสุด | รองรับผ่าน Kueue Admission + JobSet/PodGroup |
| **Multi-Tenancy & Borrowing** | Fairshare + QOS + Partition Preemption | `ClusterQueue` Cohort + `borrowingLimit` + `reclaimWithinCohort` |
| **Serving + Training Unification** | ไม่เหมาะกับ Online Serving / KEDA Autoscaling | **รวมทั้ง Serving (M1–M6) และ Training (M7) บนคลัสเตอร์เดียว** |
| **Cloud Portability & IaC** | ต้องดูแล Munge, `slurmctld`, `slurmdbd` เอง | ใช้ Kubernetes API + Helm + GitOps มาตรฐานเดียวกัน |

#### ตารางที่ 2: NVIDIA Device Plugin Time-Slicing (M2) vs Kubernetes DRA (M7)
| มิติการเปรียบเทียบ | Device Plugin Time-Slicing (`labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`) | Kubernetes DRA (`labs/m7-cluster-training/dra/gpu-dra-example.yaml`) |
| :--- | :--- | :--- |
| **Resource Abstraction** | Extended Resource แบบตัวเลขทื่อๆ (`nvidia.com/gpu: 4`) | **Structured Parameters (`DeviceClass` + `ResourceClaimTemplate`)** |
| **Per-Job Filtering (CEL)** | ไม่รองรับ (ทุก Pod เห็น `nvidia.com/gpu` เหมือนกันหมด) | **รองรับ CEL Expression (เช่น เลือก VRAM $\ge 20\text{Gi}$ หรือ Arch)** |
| **Cross-Pod Sharing & Isolation** | ConfigMap ระดับโหนด (`replicas: 4`), ต้องใส่ `--enforce-eager` เอง | จัดการ Driver/MIG/MPS parameters ผ่าน Claim ได้ละเอียดระดับ Workload |
| **ความเหมาะสมตามช่วงวัยคลัสเตอร์** | เหมาะกับคลัสเตอร์พื้นฐาน K8s <= 1.30 ที่เน้นเรียบง่าย | **มาตรฐานยุคใหม่ของ Kubernetes (v1.34+ `resource.k8s.io/v1` GA / v1.31–1.33 `v1beta1`)** |

---

## 4. Hands-on Lab (Dual-Path Execution)

### Business Scenario & Engineering Constraints
ทีมแพลตฟอร์มต้องเปิดให้บริการ Training Queue สำหรับ `training-team` (งาน Fine-Tuning ด่วน Priority สูง) และ `research-team` (งาน Evaluation Sweep Priority ต่ำ) บนคลัสเตอร์เดียวกันภายใต้เงื่อนไข:
- **Security & Cache Guardrails:** ทุก Job ต้องรันด้วย `runAsNonRoot: true`, `runAsUser: 10001`, `readOnlyRootFilesystem: true`, `allowPrivilegeEscalation: false`, ผูก `hf-model-cache-pvc` ที่ `HF_HOME=/cache/huggingface` และ `VLLM_CACHE_ROOT=/tmp/vllm-cache` (ห้ามใช้ unpinned image tag หรือพาธ cache ใต้ `/root/`)
- **Budget & Hardware:** รองรับการทดสอบบนเครื่อง 16GB RAM ที่ต้นทุน `$0`

### 4.1 โครงสร้างไฟล์ใน `labs/m7-cluster-training/`
- `kueue/queues.yaml` — `ResourceFlavor`, `WorkloadPriorityClass`, `ClusterQueue`, `LocalQueue`
- `kueue/sample-jobs.yaml` — ตัวอย่าง High vs Low Priority `Job` (`suspend: true`) ที่รัน `exec python3` เป็น PID 1 พร้อม Atomic Persistent PVC Checkpoint (`/cache/huggingface/checkpoints/...`) และ `sys.exit(143)`
- `dra/gpu-dra-example.yaml` — `DeviceClass`, `ResourceClaimTemplate` (`resource.k8s.io/v1` GA + CEL `compareTo`), และ `Pod`
- `slurm-sim/slurm.conf` — คอนฟิก Slurm น้ำหนักเบา (`AccountingStorageType=accounting_storage/none`, โหนด `c1`/`c2` ปลอดภัยบนเครื่อง 16GB RAM)
- `slurm-sim/docker-compose.slurm.yml` — ชุดจำลอง Slurm-in-Docker (`slurmctld -D`, `c1`, `c2`) พร้อม Shared Volume `hf_cache:/cache/huggingface`
- `slurm-sim/submit_mock_train.sbatch` — สคริปต์ Slurm Batch ที่รัน Distributed Workers ผ่าน `srun --ntasks=2 --ntasks-per-node=1` พร้อม `--requeue`, `--signal=B:TERM@30`, Atomic `mv` Checkpoint และ `exit 143`
- `docs/adr-005-training-scheduling-kueue-dra-slurm.md` — เอกสาร ADR-005
- `verify_m7.sh` — สคริปต์ตรวจสอบอัตโนมัติ (`static` / `cluster`)

### Path A: `No-GPU Local Path ($0 — 16GB RAM Safe)`

#### ขั้นตอนที่ 1: ตรวจสอบ Manifests ด้วย Static Verification
```bash
VERIFY_MODE=static bash labs/m7-cluster-training/verify_m7.sh
```

#### ขั้นตอนที่ 2: ทดลอง Kueue & DRA Manifests บน `kind` (`ai-platform-local`)
```bash
# 1. ตรวจสอบหรือสร้าง Namespace & PVC ตามมาตรฐาน M1-M6
kubectl get namespace ai-platform >/dev/null 2>&1 || kubectl create namespace ai-platform

# 2. (Optional) ติดตั้ง Kueue บน kind หากต้องการทดสอบ Admission จริง
# ดูเวอร์ชันล่าสุดและคำสั่งติดตั้งได้จาก https://kueue.sigs.k8s.io/docs/
kubectl apply --dry-run=client -f labs/m7-cluster-training/kueue/sample-jobs.yaml
```

#### ขั้นตอนที่ 3: จำลอง Slurm Cluster ด้วย Docker Compose (< 1.6GB RAM)
```bash
# 1. ตรวจสอบไฟล์ Compose และเปิด Slurm Simulation Cluster (slurmctld + c1 + c2)
docker compose -f labs/m7-cluster-training/slurm-sim/docker-compose.slurm.yml config >/dev/null
docker compose -f labs/m7-cluster-training/slurm-sim/docker-compose.slurm.yml up -d

# 2. ตรวจสถานะโหนดและส่งงาน Batch Training
docker exec m7-slurmctld sinfo
docker exec m7-slurmctld sbatch /data/submit_mock_train.sbatch
docker exec m7-slurmctld squeue

# 3. ปิดชุดจำลองเมื่อจบแล็บ
docker compose -f labs/m7-cluster-training/slurm-sim/docker-compose.slurm.yml down -v
```

### Path B: `Cloud L4 GPU Path (~$0.60–$0.80/hr)`
เมื่อต้องการทดสอบ DRA และ Kueue กับ NVIDIA L4 จริงบน Full GPU VM (เช่น `g6.xlarge` Spot):
1. เปิดใช้ DRA Feature/Driver บนคลัสเตอร์ Kubernetes (K8s `1.34+` ใช้ `resource.k8s.io/v1` GA ได้ทันที หรือปรับเป็น `resource.k8s.io/v1beta1` สำหรับ K8s `1.31–1.33`) และปรับ `sample-jobs.yaml` โดยเปิดคอมเมนต์ `# nvidia.com/gpu: "1"`
2. Apply `queues.yaml`, `gpu-dra-example.yaml` และสังเกต `kubectl get resourceclaims -n ai-platform`
3. **สำคัญ:** ปิดทรัพยากรทันทีหลังจบการทดสอบด้วย `tofu destroy -auto-approve` ใน `labs/optional-cloud-aws/infra` เพื่อคุมงบประมาณรวมไม่เกิน `$10`

---

## 5. Chaos & Troubleshooting Drills

### Drill 1: Bad GPU Node Drain (จำลองการ์ดจอพัง `Xid 79` / ECC Error)
- **สถานการณ์:** โหนด `c1` (หรือ Worker Node ใน `ai-platform-local`) เกิด Error จากฮาร์ดแวร์ ทำให้งาน Training ค้างหรือ Fail ซ้ำ
- **การกู้คืนบน Slurm Simulation:**
  ```bash
  # 1. สั่ง Drain โหนด c1 เพื่อไม่ให้รับงานใหม่และบันทึกเหตุผลชัดเจน
  docker exec m7-slurmctld scontrol update NodeName=c1 State=DRAIN Reason="GPU Xid 79"
  docker exec m7-slurmctld sinfo

  # 2. หลังตรวจสอบ/เปลี่ยนเครื่องเสร็จ สั่งคืนสถานะ RESUME
  docker exec m7-slurmctld scontrol update NodeName=c1 State=RESUME
  ```
- **การกู้คืนบน Kubernetes:** ใช้ `kubectl cordon <node>` และ `kubectl drain <node> --ignore-daemonsets --delete-emptydir-data` เพื่อให้ Kueue/Scheduler ย้ายงานไปรันบนโหนดที่สมบูรณ์จาก Checkpoint ล่าสุด

### Drill 2: Cohort Borrowing Reclaim & Priority Preemption
- **สถานการณ์:** `research-eval-sweep-low` (Priority `100`) ยืม GPU จาก `training-team-cq` ไปใช้งานเต็มโควตา จากนั้น `training-llm-finetune-high` (Priority `1000`) ถูกส่งเข้าคิว
- **อาการที่สังเกตได้:** Kueue ส่ง `SIGTERM` ให้ Pod ของ `research-eval-sweep-low` (`terminationGracePeriodSeconds: 60`) ซึ่งรัน Python เป็น **PID 1 (`exec python3`)** จึงรับสัญญาณโดยตรงไม่ถูก `/bin/sh` กลืน จากนั้นเขียน Atomic Checkpoint (`tmp` + `os.replace`) ลง **Persistent PVC** (`/cache/huggingface/checkpoints/research-eval-sweep-low/research_preempt.txt`) แล้วออกด้วย exit code **`143`** (`128 + SIGTERM`) เพื่อให้ Kubernetes/Kueue รู้ว่างานถูก Preempt และสั่ง Requeue ต่อจาก Checkpoint เดิมได้ (ไม่ติดสถานะ `Succeeded` หลอกๆ และไม่เสียไฟล์ไปกับ `emptyDir`) ขณะที่ `training-llm-finetune-high` ถูก Unsuspend ทันที

---

## 6. Optimization Exercise

### 1. Baseline
ส่งงาน Training หลายทีมเข้า `default` Queue แบบ FIFO โดยไม่กำหนด `ClusterQueue` Cohort, ไม่ตั้ง `WorkloadPriorityClass` และไม่มี `SIGTERM` Checkpoint Trap

### 2. Hypothesis
หากเปิดใช้ **Kueue Cohort Borrowing (`gpu-shared-cohort`) + Priority Preemption (`1000` vs `100`) + Graceful `SIGTERM` Checkpoint Trap (`terminationGracePeriodSeconds: 60`)** อัตราการใช้ GPU ว่าง (Utilization) จะเพิ่มขึ้นเกิน 80%, เวลารอคิวของงานด่วนจะลดลงต่ำกว่า 15 วินาที และความสูญเสียจาก Preemption จะลดลงเกิน 85%

### 3. Fix
1. Deploy `labs/m7-cluster-training/kueue/queues.yaml` ที่แบ่ง `nominalQuota` (4 vs 2 GPUs) พร้อม `lendingLimit: 4` / `borrowingLimit: 4` และ `reclaimWithinCohort: Any`
2. บังคับใช้งาน `WorkloadPriorityClass` (`training-high-priority` vs `research-low-priority`) และตั้ง `suspend: true` ใน `sample-jobs.yaml`
3. รัน `exec python3` (PID 1) พร้อม `SIGTERM` Handler ที่เขียน Atomic Checkpoint ลง Persistent PVC (`os.replace`) และออกด้วย `sys.exit(143)` ใน `sample-jobs.yaml` รวมถึงใช้ `srun` + `#SBATCH --requeue` + `--signal=B:TERM@30` + `exit 143` ใน `submit_mock_train.sbatch`

### 4. Measure (Before vs After)

> [!NOTE]
> **Modeled / Simulated Reference (Rule 10 Transparency):** ตัวเลขในตารางด้านล่างเป็นค่าอ้างอิงจากการจำลอง Cohort Quota (`6` GPUs ใน `gpu-shared-cohort`) และ Local Preemption Drill เพื่อเปรียบเทียบเชิงโครงสร้างก่อนนำไปวัดจริงบนคลัสเตอร์ GPU Production ของคุณ

| ตัวชี้วัด (Metric) | Baseline (FIFO No-Cohort) | Optimized (Kueue Cohort + Preemption + Trap) | ผลต่าง |
| :--- | :---: | :---: | :---: |
| **Idle-Cluster GPU Utilization** | `33%` (2/6 GPUs เมื่อทีมเดียวรัน) | **`67%–100%`** (ยืมโควตาว่างข้ามทีมได้ถึง `6/6` GPUs) | **`+34% ถึง +67%`** |
| **High-Priority Queue Starvation** | `> 45 นาที` (รอ Sweeps จบ) | **`< 15 วินาที`** (Reclaim + Preempt อัตโนมัติ) | **ลดลง > 99%** |
| **Wasted Compute on Preemption** | `100%` ของรอบที่กำลังเทรน | **`< 5%`** (Atomic PVC Checkpoint + `exit 143` Requeue ก่อน `SIGKILL`) | **ลดความสูญเสีย > 95%** |

### 5. Explain
`ClusterQueue` Cohort ช่วยปลดล็อก GPU ที่ว่างอยู่ให้ทีมอื่นยืมไปใช้ได้ทันทีถึง `6/6` (`100%`) โดยไม่เสียสิทธิ์เจ้าของเดิม เพราะ `reclaimWithinCohort: Any` รับประกันว่าเมื่อเจ้าของโควตาส่งงาน Priority สูงเข้ามา ระบบจะส่ง `SIGTERM` ไปทวงคืนทรัพยากรภายใน `terminationGracePeriodSeconds: 60` การรัน `exec python3` เป็น PID 1 ทำให้กระบวนการรับ `SIGTERM` ได้จริง เขียน Atomic Checkpoint (`os.replace`) ลง Persistent PVC (`/cache/huggingface/checkpoints/...`) ไม่สูญหายเมื่อ Pod ถูก Evict และคืน `exit 143` เพื่อให้ Kueue Requeue งานต่อจากจุดเดิมได้อย่างถูกต้อง

---

## 7. Architecture Decision Record (ADR-005)

สรุปการตัดสินใจทางสถาปัตยกรรมสำหรับระบบจัดตารางงาน Training ถูกบันทึกไว้ใน [`labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md`](../labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md) โดยเลือกใช้ **Kubernetes + Kueue + DRA** เป็นแกนหลักเพื่อรวม Serving (M1–M6) และ Batch Training (M7) บน Control Plane เดียวกัน พร้อมคง **Slurm-in-Docker** เป็นชุดฝึกทักษะ HPC Operations

| เกณฑ์การประเมิน (ADR-005) | Option A: Slurm Standalone Cluster Only | Option B (ที่เลือก): Kubernetes + Kueue + DRA | Option C: Hybrid (K8s Inference + Slurm Dedicated Training) |
| :--- | :--- | :--- | :--- |
| **Gang Scheduling & Topology** | ดีเยี่ยมในระดับ HPC (`sbatch --nodes`) | **ดีมาก** (Kueue Admission + `PodGroup` / `JobSet`) | ดีเยี่ยมในฝั่ง Training แต่ต้องดูแล Control Plane 2 ชุด |
| **Multi-Tenant Cohort Borrowing & Preemption** | รองรับผ่าน Fairshare + QOS | **รองรับโดยตรงผ่าน `ClusterQueue` Cohort, `borrowingLimit`, `reclaimWithinCohort: Any`** | แยกคลัสเตอร์จึงแชร์ GPU ว่างระหว่าง Inference/Training ได้ยาก |
| **Per-Job Hardware Selection** | GRES (`--gres=gpu:l4:1`) | **Kubernetes DRA (`DeviceClass` + CEL `ResourceClaimTemplate`)** | ผสมกัน (GRES + Device Plugin) |
| **Operational Complexity (16GB Local / Cloud)** | ต้องตั้ง `slurmctld`/`slurmdbd`/Munge แยก | **ใช้ K8s Control Plane เดิม (`ai-platform-local` / Cloud VM)** | สูงสุด (2 Control Planes) |

> **Consequences & Guardrails:** งานทุกชิ้นที่ส่งเข้า Kueue ต้องตั้ง `spec.suspend: true`, มี `SIGTERM` Checkpoint Handler (`terminationGracePeriodSeconds: 60`), และปฏิบัติตาม Security/Cache Guardrails (`runAsNonRoot: true`, `runAsUser: 10001`, `readOnlyRootFilesystem: true`, `HF_HOME=/cache/huggingface`, `VLLM_CACHE_ROOT=/tmp/vllm-cache`)

---

## 8. Mid-Level Interview Trade-off Questions & Model Answers

### คำถามข้อที่ 1: ทำไม Default Kubernetes Scheduler ถึงเกิด Deadlock กับ Multi-Node Training และ Kueue แก้ปัญหานี้อย่างไร?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **Root Cause:** Default `kube-scheduler` จัดตารางแบบ **Pod-by-Pod** ไม่ใช่ **Gang Scheduling (All-or-Nothing)** หากงาน Distributed Training ต้องการ `4` Pods (`1` GPU/Pod) แต่คลัสเตอร์เหลือ GPU ว่างเพียง `2` ใบ `kube-scheduler` จะ Bind 2 Pods แรก (ถือ GPU `2` ใบโดยเทรนไม่ได้ เพราะ NCCL รอ Rank 2–3) ส่วนอีก `2` Pods ติด `Pending` หากมี `2` งานลักษณะนี้เข้าพร้อมกัน จะเกิด **Resource Deadlock** ทันที
- **การแก้ด้วย Kueue + JobSet / PodGroup:** งานที่ส่งเข้า Kueue ต้องตั้ง `spec.suspend: true` เพื่อให้ Kueue ประเมินทรัพยากรทั้ง Workload (`JobSet` หรือ `PodGroup` ที่กำหนด `minAvailable`) ในระดับ `ClusterQueue` ก่อน หากโควตาไม่ครบชุด Kueue จะไม่ Unsuspend จึงไม่กั๊ก GPU เปล่าๆ
- **Timeout, PID-1 PVC Checkpointing & Trade-off:** ต้องตั้ง **`waitForPodsReady.timeout`** (เช่น `5m`) บน Kueue เพื่อป้องกันกรณี Workload ถูก Admit แล้วแต่ Pod บางตัวติด ImagePullBackOff หรือ Node Hardware Failure ไม่ยอม Ready ให้ระบบ Evict/Requeue ทั้งก้อนแทนการถือ GPU ค้าง และในระดับ Container ต้องรัน Training Process เป็น **PID 1 (`exec python3`)** เพื่อรับ `SIGTERM` ตรงจาก Kubelet, เขียน Checkpoint แบบ Atomic Rename (`os.replace`) ลง **Persistent PVC** (ไม่ใช้ `emptyDir` ที่หายทันทีเมื่อถูก Evict) และออกด้วย **`sys.exit(143)`** เพื่อให้ Kueue Requeue งานต่อจาก Checkpoint เดิมได้จริง **Trade-off:** งานใหญ่ต้องรอคิว Admission นานขึ้นเล็กน้อย (Queue Head-of-Line Latency) ซึ่งแลกกับ Cluster Goodput ที่ไม่สูญเสียไปกับ Deadlock และสามารถบรรเทาด้วย Topology-Aware Packing

### คำถามข้อที่ 2: การตั้ง `borrowingLimit` และ `reclaimWithinCohort: Any` มีความสำคัญอย่างไรในคลัสเตอร์หลายทีม?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **กลไก Cohort Math:** ใน `labs/m7-cluster-training/kueue/queues.yaml` (`6` GPUs) เรากำหนด `training-team-cq` (`nominalQuota: 4`, `borrowingLimit: 2`, `lendingLimit: 4`, Priority `1000`) และ `research-team-cq` (`nominalQuota: 2`, `borrowingLimit: 4`, `lendingLimit: 2`, Priority `100`) เมื่อ `training-team` ว่างทั้งหมด `research-team` สามารถยืมเพิ่มได้สูงสุด `4` GPUs (รวมเป็น `6/6` GPUs = `100%`; หรือหากจำกัด `lendingLimit: 2` จะได้ `4/6` = `67%`) ดัน Utilization จาก `33%` เป็น `67%–100%`
- **เหตุผลของ `reclaimWithinCohort: Any`:** หากตั้งเป็น `Never` ทีมวิจัยที่ส่ง Sweeps ต่อเนื่องจะยึด GPU ของทีมอื่นถาวรจนเกิด **Starvation** การตั้ง `reclaimWithinCohort: Any` คู่กับ `WorkloadPriorityClass` (`1000` vs `100`) ทำให้เจ้าของโควตาทวงคืน GPU ได้ทันที (`< 15s` queue wait) โดยส่ง `SIGTERM` พร้อม `terminationGracePeriodSeconds: 60` ให้ทีมวิจัยเซฟ Checkpoint ลง PVC และออกด้วย `exit 143` ก่อนถูก Evict
- **Trade-off:** การ Preempt บ่อยเกินไปทำให้เสียเวลา Checkpoint/Restart (ลด Goodput) จึงควรจำกัด `borrowingLimit` ให้พอดีกับงานที่ทำ Checkpoint ได้เร็ว และตั้ง Grace Period ให้มากกว่า $T_{\text{ckpt}}$ (ลด Wasted Compute จาก `100%` เหลือ `< 5%`)

### คำถามข้อที่ 3: Kubernetes DRA (`resource.k8s.io/v1` GA / `v1beta1`) เหนือกว่า NVIDIA Device Plugin Time-Slicing อย่างไร?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **ข้อจำกัดของ Device Plugin:** `nvidia-device-plugin` (`labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`) มอง GPU เป็น Extended Resource แบบจำนวนเต็ม (`nvidia.com/gpu: 4`) ไม่สามารถกรองคุณสมบัติระดับ Job (เช่น VRAM ขั้นต่ำ, สถาปัตยกรรม Ada/Hopper) หรือปรับแต่ง MIG/MPS parameters แยกต่อ Pod ได้
- **Kubernetes DRA (`v1` GA / `v1beta1`) & CDI:** DRA (เปิดตัว `resource.k8s.io/v1beta1` ใน K8s `1.31–1.33` และพัฒนาสู่ `resource.k8s.io/v1` GA ใน K8s `1.34+`) แยกการนิยามออกเป็น `DeviceClass` และ `ResourceClaimTemplate` ที่ใช้ **CEL Expressions** คัดกรอง Spec จริงด้วยเมธอด `compareTo` ของ Kubernetes Quantity (เช่น `device.capacity["gpu.nvidia.com"].memory.compareTo(quantity("20Gi")) >= 0`) จากนั้น Kubelet จะส่งพารามิเตอร์อุปกรณ์เข้า Container Runtime ผ่าน **Container Device Interface (CDI)** อย่างปลอดภัยโดยไม่ต้องใช้ Privileged Container
- **Trade-off:** DRA ให้ความยืดหยุ่นระดับ Workload และ Cross-Pod Sharing ที่แม่นยำ แต่แลกกับความซับซ้อนในการดูแล DRA Driver และต้องการ Kubernetes เวอร์ชันใหม่ (`>= 1.31` สำหรับ `v1beta1` หรือ `>= 1.34` สำหรับ `v1` GA) ในขณะที่ Device Plugin Time-Slicing เหมาะกับคลัสเตอร์เก่า (`<= 1.30`) ที่ต้องการแค่แบ่ง Dev GPU แบบ Static

### คำถามข้อที่ 4: ทำไมการฝึก Slurm (`sinfo`, `sbatch`, `scontrol`) จึงยังจำเป็นสำหรับ AI Infrastructure Engineer ในยุค Kubernetes?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **โลกสองใบของ AI Infra:** คลัสเตอร์ Pre-Training ขนาดใหญ่ (`1,000+` GPUs) และ Neocloud Providers ยังคงใช้ **Slurm** เป็นหลักเพราะ Scheduler Overhead ต่ำมาก, รองรับ Topology-aware NVLink/InfiniBand Placement ตั้งแต่ระดับ Kernel/Switch และมีระบบ Fairshare + Accounting (`slurmdbd`) ที่เสถียร ขณะที่ฝั่ง Online Inference นิยม **Kubernetes** (`vLLM` + `KEDA`)
- **Slurm-on-K8s Hybrid:** ในองค์กรสมัยใหม่เริ่มมีรูปแบบ **Hybrid / Slurm-on-K8s** (เช่น Slinky / Slurm Operator ที่รัน `slurmd` Worker Pods บน K8s หรือเชื่อมผ่าน Kueue MultiKueue) เพื่อให้ทีม Researcher ใช้คำสั่งคุ้นเคย (`sbatch`, `srun`, `squeue`, `#SBATCH --requeue`, `#SBATCH --signal=B:TERM@30`) และทีม SRE ยังจัดการ Node Drain (`scontrol update NodeName=c1 State=DRAIN Reason="GPU Xid 79"`) ได้คล่อง
- **Trade-off:** การรัน Slurm-on-K8s หรือ Dual Control Plane เพิ่มภาระดูแล Munge Auth, `slurmctld`, และ `slurmdbd` แยกจาก GitOps ของ K8s จึงเหมาะเฉพาะกรณีที่มีทีม ML/HPC เดิมใช้ Slurm Workflow เข้มข้น หากเป็นทีม Cloud-Native ล้วน การใช้ Kubernetes + Kueue + JobSet จะลด Operational Overhead ได้มากกว่า

### คำถามข้อที่ 5: หากคำนวณพบว่า Effective Goodput ตกเหลือ 66% ทั้งที่ GPU ไม่ได้ช้าลง คุณจะตรวจสอบและจูนค่าใดเป็นอันดับแรก?
#### เฉลยแนวทางการตอบระดับ Strong Mid-Level (Model Answer)
- **การวินิจฉัยด้วย Young-Daly:** ตรวจสอบ **Checkpoint Overhead ($T_{\text{ckpt}}$)** เทียบกับ **Checkpoint Interval ($T$)** ตามสมการ $T_{\text{opt}} = \sqrt{2 \cdot T_{\text{ckpt}} \cdot \text{MTBF}}$ อาการ Goodput ตกเหลือ `~66.51%` มักเกิดจากการตั้ง Checkpoint ถี่เกินไป (เช่น เซฟทุก `10` นาที ทั้งที่ $T_{\text{ckpt}} = 5$ นาที บนคลัสเตอร์ที่ $\text{MTBF} = 24\text{ ชม.} = 1,440\text{ นาที}$) ทำให้ GPU หยุดรอ I/O กว่า `25%–33%` ของเวลาทั้งหมด เมื่อปรับระยะห่างเป็น $T_{\text{opt}} = \sqrt{2 \times 5 \times 1,440} = \mathbf{120\text{ นาที}}$ Goodput จะฟื้นกลับเป็น **`92.31%`** ทันที
- **การลด $T_{\text{ckpt}}$ ด้วย Async Checkpoint RAM Double-Buffering:** หากไม่สามารถเพิ่ม Interval ได้ (เช่น Spot Cluster ที่ $\text{MTBF}$ ต่ำ) ให้ใช้ **Asynchronous Checkpointing แบบ Host-RAM Double-Buffering** โดยก๊อปปี้ Tensor/Optimizer State จาก GPU VRAM ลง Pinned Host RAM ผ่าน PCIe/NVLink-C2C ภายในไม่กี่วินาที แล้วปล่อย GPU กลับไปเทรนต่อทันที ขณะที่ Background Thread ทยอยเขียนจาก RAM ลง Shared Storage (`HF_HOME`/S3/Lustre)
- **Trade-off:** Async RAM Double-Buffering ลด Blocking $T_{\text{ckpt}}$ ให้เกือบเป็น `0` บน GPU แต่ต้องเตรียม **Host RAM Headroom อย่างน้อย `1.5×–2×`** ของ Sharded Model/Optimizer State ต่อโหนด (เช่น `70B` AdamW Persisted Checkpoint ใช้ **`0.84 TB`** รวมทั้งคลัสเตอร์ จาก `12 B/param` = FP32 Master Weights `4 B` + First Moment $m$ `4 B` + Second Moment $v$ `4 B` โดยไม่รวม Gradient ที่ถูก Zero หลังจบ Step) ไม่เช่นนั้นจะเกิด Host OS OOM-Kill ระหว่าง Flush Checkpoint

---

## 9. ตรวจสอบความสำเร็จของบทที่ 7 (Verification Command)

```bash
# 1. ตรวจสอบความครบถ้วนของบทที่ 7, Kueue/DRA/Slurm Manifests และ Security Guardrails
VERIFY_MODE=static bash labs/m7-cluster-training/verify_m7.sh

# 2. ตรวจสอบภาพรวมทั้ง Repository
python3 scripts/make verify-static
```

### 9.1 รายการไฟล์ส่งมอบใน [`labs/m7-cluster-training/`](../labs/m7-cluster-training/) (Deliverables)
1. `kueue/queues.yaml` (`ResourceFlavor`, `WorkloadPriorityClass`, `ClusterQueue`, `LocalQueue`)
2. `kueue/sample-jobs.yaml` (High vs Low Priority `Job` พร้อม `UID 10001`, `readOnlyRootFilesystem: true`, `HF_HOME=/cache/huggingface`)
3. `dra/gpu-dra-example.yaml` (`DeviceClass`, `ResourceClaimTemplate`, `Pod`)
4. `slurm-sim/slurm.conf`, `slurm-sim/docker-compose.slurm.yml` และ `slurm-sim/submit_mock_train.sbatch`
5. `docs/adr-005-training-scheduling-kueue-dra-slurm.md`
6. `verify_m7.sh`

### 9.2 เกณฑ์ผ่าน (Pass Criteria Checklist)
- [ ] รัน `VERIFY_MODE=static bash labs/m7-cluster-training/verify_m7.sh` ผ่าน 100%
- [ ] รัน `python3 scripts/make verify-static` ผ่าน 100%
- [ ] เข้าใจความแตกต่างของ Slurm vs Kueue และ Device Plugin Time-Slicing vs Kubernetes DRA พร้อมคำนวณ Goodput / Young-Daly Checkpoint ได้

### 9.3 แหล่งเรียนรู้อ้างอิงประจำบทที่ 7 (Curated Verified Resources)
1. **Kubernetes Kueue Official Documentation** — https://kueue.sigs.k8s.io/docs/
2. **Kubernetes Dynamic Resource Allocation (DRA) Docs** — https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/
3. **Stanford CS336: Language Modeling from Scratch & Systems** — https://github.com/stanford-cs336
4. **Slurm Docker Cluster (`giovtorres/slurm-docker-cluster`)** — https://github.com/giovtorres/slurm-docker-cluster

### Paired Free External Labs & Unseen Drills
- ฝึกแนวคิด **Multi-Tenant Queueing, Cohort Borrowing & Preemption** จากเอกสารทางการของ [Kubernetes Kueue Docs](https://kueue.sigs.k8s.io/docs/) คู่กับ `labs/m7-cluster-training/kueue/`
- ฝึกเขียน **CEL Device Selectors & ResourceClaimTemplate** ตามสเปกใน [Kubernetes DRA Docs](https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/) เปรียบเทียบกับ `labs/m2-k8s-gpu/gpu-time-slicing-config.yaml`
- ฝึกปฏิบัติการ **HPC Job Scheduling & Node Drain Drills** บนชุดจำลอง [slurm-docker-cluster](https://github.com/giovtorres/slurm-docker-cluster) ผ่าน `labs/m7-cluster-training/slurm-sim/`
- ศึกษา **Distributed Training Systems, Scaling & Hardware Bottlenecks** เพิ่มเติมฟรีจาก [Stanford CS336](https://github.com/stanford-cs336)

---

# ภาคผนวก (Appendices)

## ภาคผนวก ก: รวมแหล่งเรียนรู้อ้างอิงฉบับสมบูรณ์ครบทุก Module (Consolidated Curated Verified Resources: M0–M7)

ตารางและรายการด้านล่างรวบรวมเอกสารทางการ (Official Documentation), งานวิจัยต้นฉบับ (Whitepapers), และสเปกมาตรฐานที่ใช้จริงในทุกบทตั้งแต่ Module 0 ถึง Module 7 เพื่อให้ใช้อ้างอิงและทบทวนเชิงลึกหลังเรียนจบ:

### Module 0: สภาพแวดล้อมวิศวกรรม, 16GB RAM Strategy & มาตรฐานกลาง (`chapters/00`)
1. **Astral `uv` Installer & Docker Integration Docs**  
   - URL / Reference: [https://astral.sh/uv/install.sh](https://astral.sh/uv/install.sh) และ [https://docs.astral.sh/uv/guides/integration/docker/](https://docs.astral.sh/uv/guides/integration/docker/)  
   - ส่วนที่ควรอ่าน: Installation & multi-stage Python dependency caching (~1 ชั่วโมง | ฟรี)
2. **Docker Engine & Official Multi-Stage Docs**  
   - URL / Reference: [https://get.docker.com](https://get.docker.com) และ [https://docs.docker.com/build/building/multi-stage/](https://docs.docker.com/build/building/multi-stage/)  
   - ส่วนที่ควรอ่าน: Docker Engine setup, non-root runtime, read-only rootfs (~1.5 ชั่วโมง | ฟรี)
3. **Kubernetes Toolchain (`kubectl`, `kind`, `helm`)**  
   - URL / Reference: [https://kubernetes.io/docs/home/](https://kubernetes.io/docs/home/) และ [https://kind.sigs.k8s.io/docs/](https://kind.sigs.k8s.io/docs/) และ [https://helm.sh/docs/](https://helm.sh/docs/)  
   - ส่วนที่ควรอ่าน: Local 16GB Kind cluster configuration with shared `HF_HOME` extraMounts (~2 ชั่วโมง | ฟรี)
4. **OpenTofu & Trivy Security Scanner**  
   - URL / Reference: [https://opentofu.org/docs/](https://opentofu.org/docs/) และ [https://trivy.dev/docs/](https://trivy.dev/docs/)  
   - ส่วนที่ควรอ่าน: Declarative IaC installation and container vulnerability scanning (~1.5 ชั่วโมง | ฟรี)
5. **Handbook Canonical Naming & Guardrails SSOT**  
   - URL / Reference: [`../SPEC_AND_STYLE_GUIDE.md`](../SPEC_AND_STYLE_GUIDE.md)  
   - ส่วนที่ควรอ่าน: Canonical ports, model IDs, `HF_HOME=/cache/huggingface`, V1 metrics (~30 นาที | Local)
6. **Portability Guide & Optional AWS Cloud Track (`g6.xlarge` Spot L4)**  
   - URL / Reference: [`../PORTABILITY_AND_QUICKSTART.md`](../PORTABILITY_AND_QUICKSTART.md) และ [`../labs/optional-cloud-aws/README.md`](../labs/optional-cloud-aws/README.md)  
   - ส่วนที่ควรอ่าน: DevContainer/Compose setup, Offline Reading, AWS S3/ECR/Budgets & Dead-Man's Switch (~1.5 ชั่วโมง | ฟรี / \$10–\$30 AWS)
7. **2025–2026 Core Books (*AI Systems Performance Engineering*, *AI Engineering*, *Ultra-Scale Playbook*, *How to Scale Your Model*)**  
   - URL / Reference: [https://huggingface.co/spaces/nanotron/ultrascale-playbook](https://huggingface.co/spaces/nanotron/ultrascale-playbook) และ [https://jax-ml.github.io/scaling-book/](https://jax-ml.github.io/scaling-book/)  
   - ส่วนที่ควรอ่าน: Roofline math, Disaggregated PD, Tensor/Pipeline Parallelism & Eval Gates (เสริมเชิงลึก)

### Module 1: Production Containers, Bounded Concurrency, CI/CD & IaC (`chapters/01`)
1. **[แหล่งหลัก 1.1]** **Astral `uv` Docker Integration Guide & Docker Official Multi-Stage Docs**
   - URL: https://docs.astral.sh/uv/guides/integration/docker/ และ https://docs.docker.com/build/building/multi-stage/
   - ส่วนที่ควรอ่าน: *Installing uv in Docker*, *Caching dependencies with bytecode compilation*, *Non-root user setup* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 1.2]** **OpenTofu Official Documentation (Core Workflow & Modules)**
   - URL: https://opentofu.org/docs/
   - ส่วนที่ควรอ่าน: *CLI Workflow (`init`, `validate`, `plan`, `apply`, `destroy`)* และ *Input Variables with Validation* (ใช้เวลาอ่าน ~2.5 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **Trivy Official Docs & GitHub Actions Documentation**
   - URL: https://trivy.dev/docs/ และ https://docs.github.com/en/actions
   - ส่วนที่ควรอ่าน: *Trivy Container Image & Misconfiguration Scanning* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ]** **AI Systems Performance Engineering** *(Chris Fregly, O'Reilly 2025 — บท OS/Docker/GPU Environment Tuning)* และ **Production Kubernetes** *(Josh Rosso et al., O'Reilly — บท Container Security & Resource Management)*

### Module 2: Kubernetes GPU Orchestration, VRAM Sizing & Time-Slicing (`chapters/02`)
1. **[แหล่งหลัก]** **NVIDIA GPU Operator Official Documentation**
   - URL: https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html
   - ส่วนที่ควรอ่าน: *Time-Slicing GPUs in Kubernetes*, *GPU Operator with MIG*, และ *GPU Telemetry* (ใช้เวลาอ่าน ~3.5 ชั่วโมง | ฟรี)
2. **[แหล่งเสริม 1]** **Kubernetes Official Documentation (Probes, Scheduling & GPUs)**
   - URL: https://kubernetes.io/docs/home/
   - ส่วนที่ควรอ่าน: *Configure Liveness, Readiness and Startup Probes*, *Taints and Tolerations*, *Pod Priority and Preemption* (ใช้เวลาอ่าน ~3 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม 2]** **Helm Docs, Kubernetes `kind` Docs, Kubernetes DRA Docs & Run:ai `fake-gpu-operator`**
   - URL: https://helm.sh/docs/ , https://kind.sigs.k8s.io/docs/ , https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/ และ https://github.com/run-ai/fake-gpu-operator (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ]** **Production Kubernetes** *(Josh Rosso et al., O'Reilly)* และ **The Ultra-Scale Playbook** *(Hugging Face, 2025 — บท GPU Memory & Compute Math)*

### Module 3: `vLLM` V1 Internals, Prefix Caching, Quantization & FinOps (`chapters/03`)
1. **[แหล่งหลัก 3.1]** **`vLLM` Official Documentation — V1 Engine Architecture & Performance Tuning**
   - URL: https://docs.vllm.ai/en/latest/design/v1/ และ https://docs.vllm.ai/en/latest/configuration/optimization.html
   - ส่วนที่ควรอ่าน: *Automatic Prefix Caching*, *Chunked Prefill*, *Optimization & Tuning* (ใช้เวลาอ่าน ~3 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 3.2]** **PagedAttention Paper (SOSP '23) — Efficient Memory Management for Large Language Model Serving**
   - URL: https://arxiv.org/abs/2309.06180
   - ส่วนที่ควรอ่าน: *Section 3 Memory Waste & Section 4 PagedAttention* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **Anyscale / vLLM Blog — Prefix Caching & Chunked Prefill Tuning**
   - URL: https://docs.vllm.ai/en/latest/features/automatic_prefix_caching.html
   - ส่วนที่ควรอ่าน: *How APC Works & Metrics (`prefix_cache_hits_total`)* (ใช้เวลาอ่าน ~1 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ 2025–2026]** **AI Systems Performance Engineering** *(Chris Fregly, O'Reilly 2025)*, **AI Engineering** *(Chip Huyen, O'Reilly 2025 — Eval Gates & Latency/Cost)*, และ **How to Scale Your Model** *(Google DeepMind, 2025 — Roofline & Parallelism Math)*

### Module 4: `LiteLLM` AI Gateway, K8s `InferencePool`/`EPP` & PDPA Guardrails (`chapters/04`)
1. **[แหล่งหลัก 4.1]** **LiteLLM Proxy Official Documentation (Routing, Fallbacks, Virtual Keys & Custom Guardrails)**
   - URL: https://docs.litellm.ai/docs/proxy/quick_start และ https://docs.litellm.ai/docs/proxy/custom_guardrails
   - ส่วนที่ควรอ่าน: *Load Balancing & Fallback Routing*, *Pre-call Guardrail Hooks*, *Redis Caching* (ใช้เวลาอ่าน ~3 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 4.2]** **Kubernetes Gateway API Inference Extension (`InferencePool` v1 & `Endpoint Picker`)**
   - URL: https://gateway-api-inference-extension.sigs.k8s.io/
   - ส่วนที่ควรอ่าน: *Overview*, *Architecture (EPP)*, *InferencePool v1 CRD* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **OWASP Top 10 for Large Language Model Applications (2025) & CNCF `llm-d`**
   - URL: https://genai.owasp.org/llm-top-10/ และ https://llm-d.ai/
   - ส่วนที่ควรอ่าน: *LLM02:2025 Sensitive Information Disclosure*, *LLM10:2025 Unbounded Consumption* และ `InferenceObjective` Routing (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ]** **Production Kubernetes** *(O'Reilly — NetworkPolicies & Ingress Security)* และ **AI Engineering** *(Chip Huyen, O'Reilly 2025 — Guardrails & Gateway Routing)*

### Module 5: NVIDIA DCGM Telemetry, Prometheus, KEDA & SRE Drills (`chapters/05`)
1. **[แหล่งหลัก 5.1]** **KEDA Prometheus Scaler Documentation & NVIDIA DCGM Exporter Metrics Guide**
   - URL: https://keda.sh/docs/latest/scalers/prometheus/ และ https://docs.nvidia.com/datacenter/dcgm/latest/gpu-telemetry/dcgm-exporter.html
   - ส่วนที่ควรอ่าน: *Prometheus Scaler (`metricType: Value` vs `AverageValue`)*, *Profiling Metrics (`SM_ACTIVE`, `DRAM_ACTIVE`)* (ใช้เวลาอ่าน ~2.5 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 5.2]** **Google SRE Workbook — Alerting on SLOs (Multi-Window Burn-Rate Alerts)**
   - URL: https://sre.google/workbook/alerting-on-slos/
   - ส่วนที่ควรอ่าน: *Multiwindow, Multi-Burn-Rate Alerts (`14.4x` for `5m` and `1h`)* (ใช้เวลาอ่าน ~1.5 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **OpenTelemetry Semantic Conventions for Generative AI**
   - URL: https://opentelemetry.io/docs/specs/semconv/gen-ai/
   - ส่วนที่ควรอ่าน: *GenAI Spans & Metrics Attributes* (ใช้เวลาอ่าน ~1 ชั่วโมง | ฟรี)
4. **[หนังสืออ้างอิงแนะนำ]** **The Site Reliability Workbook** *(Google, Free Online — Chapter 5 Alerting on SLOs & Postmortem Culture)* และ **AI Systems Performance Engineering** *(Chris Fregly, O'Reilly 2025 — DCGM & Kernel Profiling)*

### Module 6: Capstone — `Project SiamShield AI` (`chapters/06`)
1. **[แหล่งหลัก 6.1]** **Kubernetes Multi-Tenancy & PriorityClass / Pod Disruption Budgets**
   - URL: https://kubernetes.io/docs/concepts/scheduling-eviction/pod-priority-preemption/
   - ส่วนที่ควรอ่าน: *PriorityClass & Non-preempting Priority* (ใช้เวลาอ่าน ~1.5 ชั่วโมง | ฟรี)
2. **[แหล่งหลัก 6.2]** **Well-Architected Generative AI Inference Patterns (Architecture & FinOps)**
   - URL: https://docs.vllm.ai/en/latest/deployment/k8s.html และ https://gateway-api-inference-extension.sigs.k8s.io/
   - ส่วนที่ควรอ่าน: *Production Kubernetes Deployment* & *Criticality-Aware Load Shedding* (ใช้เวลาอ่าน ~2 ชั่วโมง | ฟรี)
3. **[แหล่งเสริม]** **Google SRE Book — Postmortem Culture & Practical Incident Response**
   - URL: https://sre.google/sre-book/postmortem-culture/
   - ส่วนที่ควรอ่าน: *Blameless Postmortem Standards* (ใช้เวลาอ่าน ~1 ชั่วโมง | ฟรี)

### Module 7: AI Cluster Scheduling — Kueue, DRA & Slurm (`chapters/07`)
1. **Kubernetes Kueue Official Documentation** — https://kueue.sigs.k8s.io/docs/
2. **Kubernetes Dynamic Resource Allocation (DRA) Docs** — https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/
3. **Stanford CS336: Language Modeling from Scratch & Systems** — https://github.com/stanford-cs336
4. **Slurm Docker Cluster (`giovtorres/slurm-docker-cluster`)** — https://github.com/giovtorres/slurm-docker-cluster

---

## ภาคผนวก ข: ตารางตรวจสอบเกณฑ์ผ่าน 5 Definitions of Done (5 DoDs Traceability & Verification Matrix)

ผู้เรียนระดับ **Mid-Level Ready** ต้องสร้างผลงานครบทั้ง **5 Portfolio DoDs**, ทำคะแนนประเมิน Capstone ไม่ต่ำกว่า **85 / 100 คะแนน**, และไม่ติดเงื่อนไขตกอัตโนมัติ (Mandatory Auto-Fail):

| รหัส DoD | สมรรถนะหลัก (Core Competency) | ไฟล์ผลงานส่งมอบ (Canonical Artifact Paths) | เกณฑ์ตรวจสอบเชิงประจักษ์ (Auditable Criteria) | น้ำหนักคะแนน |
| :---: | :--- | :--- | :--- | :---: |
| **DoD #1** | Architecture Design Document & VRAM/FinOps Math | [`labs/m6-capstone-siamshield/docs/design-doc.md`](../labs/m6-capstone-siamshield/docs/design-doc.md)<br>[`labs/m1-foundations/docs/adr-001...`](../labs/m1-foundations/docs/adr-001-container-and-model-cache-strategy.md), [`adr-002`](../labs/m2-k8s-gpu/docs/adr-002-gpu-sharing-and-scheduling.md), [`adr-003`](../labs/m4-gateway/docs/adr-003-ai-gateway-and-inference-routing.md), [`adr-004`](../labs/m5-observability-sre/docs/adr-004-observability-and-keda-autoscaling.md) | คำนวณ GQA KV-Cache (`258,773 tokens` ในหน่วย Pure Binary `GiB` บน L4 `22.50 GiB` usable), Break-even (`27.1%` บน 1× L4 / `54.3%` บน 2× L4 HA), และมี Trade-off Matrix $\ge 2$ ทางเลือกครบ 3 การตัดสินใจหลัก | 20 คะแนน |
| **DoD #2** | Reproducible IaC, K8s Helm, Gateway & Two-Tier Stack | [`labs/m6-capstone-siamshield/Makefile`](../labs/m6-capstone-siamshield/Makefile)<br>[`labs/m6-capstone-siamshield/k8s/siamshield-platform.yaml`](../labs/m6-capstone-siamshield/k8s/siamshield-platform.yaml)<br>[`labs/m6-capstone-siamshield/k8s/siamshield-mock-backends.yaml`](../labs/m6-capstone-siamshield/k8s/siamshield-mock-backends.yaml)<br>[`labs/m6-capstone-siamshield/src/siamshield_simulator.py`](../labs/m6-capstone-siamshield/src/siamshield_simulator.py) | Non-root (`UID 10001`), `readOnlyRootFilesystem: true`, `HF_HOME=/cache/huggingface` PVC, `terminationGracePeriodSeconds: 60`, Layer-1 PDPA Pre-Filter `<THAI_ID_REDACTED>` (Defense-in-Depth), แยกโควตา Two-Tier (`HTTP 429` บน `tier-batch`) | 25 คะแนน |
| **DoD #3** | Measurable Latency & Throughput Optimization Report | [`labs/m6-capstone-siamshield/reports/capstone-optimization-report.md`](../labs/m6-capstone-siamshield/reports/capstone-optimization-report.md)<br>[`labs/m3-vllm/optimization-report-template.md`](../labs/m3-vllm/optimization-report-template.md) | แสดง Before vs After (`AWQ 4-bit` + APC + Chunked Prefill + EPP): `tier-realtime` TTFT p95 `< 800 ms`, ITL p95 `< 30 ms`, KV-Cache pool `4.41×` (`13.82 GiB` / `258,773 tokens`) พร้อมอธิบายกลไกฮาร์ดแวร์ | 20 คะแนน |
| **DoD #4** | SRE Observability, KEDA Autoscaling, Runbook & Blameless Postmortem | [`labs/m6-capstone-siamshield/docs/runbooks/capstone-runbook.md`](../labs/m6-capstone-siamshield/docs/runbooks/capstone-runbook.md)<br>[`labs/m6-capstone-siamshield/docs/postmortems/capstone-postmortem.md`](../labs/m6-capstone-siamshield/docs/postmortems/capstone-postmortem.md)<br>[`labs/m5-observability-sre/grafana-dashboard-vllm-v1.json`](../labs/m5-observability-sre/grafana-dashboard-vllm-v1.json) | ใช้ Canonical `vLLM` V1 Metrics (`prefix_cache_hits_total`, `kv_cache_usage_perc`, `num_requests_waiting`), Dual-Trigger KEDA (`AverageValue` + `Value`, `stabilizationWindowSeconds: 300`), 4-Step Runbook และ 5 Whys Postmortem | 20 คะแนน |
| **DoD #5** | Mid-Level Architecture Defense & Interview Readiness | [`labs/m6-capstone-siamshield/docs/interview-defense-guide.md`](../labs/m6-capstone-siamshield/docs/interview-defense-guide.md)<br>[`docs/system-design-playbooks.md`](../docs/system-design-playbooks.md)<br>คำถาม-เฉลย 34 ข้อในบทที่ 1–7 | ตอบคำถามเชิงสถาปัตยกรรม การคำนวณคอขวด (`Prefill` Compute vs `Decode` Memory Bandwidth), FinOps Break-even (`27.1%` / `54.3%` HA) และการกู้คืนระบบได้อย่างมีเหตุผลเชิงวิศวกรรม | 15 คะแนน |
| **รวมทั้งหมด** | **End-to-End AI Platform Readiness** | **ครบทั้ง 7 Labs (`labs/m1`–`labs/m7`)** | **รันชุดสคริปต์ตรวจสอบอัตโนมัติครบทุก Module ผ่าน 100%** | **100 คะแนน** |

### ชุดคำสั่งตรวจสอบอัตโนมัติครบทั้งเล่ม (Complete Verification Suite Commands)

```bash
# 0. ตรวจสอบเครื่องมือและหน่วยความจำบนเครื่อง Local 16GB RAM
bash scripts/check-env.sh

# 1. Milestone Gate 1 (Weeks 1-4): Foundations + Kubernetes GPU Orchestration
bash labs/m1-foundations/verify_m1.sh
bash labs/m2-k8s-gpu/verify_m2.sh

# 2. Milestone Gate 2 (Weeks 5-8): vLLM V1 Serving + LiteLLM/EPP AI Gateway
bash labs/m3-vllm/verify_m3.sh
bash labs/m4-gateway/verify_m4.sh

# 3. Milestone Gate 3 (Weeks 9-12): Observability/KEDA SRE + Project SiamShield AI Capstone
bash labs/m5-observability-sre/verify_m5.sh
bash labs/m6-capstone-siamshield/verify_capstone.sh

# 4. Module 7 (Weeks 19-21 Track): AI Cluster Scheduling — Kueue, DRA & Slurm
bash labs/m7-cluster-training/verify_m7.sh
```

### เงื่อนไขตกอัตโนมัติที่ต้องเฝ้าระวังเป็นพิเศษ (Mandatory Auto-Fail Checklist)
- [ ] **PDPA Layer-1 Pre-Filter Check:** ห้ามมีเลขบัตรประชาชนไทย 13 หลัก หรือเบอร์โทรศัพท์หลุดรอดจาก Layer-1 Pre-Filter โดยไม่ถูกแปลงเป็น `<THAI_ID_REDACTED>` และ `<THAI_PHONE_REDACTED>` (และต้องออกแบบ Defense-in-Depth เสริมด้วย NER + Output/SSE Guardrail ใน Production)
- [ ] **Model Cache Volume Check:** ทุก Deployment ของโมเดลใน M2, M3, M5, M6 ต้องผูก `HF_HOME=/cache/huggingface` เข้ากับ `hf-model-cache-pvc`
- [ ] **Canonical `vLLM` V1 Metrics Check:** ห้ามใช้ชื่อ Metric เก่าของ V0 (`vllm:gpu_cache_usage_perc`) หรือทำ KEDA Autoscale จาก CPU/Memory เพียงอย่างเดียว

---

## ภาคผนวก ค: แผนการเรียนรู้แบบผสมผสาน 24 สัปดาห์ (24-Week Hybrid Pathway)

> **ภาคผนวก ค — 24-Week Hybrid Pathway** ([`PATHWAY_24_WEEKS.md`](../PATHWAY_24_WEEKS.md))

# 24-Week Hybrid Pathway: AI Infrastructure & Platform Engineering

> **เส้นทางฝึกปฏิบัติ 24 สัปดาห์ (8 บล็อก × 3 สัปดาห์ | 12–15 ชม./สัปดาห์ = 288–360 ชม.)**  
> ผสานเนื้อหาและแล็บมาตรฐานใน `ai-infra-handbook` (Core 12-Week Competency Roadmap) เข้ากับ **Free External Simulators & Unseen Incident Drills** จากแหล่งทางการ เพื่อปั้นทักษะจากพื้นฐานสู่ระดับ **Mid-Level-Capable AI Platform / AI Infrastructure Engineer** โดยใช้เส้นทาง **`No-GPU Local Path ($0 — 16GB RAM Safe)`** เป็นหลัก (85–90% ของเวลาเรียน) และเสริม Cloud L4 GPU เฉพาะช่วง Benchmark  
> **Portfolio & Interview Prep:** [`README.en.md`](../README.en.md) | [`docs/system-design-playbooks.md`](../docs/system-design-playbooks.md)

---

## 1. มาตรฐานกลางและสภาพแวดล้อมที่ใช้ร่วมกัน (Canonical Environment & SSOT)

ทุกบล็อกในเส้นทาง 24 สัปดาห์ยึดตัวแปรกลางจาก [`SPEC_AND_STYLE_GUIDE.md`](../SPEC_AND_STYLE_GUIDE.md) และ [`Makefile`](../Makefile) ตรงกัน 100%:
- **Cluster & Namespaces:** `ai-platform-local` (`kind`) | `ai-platform`, `monitoring`, `gpu-operator`, `keda`
- **Model Cache & Security:** `HF_HOME=/cache/huggingface`, `VLLM_CACHE_ROOT=/tmp/vllm-cache`, `runAsUser: 10001`, `readOnlyRootFilesystem: true` (ห้ามใช้ `/root/.cache/huggingface` หรือ image tag `:latest`)
- **Execution Paths:**
  - `No-GPU Local Path ($0 — 16GB RAM Safe)`: `kind` + `fake-gpu-operator` + `Qwen/Qwen2.5-0.5B-Instruct` (CPU 1 Pod) หรือ `mock-vllm-server:1.0.0` (`<80MB RAM/Pod`) สำหรับ Multi-Replica / Gateway / KEDA
  - `Local CUDA Path / Cloud L4 GPU Path`: `Qwen/Qwen2.5-3B-Instruct-AWQ` (RTX 4050 6GB) หรือ `Qwen/Qwen2.5-7B-Instruct` / `AWQ` / `FP8` (NVIDIA L4 24GB)

---

## 2. รูทีนการเรียนรายสัปดาห์ (12–15 ชม./สัปดาห์)

| ช่วงเวลา / กิจกรรม | สัดส่วนเวลา | กิจกรรมหลัก | เป้าหมายเชิงผลลัพธ์ |
| :--- | :---: | :--- | :--- |
| **1. Theory & Engineering Math** | 3–4 ชม. | อ่านบทเรียนใน `chapters/00–07` + ทบทวนสมการ VRAM, Little's Law, Roofline, PromQL | เข้าใจ **"Why"** และคำนวณ Sizing ด้วยมือได้ |
| **2. Repo Hands-On Labs** | 5–6 ชม. | ลงมือทำโค้ดและ Manifests ใน `labs/m1`–`labs/m7` + รัน `Static` / `Cluster` verification | สร้างชิ้นงานจริงใน Git Portfolio |
| **3. External Unseen Drills** | 2–3 ชม. | ฝึกโจทย์นอกบทเรียนบน Simulator ฟรี (iximiuz, SadServers, Killercoda, MIT EfficientML, NVIDIA Blueprints) | แก้ปัญหาหน้างานที่ไม่เคยเห็นมาก่อน (Unseen Scenarios) |
| **4. Docs, ADR & Verification** | 2 ชม. | เขียน ADR / Runbook / Postmortem / Optimization Report และรัน `python3 scripts/make verify-static` | ปิดสัปดาห์ด้วยหลักฐานที่ตรวจสอบได้ (Verifiable Artifacts) |

---

## 3. ตารางแผนการเรียนรู้ 24 สัปดาห์ (8 บล็อก)

| บล็อก | สัปดาห์ | บทเรียนและแล็บใน Repo | จุดเน้นหลัก (Core Competency) | Paired Free External Labs (Allowlist) | Gate / เป้าหมายปลายบล็อก |
| :---: | :---: | :--- | :--- | :--- | :--- |
| **Block 1** | **W1–W3** | [`chapters/00`](../chapters/00-onboarding-and-setup.md), [`chapters/00b`](../chapters/00b-core-fundamentals.md), [`chapters/01`](../chapters/01-foundations-containers-iac.md)<br>[`labs/m0-fundamentals/`](../labs/m0-fundamentals/), [`labs/m1-foundations/`](../labs/m1-foundations/) | Pre-Flight Core Fundamentals (PID 1/OOM, SSE, K8s QoS/RBAC, KV-Cache/Precision, Drift) + Multi-stage Docker (`uv`, Non-root `10001`), Bounded Queue (`429`), OpenTofu & Trivy CI | • [iximiuz Labs](https://labs.iximiuz.com/) (Containers & Linux Networking)<br>• [SadServers](https://sadservers.com/) (Easy 8–10 scenarios)<br>• [Linux Foundation](https://training.linuxfoundation.org/) (ค้นหา LFS101) | `verify_m0.sh` + `verify_m1.sh` ผ่าน + ADR-001 |
| **Block 2** | **W4–W6** | [`chapters/02`](../chapters/02-kubernetes-gpu-orchestration.md)<br>[`labs/m2-k8s-gpu/`](../labs/m2-k8s-gpu/) | K8s Probes (`startup`/`readiness`/`liveness`), `preStop`, Helm Chart, `vram_calculator.py` (GQA), Time-Slicing (`--enforce-eager`) vs MIG, `fake-gpu-operator` | • [Linux Foundation LFS158](https://training.linuxfoundation.org/training/introduction-to-kubernetes/)<br>• [Killercoda](https://killercoda.com/) (CKA & CKNE scenarios)<br>• [Kubernetes the Hard Way](https://github.com/kelseyhightower/kubernetes-the-hard-way)<br>• [SadServers](https://sadservers.com/) (Medium 5 scenarios) | **Milestone Gate 1:** `verify_m1` + `verify_m2` ผ่าน 100% + ADR-002 |
| **Block 3** | **W7–W9** | [`chapters/03`](../chapters/03-vllm-serving-optimization.md)<br>[`labs/m3-vllm/`](../labs/m3-vllm/) | `vLLM` V1 (`v0.11.0`), PagedAttention, Unified Chunked Prefill, APC, Quantization (`AWQ`/`FP8`), Thai Eval Gate, Benchmark (TTFT/ITL/TPS) & Unit Economics | • [MIT 6.5940 EfficientML.ai (Course)](https://hanlab.mit.edu/course)<br>• [EfficientML.ai](https://efficientml.ai) (Quantization & LLM Deployment) | `verify_m3.sh` ผ่าน + Optimization Report (Before vs After) |
| **Block 4** | **W10–W12** | [`chapters/04`](../chapters/04-ai-gateway-governance.md)<br>[`labs/m4-gateway/`](../labs/m4-gateway/) | LiteLLM Proxy, Virtual Keys & TPM/RPM, Redis Cache, `num_retries: 0` + Fallback, PDPA 13-Digit Masking, Gateway API Inference Extension (`InferencePool` v1 / EPP) | • [Killercoda](https://killercoda.com/) (Gateway API & NetworkPolicies)<br>• [NVIDIA AI Blueprints (GitHub)](https://github.com/NVIDIA-AI-Blueprints)<br>• [NVIDIA Build Blueprints](https://build.nvidia.com/blueprints) | **Milestone Gate 2:** `verify_m4.sh` + `test_gateway_resilience.py` + ADR-003 |
| **Block 5** | **W13–W15** | [`chapters/05`](../chapters/05-observability-autoscaling-sre.md)<br>[`labs/m5-observability-sre/`](../labs/m5-observability-sre/) | Prometheus, Grafana (9 Panels), DCGM & `vLLM` V1 Metrics, Multi-Window Burn-Rate Alerts, KEDA `ScaledObject`, Chaos Drill, Runbook & Postmortem | • [Linux Foundation](https://training.linuxfoundation.org/) (ค้นหา LFS148 OpenTelemetry & LFS144 Istio)<br>• [Killercoda](https://killercoda.com/) (Prometheus & Alerting) | `verify_m5.sh` + ADR-004 + Runbook + Blameless Postmortem |
| **Block 6** | **W16–W18** | **GitOps & LLMOps Bridge**<br>*(ต่อยอดจาก M1–M5)* | Local IDP & GitOps Delivery, Production ML/LLM Pipelines, End-to-End Evaluation & Service Catalog Workflows | • [CNOE idpbuilder (GitHub)](https://github.com/cnoe-io/idpbuilder) & [Docs](https://cnoe.io/docs/idpbuilder)<br>• [Made With ML](https://madewithml.com/)<br>• [DataTalks.Club MLOps Zoomcamp](https://github.com/DataTalksClub/mlops-zoomcamp) & [LLM Zoomcamp](https://github.com/DataTalksClub/llm-zoomcamp)<br>• [Linux Foundation](https://training.linuxfoundation.org/) (ค้นหา LFS169 GitOps & LFS142 Backstage) | ทดลอง GitOps/IDP workflow และเชื่อมต่อ LLMOps Eval เข้ากับโมเดลใน M3–M4 |
| **Block 7** | **W19–W21** | [`chapters/07`](../chapters/07-cluster-training-kueue-dra-slurm.md)<br>[`labs/m7-cluster-training/`](../labs/m7-cluster-training/) | Batch Queueing บน K8s (`Kueue`), Dynamic Resource Allocation (`DRA`), Slurm Cluster Simulation & LLM Scaling Systems | • [Stanford CS336](https://github.com/stanford-cs336)<br>• [Kubernetes Kueue Docs](https://kueue.sigs.k8s.io/docs/)<br>• [Kubernetes DRA Docs](https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/)<br>• [slurm-docker-cluster](https://github.com/giovtorres/slurm-docker-cluster) | `verify_m7.sh` ผ่าน + [`ADR-005`](../labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md) + Batch GPU Scheduling & DRA |
| **Block 8** | **W22–W24** | [`chapters/06`](../chapters/06-capstone-siamshield-ai.md)<br>[`labs/m6-capstone-siamshield/`](../labs/m6-capstone-siamshield/) | Capstone `Project SiamShield AI`: Two-Tier (`tier-realtime` vs `tier-batch`), Design Doc, Two-Tier Optimization, Chaos Defense & 34 Interview Questions (Ch1–7) | • ทบทวน Unseen Drills บน [Killercoda](https://killercoda.com/) & [SadServers](https://sadservers.com/)<br>• ปิดงาน Portfolio ครบ 5 DoDs | **Milestone Gate 3:** `verify_capstone.sh --target workspace` ได้ **100/100** |

---

## 4. เช็กลิสต์ติดตามผลรายบล็อก (Static Pass vs Cluster + Workspace Pass)

> **วิธีใช้:** ทำเครื่องหมาย `- [x]` เมื่อผ่านเกณฑ์ในแต่ละโหมด  
> - **Static Pass:** รันบนเครื่องทุกสเปกได้ทันที (ไม่ต้องมี Docker/Kind/GPU) เพื่อตรวจโค้ด, YAML/Helm/HCL, Unit Tests และ Simulation  
> - **Cluster + Workspace Pass:** รันเมื่อมีเครื่องมือครบ (`docker`, `kind`, `kubectl`, `helm`, `tofu`, `trivy`, `promtool`) และกรอกเอกสารใน Workspace เสร็จสมบูรณ์ (ห้ามคัดลอก `examples/` มาส่ง)

### Block 1 (W1–W3): M0 Core Fundamentals, M1 Foundations & Linux Networking
- **Static Pass:**
  - [ ] รัน `python3 scripts/make check-env` และ `python3 scripts/make verify-structure` ผ่าน
  - [ ] รัน `VERIFY_MODE=static bash labs/m0-fundamentals/verify_m0.sh` และ `VERIFY_MODE=static bash labs/m1-foundations/verify_m1.sh` ผ่าน 100%
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m0-fundamentals/verify_m0.sh` และ `VERIFY_MODE=cluster bash labs/m1-foundations/verify_m1.sh` (`tofu` + `trivy` + container build & `kind` deploy) ผ่าน 100%
  - [ ] กรอก `labs/m1-foundations/docs/adr-001-container-and-model-cache-strategy.md` ครบถ้วน และฝึกจบ Easy scenarios (8–10 ด่าน) บน SadServers / iximiuz Labs

### Block 2 (W4–W6): M2 Kubernetes & GPU Orchestration (Milestone Gate 1)
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m2-k8s-gpu/verify_m2.sh` ผ่าน (รวม `test_vram_calculator.py`)
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m2-k8s-gpu/verify_m2.sh` (`helm lint/template` + deploy บน `ai-platform-local`) ผ่าน 100%
  - [ ] กรอก `labs/m2-k8s-gpu/docs/adr-002-gpu-sharing-and-scheduling.md` และฝึก CKA/CKNE + SadServers Medium (5 ด่าน)

### Block 3 (W7–W9): M3 vLLM V1 Serving & Optimization
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m3-vllm/verify_m3.sh --target examples` และ `bash labs/m3-vllm/run_benchmark_suite.sh --simulate` ผ่าน
- **Cluster + Workspace Pass:**
  - [ ] รัน Benchmark จริง (`--local-cpu`, `--local-rtx4050`, หรือ Cloud L4) + `eval_thai_quality.py`
  - [ ] กรอก `labs/m3-vllm/optimization-report-template.md` เองจน `bash labs/m3-vllm/verify_m3.sh --target workspace` ผ่าน 100%

### Block 4 (W10–W12): M4 Enterprise AI Gateway & Governance (Milestone Gate 2)
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m4-gateway/verify_m4.sh` ผ่าน 100% (14 Core docs + PDPA masking + `test_gateway_resilience.py`)
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m4-gateway/verify_m4.sh` (Deploy `litellm-gateway-svc`, `mock-vllm-server`, `redis-svc`, `postgres-svc` บน `ai-platform`) ผ่าน 100%
  - [ ] กรอก `labs/m4-gateway/docs/adr-003-ai-gateway-and-inference-routing.md` และซ้อม Gateway API / NetworkPolicies บน Killercoda

### Block 5 (W13–W15): M5 AI Observability, KEDA & SRE
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m5-observability-sre/verify_m5.sh` ผ่าน 100% (Grafana 9 panels + Multi-window Burn-Rate + KEDA + Chaos sim)
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m5-observability-sre/verify_m5.sh` (`promtool check rules` + KEDA/ServiceMonitor validation) ผ่าน 100%
  - [ ] ทบทวน/ปรับแต่ง Runbook, Postmortem และ `adr-004` พร้อมซ้อม Prometheus & Alerting บน Killercoda

### Block 6 (W16–W18): GitOps & LLMOps Bridge
- **Static Pass:**
  - [ ] รัน `python3 scripts/make verify-static` ยืนยันว่าโครงสร้าง Repo และโมดูล M1–M5 ยังผ่าน 100% หลังทดลองแนวคิด GitOps/LLMOps
- **Cluster + Workspace Pass:**
  - [ ] ทดลอง Local IDP ด้วย CNOE `idpbuilder` และฝึก Pipeline/Eval จาก Made With ML & DataTalks.Club MLOps/LLM Zoomcamp

### Block 7 (W19–W21): M7 AI Cluster Scheduling & Training ([`chapters/07`](../chapters/07-cluster-training-kueue-dra-slurm.md))
- **Static Pass:**
  - [ ] รัน `VERIFY_MODE=static bash labs/m7-cluster-training/verify_m7.sh` ผ่าน 100% (Kueue `ClusterQueue`/`LocalQueue`, DRA `DeviceClass`/`ResourceClaimTemplate`, Slurm-in-Docker configs)
- **Cluster + Workspace Pass:**
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m7-cluster-training/verify_m7.sh` และทดลองจำลอง Slurm Cluster (`slurm-sim/`) หรือ Queueing & DRA concepts บนคลัสเตอร์ทดสอบ
  - [ ] ทบทวน/กรอก [`labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md`](../labs/m7-cluster-training/docs/adr-005-training-scheduling-kueue-dra-slurm.md) เปรียบเทียบ Online Serving (`vLLM` + `KEDA`) กับ Batch Queueing (`Kueue` + `DRA` + `Slurm`)

### Block 8 (W22–W24): M6 Capstone — Project SiamShield AI (Milestone Gate 3)
- **Static Pass:**
  - [ ] รัน `python3 scripts/make verify-static` ผ่าน 100% (`verify_capstone.sh --target examples` ได้ 100/100)
- **Cluster + Workspace Pass:**
  - [ ] กรอกเอกสาร Workspace ครบ 5 ไฟล์ (`design-doc.md`, `capstone-optimization-report.md`, `capstone-runbook.md`, `capstone-postmortem.md`, `interview-defense-guide.md`) โดยไม่เหลือ `<TODO>`
  - [ ] รัน `VERIFY_MODE=cluster bash labs/m6-capstone-siamshield/verify_capstone.sh --target workspace` ได้คะแนน **100 / 100** (และไม่ติด Auto-Fail ทั้ง 3 ข้อ)
  - [ ] ซ้อมรอบ Whiteboard System Design 45–60 นาที ด้วย [`docs/system-design-playbooks.md`](../docs/system-design-playbooks.md) และตรวจสอบหน้า Portfolio ภาษาอังกฤษ [`README.en.md`](../README.en.md) ก่อนยื่นสมัครงาน

---

## 5. แหล่งเรียนรู้และ Simulator ฟรีที่ผ่านการคัดกรอง (Verified URL Allowlist)

| หมวดหมู่ / บล็อก | แหล่งเรียนรู้ / Simulator | URL ทางการ | ใช้ฝึกทักษะอะไร |
| :--- | :--- | :--- | :--- |
| **M1 (Block 1)** | iximiuz Labs | https://labs.iximiuz.com/ | Containers & Linux Networking |
| **M1 (Block 1)** | SadServers (Easy) | https://sadservers.com/ | Linux Troubleshooting (Easy 8–10 scenarios) |
| **M1 (Block 1)** | Linux Foundation (LFS101) | https://training.linuxfoundation.org/ | ค้นหา `LFS101` — Introduction to Linux |
| **M2 (Block 2)** | Linux Foundation LFS158 | https://training.linuxfoundation.org/training/introduction-to-kubernetes/ | Introduction to Kubernetes |
| **M2 (Block 2)** | Killercoda | https://killercoda.com/ | CKA & CKNE scenarios |
| **M2 (Block 2)** | Kubernetes the Hard Way | https://github.com/kelseyhightower/kubernetes-the-hard-way | K8s Control Plane & Networking Internals |
| **M2 (Block 2)** | SadServers (Medium) | https://sadservers.com/ | Linux/Service Incident Drills (Medium 5 scenarios) |
| **M3 (Block 3)** | MIT 6.5940 EfficientML.ai | https://hanlab.mit.edu/course และ https://efficientml.ai | Quantization & LLM Deployment |
| **M4 (Block 4)** | Killercoda | https://killercoda.com/ | Gateway API & NetworkPolicies |
| **M4 (Block 4)** | NVIDIA AI Blueprints | https://github.com/NVIDIA-AI-Blueprints และ https://build.nvidia.com/blueprints | Enterprise AI Reference Architectures |
| **M5 (Block 5)** | Linux Foundation (LFS148 / LFS144) | https://training.linuxfoundation.org/ | ค้นหา `LFS148` OpenTelemetry & `LFS144` Istio |
| **M5 (Block 5)** | Killercoda | https://killercoda.com/ | Prometheus & Alerting |
| **Bridge (Block 6)** | CNOE idpbuilder | https://github.com/cnoe-io/idpbuilder และ https://cnoe.io/docs/idpbuilder | Local Internal Developer Platform (IDP) & GitOps |
| **Bridge (Block 6)** | Made With ML | https://madewithml.com/ | Production ML Systems & Engineering |
| **Bridge (Block 6)** | DataTalks.Club | https://github.com/DataTalksClub/mlops-zoomcamp และ https://github.com/DataTalksClub/llm-zoomcamp | MLOps & LLM Engineering Zoomcamps |
| **Bridge (Block 6)** | Linux Foundation (LFS169 / LFS142) | https://training.linuxfoundation.org/ | ค้นหา `LFS169` GitOps & `LFS142` Backstage |
| **M7 (Block 7)** | Stanford CS336 | https://github.com/stanford-cs336 | Language Modeling from Scratch & Systems |
| **M7 (Block 7)** | Kubernetes Kueue | https://kueue.sigs.k8s.io/docs/ | Job Queueing & Multi-Tenant Batch GPU |
| **M7 (Block 7)** | Kubernetes DRA | https://kubernetes.io/docs/concepts/scheduling-eviction/dynamic-resource-allocation/ | Dynamic Resource Allocation for GPUs |
| **M7 (Block 7)** | slurm-docker-cluster | https://github.com/giovtorres/slurm-docker-cluster | Local Slurm Cluster Simulation |

---

## ภาคผนวก ง: คู่มือออกแบบระบบระดับ High-Scale (System Design Playbooks)

> **ภาคผนวก ง — High-Scale AI Infrastructure System Design Playbooks** ([`docs/system-design-playbooks.md`](../docs/system-design-playbooks.md))

# High-Scale AI Infrastructure System Design Playbooks (45–60 Minute Whiteboard Guide)

> **Target Roles & Organizations:** Mid-to-Senior AI Platform / AI Infrastructure Engineer interviews at **Agoda, SCBX / SCB DataX, KBTG, Sertis, LINE MAN Wongnai, True Digital, KTB/TTB, Amity, Grab, Shopee**, and **Remote Cloud-Native AI Teams**.  
> **Companion Artifacts:** [`README.en.md`](../README.en.md) | [`PATHWAY_24_WEEKS.md`](../PATHWAY_24_WEEKS.md) | [`labs/m6-capstone-siamshield/examples/design-doc-sample.md`](../labs/m6-capstone-siamshield/examples/design-doc-sample.md)

---

## Part 0: 45-Minute Blank-Whiteboard Estimation Framework

When handed a blank whiteboard and a prompt such as *"Design a multi-region LLM serving platform for 5,000 QPS"* or *"Design a PDPA-compliant enterprise RAG & agent platform"*, structure your 45 minutes into **five disciplined phases**:

| Time Window | Phase | Concrete Deliverables on the Whiteboard |
| :---: | :--- | :--- |
| **0–5 min** | **1. Requirements & SLOs** | Clarify QPS (peak vs avg), input/output token distribution, `TTFT p95`, `ITL p95`, availability SLA (`99.9%`–`99.95%`), data residency / PDPA constraints, and cost ceiling (`$/1M tokens`). |
| **5–15 min** | **2. Back-of-the-Envelope Math** | Compute total tokens/sec, Prefill FLOPs vs Decode memory-bandwidth saturation, KV-Cache bytes/token, GPU count + `N+1` failover headroom, and break-even utilization. |
| **15–30 min** | **3. High-Level Architecture** | Draw Data Plane vs Control Plane: Edge/Anycast, AI Gateway (`LiteLLM` + `InferencePool` EPP), Exact/Semantic Cache, Serving Pool (`vLLM` V1), and Observability/Autoscaling (`DCGM` + `KEDA` / `Kueue`). |
| **30–40 min** | **4. Deep-Dive Bottlenecks & Failure Modes** | Address KV-Cache preemption thrashing, head-of-line blocking, retry storms (`num_retries: 0`), Spot preemption, NVIDIA XID errors, and cross-region failover. |
| **40–45 min** | **5. Trade-offs, FinOps & Observability** | Defend model compression (`AWQ`/`FP8`), Reserved + Spot + API spillover layering, and SLO multi-window burn-rate alerts. |

### Hardware & Capacity Cheat-Sheet (Memorize for Whiteboard Math)
| Accelerator / Interconnect | Memory & Bandwidth | Compute (FP8 / BF16) | Typical Whiteboard Role |
| :--- | :--- | :--- | :--- |
| **NVIDIA L4 (24GB)** | `24 GB GDDR6` / `300 GB/s` | `242 TFLOPS` FP8 / `121` BF16 | Cost-efficient 7B–8B AWQ/FP8 serving (`~$0.60–$0.85/hr`) |
| **NVIDIA H100 SXM (80GB)** | `80 GB HBM3` / `3.35 TB/s` | `1,979 TFLOPS` FP8 / `989` BF16 | High-QPS 70B–405B serving & distributed training |
| **NVLink (4th Gen, H100)** | `900 GB/s` bidirectional | Intra-node (`8× GPU`) | Tensor Parallelism (`TP=2..8`) AllReduce |
| **InfiniBand / RoCEv2 (400GbE)** | `50 GB/s` per NIC | Inter-node fabric | Pipeline Parallelism (`PP`), Disaggregated KV transfer, RDMA |

---

## Case 1: Multi-Region High-QPS LLM Gateway & Hybrid FinOps (5,000+ QPS)

### 1.1 Requirements & SLOs
- **Traffic Profile:** `5,000 QPS` peak (`3,500 QPS` `tier-realtime` chat/copilot + `1,500 QPS` `tier-batch` summarization).
- **Token Distribution:** Average `800` input tokens, `200` output tokens per request (total `1,000` tokens/req).
- **Latency & Availability SLOs:** `TTFT p95 < 800 ms`, `ITL p95 < 30 ms`, `99.95%` availability across 2 regions (`ap-southeast-1` + `ap-southeast-2`).
- **Compliance & Budget:** Thai PDPA PII masking (`<THAI_ID_REDACTED>`, `<THAI_PHONE_REDACTED>`) before caching or external spillover; blended unit cost `< $0.40 / 1M output tokens`.

### 1.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Raw Token Throughput:**
   $$\text{Total Output Throughput} = 5,000\text{ QPS} \times 200\text{ tokens/req} = \mathbf{1,000,000\text{ output tokens/sec}}$$
   $$\text{Total Input Throughput} = 5,000\text{ QPS} \times 800\text{ tokens/req} = \mathbf{4,000,000\text{ input tokens/sec}}$$
2. **Cache Offload (Exact Redis + Semantic Cache = 25% Hit Rate):**
   $$\text{Origin Output Throughput} = 1,000,000 \times (1 - 0.25) = \mathbf{750,000\text{ output tokens/sec}}$$
3. **GPU Fleet Sizing (using H100 80GB serving `Qwen2.5-72B-Instruct-FP8` or `Llama-3.1-70B-FP8` at `TP=2`, yielding ~`3,000 output tokens/sec` per 2-GPU replica within ITL `< 30 ms`):**
   $$\text{Replicas Needed} = \frac{750,000}{3,000} = 250\text{ replicas} = \mathbf{500\text{ H100 GPUs}}$$
   Adding `15%` N+1 headroom and rounding up to an **even GPU count per region** (required for `TP=2`): $500 \times 1.15 = 575 \rightarrow \mathbf{576\text{ H100 GPUs}}$ total (**`288` GPUs / `144` replicas per region** across 2 regions).
4. **50% Regional Failover Proof (Surviving Full Loss of 1 Region):**
   - Total origin demand (`750k` output tok/s) splits into `525,000` output tok/s `tier-realtime` (`3,500 QPS × 200 × 0.75`) and `225,000` output tok/s `tier-batch` (`1,500 QPS × 200 × 0.75`).
   - If 1 region fails completely, the surviving region supplies $144 \times 3,000 = \mathbf{432,000\text{ output tok/s}}$.
   - **Mitigation Math:** EPP (`priority: -10`) sheds `225,000` output tok/s of `tier-batch` (`HTTP 429`), leaving a `tier-realtime` deficit of $525,000 - 432,000 = \mathbf{93,000\text{ output tok/s}}$, which is absorbed by **Commercial API spillover + Spot autoscaling** (`93k` fits inside the `112.5k` spillover budget) with zero `tier-realtime` downtime!
5. **Hybrid FinOps Capacity Layering & Blended Cost (`4:1` Input:Output API Billing):**
   - **60% Reserved/Committed GPUs** (**`346` even GPUs** = `173` `TP=2` replicas at `\$2.10/hr/GPU` = `\$4.20/hr/replica`): steady baseline load. At `u=75%`: $\text{Cost}_{1\text{M, res}} = \frac{4.20 \times 10^6}{3,000 \times 3,600 \times 0.75} = \mathbf{\$0.519/1\text{M output}}$.
   - **25% Spot GPUs** (**`144` GPUs** = `72` `TP=2` replicas at `\$1.15/hr/GPU` = `\$2.30/hr/replica`): daytime burst, protected by Checkpoint/Drain. At `u=75%`: $\text{Cost}_{1\text{M, spot}} = \mathbf{\$0.284/1\text{M output}}$.
   - **15% Commercial API Spillover (`4:1` input:output ratio):** With `800` input + `200` output tokens per request (`4` input tokens per `1` output token), an API priced at `\$0.10/1M input` + `\$0.40/1M output` costs $4 \times \$0.10 + 1 \times \$0.40 = \mathbf{\$0.80 / 1\text{M output-equivalent}}$ (not just output-only!).
   - **Blended Served Cost (after 25% Cache Offload):** Origin mix = `0.60 × $0.519 + 0.25 × $0.284 + 0.15 × $0.80 = $0.502/1M` origin output-equivalent; after `25%` cache offload, effective served cost = `0.75 × $0.502` = **`$0.377/1M` (`< $0.40/1M` SLO)**.

### 1.3 Architecture Diagram

```mermaid
flowchart LR
    Clients["Global Clients (5,000+ QPS)"] -->|"Anycast + GeoDNS"| Edge["Regional Ingress & WAF (TLS Termination)"]
    Edge -->|"Pre-Call PDPA Masking"| GW["LiteLLM + K8s InferencePool EPP (2 Regions)"]
    GW -->|"Lookup (Hash / Vector)"| Cache["Redis Exact Cache + Qdrant Semantic Cache (25% Hit)"]
    Cache -->|"Cache Miss (75%)"| Router["Hybrid Capacity Router (Priority + Spillover)"]
    Router -->|"60% Baseline"| ResPool["Reserved GPU Pool (vLLM V1 + APC)"]
    Router -->|"25% Burst"| SpotPool["Spot GPU Pool (KEDA Scaled)"]
    Router -->|"15% Peak Spillover"| ExtAPI["Commercial LLM API Fallback (Redacted Only)"]
```

### 1.4 Bottlenecks, Trade-offs & Interview Follow-up Questions
- **Exact Cache vs Semantic Cache:** Exact cache (`Redis`, `< 5 ms`) has zero false positives once PDPA normalization is applied; Semantic Cache (`cosine >= 0.96`) risks returning wrong answers on subtle entity changes (e.g., different dates/amounts). **Mitigation:** Restrict Semantic Cache to FAQ/static intents and bypass it for transactional/SQL prompts.
- **Retry Storm Amplification:** Retrying failed streams across 5,000 QPS multiplies traffic by $1 + r$. **Rule:** Set `num_retries: 0` at the gateway for streaming requests and fail over once on `stream_timeout` (`3.0s`) to the secondary pool or regional standby.
- **Hot-Path Data Plane at `5,000 QPS` (Rust/Envoy vs Python LiteLLM):** Python-based `LiteLLM` proxies are ideal for low-to-medium QPS governance (`< 500–1,000 QPS`) and rapid virtual-key/guardrail prototyping, but become CPU/GIL-bound at `5,000 QPS` SSE streaming (requiring 20–30+ proxy pods and adding `5–15 ms` jitter). At `5,000+ QPS`, put **Envoy Gateway + Rust/Go `InferencePool` EPP** (e.g., Envoy AI Gateway / Rust proxy) directly on the hot data plane and keep Python services off the token-streaming path.
- **Graceful Degradation Ladder:** (1) Shed `tier-batch` (`HTTP 429`) via EPP priority (`-10`) → (2) Route `tier-realtime` overflow to quantized 7B–8B model → (3) Spillover anonymized prompts to Commercial API.

---

## Case 2: Large Model Serving (70B–405B+) & Disaggregated Prefill/Decode

### 2.1 Requirements & SLOs
- **Models:** `Llama-3.1-70B-Instruct (FP8)` and `Llama-3.1-405B-Instruct (FP8)` with `32k–128k` context windows.
- **Core Problem:** Long-prompt Prefill (`32k` tokens) is **Compute-Bound** and monopolizes GPU SMs for hundreds of milliseconds, causing severe **ITL spikes (`> 100 ms`)** for concurrent Decode users in a co-located engine.
- **SLOs:** `TTFT p95 < 1.5 s` (at 16k prompt), `ITL p95 < 35 ms` (strictly isolated from prefill bursts).

### 2.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Model Weights & Parallelism Sizing (FP8 = 1 Byte/param):**
   - **70B FP8:** Weights = `70 GB`. A single H100 (`80 GB`) leaves only `~8 GB` for KV-Cache. Using **`TP=2`** on `2× H100` gives `160 GB` total VRAM → `160 - 70 - 6 (CUDA/Act) = 84 GB` KV-Cache pool.
   - **405B FP8:** Weights = `405 GB`. Using **`TP=8`** on `1× 8-H100` node (`640 GB` total VRAM) leaves `640 - 405 - 25 = 210 GB` KV-Cache pool. (For `BF16` at `810 GB`, use `TP=8 × PP=2` across 2 nodes).
2. **Why TP Stays Intra-Node (Unidirectional `450 GB/s` NVLink vs `50 GB/s` 400GbE RoCEv2):**
   - Each Transformer layer in TP executes 2 Ring-`AllReduce` collectives (Attention + MLP) on FP16 (`2 B`) activations for batch $B = 32$ tokens, transferring $2 \cdot \frac{\text{TP}-1}{\text{TP}} \cdot (B \cdot H \cdot 2\text{ B})$ bytes per GPU over **unidirectional** link bandwidth (`450 GB/s` TX / `450 GB/s` RX on H100 NVLink — *never* double-count `900 GB/s` bidirectional):
   - **`Llama-3.1-70B` at `TP=2` ($H = 8,192, L = 80$, `160` AllReduces/step):**
     $$\text{Per AllReduce} = 2 \times \frac{1}{2} \times (32 \times 8,192 \times 2) = 0.524\text{ MB} \implies \mathbf{83.89\text{ MB/step}}$$
     Over `450 GB/s` uni NVLink: **`0.19 ms`** (vs `1.68 ms` over `50 GB/s` 400GbE). *(At `70B TP=8`: `0.918 MB/AR` → `146.80 MB/step` → **`0.33 ms`** on `450 GB/s` uni NVLink vs `2.94 ms` on 400GbE.)*
   - **`Llama-3.1-405B` at `TP=8` ($H = 16,384, L = 126$, `252` AllReduces/step):**
     $$\text{Per AllReduce} = 2 \times \frac{7}{8} \times (32 \times 16,384 \times 2) = 1.835\text{ MB} \implies \mathbf{462.42\text{ MB/step}}$$
     Over `450 GB/s` uni NVLink: **`1.03 ms`** (+ small kernel launch overhead); over `50 GB/s` 400GbE RoCEv2: **`9.25 ms`** + network jitter, consuming >25% of the `ITL < 35 ms` budget on communication alone! Therefore, **keep TP inside NVLink** and use **PP or DP across nodes**.
3. **Disaggregated Prefill → Decode KV-Cache Transfer Budget:**
   - For `Llama-3.1-70B` (GQA: $L=80, H_{kv}=8, D_h=128$, FP8 KV = 1B):
     $$\text{KV}_{\text{bytes/token}} = 2 \times 80 \times 8 \times 128 \times 1\text{ B} = \mathbf{160\text{ KiB/token}}$$
   - A `16,384`-token prompt produces $16,384 \times 160\text{ KiB} = \mathbf{2.5\text{ GiB}}$ of KV-Cache.
   - Over `400GbE InfiniBand/RDMA` (`50 GB/s` = `46.5 GiB/s`): $\text{Transfer Time} = \frac{2.5}{46.5} \approx \mathbf{54\text{ ms}}$ (pipelined layer-by-layer via NIXL/RDMA, well within `TTFT < 1.5 s`, while Decode nodes never experience Prefill stalls).

### 2.3 Architecture Diagram

```mermaid
flowchart LR
    Client["Long-Context Client (32k Prompt)"] -->|"HTTP/gRPC"| EPP["K8s InferencePool EPP + llm-d Router"]
    EPP -->|"1. Prefix-Aware Route"| Prefill["Prefill Pool (Compute-Bound H100s)"]
    Prefill -->|"2. Layer-wise KV-Cache RDMA (NIXL / 400GbE)"| Decode["Decode Pool (Bandwidth-Bound H100s)"]
    EPP -->|"3. Stream Assignment"| Decode
    Decode -->|"4. Token Stream (ITL < 35ms)"| Client
```

### 2.4 Bottlenecks, Trade-offs & Interview Follow-up Questions
- **When NOT to Disaggregate:** For short prompts (`< 1,000` tokens), co-located `vLLM` V1 **Unified Chunked Prefill** (`--max-num-batched-tokens 2048`) is simpler and avoids RDMA transfer overhead and idle Prefill/Decode pool imbalances.
- **TP vs PP Trade-off:** `TP` minimizes single-request latency (great for `tier-realtime`) but requires NVLink; `PP` works over slower Ethernet/IB between nodes but introduces pipeline bubbles (`(PP - 1) / (M + PP - 1)`) unless micro-batching $M$ is large.
- **Prefix Cache Affinity:** `llm-d` EPP (`inference.networking.k8s.io/v1`) routes requests sharing system prompts to the same Prefill worker to maximize APC hit rate before transferring only the delta KV blocks.

---

## Case 3: PDPA-Compliant Enterprise RAG & Secure Agent Platform

### 3.1 Requirements & SLOs
- **Corpus:** `10M` enterprise documents (Thai + English PDFs, policies, contracts), updated incrementally.
- **Security & Compliance:** Strict **Row-Level ACL** (user only retrieves chunks they have RBAC/ABAC permission for), **zero PDPA PII leakage** (13-digit Thai National ID & phone masked before LLM/logs), and **isolated execution** for untrusted Agent-generated Python/SQL code.
- **SLO:** End-to-end RAG first-token latency `p95 < 1.5 s`.

### 3.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Vector Index & RAM Sizing:**
   - `10M` docs × `5` chunks/doc = `50M` chunks.
   - `1,024`-dim embeddings in `FP16` (`2 Bytes/dim`) = $1,024 \times 2 = 2\text{ KB/chunk}$.
   - Raw vector size = $50\text{M} \times 2\text{ KB} = \mathbf{100\text{ GB}}$.
   - With **HNSW** graph metadata (**`1.5× total`** = `+50%` graph overhead → `150 GB` for vectors + HNSW graph) + BM25 inverted index (`~30 GB`, using **Thai word-segmentation tokenizers** such as `PyThaiNLP`/`newmm` or ICU since Thai lacks whitespace word boundaries): Total RAM = $\mathbf{180\text{ GB}}$ → deploy **3 Vector DB shards × 64 GB RAM** (or `128 GB` each with replica HA).
2. **End-to-End `1,500 ms` Latency Budget Breakdown:**
   - Pre-call PDPA Masking (`PDPAPIIMasker` regex/NER): `5 ms`
   - Query Embedding (batched BGE-M3 / multilingual): `25 ms`
   - Hybrid Search (Dense HNSW + Sparse BM25 + **Pre-filter ACL**): `80 ms`
   - Cross-Encoder Reranker (top-50 → top-5): `120 ms`
   - Prompt Assembly + `vLLM` TTFT (with APC): `350 ms`
   - **Total TTFT:** `580 ms` (leaves `> 900 ms` headroom inside `1.5 s` SLO).
3. **Agent Tool Sandbox Density (`500` concurrent Python/SQL sandboxes):**
   - **Firecracker MicroVM:** `~5 MB` VMM overhead + `128 MB` guest RAM = `133 MB/VM` → `500 × 133 MB = 66.5 GB RAM`, boot time `~125 ms` (hardware-virtualized KVM isolation).
   - **gVisor (`runsc`):** `~15 MB` overhead + `64 MB` app RAM = `79 MB/pod` → `39.5 GB RAM` (user-space kernel syscall interception, native Kubernetes `runtimeClassName: gvisor`).

### 3.3 Architecture Diagram

```mermaid
flowchart TD
    Docs["Enterprise Docs (10M Thai/EN)"] -->|"Async Ingestion"| Ingest["OCR + Semantic Chunker + ACL Tagger"]
    Ingest -->|"Dense + Sparse + ACL Metadata"| VDB["Sharded Hybrid Vector DB (HNSW + BM25)"]
    User["Employee Query + JWT Claims"] -->|"Pre-Call Filter"| Masker["PDPA PII Masker (Thai ID / Phone Redacted)"]
    Masker -->|"Embed + Pre-Filter ACL"| VDB
    VDB -->|"Top-50 Chunks"| Rerank["Cross-Encoder Reranker (Top-5)"]
    Rerank -->|"Grounded Prompt"| LLM["vLLM V1 Serving Pool"]
    LLM -->|"Tool Call (Python / SQL)"| Sandbox["Firecracker MicroVM / gVisor Sandbox (No Egress)"]
```

### 3.4 Bottlenecks, Trade-offs & Interview Follow-up Questions
- **Pre-Filtering vs Post-Filtering ACL & Revocation Latency:** Never use **Post-filtering** (fetch top-10, then drop unauthorized docs) because if a user lacks access to the top-10 matches, they get `0` results (recall collapse) and timing side-channels leak existence. Always use **Pre-filtering** (bitmap/inverted-index ACL filter evaluated during HNSW traversal). To prevent stale permissions when an employee leaves or changes roles (**ACL Revocation Latency**), tag chunks with opaque **Group/Role IDs** (not individual user IDs) and resolve active user→group memberships via a live IdP/Redis cache (`< 5 ms` lookup) at query time, paired with CDC metadata sync (`< 60 s`) for document-level re-classification.
- **Thai BM25 Tokenization:** Standard whitespace BM25 fails on Thai text (`"ประกันสุขภาพคุ้มครองโรคร้ายแรง"` becomes 1 token). Index Thai fields with dictionary/CRF segmentation (`PyThaiNLP` `newmm` or Elasticsearch ICU/Thai analyzer) alongside multilingual dense embeddings (`BGE-M3`).
- **Firecracker vs gVisor:** Choose **Firecracker MicroVM** when running arbitrary untrusted LLM-generated Python/bash code (strongest hypervisor boundary); choose **gVisor** when you need fast, native Kubernetes Pod semantics (`runtimeClassName: gvisor`) with minimal operational friction.
- **Prompt Injection Defense:** Separate system instructions from retrieved chunks, disable internet egress (`NetworkPolicy` default-deny) inside the Agent Sandbox, and enforce read-only DB credentials with row limits.

---

## Case 4: Multi-Tenant GPU Cluster for Mixed Training & Inference

### 4.1 Requirements & SLOs
- **Cluster:** `128× GPU` shared fleet serving daytime **Online Inference** (`tier-realtime`) and 24/7 **Distributed Training / Eval Sweeps** (`training-team`, `research-team`).
- **Targets:** Fleet GPU utilization `> 80%` (avoiding daytime-only idle waste), zero starvation for `tier-realtime`, and automated recovery from hardware faults (`NVIDIA XID` errors).

### 4.2 Back-of-the-Envelope Math (Worked Numerical Example)
1. **Kueue Cohort Quota & Borrowing Allocation (`128` GPUs):**
   - Daytime peak: `80` GPUs pinned to `tier-realtime` (**Kueue-managed** `vLLM` Deployments + `KEDA`, so Kueue tracks both inference and training quota inside one shared `gpu-shared-cohort`), `48` GPUs for training (`training-team-cq` nominal `32` + `research-team-cq` nominal `16`). *(Note: unmanaged KEDA Deployments cannot lend quota back to Kueue; inference workloads must be admitted via Kueue's `Deployment`/`Pod` integration or a dedicated inference `ClusterQueue`.)*
   - Nighttime off-peak: `tier-realtime` scales down from `80` → `32` GPUs, lending `48` idle GPUs to `gpu-shared-cohort` (`96` GPUs active for Training). When morning traffic rises, `Kueue` `reclaimWithinCohort: Any` preempts low-priority research jobs (`priority: 100`) within `60 s`.
2. **Checkpoint I/O & Young-Daly Optimal Interval ($T_{\text{opt}}$):**
   - Training a `70B` model with AdamW persists **`12 Bytes/param`** (`FP32` master weights `4 B` + first moment $m$ `4 B` + second moment $v$ `4 B`; gradients are zeroed at the step boundary and **not** written to disk):
     $$\text{Checkpoint Size} = 70 \times 10^9 \times 12\text{ B} = \mathbf{0.84\text{ TB}}\text{ (}840\text{ GB)}$$
   - Writing to **Parallel Lustre / S3 Express One Zone** at `20 GB/s`:
     $$T_{\text{ckpt}} = \frac{840\text{ GB}}{20\text{ GB/s}} = \mathbf{42\text{ seconds}}$$
   - With a 128-GPU cluster $\text{MTBF} = 12\text{ hours} = 43,200\text{ seconds}$:
     $$T_{\text{opt}} = \sqrt{2 \cdot T_{\text{ckpt}} \cdot \text{MTBF}} = \sqrt{2 \times 42 \times 43,200} = \sqrt{3,628,800} = \mathbf{1,904.9\text{ s} \approx 31.8\text{ minutes}}$$
   - Resulting **Effective Training Goodput ($\eta$)** (under standard Young-Daly `T_restart ≈ 0` approximation):
     $$\eta = \frac{1,904.9}{1,904.9 + 42 + \frac{1,904.9^2}{2 \times 43,200}} = \frac{1,904.9}{1,904.9 + 42 + 42} = \frac{1,904.9}{1,988.9} = \mathbf{95.78\%}$$
     *(Sensitivity note: including a realistic `T_restart = 300 s` node-replacement & reload penalty adds $(T_{\text{opt}} / \text{MTBF}) \times 300 \approx 13.2\text{ s}$ per cycle, lowering effective goodput slightly from `95.78%` to **`95.14%`**.)*

### 4.3 Architecture Diagram

```mermaid
flowchart TD
    InfReq["Daytime Online Inference"] -->|"KEDA Autoscaler"| InfPool["vLLM Inference Pool (32-80 GPUs)"]
    TrainReq["Training & Eval Jobs"] -->|"Kueue Cohort + DRA"| TrainPool["Training Pool (48-96 GPUs)"]
    InfPool --> Fleet["128x GPU Shared Cluster (NVLink + IB)"]
    TrainPool --> Fleet
    Fleet -->|"Async Checkpoints (20 GB/s)"| Storage["Lustre / S3 Express One Zone"]
    Fleet -->|"DCGM + Kernel Logs"| NPD["Node Problem Detector (XID 48 / 79 / 94)"]
    NPD -->|"Fatal XID Detected"| Drain["Auto Cordon & Drain -> Resume from Checkpoint"]
```

### 4.4 Bottlenecks, Trade-offs & Interview Follow-up Questions
- **Handling NVIDIA XID Errors:**
  - **Fatal XIDs** (`Xid 48`: Double-bit uncorrectable ECC error, `Xid 79`: GPU fallen off the bus, `Xid 94`: Contained ECC): trigger **Node Problem Detector** → `kubectl cordon` + `kubectl drain` (or Slurm `scontrol update NodeName=... State=DRAIN`) → reset/replace GPU node → auto-resume job from last checkpoint.
  - **Silent Data Corruption (SDC):** Run periodic quick matrix-multiply checksums (DCGM diagnostic level 2/3) before admitting reclaimed nodes back to the pool.
- **Kueue + DRA vs Slurm:** Use **Kubernetes + Kueue + DRA** (`resource.k8s.io/v1` GA on K8s 1.34+, with `v1beta1` compatibility on K8s 1.31–1.33) when sharing GPUs dynamically between Online Serving and Batch Training on one control plane; use **Slurm** when running dedicated multi-thousand-GPU pre-training clusters where HPC gang scheduling and `slurmdbd` accounting dominate.

---

