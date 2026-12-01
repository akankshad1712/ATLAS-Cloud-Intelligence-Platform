# Observability plan

Instrument the control plane with:
- RED metrics: request rate, errors, duration
- Infrastructure metrics: CPU, memory, disk, pod restarts
- Structured logs with correlation/request IDs
- Distributed traces via OpenTelemetry

Define service-level indicators before setting objectives. Example candidate:
successful API requests / all valid API requests over a rolling 30-day window.
Choose an SLO only after collecting baseline measurements.
