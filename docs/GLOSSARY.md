# Glossary

## Observability Terms

| Term | Definition |
|------|------------|
| **Trace** | A record of a request as it flows through a distributed system |
| **Span** | A single unit of work within a trace |
| **Trace ID** | A unique identifier for a trace, shared across all spans |
| **Span ID** | A unique identifier for a specific span within a trace |
| **Exemplar** | A specific trace ID attached to a metric data point, enabling metric-to-trace correlation |
| **Metric** | A numerical measurement of system behavior over time |
| **Counter** | A metric that only increases (e.g., total requests) |
| **Gauge** | A metric that can go up or down (e.g., current requests in progress) |
| **Histogram** | A metric that samples observations and counts them in buckets (e.g., request duration) |

## Technology Terms

| Term | Definition |
|------|------------|
| **OTLP** | OpenTelemetry Protocol — standard wire format for telemetry data |
| **gRPC** | Google Remote Procedure Call — high-performance RPC framework |
| **ASGI** | Asynchronous Server Gateway Interface — Python async web standard |
| **OpenMetrics** | Evolved Prometheus exposition format supporting exemplars |
| **W3C Trace Context** | Standard for propagating trace context via HTTP headers |
| **Derived Field** | A Grafana Loki feature that extracts values from logs using regex |
| **Node Graph** | A Grafana visualization showing service dependencies from traces |
| **Scrape** | The process by which Prometheus pulls metrics from targets |
| **Instrumentation** | The process of adding observability code to an application |
| **Propagation** | Passing trace context from one service to another |
