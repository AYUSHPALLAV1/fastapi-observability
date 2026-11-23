# Technology Stack Reference

## Complete Technology Stack

This document provides an exhaustive reference of every technology, library, tool, and protocol used in this project.

---

## Application Layer

### FastAPI (v0.115.12)
- **What**: Modern, fast (high-performance) Python web framework for building APIs
- **Why**: Built on Starlette (ASGI) and Pydantic, it provides automatic OpenAPI docs, async support, type checking, and excellent performance
- **Role in Project**: Core application framework for all three microservices
- **Website**: https://fastapi.tiangolo.com/

### Starlette (v0.46.2)
- **What**: Lightweight ASGI framework/toolkit
- **Why**: FastAPI is built on top of Starlette; we use Starlette's middleware system (`BaseHTTPMiddleware`) for the Prometheus metrics middleware
- **Role in Project**: Provides middleware, routing, request/response handling
- **Website**: https://www.starlette.io/

### Pydantic (v2.11.4)
- **What**: Data validation using Python type annotations
- **Why**: FastAPI uses Pydantic for request/response validation and serialization
- **Role in Project**: Implicit dependency — handles data validation in FastAPI
- **Website**: https://docs.pydantic.dev/

### Uvicorn (v0.34.2)
- **What**: Lightning-fast ASGI server implementation
- **Why**: Production-grade ASGI server that runs the FastAPI application
- **Role in Project**: Serves the application, provides access logging with custom format
- **Website**: https://www.uvicorn.org/

### HTTPX (v0.28.1)
- **What**: Async-capable HTTP client for Python
- **Why**: Used for making async HTTP calls between services in the `/chain` endpoint
- **Role in Project**: Inter-service communication with trace context propagation
- **Website**: https://www.python-httpx.org/

---

## Tracing Layer

### OpenTelemetry Python SDK (v1.33.0)
- **What**: Vendor-neutral observability framework for generating, collecting, and exporting telemetry data
- **Why**: Industry-standard SDK for distributed tracing instrumentation
- **Role in Project**: Core tracing infrastructure — creates spans, propagates context, exports to Tempo

#### OpenTelemetry Components Used

| Package | Version | Purpose |
|---------|---------|---------|
| `opentelemetry-api` | 1.33.0 | Core API interfaces (Tracer, Span, Context) |
| `opentelemetry-sdk` | 1.33.0 | SDK implementation (TracerProvider, SpanProcessor) |
| `opentelemetry-exporter-otlp-proto-grpc` | 1.33.0 | Exports spans to Tempo via gRPC OTLP protocol |
| `opentelemetry-instrumentation-fastapi` | 0.54b0 | Auto-instruments FastAPI request/response spans |
| `opentelemetry-instrumentation-logging` | 0.54b0 | Injects trace_id/span_id into Python log records |
| `opentelemetry-distro` | 0.54b0 | Distribution package with common defaults |
| `opentelemetry-semantic-conventions` | 0.54b0 | Standard attribute names for spans |
| `opentelemetry-instrumentation-asgi` | 0.54b0 | Base ASGI instrumentation (used by FastAPI instrumentor) |
| `opentelemetry-util-http` | 0.54b0 | HTTP utility functions for instrumentation |

### Grafana Tempo (v2.7.2)
- **What**: High-scale distributed tracing backend
- **Why**: Cost-effective trace storage that integrates natively with Grafana
- **Role in Project**: Receives OTLP spans via gRPC, stores traces, serves trace queries to Grafana
- **Website**: https://grafana.com/oss/tempo/

### OTLP Protocol
- **What**: OpenTelemetry Protocol — the standard wire protocol for telemetry data
- **Why**: Vendor-neutral, supports both gRPC and HTTP transport
- **Role in Project**: Carries span data from FastAPI apps to Tempo over gRPC (port 4317)

---

## Metrics Layer

### Prometheus Python Client (v0.21.1)
- **What**: Official Python client library for Prometheus
- **Why**: Provides Counter, Gauge, Histogram metric types with exemplar support
- **Role in Project**: Defines and records application metrics, exposes `/metrics` endpoint in OpenMetrics format
- **Website**: https://github.com/prometheus/client_python

#### Metric Types Used

| Type | Name | Purpose |
|------|------|---------|
| Gauge | `fastapi_app_info` | Application lifecycle indicator |
| Counter | `fastapi_requests_total` | Total request count by method/path |
| Counter | `fastapi_responses_total` | Total response count by method/path/status |
| Histogram | `fastapi_requests_duration_seconds` | Request duration distribution (with exemplars) |
| Counter | `fastapi_exceptions_total` | Exception count by type |
| Gauge | `fastapi_requests_in_progress` | Currently processing requests |

### Prometheus Server (v3.3.1)
- **What**: Open-source monitoring and alerting toolkit
- **Why**: Industry-standard metrics collection with pull-based scraping model
- **Role in Project**: Scrapes `/metrics` from all three apps every 5 seconds, stores time-series data, serves queries to Grafana
- **Configuration**: `--enable-feature=exemplar-storage` flag enables exemplar storage
- **Website**: https://prometheus.io/

