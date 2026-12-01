# Production Incident Runbook (`RB-AI-005`): vLLM V1 KV-Cache Saturation, High TTFT, GPU Hardware Faults & Spot Preemption

- **Runbook ID:** `RB-AI-005`
- **Service / Namespace:** `vllm-primary-svc:8000` (`namespace: ai-platform`)
- **Severity Classification:**
  - **SEV-2:** `p95 TTFT >= 0.8s` (800 ms) แต่ `< 2.0s`, `avg(vllm:kv_cache_usage_perc) > 0.85`, หรือ `NvidiaGPUClockThrottleWarning` โดยยังไม่มีการตัดการเชื่อมต่อ
  - **SEV-1:** `p95 TTFT >= 2.0s`, เกิด `vllm:num_preemptions_total > 0` ต่อเนื่อง, SLO Burn Rate `> 14.4x` ทั้งหน้าต่าง `5m` และ `1h`, หรือเกิด Hardware Fault (`NvidiaGPUXidErrorCritical` / `NvidiaGPUECCDoubleBitErrorCritical`)
- **Triggering Prometheus Alerts (`prometheus-alert-rules.yaml`):**
  - `VLLMKVCacheSaturationWarning` (`avg(vllm:kv_cache_usage_perc) > 0.85` for `2m`)
  - `VLLMPreemptionThrashingCritical` (`sum(rate(vllm:num_preemptions_total[5m])) > 0` for `1m`)
  - `VLLMHighTTFTBurnRateCritical` (`5m` & `1h` multi-window breach rate `> 1.44%` / `B = 14.4` on `99.9%` TTFT 800ms SLO)
  - `VLLMPrefixCacheHitDropWarning` (`APC Hit Ratio < 0.50` while active queries `> 0`)
  - `NvidiaGPUXidErrorCritical` (`DCGM_FI_DEV_XID_ERRORS > 0` for `1m`)
  - `NvidiaGPUECCDoubleBitErrorCritical` (`increase(DCGM_FI_DEV_ECC_DBE_VOL_TOTAL[5m]) > 0` for `1m`)
  - `NvidiaGPUClockThrottleWarning` (`DCGM_FI_DEV_CLOCK_THROTTLE_REASONS > 0` for `5m`)

---

## 1. ขั้นตอนที่ 1: ประเมินสถานการณ์ใน 60 วินาทีแรก (Observe & Verify)

1. ตรวจสอบค่าคอขวด KV-Cache, คิวรอ และจำนวนการเกิด Preemption (`RECOMPUTE`) จากพอดจริงโดยใช้ `python3` stdlib (เพราะคอนเทนเนอร์ที่ Hardened แล้วไม่มี `curl` ติดตั้งอยู่ — หรือใช้ `kubectl port-forward svc/vllm-primary-svc 8000:8000 -n ai-platform` จากเครื่องผู้ดูแลแทน):
   ```bash
   kubectl exec -n ai-platform deploy/vllm-primary -- \
     python3 -c "import re, urllib.request; text = urllib.request.urlopen('http://localhost:8000/metrics', timeout=5).read().decode(); print('\n'.join(l for l in text.splitlines() if re.search(r'^vllm:(kv_cache_usage_perc|num_requests_waiting|num_preemptions_total|prefix_cache_hits_total|prefix_cache_queries_total)', l)))"
   ```
2. ตรวจสอบการทำงานของ `KEDA ScaledObject` (`vllm-keda-scaler`) และ HorizontalPodAutoscaler (`HPA`) รวมถึง `scaleDown.stabilizationWindowSeconds: 300`:
   ```bash
   kubectl get scaledobject,hpa,pods -n ai-platform -l app=vllm-serving
   kubectl describe scaledobject vllm-keda-scaler -n ai-platform
   ```
3. แยกแยะสาเหตุฮาร์ดแวร์บนแดชบอร์ด Grafana (`grafana-dashboard-vllm-v1.json`) และ DCGM Exporter:
   - **Memory-Bandwidth Bound (Decode Bottleneck):** `DCGM_FI_PROF_DRAM_ACTIVE` สูง (> 0.70) ขณะที่ `DCGM_FI_PROF_SM_ACTIVE` ต่ำ → โมเดลติดแบนด์วิดท์ HBM/GDDR6 ระหว่างเฟส Decode
   - **Compute Bound / Prefill Saturation:** `DCGM_FI_PROF_SM_ACTIVE` สูงมาก → มีคำขอ Prompt ยาวพร้อมกันสูง หรือ APC Cache Miss
   - **GPU Hardware Fault / Thermal Throttle:** ตรวจสอบ `DCGM_FI_DEV_XID_ERRORS`, `DCGM_FI_DEV_ECC_DBE_VOL_TOTAL`, และ `DCGM_FI_DEV_CLOCK_THROTTLE_REASONS` — หากพบ XID critical (เช่น XID 48/79/95) หรือ Double-Bit ECC ให้ Cordon & Drain โหนดทันที

