# Changelog

All notable changes to this project will be documented in this file.

## [1.0.0] - 2024-01-01

### Added
- FastAPI application with observability instrumentation
- OpenTelemetry tracing with Tempo backend
- Prometheus metrics with exemplar support
- Loki log aggregation via Docker Driver
- Grafana dashboards and data source provisioning

### Infrastructure
- Docker Compose for multi-service orchestration
- Pre-configured Prometheus scrape jobs
- Tempo OTLP receiver configuration
- Grafana auto-provisioning for data sources and dashboards

### Testing
- siege-based load testing script
- Locust load testing configuration
- k6 load testing script
- Manual trace injection script

### CI/CD
- GitHub Actions workflow for multi-arch Docker builds
- Automatic push to GitHub Container Registry
