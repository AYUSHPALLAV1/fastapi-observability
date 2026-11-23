# Frequently Asked Questions

## General

### Q: What is observability?
**A**: Observability is the ability to understand the internal state of a system by examining its external outputs. The three pillars are metrics (what is happening), traces (why it is happening), and logs (what exactly happened).

### Q: Why use three separate backends (Prometheus, Tempo, Loki) instead of one?
**A**: Each backend is optimized for its data type. Prometheus excels at time-series metrics, Tempo is designed for high-volume trace storage, and Loki efficiently indexes log metadata without full-text indexing. Grafana unifies them in a single UI.

### Q: Why use code-based instrumentation instead of zero-code?
**A**: Code-based instrumentation allows adding exemplars to metrics, which enables the metrics-to-traces correlation. Zero-code instrumentation does not support exemplars, so you would lose this powerful debugging capability.
