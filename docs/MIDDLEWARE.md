# Middleware Documentation

## PrometheusMiddleware

The `PrometheusMiddleware` class (defined in `fastapi_app/utils.py`) is a custom Starlette middleware that intercepts every HTTP request to collect Prometheus metrics.

### Class Definition

```python
class PrometheusMiddleware(BaseHTTPMiddleware):
    def __init__(self, app: ASGIApp, app_name: str = "fastapi-app") -> None:
        super().__init__(app)
        self.app_name = app_name
        INFO.labels(app_name=self.app_name).inc()
```

### Constructor
- Accepts `app_name` parameter to tag all metrics with the service name
- Increments `fastapi_app_info` gauge on initialization (tracks active instances)

### Request Processing Flow

```
Request Arrives
       │
       ▼
┌─────────────────┐
│ get_path()       │  Determine if the path matches a defined route
│ Check if handled │
└─────┬───────────┘
      │
      ├── Not Handled → Pass through (no metrics)
      │
      ▼ Handled
┌─────────────────┐
│ REQUESTS_IN_    │  Increment in-progress gauge
│ PROGRESS.inc()  │
│ REQUESTS.inc()  │  Increment request counter
└─────┬───────────┘
      │
      ▼
┌─────────────────┐
│ call_next()      │  Execute the actual endpoint
│ (time measured)  │
└─────┬───────────┘
      │
      ├── Exception? → EXCEPTIONS.inc(), re-raise
      │
      ▼ Success
┌─────────────────┐
│ Get trace_id     │  Extract from current OpenTelemetry span
│ Record histogram │  Duration with TraceID exemplar
└─────┬───────────┘
      │
      ▼
┌─────────────────┐
│ RESPONSES.inc()  │  Increment response counter with status code
│ REQUESTS_IN_    │  Decrement in-progress gauge
│ PROGRESS.dec()  │
└─────────────────┘
```

### Path Resolution

The `get_path()` static method determines the route template for a request:

```python
@staticmethod
def get_path(request: Request) -> Tuple[str, bool]:
    for route in request.app.routes:
        match, child_scope = route.matches(request.scope)
        if match == Match.FULL:
            return route.path, True
    return request.url.path, False
```

- Returns the **route template** (e.g., `/items/{item_id}`) not the actual path (`/items/42`)
- This prevents high-cardinality metric labels (each unique item_id would create a new time series)
- Unmatched paths return `False` for `is_handled_path`, and the middleware passes through without metrics

### Exemplar Attachment

The key innovation in this middleware is attaching trace IDs as exemplars to histogram metrics:

```python
span = trace.get_current_span()
trace_id = trace.format_trace_id(span.get_span_context().trace_id)
REQUESTS_PROCESSING_TIME.labels(...).observe(
    after_time - before_time,
    exemplar={'TraceID': trace_id}
)
```

This creates a bridge between metrics and traces — when viewing a histogram in Grafana, you can click an exemplar to jump directly to the corresponding trace in Tempo.

## Metrics Endpoint

The `/metrics` endpoint uses OpenMetrics format specifically to expose exemplars:

```python
from prometheus_client.openmetrics.exposition import CONTENT_TYPE_LATEST, generate_latest

def metrics(request: Request) -> Response:
    return Response(
        generate_latest(REGISTRY),
        headers={"Content-Type": CONTENT_TYPE_LATEST}
    )
```

**Critical Note**: Using `prometheus_client.generate_latest` (standard format) instead of `prometheus_client.openmetrics.exposition.generate_latest` would silently drop all exemplars. The OpenMetrics format is essential.

## EndpointFilter

A simple logging filter that suppresses Uvicorn access log entries for the `/metrics` endpoint:

```python
class EndpointFilter(logging.Filter):
    def filter(self, record: logging.LogRecord) -> bool:
        return record.getMessage().find("GET /metrics") == -1
```

This prevents the logs from being flooded with Prometheus scrape requests (every 5 seconds × 3 services = 36 log entries/minute just for scraping).
