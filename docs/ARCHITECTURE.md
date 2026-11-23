# Architecture Documentation

## System Architecture

This project follows a microservices architecture with a centralized observability stack. All services are containerized and orchestrated using Docker Compose.

```
                    ┌─────────────────────────────────────────────────┐
                    │              Load Generators                     │
                    │   (siege / locust / k6 / curl)                  │
                    └───────┬──────────┬──────────┬───────────────────┘
                            │          │          │
                     HTTP   │   HTTP   │   HTTP   │
                            ▼          ▼          ▼
                    ┌──────────┐ ┌──────────┐ ┌──────────┐
                    │  app-a   │ │  app-b   │ │  app-c   │
                    │  :8000   │ │  :8001   │ │  :8002   │
                    │ FastAPI  │ │ FastAPI  │ │ FastAPI  │
                    └──┬─┬─┬──┘ └──┬─┬─┬──┘ └──┬─┬─┬──┘
                       │ │ │       │ │ │       │ │ │
              gRPC     │ │ │       │ │ │       │ │ │    HTTP scrape
        ┌──────────────┘ │ └──┐    │ │ │    ┌──┘ │ └──────────────┐
        │       Logs     │    │    │ │ │    │    │    Logs        │
        ▼     (Docker    │    ▼    │ │ │    ▼    │  (Docker       ▼
   ┌─────────┐ Driver)   │  ┌─────┤ │ ├────┐    │  Driver)  ┌──────────┐
   │  Tempo  │◄──────────┘  │Loki │ │ │    │    └──────────►│Prometheus│
   │  :4317  │              │:3100│ │ │    │               │  :9090   │
   │ Traces  │              │Logs │ │ │    │               │ Metrics  │
   └────┬────┘              └──┬──┘ │ │    │               └────┬─────┘
        │                      │    │ │    │                    │
        │         ┌────────────┘    │ │    └────────────────┐   │
        │         │                 │ │                     │   │
        ▼         ▼                 │ │                     ▼   ▼
   ┌──────────────────────────────────────────────────────────────┐
   │                        Grafana :3000                          │
   │  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────┐  │
   │  │ Tempo Panel  │  │ Loki Panel  │  │ Prometheus Panel    │  │
   │  │ (Traces)     │  │ (Logs)      │  │ (Metrics+Exemplars) │  │
   │  └──────┬───────┘  └──────┬──────┘  └──────────┬──────────┘  │
   │         │                 │                     │             │
   │         └────── Cross-Correlation ──────────────┘             │
   │         Metrics→Traces  Traces→Logs  Logs→Traces             │
   └──────────────────────────────────────────────────────────────┘
```

## Service Components

### Application Layer

| Service | Container Name | Internal Port | External Port | Purpose |
|---------|---------------|---------------|---------------|---------|
| FastAPI App A | app-a | 8000 | 8000 | Primary application, initiates chain calls |
| FastAPI App B | app-b | 8000 | 8001 | Secondary service, handles I/O tasks |
| FastAPI App C | app-c | 8000 | 8002 | Tertiary service, handles CPU tasks |

### Observability Layer

| Service | Container Name | Port(s) | Purpose |
|---------|---------------|---------|---------|
| Grafana Tempo | tempo | 4317 (gRPC), 4318 (HTTP) | Distributed tracing backend |
| Prometheus | prometheus | 9090 | Metrics collection and storage |
| Grafana Loki | loki | 3100 | Log aggregation backend |
| Grafana | grafana | 3000 | Visualization and dashboards |

## Data Flow

### Trace Data Flow
1. FastAPI app receives HTTP request
2. `FastAPIInstrumentor` creates a span automatically
3. `PrometheusMiddleware` runs, OpenTelemetry captures timing
4. For `/chain` endpoint, `inject(headers)` adds trace context to outgoing HTTP headers
5. `BatchSpanProcessor` batches spans and sends to Tempo via `OTLPSpanExporter` (gRPC on port 4317)
6. Tempo stores spans and makes them queryable by trace ID

### Metrics Data Flow
1. `PrometheusMiddleware` intercepts every request
2. Records counters (requests, responses, exceptions) and histograms (duration)
3. Attaches trace ID as an exemplar to histogram observations
4. Prometheus scrapes `/metrics` endpoint every 5 seconds
5. Metrics are stored in Prometheus time-series database
6. Grafana queries Prometheus and displays dashboards with exemplar links

### Log Data Flow
1. Application logs using Python `logging` module
2. `LoggingInstrumentor` injects trace_id, span_id, service.name into log format
3. Uvicorn outputs formatted logs to stdout
4. Loki Docker Driver captures container stdout/stderr
5. Logs are pushed to Loki with multiline processing and regex extraction
6. Grafana queries Loki and displays logs with derived TraceID links

## Network Communication

### Internal Docker Network
All services communicate on the default Docker Compose bridge network:
- Services reference each other by container name (e.g., `app-b`, `tempo`, `prometheus`)
- No explicit network configuration needed — Docker Compose creates one automatically

### External Access Points
- `localhost:3000` — Grafana UI (login: admin/admin)
- `localhost:8000` — app-a API
- `localhost:8001` — app-b API
- `localhost:8002` — app-c API
- `localhost:9090` — Prometheus UI
- `localhost:3100` — Loki API

## Cross-Service Communication

### The `/chain` Endpoint
The `/chain` endpoint on app-a demonstrates distributed tracing:

```
Client → app-a:/chain
           ├─→ app-a:/          (self-call)
           ├─→ app-b:/io_task   (cross-service, I/O simulation)
           └─→ app-c:/cpu_task  (cross-service, CPU simulation)
```

Trace context is propagated via HTTP headers using `opentelemetry.propagate.inject()`, ensuring all spans share the same trace ID.
