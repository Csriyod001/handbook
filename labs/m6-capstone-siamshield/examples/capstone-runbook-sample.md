# Production Incident Runbook (Sample Reference): `Project SiamShield AI` Multi-Tier Platform (`CAPSTONE-DOD-004A-SAMPLE`)

- **รหัสคู่มือ (Runbook ID):** `RB-SIAMSHIELD-001`
- **สถานะ:** Worked Reference Sample (เปรียบเทียบหลังเขียน `docs/runbooks/capstone-runbook.md` ด้วยตนเอง)
- **ระบบที่ครอบคลุม:** `litellm-gateway-svc:4000`, `vllm-primary-svc:8000`, `vllm-secondary-svc:8000`, `vllm-keda-scaler`
- **สัญญาณเตือนที่เรียกใช้คู่มือนี้:** `VLLMKVCacheSaturationWarning`, `VLLMPreemptionThrashingCritical`, `VLLMHighTTFTBurnRateCritical`, `VLLMHighITLWarning`, `NvidiaGPUXidErrorCritical`, `NvidiaGPUECCDoubleBitErrorCritical`, `NvidiaGPUClockThrottleWarning`

---

## ขั้นตอนปฏิบัติการกู้คืนระบบ 4 ขั้น (4-Step SRE Mitigation Playbook)

### ขั้นที่ 1: ตรวจสอบและระบุชั้นที่เกิดคอขวดภายใน 60 วินาที (Triage & Pinpoint)
1. ตรวจสอบเมทริกซ์ `vLLM` V1 จากพอดหลักและพอดสำรองด้วย `python3` stdlib (คอนเทนเนอร์ที่ Hardened แล้วไม่มี `curl` — หรือใช้ `kubectl port-forward svc/vllm-primary-svc 8000:8000 -n ai-platform` จากเครื่องผู้ดูแลแทน):
   ```bash
   kubectl exec -n ai-platform deploy/vllm-primary -- \
     python3 -c "import re, urllib.request; text = urllib.request.urlopen('http://localhost:8000/metrics', timeout=5).read().decode(); print('\n'.join(l for l in text.splitlines() if re.search(r'^vllm:(kv_cache_usage_perc|num_requests_waiting|prefix_cache_hits_total|num_preemptions_total)', l)))"
   ```
2. ตรวจสอบสถานะของ KEDA `ScaledObject`, `scaleDown.stabilizationWindowSeconds: 300`, และ Prometheus Query ที่ใช้ Label จริง (`pod=~"vllm-primary-.*"`):
   ```bash
   kubectl get scaledobject,hpa,pods -n ai-platform
   kubectl describe scaledobject vllm-keda-scaler -n ai-platform
   ```
3. ตรวจสอบสุขภาพฮาร์ดแวร์ GPU บน DCGM Exporter (`DCGM_FI_DEV_XID_ERRORS`, `DCGM_FI_DEV_ECC_DBE_VOL_TOTAL`, `DCGM_FI_DEV_CLOCK_THROTTLE_REASONS`) เพื่อแยกแยะระหว่างโหลดทราฟฟิกพุ่งกับความผิดพลาดของฮาร์ดแวร์

### ขั้นที่ 2: ปกป้องทราฟฟิก `tier-realtime` ทันทีภายใน 3 นาที (Immediate Isolation & Failover)
1. **หาก `vllm:kv_cache_usage_perc > 0.85` หรือ `vllm:num_requests_waiting > 5` จากการไหลทะลักของงาน Batch:**
   - ยืนยันว่า Endpoint Picker (`EPP v1.0.0`) ทำการ Shed ทราฟฟิก `InferenceObjective/siamshield-tier-batch` (`inference.networking.x-k8s.io/v1alpha2`, `priority: -10`, Sheddable) แล้ว
   - หากจำเป็น ให้ปรับลดโควตา RPM ของ `batch-team` (`qwen2.5-7b-batch`) ลงชั่วคราวที่ `litellm-gateway-svc:4000`
2. **หากพอดใน `vllm-primary-svc` ค้างหรือเกิด XID / Double-Bit ECC Error:**
   - ยืนยันว่า `LiteLLM Proxy` (`num_retries: 0`) สลับทราฟฟิกไปยัง `vllm-secondary-svc:8000` ภายใน `stream_timeout: 3.0s` (สังเกตจาก Log ของ `deploy/litellm-gateway` / Response Header `x-litellm-api-base` บน Gateway จริง หรือ Header `X-Sim-Fallback-Triggered: true` ในโหมด Simulator)
   - สั่ง `kubectl cordon <node>` และ `kubectl drain <node> --ignore-daemonsets --delete-emptydir-data` สำหรับโหนดที่เกิด `NvidiaGPUXidErrorCritical` หรือ `NvidiaGPUECCDoubleBitErrorCritical`
