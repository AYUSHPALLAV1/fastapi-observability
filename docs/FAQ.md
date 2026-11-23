# Frequently Asked Questions

## General

### Q: What is observability?
**A**: Observability is the ability to understand the internal state of a system by examining its external outputs. The three pillars are metrics (what is happening), traces (why it is happening), and logs (what exactly happened).

### Q: Why use three separate backends (Prometheus, Tempo, Loki) instead of one?
**A**: Each backend is optimized for its data type. Prometheus excels at time-series metrics, Tempo is designed for high-volume trace storage, and Loki efficiently indexes log metadata without full-text indexing. Grafana unifies them in a single UI.

### Q: Why use code-based instrumentation instead of zero-code?
**A**: Code-based instrumentation allows adding exemplars to metrics, which enables the metrics-to-traces correlation. Zero-code instrumentation does not support exemplars, so you would lose this powerful debugging capability.

### Q: Why are log levels set to ERROR in the demo endpoints?
**A**: The demo uses `logging.error()` to ensure logs are visible at the default logging level. In production, you would use appropriate levels (DEBUG, INFO, WARNING, ERROR) based on the significance of each message.

### Q: Can I use this setup in production?
**A**: This project is a demo/reference architecture. For production use, you would need to:
- Add persistent storage volumes for Prometheus, Tempo, and Loki
- Configure proper authentication and authorization
- Set up alerting rules
- Scale services horizontally
- Use a proper secrets management solution
- Configure TLS for all communications

## Technical

### Q: Why does the /metrics endpoint use OpenMetrics format?
**A**: Standard Prometheus format does not support exemplars. The OpenMetrics format (via `prometheus_client.openmetrics.exposition`) is required to expose trace IDs alongside metrics data points.

### Q: Why is Tempo configured with endpoint 0.0.0.0 instead of localhost?
**A**: Starting with Tempo 2.7, OTLP receivers default to localhost for security. Since the FastAPI containers need to reach Tempo over the Docker network (not localhost), we explicitly bind to 0.0.0.0.

### Q: What is the purpose of the inject() function in the /chain endpoint?
**A**: `inject()` adds the W3C Trace Context headers (traceparent, tracestate) to outgoing HTTP requests. Without it, each downstream service would start a new trace instead of continuing the existing one, breaking the distributed trace chain.

### Q: Why use $$ (double dollar sign) in the Docker Compose file?
**A**: Docker Compose uses $ for variable substitution. To include a literal $ in configuration values (like Loki regex patterns or Grafana derived field URLs), you must escape it as $$.