---

## 2. ขั้นตอนที่ 2: บรรเทาผลกระทบเฉพาะหน้าภายใน 3 นาที (Immediate Traffic Mitigation)

- **กรณีที่ A — KEDA ขยายถึง `maxReplicaCount: 3` แล้วแต่คิวยังไม่ลด (Noisy Neighbor Batch Traffic):**
  1. ตรวจสอบว่า Endpoint Picker (`EPP v1.0.0`) ตัดโหลดทราฟฟิก `Sheddable` (`priority: -10`) ที่ `InferenceObjective` (`inference.networking.x-k8s.io/v1alpha2`: `qwen-tier-batch`) แล้วหรือไม่
  2. ลดโควตา `rpm` / `tpm` ของ Virtual Key ทีม `batch-team` ชั่วคราวผ่าน `LiteLLM Proxy` Admin API (`http://litellm-gateway-svc:4000/key/update`) เพื่อสงวนทรัพยากรให้ `realtime-team`
- **กรณีที่ B — พอดใหม่ค้างสถานะ `Pending` เนื่องจากสล็อต GPU ในคลัสเตอร์เต็ม:**
  1. ตรวจสอบสถานะ Spillover Routing ใน `litellm-gateway-svc:4000` ให้กระจายคำขอไปยัง `vllm-secondary-svc:8000` (`fallbacks: [{"qwen2.5-7b": ["qwen2.5-7b-secondary"]}]`)
  2. ยืนยันว่าไม่ได้ปิด Shared Cache Volume (`hf-model-cache-pvc` → `HF_HOME=/cache/huggingface`) จนทำให้พอดใหม่เสียเวลาโหลดน้ำหนักโมเดลซ้ำ และตรวจสอบว่าคลัสเตอร์มี local image pre-pull/DaemonSet cache สำหรับอิมเมจ `vllm/vllm-openai` (~10 GB)
- **กรณีที่ C — Mid-Stream Spot GPU Preemption (โหนด Spot GPU ถูกเรียกคืนกลางการสตรีม SSE):**
  1. เมื่อ Node Termination Handler รับสัญญาณ Spot Preemption (30–120 วินาทีก่อนปิดเครื่อง) ให้ Cordon โหนดและส่ง `SIGTERM` เพื่อให้ `preStop: sleep 5` ตัด Pod ออกจาก Service/EPP EndpointSlice ก่อนหยุดรับคำขอใหม่ ขณะที่คำขอที่กำลังสตรีมอยู่มีเวลา `terminationGracePeriodSeconds: 60` ในการจบ stream
  2. หากคำขอสตรีมถูกตัดกลางคัน (TCP reset/EOF หลังส่งบางโทเคนไปแล้ว) LiteLLM **ไม่สามารถ** Replay stream โดยอัตโนมัติได้ — ฝั่ง Client SDK ต้องรองรับ **Idempotent Continuation** (ส่งข้อความที่รับไปแล้วกลับไปต่อยอด) ขณะที่คำขอใหม่ทั้งหมดจะถูก Route ไปที่เรพลิกาที่เหลือหรือ Warm-Standby (`vllm-secondary-svc:8000`) ภายใน `< 3.5 วินาที`
  3. ตรวจสอบ Node Pool Fallback ว่า Cluster Autoscaler/Karpenter สลับไปสร้างโหนด On-Demand สำรองเมื่อ Spot Capacity Pool ขาดตลาด

---

## 3. ขั้นตอนที่ 3: แก้ไขที่ต้นเหตุ & ตรวจจับ Silent Degradation (Root-Cause & Synthetic Canary Probe)

1. **หากพบค่า `APC Hit Ratio` ร่วงผิดปกติ (`VLLMPrefixCacheHitDropWarning`):**
   - ตรวจสอบฝั่ง Prompt Builder ของทีมแอปพลิเคชันทันทีว่ามีการแทรกตัวแปรพลวัต (เช่น Timestamp, UUID, Request ID, User ID) ไว้ที่ส่วนต้นของ System Prompt หรือไม่ เนื่องจาก SHA-256 Prefix Hash เป็นแบบลูกโซ่ บล็อกแรกที่เปลี่ยนจะทำลายแคชทั้งห่วงโซ่
