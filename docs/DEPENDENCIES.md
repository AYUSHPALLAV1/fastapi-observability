# Dependencies Documentation

## Python Dependencies

### Core Application Dependencies

| Package | Version | Purpose | Category |
|---------|---------|---------|----------|
| `fastapi` | 0.115.12 | Web framework for building APIs | Application |
| `uvicorn` | 0.34.2 | ASGI server to run FastAPI | Server |
| `httpx` | 0.28.1 | Async HTTP client for inter-service calls | HTTP Client |
| `pydantic` | 2.11.4 | Data validation (FastAPI dependency) | Validation |
| `starlette` | 0.46.2 | ASGI toolkit (FastAPI dependency) | Framework |

### OpenTelemetry Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `opentelemetry-api` | 1.33.0 | Core tracing API interfaces |
| `opentelemetry-sdk` | 1.33.0 | Tracing SDK implementation |
| `opentelemetry-distro` | 0.54b0 | Distribution with common defaults |
| `opentelemetry-exporter-otlp` | 1.33.0 | Meta-package for OTLP exporters |
| `opentelemetry-exporter-otlp-proto-grpc` | 1.33.0 | gRPC OTLP exporter |
| `opentelemetry-exporter-otlp-proto-http` | 1.33.0 | HTTP OTLP exporter (included but not used) |
| `opentelemetry-exporter-otlp-proto-common` | 1.33.0 | Common OTLP protobuf definitions |
| `opentelemetry-instrumentation` | 0.54b0 | Base instrumentation utilities |
| `opentelemetry-instrumentation-asgi` | 0.54b0 | ASGI instrumentation |
| `opentelemetry-instrumentation-fastapi` | 0.54b0 | FastAPI auto-instrumentation |
| `opentelemetry-instrumentation-logging` | 0.54b0 | Logging trace context injection |
| `opentelemetry-proto` | 1.33.0 | OTLP protobuf definitions |
| `opentelemetry-semantic-conventions` | 0.54b0 | Standard span attribute names |
| `opentelemetry-util-http` | 0.54b0 | HTTP utility functions |

### Metrics Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `prometheus-client` | 0.21.1 | Prometheus metrics client with exemplar support |

### Transport Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `grpcio` | 1.71.0 | gRPC framework for OTLP export |
| `protobuf` | 5.29.4 | Protocol Buffers serialization |
| `googleapis-common-protos` | 1.70.0 | Common Google API protobuf types |

### Utility Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| `anyio` | 4.9.0 | Asynchronous compatibility layer |
| `asgiref` | 3.8.1 | ASGI reference implementation |
| `certifi` | 2025.4.26 | SSL certificate verification |
| `charset-normalizer` | 3.4.2 | Character encoding detection |
| `click` | 8.2.0 | CLI framework (Uvicorn dependency) |
| `deprecated` | 1.2.18 | Deprecation decorator |
| `h11` | 0.16.0 | HTTP/1.1 protocol implementation |
| `httpcore` | 1.0.9 | Low-level HTTP client (httpx dependency) |
| `idna` | 3.10 | Internationalized domain names |
| `importlib-metadata` | 8.6.1 | Package metadata access |
| `packaging` | 25.0 | Version parsing utilities |
| `pydantic-core` | 2.33.2 | Pydantic core validation engine (Rust) |
| `requests` | 2.32.3 | HTTP library (may be used by OTel internals) |
| `sniffio` | 1.3.1 | Async library detection |
| `typing-extensions` | 4.13.2 | Extended typing support |
| `typing-inspection` | 0.4.0 | Runtime type inspection |
| `urllib3` | 2.4.0 | HTTP client library |
| `wrapt` | 1.17.2 | Decorator/wrapper utilities |
| `zipp` | 3.21.0 | Zipfile path utilities |

## Docker Images

| Image | Version | Purpose |
|-------|---------|---------|
| `python:3.12` | 3.12 | Base image for FastAPI app |
| `grafana/loki` | 3.5.0 | Log aggregation backend |
| `prom/prometheus` | v3.3.1 | Metrics collection |
| `grafana/tempo` | 2.7.2 | Distributed tracing backend |
| `grafana/grafana` | 12.0.0 | Visualization platform |
| `grafana/loki-docker-driver` | 3.3.2 | Docker logging plugin |

## Build Tools

| Tool | Purpose |
|------|---------|
| `uv` | Fast Python package installer (used in Dockerfile) |
| `Docker Buildx` | Multi-architecture Docker builds (CI/CD) |

## Total Dependency Count

- **Direct Python dependencies**: 8 (defined in `pyproject.toml`)
- **Transitive Python dependencies**: 43 (pinned in `requirements.txt`)
- **Docker images**: 5 (application + infrastructure)
- **Docker plugins**: 1 (Loki Docker Driver)
