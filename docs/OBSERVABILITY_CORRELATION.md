# Observability Correlation Guide

## The Three Pillars of Observability

Observability is built on three interconnected pillars:

| Pillar | Tool | Data Type | Question It Answers |
|--------|------|-----------|---------------------|
| **Metrics** | Prometheus | Numerical time-series | "What is happening?" (rates, counts, percentages) |
| **Traces** | Tempo | Request flow graphs | "Why is it happening?" (latency, service dependencies) |
| **Logs** | Loki | Textual records | "What exactly happened?" (error messages, stack traces) |

The real power comes from **correlating** these three pillars — navigating from one to another using shared identifiers (primarily the **Trace ID**).

## Correlation Flows

### 1. Metrics → Traces (via Exemplars)

**What**: Click an exemplar point on a Prometheus metric chart to jump to the corresponding trace in Tempo.

**How it works**:
1. `PrometheusMiddleware` records request duration in a histogram
2. It attaches the current trace ID as an exemplar: `exemplar={'TraceID': trace_id}`
3. Prometheus scrapes the OpenMetrics format which includes exemplars
4. Prometheus stores exemplars alongside the metric data (requires `--enable-feature=exemplar-storage`)
5. Grafana's Prometheus data source is configured with `exemplarTraceIdDestinations` pointing to Tempo
6. In Grafana, exemplars appear as diamond-shaped points on the graph
7. Clicking an exemplar opens the trace in Tempo

**Grafana Query Example**:
```promql
histogram_quantile(.99, sum(rate(fastapi_requests_duration_seconds_bucket{app_name="app-a", path!="/metrics"}[1m])) by(path, le))
```

### 2. Traces → Logs (via Trace-to-Logs)

**What**: From a trace span in Tempo, jump to the corresponding logs in Loki.

**How it works**:
1. Tempo's data source has `tracesToLogsV2` configured
2. When viewing a span, Grafana shows a "Logs" button
3. Clicking it queries Loki with:
   - `traceID` filter (from the span's trace ID)
   - `compose_service` label (mapped from the span's `service.name` tag)
4. Loki returns all log entries that match the trace ID and service

**Configuration** (in `etc/grafana/datasource.yml`):
```yaml
tracesToLogsV2:
  customQuery: false
  datasourceUid: loki
  filterBySpanID: false
  filterByTraceID: true
  tags:
    - key: service.name
      value: compose_service
```

### 3. Logs → Traces (via Derived Fields)

**What**: Click a trace ID in a Loki log entry to jump to the corresponding trace in Tempo.

**How it works**:
1. `LoggingInstrumentor` injects `trace_id=<hex_id>` into every log line
2. Loki's data source has a derived field configured with regex `(?:trace_id)=(\w+)`
3. When viewing logs in Grafana, the trace ID becomes a clickable link
4. Clicking it opens the trace in Tempo

**Configuration** (in `etc/grafana/datasource.yml`):
```yaml
derivedFields:
  - datasourceUid: tempo
    matcherRegex: (?:trace_id)=(\w+)
    matcherType: regex
    name: TraceID
    url: $${__value.raw}
```

## Correlation Diagram

```
         ┌──────────────┐
         │   METRICS     │
         │  (Prometheus)  │
         └──────┬───────┘
                │
                │ Exemplar contains TraceID
                │ Click exemplar diamond → opens trace
                ▼
         ┌──────────────┐
         │   TRACES      │
         │   (Tempo)      │
         └──┬────────┬──┘
            │        │
            │        │ tracesToLogsV2
            │        │ service.name → compose_service
            │        │ filter by traceID
            │        ▼
            │  ┌──────────────┐
            │  │    LOGS       │
            │  │   (Loki)      │
            │  └──────┬───────┘
            │         │
            │         │ Derived field: regex extracts trace_id
            │         │ Click TraceID link → opens trace
            │         │
            └─────────┘
                 ▲
                 │
           Full Circle:
      Metrics → Traces → Logs → Traces
```

## Practical Debugging Workflow

### Scenario: Investigating High Latency

1. **Start with Metrics**: Open the Grafana dashboard, notice P99 latency spike on `/chain` endpoint
2. **Jump to Trace**: Click the exemplar diamond on the latency spike → opens the specific slow trace
3. **Analyze Trace**: See that `app-b:/io_task` span took 3 seconds instead of normal 1 second
4. **Jump to Logs**: Click "Logs" on the slow span → see the application logs during that exact request
5. **Root Cause**: Find an error message in the logs explaining the delay

### Scenario: Investigating Error Spike

1. **Start with Metrics**: Notice `fastapi_exceptions_total` counter increasing
2. **Check Logs**: Query Loki for error-level logs: `{compose_service="app-a"} |= "ERROR"`
3. **Find Stack Trace**: See `ValueError: value error` with trace ID in the log
4. **Jump to Trace**: Click the TraceID derived field → opens the trace showing the failed request
5. **Context**: See which endpoint was called, what services were involved, and exactly when it happened