### OpenMetrics Format
- **What**: Evolved Prometheus exposition format that supports exemplars
- **Why**: Standard `prometheus_client` format doesn't expose exemplars — OpenMetrics does
- **Role in Project**: The `/metrics` endpoint uses `prometheus_client.openmetrics.exposition.generate_latest()` specifically to include exemplars with trace IDs

---

## Logging Layer

### Grafana Loki (v3.5.0)
- **What**: Log aggregation system designed for efficiency
- **Why**: Loki indexes only metadata (labels), not log content, making it cost-effective
- **Role in Project**: Receives, stores, and queries logs from all containers
- **Website**: https://grafana.com/oss/loki/

### Loki Docker Driver (v3.3.2)
- **What**: Docker logging plugin that sends container logs directly to Loki
- **Why**: No sidecar or agent needed — logs flow from Docker daemon directly to Loki
- **Role in Project**: Captures stdout/stderr from all containers, applies multiline processing and regex extraction
- **Configuration**: YAML anchor `x-logging` in docker-compose.yaml defines shared logging config

### Python Logging Module
- **What**: Python standard library logging
- **Why**: Universal Python logging interface
- **Role in Project**: Application code uses `logging.error()`, `logging.info()`, `logging.critical()` for structured output

---

## Visualization Layer

### Grafana (v12.0.0)
- **What**: Open-source analytics and monitoring platform
- **Why**: Best-in-class visualization with native support for Tempo, Prometheus, and Loki
- **Role in Project**: Provides unified UI for traces, metrics, and logs with cross-correlation
- **Website**: https://grafana.com/

#### Grafana Features Used
- **Data Source Provisioning**: Automatic configuration via `etc/grafana/datasource.yml`
- **Dashboard Provisioning**: Pre-built dashboard via `etc/dashboards/`
- **Exemplar Links**: Click trace ID in metrics to jump to Tempo trace
- **Derived Fields**: Extract trace ID from Loki logs to create Tempo links
- **Trace-to-Logs**: Navigate from Tempo spans to Loki logs filtered by trace ID

---

## Infrastructure Layer

### Docker
- **What**: Container runtime platform
- **Why**: Ensures consistent environments, easy deployment, service isolation
- **Role in Project**: All 7 services run as Docker containers
- **Image Base**: `python:3.12` for FastAPI apps

### Docker Compose
- **What**: Multi-container orchestration tool
- **Why**: Single-command deployment of the entire stack
- **Role in Project**: Defines all services, networking, volumes, environment variables, and logging configuration
- **Features Used**: YAML anchors/aliases for DRY logging config, volume mounts for configuration

### uv
- **What**: Ultra-fast Python package installer and resolver (by Astral)
- **Why**: 10-100x faster than pip for installing Python packages
- **Role in Project**: Installs Python dependencies in the Docker build
- **Website**: https://github.com/astral-sh/uv

---

## Transport Layer

### gRPC (via grpcio v1.71.0)
- **What**: High-performance RPC framework by Google
- **Why**: Efficient binary protocol for transmitting telemetry data
- **Role in Project**: Transports OTLP trace spans from apps to Tempo

### Protocol Buffers (protobuf v5.29.4)
- **What**: Language-neutral data serialization format
- **Why**: OTLP messages are encoded as Protocol Buffers over gRPC
- **Role in Project**: Serialization layer for trace data

---

## Load Testing Tools

### Locust
- **What**: Python-based load testing framework
- **Why**: Easy to write test scenarios in Python, provides web UI
- **Role in Project**: Generates weighted traffic across all endpoints
- **Config**: `locustfile.py`

### k6
- **What**: Modern load testing tool by Grafana Labs
- **Why**: JavaScript-based scenarios, excellent performance
- **Role in Project**: Iterates all servers × all endpoints
- **Config**: `k6-script.js`

### siege
- **What**: HTTP load testing and benchmarking utility
- **Why**: Simple CLI tool for quick load tests
- **Role in Project**: Runs concurrent requests against app-a endpoints
- **Config**: `request-script.sh`

---

## CI/CD

### GitHub Actions
- **What**: CI/CD platform integrated with GitHub
- **Why**: Automates Docker image building and publishing
- **Role in Project**: Builds multi-arch Docker images (amd64/arm64) on push to main
- **Config**: `.github/workflows/build.yaml`

### GitHub Container Registry (ghcr.io)
- **What**: Docker container registry hosted by GitHub
- **Why**: Free for public repos, integrated with GitHub
- **Role in Project**: Hosts the pre-built FastAPI app Docker image at `ghcr.io/blueswen/fastapi-observability/app:latest`

---

## Protocols & Standards

| Protocol/Standard | Used For |
|-------------------|----------|
| HTTP/1.1 | Inter-service communication, Prometheus scraping, Grafana queries |
| gRPC (HTTP/2) | OTLP span export from apps to Tempo |
| OTLP (OpenTelemetry Protocol) | Trace span wire format |
| OpenMetrics | Metrics exposition format with exemplar support |
| W3C Trace Context (`traceparent`) | Distributed trace context propagation header |
| JSON | FastAPI API responses |
| YAML | Docker Compose, Prometheus, Tempo, Grafana configuration |
| Protobuf | Serialization for gRPC/OTLP messages |