2. **หากพบคำขอยาวผูกขาดบล็อก PagedAttention หรือ Mixed-Batch Prefill ทำให้ ITL พุ่ง:**
   - ตรวจสอบพารามิเตอร์ Startup ของ `vLLM` V1 ให้จำกัดขอบเขตที่ `--max-model-len 4096` และ `--max-num-seqs 64` พร้อมปรับ `--max-num-batched-tokens` (`256`–`512` เมื่อต้องป้องกัน `ITL p95 < 30 ms` ภายใต้ทราฟฟิกผสม หรือแยก Batch ออกไปยังเรพลิกาเฉพาะ)
3. **Synthetic Canary Probe (ตรวจจับ Silent GPU Corruption / Gibberish Output):**
   - `/health` และ `/readyz` ตอบ HTTP 200 ได้แม้ GPU จะเกิด ECC/XID หรือ Weights เสียหายจนพ่นข้อความซ้ำ/ภาษาเพี้ยน (Silent Degradation) ให้รัน Synthetic Canary Probe แบบกำหนดผลลัพธ์ได้ (`temperature: 0`, `max_tokens: 16`) ผ่าน `kubectl port-forward` หรือ `python3` ในพอด:
     ```bash
     kubectl exec -n ai-platform deploy/vllm-primary -- \
       python3 -c "import json, urllib.request; req = urllib.request.Request('http://localhost:8000/v1/chat/completions', data=json.dumps({'model':'Qwen/Qwen2.5-7B-Instruct-AWQ','temperature':0,'max_tokens':16,'messages':[{'role':'user','content':'Reply with exactly OK'}]}).encode(), headers={'Content-Type':'application/json'}); resp = json.loads(urllib.request.urlopen(req, timeout=10).read().decode()); content = resp['choices'][0]['message']['content']; print('CANARY_OUTPUT:', content); assert content and len(content.strip()) > 0"
     ```
   - หาก Canary Probe ล้มเหลวหรือพ่นโทเคนผิดรูป ให้ Cordon & Drain โหนด GPU ทันทีและแจ้งเปลี่ยนฮาร์ดแวร์ (Node Replacement)

---

## 4. ขั้นตอนที่ 4: ยืนยันการฟื้นตัวก่อนปิดเหตุการณ์ (Recovery Verification & Sign-Off)

ห้ามปิด Incident จนกว่าจะผ่านเกณฑ์ทั้ง 4 ข้อต่อเนื่องอย่างน้อย **10 นาที**:
1. `sum(rate(vllm:num_preemptions_total[5m])) == 0` (ไม่มีการยึดบล็อก KV-Cache เพื่อ Recompute เพิ่มเติม)
2. `histogram_quantile(0.95, sum(rate(vllm:time_to_first_token_seconds_bucket[5m])) by (le)) < 0.8` (`p95 TTFT < 800 ms`, และ Burn-Rate Alert กลับสู่ปกติ)
3. `avg(vllm:kv_cache_usage_perc{namespace="ai-platform",pod=~"vllm-primary-.*"}) < 0.75` และ `KEDA` คงเสถียรภาพจำนวน Pod โดยไม่มีการ Scale Flap (`stabilizationWindowSeconds: 300`)
4. `DCGM_FI_DEV_XID_ERRORS == 0`, `increase(DCGM_FI_DEV_ECC_DBE_VOL_TOTAL[5m]) == 0`, และ Synthetic Canary Probe ผ่าน 100%

---

## 5. เอกสารอ้างอิงที่เกี่ยวข้อง

- **Postmortem ตัวอย่าง:** [postmortem-001-peak-hour-latency-outage.md](postmortem-001-peak-hour-latency-outage.md)
- **ADR ที่เกี่ยวข้อง:** [adr-004-observability-and-keda-autoscaling.md](adr-004-observability-and-keda-autoscaling.md)
- **Alert Rules:** [prometheus-alert-rules.yaml](../prometheus-alert-rules.yaml)
- **KEDA Manifest:** [keda-vllm-scaledobject.yaml](../keda-vllm-scaledobject.yaml)
- **Local Mock Deployment:** [mock-vllm-deployment.yaml](../mock-vllm-deployment.yaml)