3. **Mid-Stream Spot GPU Preemption Recovery (โหนด Spot GPU ถูกเรียกคืนกลางการสตรีม):**
   - เมื่อได้รับ Spot Interruption Notice (30–120 วินาที) Node Termination Handler จะ Cordon โหนดและส่ง `SIGTERM` เพื่อให้ `preStop: sleep 5` ตัด Pod ออกจาก Service/EPP EndpointSlice และให้เวลา `terminationGracePeriodSeconds: 60` ในการจบ SSE stream ที่ค้างอยู่
   - หาก stream ถูกตัดกลางคัน ฝั่ง Client ต้องใช้ **Idempotent Continuation** (ส่งข้อความที่รับไปแล้วกลับไปต่อยอดบนคำขอใหม่) ซึ่ง LiteLLM จะส่งต่อไปยังเรพลิกาที่เหลือหรือ `vllm-secondary-svc:8000` โดยอัตโนมัติ และตรวจสอบว่า Cluster Autoscaler/Karpenter มี On-Demand fallback node pool

### ขั้นที่ 3: แก้ไขที่ต้นเหตุ, ตรวจสอบแคชโวลุ่ม & Synthetic Canary Probe (Root-Cause & Silent Degradation)
1. ตรวจสอบว่าพอดที่สเกลเพิ่มโดย KEDA เมานต์โวลุ่ม `hf-model-cache-pvc` ที่พาธ `HF_HOME=/cache/huggingface` (`VLLM_CACHE_ROOT=/tmp/vllm-cache`, Non-root UID 10001) สำเร็จและพร้อมใช้งาน (`< 10 วินาที` บน Mock Pod หรือ `~35–75 วินาที` บน Cloud L4 GPU เมื่อ pre-pull อิมเมจ `vllm/vllm-openai` ~10 GB แล้ว)
2. หาก `VLLMPrefixCacheHitDropWarning` ดังขึ้น (`sum(rate(vllm:prefix_cache_hits_total[5m])) / clamp_min(sum(rate(vllm:prefix_cache_queries_total[5m])), 1e-9) < 0.50`) ให้ตรวจสอบว่าไม่มีการแทรก Dynamic Timestamp ไว้ต้น System Prompt และยืนยันว่า **Layer-1 PDPA Pre-Filter** (`PDPAPIIMasker`) แปลง `<THAI_ID_REDACTED>` (รวมถึงข้อความไทยติดกันและเลขไทย) ก่อนชั้น Cache
3. **Synthetic Canary Probe (ตรวจจับ Silent GPU Corruption ที่ `/health` ตอบ 200 OK):**
   ```bash
   kubectl exec -n ai-platform deploy/vllm-primary -- \
     python3 -c "import json, urllib.request; req = urllib.request.Request('http://localhost:8000/v1/chat/completions', data=json.dumps({'model':'Qwen/Qwen2.5-7B-Instruct-AWQ','temperature':0,'max_tokens':16,'messages':[{'role':'user','content':'Reply with exactly OK'}]}).encode(), headers={'Content-Type':'application/json'}); resp = json.loads(urllib.request.urlopen(req, timeout=10).read().decode()); out = resp['choices'][0]['message']['content']; print('CANARY_OUTPUT:', out); assert out and len(out.strip()) > 0"
   ```
   หาก Canary Probe พ่นข้อความซ้ำผิดปกติหรือภาษาเพี้ยน ให้ Cordon & Drain โหนด GPU เพื่อตรวจสอบฮาร์ดแวร์ทันที

### ขั้นที่ 4: ยืนยันการฟื้นตัวและถอนสถานะวิกฤต (Recovery & Scale-In Verification)
1. ยืนยันว่า `TTFT p95 < 800 ms`, `ITL p95 < 30 ms`, `rate(vllm:num_preemptions_total[5m]) == 0`, `DCGM_FI_DEV_XID_ERRORS == 0`, และ Synthetic Canary Probe ผ่านติดต่อกัน 10 นาที
2. เมื่อโหลดลดลงและ KEDA/HPA สั่ง Scale-in กลับสู่ `minReplicaCount: 1` (หน่วงเวลาลดเรพลิกาผ่าน `scaleDown.stabilizationWindowSeconds: 300` ไม่ใช่ `cooldownPeriod`) ให้ยืนยันว่า `terminationGracePeriodSeconds: 60` และ `preStop: sleep 5` ทำงานโดยไม่มีคำขอสตรีมมิ่งหลุด (`0 dropped requests`)
