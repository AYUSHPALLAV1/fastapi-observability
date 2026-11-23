# Configuration Reference

## Environment Variables

The FastAPI application is configured entirely through environment variables, making it suitable for containerized deployments.

| Variable | Default Value | Description |
|----------|---------------|-------------|
| `APP_NAME` | `"app"` | Service name used in traces (service.name attribute), metrics labels, and log identification |
| `EXPOSE_PORT` | `8000` | Port on which Uvicorn listens for incoming HTTP requests |
| `OTLP_GRPC_ENDPOINT` | `"tempo:4317"` | gRPC endpoint of the OpenTelemetry collector (Tempo) for trace export |
| `TARGET_ONE_HOST` | `"app-b"` | Hostname of the first target service called by the `/chain` endpoint |
| `TARGET_TWO_HOST` | `"app-c"` | Hostname of the second target service called by the `/chain` endpoint |

## Docker Compose Configuration

### Loki Docker Driver (x-logging anchor)

```yaml
x-logging: &default-logging
  driver: loki
  options:
    loki-url: 'http://localhost:3100/api/prom/push'
    loki-pipeline-stages: |
      - multiline:
          firstline: '^\d{4}-\d{2}-\d{2} \d{1,2}:\d{2}:\d{2}'
          max_wait_time: 3s
      - regex:
          expression: '^(?P<time>\d{4}-\d{2}-\d{2} \d{1,2}:\d{2}:\d{2},\d{3}) (?P<message>(?s:.*))$$'
```

**Pipeline Stages**:
1. **Multiline**: Groups log lines that start with a timestamp pattern into a single log entry (handles Python tracebacks)
2. **Regex**: Extracts timestamp and message from the combined log line

### Service Definitions

Each FastAPI app service uses:
- Pre-built image from GitHub Container Registry
- Loki logging via YAML alias `*default-logging`
- Environment variable for unique service name
- Dependency on Loki service

### Volume Mounts

| Service | Host Path | Container Path | Purpose |
|---------|-----------|----------------|---------|
| Prometheus | `./etc/prometheus` | `/workspace` | Prometheus configuration |
| Tempo | `./etc/tempo/tempo.yml` | `/etc/tempo.yml` | Tempo configuration |
| Grafana | `./etc/grafana/` | `/etc/grafana/provisioning/datasources` | Data source provisioning |
| Grafana | `./etc/dashboards.yaml` | `/etc/grafana/provisioning/dashboards/dashboards.yaml` | Dashboard provisioning config |
| Grafana | `./etc/dashboards` | `/etc/grafana/dashboards` | Dashboard JSON files |

## Prometheus Configuration

**File**: `etc/prometheus/prometheus.yml`

### Global Settings
- **Scrape Interval**: 15 seconds (default)
- **Evaluation Interval**: 15 seconds (rule evaluation)

### Scrape Jobs

| Job Name | Target | Interval | Description |
|----------|--------|----------|-------------|
| `prometheus` | `localhost:9090` | 15s | Prometheus self-monitoring |
| `app-a` | `app-a:8000` | 5s | FastAPI app-a metrics |
| `app-b` | `app-b:8000` | 5s | FastAPI app-b metrics |
| `app-c` | `app-c:8000` | 5s | FastAPI app-c metrics |

### Important Flag
Prometheus is started with `--enable-feature=exemplar-storage` to support storing trace ID exemplars attached to histogram and counter metrics.

## Tempo Configuration

**File**: `etc/tempo/tempo.yml`

### OTLP Receivers
- **gRPC**: Listens on `0.0.0.0:4317` (explicitly set because Tempo 2.7+ defaults to localhost for security)
- **HTTP**: Listens on `0.0.0.0:4318`

### Storage
- Backend: local filesystem
- Path: `/var/tempo` (inside container)

### Command-line Flags
```
-config.file=/etc/tempo.yml
--target=all
--storage.trace.backend=local
--storage.trace.local.path=/var/tempo
--auth.enabled=false
```

## Grafana Data Sources

**File**: `etc/grafana/datasource.yml`

### Prometheus Data Source
- **UID**: `prometheus`
- **URL**: `http://prometheus:9090`
- **Default**: Yes
- **HTTP Method**: POST
- **Exemplar Configuration**: Links `TraceID` exemplar label to Tempo data source

### Tempo Data Source
- **UID**: `tempo`
- **URL**: `http://tempo`
- **Trace-to-Logs**: Configured to link to Loki
  - Filters by Trace ID: Yes
  - Filters by Span ID: No
  - Tag mapping: `service.name` → `compose_service` (Loki label)

### Loki Data Source
- **UID**: `loki`
- **URL**: `http://loki:3100`
- **Derived Fields**: Extracts `TraceID` from logs using regex `(?:trace_id)=(\w+)` and creates Tempo link

## Grafana Dashboard

**File**: `etc/dashboards/fastapi-observability.json`
**Provisioner**: `etc/dashboards.yaml`

The dashboard is auto-loaded by Grafana on startup and is also available publicly on [Grafana Dashboards (ID: 16110)](https://grafana.com/grafana/dashboards/16110).

## Log Format

The application uses a custom log format that includes OpenTelemetry trace context:

```
%(asctime)s %(levelname)s [%(name)s] [%(filename)s:%(lineno)d] [trace_id=%(otelTraceID)s span_id=%(otelSpanID)s resource.service.name=%(otelServiceName)s] - %(message)s
```

**Fields**:
| Field | Source | Description |
|-------|--------|-------------|
| `asctime` | Python logging | Timestamp |
| `levelname` | Python logging | Log level (INFO, ERROR, etc.) |
| `name` | Python logging | Logger name |
| `filename:lineno` | Python logging | Source file and line number |
| `otelTraceID` | OpenTelemetry LoggingInstrumentor | 32-character hex trace ID |
| `otelSpanID` | OpenTelemetry LoggingInstrumentor | 16-character hex span ID |
| `otelServiceName` | OpenTelemetry LoggingInstrumentor | Service name from Resource |
| `message` | Python logging | Log message content |
