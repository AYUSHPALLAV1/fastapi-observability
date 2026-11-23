# Distributed Tracing Documentation

## Overview

This project uses OpenTelemetry for distributed tracing, with Grafana Tempo as the trace backend. Every HTTP request to any FastAPI service generates a trace span, and cross-service calls share the same trace ID.

## OpenTelemetry Setup

### Configuration Function

```python
def setting_otlp(app: ASGIApp, app_name: str, endpoint: str, log_correlation: bool = True) -> None:
    # 1. Create a Resource with service name
    resource = Resource.create(attributes={
        "service.name": app_name
    })

    # 2. Create and set TracerProvider
    tracer = TracerProvider(resource=resource)
    trace.set_tracer_provider(tracer)

    # 3. Add BatchSpanProcessor with OTLP gRPC exporter
    tracer.add_span_processor(BatchSpanProcessor(
        OTLPSpanExporter(endpoint=endpoint, insecure=True)))

    # 4. Instrument logging (inject trace_id/span_id)
    if log_correlation:
        LoggingInstrumentor().instrument(set_logging_format=True)

    # 5. Instrument FastAPI app
    FastAPIInstrumentor.instrument_app(app, tracer_provider=tracer)
```

### Component Breakdown

#### Resource
- Defines service-level attributes that apply to all spans
- `service.name` is used by Tempo to identify and group spans by service

#### TracerProvider
- Central registry for creating tracers
- Associates the resource with all produced spans

#### BatchSpanProcessor
- Batches spans before sending to reduce network overhead
- Sends in configurable intervals (default: 5 seconds)
- Prevents span loss on application shutdown (flush on shutdown)

#### OTLPSpanExporter
- Serializes spans to OTLP protobuf format
- Sends via gRPC to Tempo (endpoint: `tempo:4317`)
- `insecure=True` disables TLS (appropriate for internal Docker network)

#### LoggingInstrumentor
- Overrides Python's default logging format
- Injects `otelTraceID`, `otelSpanID`, `otelServiceName` into every log record
- Enables log-to-trace correlation

#### FastAPIInstrumentor
- Automatically creates spans for every incoming HTTP request
- Captures HTTP method, URL, status code, and other attributes
- Creates child spans for ASGI lifecycle events

## Trace Context Propagation

### The W3C Trace Context Standard

OpenTelemetry uses the W3C Trace Context standard for propagating trace information across services. The trace context is transmitted via HTTP headers:

```
traceparent: 00-{trace_id}-{span_id}-{trace_flags}
```

Example:
```
traceparent: 00-df853039b602c93e641526aaa7d67b8c-339f2b7a83c7d606-01
```

| Field | Description |
|-------|-------------|
| `00` | Version |
| `df853039b602c93e641526aaa7d67b8c` | 32-hex-character trace ID |
| `339f2b7a83c7d606` | 16-hex-character parent span ID |
| `01` | Trace flags (01 = sampled) |

### inject() Function

In the `/chain` endpoint, `opentelemetry.propagate.inject()` adds the current trace context to outgoing HTTP request headers:

```python
from opentelemetry.propagate import inject

headers = {}
inject(headers)  # Adds 'traceparent' (and optionally 'tracestate') to headers

async with httpx.AsyncClient() as client:
    await client.get(f"http://{TARGET_ONE_HOST}:8000/io_task", headers=headers)
```

This ensures that:
1. app-b and app-c receive the same trace ID as app-a
2. Their spans appear as children of app-a's span
3. The entire distributed transaction is visible as a single trace in Tempo

## Span Hierarchy

For a `/chain` request, the span hierarchy looks like:

```
Trace: df853039b602c93e641526aaa7d67b8c
│
├── app-a: GET /chain (root span)
│   │
│   ├── app-a: GET /           (child span, self-call)
│   │   └── ASGI internal spans
│   │
│   ├── app-b: GET /io_task    (child span, cross-service)
│   │   └── ASGI internal spans
│   │
│   └── app-c: GET /cpu_task   (child span, cross-service)
│       └── ASGI internal spans
```

## Span Attributes

Each span automatically includes:

| Attribute | Example | Source |
|-----------|---------|--------|
| `service.name` | `app-a` | Resource configuration |
| `http.method` | `GET` | FastAPIInstrumentor |
| `http.url` | `http://app-a:8000/chain` | FastAPIInstrumentor |
| `http.status_code` | `200` | FastAPIInstrumentor |
| `http.scheme` | `http` | FastAPIInstrumentor |
| `http.host` | `app-a:8000` | FastAPIInstrumentor |
| `http.target` | `/chain` | FastAPIInstrumentor |

## Viewing Traces in Grafana

1. Open Grafana at http://localhost:3000
2. Go to Explore → Select Tempo data source
3. Search by trace ID, service name, or duration
4. View the trace waterfall diagram showing all spans
5. Click on a span to see its attributes, duration, and events
6. Click "Logs for this span" to jump to correlated Loki logs
