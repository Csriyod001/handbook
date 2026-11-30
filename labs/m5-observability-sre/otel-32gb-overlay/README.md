# Optional 32GB RAM Overlay: Live OTel GenAI Tracing (Collector + Tempo)

> **คำเตือนเรื่องทรัพยากร (SPEC กฎข้อที่ 8):**  
> Overlay นี้เป็น **ตัวเลือกเสริมสำหรับเครื่อง RAM 32GB** (เช่น HP Victus ที่ตั้ง `.wslconfig` `memory=22GB`) เพื่อดู Distributed Trace แบบสดตั้งแต่ `LiteLLM Gateway -> PDPA Guardrail -> Redis Cache -> vLLM`  
> สำหรับผู้เรียนที่ใช้ **`No-GPU Local Path ($0 — 16GB RAM Safe)`** ไม่จำเป็นต้องติดตั้ง Overlay นี้ (สามารถศึกษาโครงสร้าง Span/Attribute ในบทที่ 5 ได้โดยตรงโดยไม่กิน RAM เพิ่ม)

## ส่วนประกอบในโฟลเดอร์
- `tempo-lightweight.yaml` — Grafana Tempo single-binary (`grafana/tempo:2.6.1`, Non-root `UID 10001`, `readOnlyRootFilesystem: true`, `768Mi` limit) ใน Namespace `monitoring`
- `otel-collector.yaml` — OpenTelemetry Collector (`otel/opentelemetry-collector-contrib:0.114.0`, รับ OTLP gRPC `4317` / HTTP `4318`, ส่ง Trace ไป `tempo-svc.monitoring.svc.cluster.local:4317` และ Metrics ไป Prometheus พอร์ต `8889`)
- `litellm-otel-patch.yaml` — Strategic Merge Patch สำหรับ `Deployment/litellm-gateway` (`ai-platform`) เพื่อส่งออก OTel GenAI Semantic Conventions Spans

## ขั้นตอนเปิดใช้งาน
1. **ติดตั้ง Tempo และ OpenTelemetry Collector ลงใน Namespace `monitoring`:**
   ```bash
   kubectl apply -f labs/m5-observability-sre/otel-32gb-overlay/tempo-lightweight.yaml
   kubectl apply -f labs/m5-observability-sre/otel-32gb-overlay/otel-collector.yaml
   kubectl -n monitoring rollout status deployment/tempo deployment/otel-collector --timeout=120s
   ```
2. **อัปเดต `litellm-gateway` ให้ส่ง Traces เข้า Collector:**
   ```bash
   kubectl patch deployment litellm-gateway -n ai-platform \
     --patch-file labs/m5-observability-sre/otel-32gb-overlay/litellm-otel-patch.yaml
   ```
   *(และใน `litellm_config.yaml` ของคลัสเตอร์ทดสอบ สามารถเพิ่ม `"otel"` ในรายการ `litellm_settings.callbacks` ร่วมกับ `pdpa_guardrail.proxy_handler_instance`)*

3. **เชื่อมต่อ Tempo ใน Grafana เพื่อดู Trace:**
   - เปิด Grafana (`kubectl -n monitoring port-forward svc/monitoring-grafana 3000:80`)
   - ไปที่ **Connections -> Data sources -> Add data source -> Tempo**
   - ใส่ URL: `http://tempo-svc.monitoring.svc.cluster.local:3200` แล้วกด **Save & test**
   - เปิด **Explore -> Tempo** และกรอง `service.name = litellm-gateway` เพื่อดู Span ของ Gateway, PDPA Redaction, Redis Cache และ `vllm-primary-svc`

## แหล่งเรียนรู้เพิ่มเติม
- **Linux Foundation (`LFS148` OpenTelemetry):** https://training.linuxfoundation.org/ *(ค้นหา `LFS148`)*
