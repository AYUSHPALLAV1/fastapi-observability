# API Reference

## FastAPI Application Endpoints

All three application instances (app-a, app-b, app-c) share the same codebase and expose identical endpoints.

---

### GET /

**Description**: Root endpoint, returns a simple greeting.

**Response**:
```json
{
    "Hello": "World"
}
```

**Status Code**: 200 OK

**Logging**: Logs "Hello World" at ERROR level (for demonstration purposes)

**Tracing**: Automatically instrumented by `FastAPIInstrumentor`

---

### GET /items/{item_id}

**Description**: Returns the requested item ID with an optional query parameter.

**Path Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `item_id` | int | Yes | The ID of the item to retrieve |

**Query Parameters**:
| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `q` | string | No | Optional search query |

**Response**:
```json
{
    "item_id": 42,
    "q": "search_term"
}
```

**Status Code**: 200 OK

**Example**: `GET /items/42?q=test`

---

### GET /io_task

**Description**: Simulates an I/O-bound task by sleeping for 1 second.

**Response**:
```json
"IO bound task finish!"
```

**Status Code**: 200 OK

**Latency**: ~1 second (fixed `time.sleep(1)`)

**Use Case**: Demonstrates how I/O-bound tasks appear in traces and metrics

---

### GET /cpu_task

**Description**: Simulates a CPU-bound task by performing 1000 cube calculations.

**Response**:
```json
"CPU bound task finish!"
```

**Status Code**: 200 OK

**Latency**: Very fast (simple arithmetic loop)

**Use Case**: Demonstrates how CPU-bound tasks appear in traces and metrics

---

### GET /random_status

**Description**: Returns a random HTTP status code for testing error rate metrics.

**Response**:
```json
{
    "path": "/random_status"
}
```

**Status Codes**: Randomly chosen from [200, 200, 300, 400, 500]
- 200 OK: 40% probability
- 300 Redirect: 20% probability
- 400 Bad Request: 20% probability
- 500 Internal Server Error: 20% probability

**Use Case**: Generates varied status codes for testing error rate dashboards

---

### GET /random_sleep

**Description**: Sleeps for a random duration between 0 and 5 seconds.

**Response**:
```json
{
    "path": "/random_sleep"
}
```

**Status Code**: 200 OK

**Latency**: 0-5 seconds (random `time.sleep(randint(0, 5))`)

**Use Case**: Generates varied latency patterns for histogram visualization

---

### GET /error_test

**Description**: Intentionally raises a ValueError exception.

**Response**: HTTP 500 Internal Server Error

**Exception**: `ValueError("value error")`

**Use Case**: Tests exception tracking metrics and error handling in traces

---

### GET /chain

**Description**: Demonstrates distributed tracing by calling multiple services sequentially.

**Call Chain**:
1. Calls `GET /` on itself (localhost:8000)
2. Calls `GET /io_task` on app-b (TARGET_ONE_HOST:8000)
3. Calls `GET /cpu_task` on app-c (TARGET_TWO_HOST:8000)

**Trace Propagation**: Uses `opentelemetry.propagate.inject(headers)` to inject trace context (W3C `traceparent` header) into outgoing requests.

**Response**:
```json
{
    "path": "/chain"
}
```

**Status Code**: 200 OK

**Use Case**: Demonstrates end-to-end distributed tracing across three services

---

### GET /metrics

**Description**: Prometheus metrics endpoint in OpenMetrics format.

**Response**: Plain text OpenMetrics format with exemplars

**Content-Type**: `application/openmetrics-text; version=1.0.0; charset=utf-8`

**Metrics Exposed**:

| Metric | Type | Labels |
|--------|------|--------|
| `fastapi_app_info` | gauge | app_name |
| `fastapi_requests_total` | counter | method, path, app_name |
| `fastapi_responses_total` | counter | method, path, status_code, app_name |
| `fastapi_requests_duration_seconds` | histogram | method, path, app_name |
| `fastapi_exceptions_total` | counter | method, path, exception_type, app_name |
| `fastapi_requests_in_progress` | gauge | method, path, app_name |

**Note**: The `/metrics` endpoint itself is excluded from metrics collection by the `is_handled_path` check in `PrometheusMiddleware` and filtered from access logs by `EndpointFilter`.

---

## Service Ports

| Service | URL |
|---------|-----|
| app-a | http://localhost:8000 |
| app-b | http://localhost:8001 |
| app-c | http://localhost:8002 |
| Grafana | http://localhost:3000 (admin/admin) |
| Prometheus | http://localhost:9090 |
| Loki | http://localhost:3100 |
| Tempo (gRPC) | localhost:4317 |
| Tempo (HTTP) | localhost:4318 |
