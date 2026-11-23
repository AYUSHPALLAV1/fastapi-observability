# Load Testing Guide

## Overview

This project includes three different load testing approaches to generate traffic for observability demonstration. Each tool has different strengths and use cases.

## Option 1: siege + curl Scripts

### request-script.sh

**Tool**: [siege](https://linux.die.net/man/1/siege) — an HTTP load testing utility

**What it does**: Runs siege against all endpoints of app-a with varying concurrency and repetitions.

```bash
bash request-script.sh
```

**Endpoints tested**:
| Endpoint | Concurrency | Repetitions |
|----------|-------------|-------------|
| `/` | 1 | 10 |
| `/io_task` | 3 | 5 |
| `/cpu_task` | 2 | 5 |
| `/random_sleep` | 5 | 3 |
| `/random_status` | 2 | 10 |
| `/chain` | 2 | 3 |
| `/error_test` | 1 | 1 |

### trace.sh

**Tool**: curl

**What it does**: Sends a single request with a specific `traceparent` header, useful for testing trace propagation with a known trace ID.

```bash
bash trace.sh
```

This sends:
```
traceparent: 00-df853039b602c93e641526aaa7d67b8c-339f2b7a83c7d606-01
```

You can then search for trace ID `df853039b602c93e641526aaa7d67b8c` in Tempo to see the resulting trace.

## Option 2: Locust

### Setup
```bash
pip install locust
```

### Run
```bash
locust -f locustfile.py --headless --users 10 --spawn-rate 1 -H http://localhost:8000
```

**Parameters**:
| Parameter | Value | Description |
|-----------|-------|-------------|
| `--headless` | — | Run without web UI |
| `--users` | 10 | Number of simulated users |
| `--spawn-rate` | 1 | Users spawned per second |
| `-H` | http://localhost:8000 | Target host |

### Task Weights

| Task | Weight | Relative Frequency |
|------|--------|--------------------|
| `home` (/) | 10 | Very frequent |
| `random_status` | 10 | Very frequent |
| `io_task` | 5 | Moderate |
| `cpu_task` | 5 | Moderate |
| `random_sleep` | 3 | Occasional |
| `chain` | 3 | Occasional |
| `error_test` | 1 (default) | Rare |

### Wait Time
Each simulated user waits 1-5 seconds between requests (`between(1, 5)`).

## Option 3: k6

### Setup
Install k6 from https://k6.io/

### Run
```bash
k6 run --vus 1 --duration 300s k6-script.js
```

**Parameters**:
| Parameter | Value | Description |
|-----------|-------|-------------|
| `--vus` | 1 | Virtual users |
| `--duration` | 300s | Test duration (5 minutes) |

### What it does
Iterates through all 3 servers × 7 endpoints = 21 requests per iteration, with 0.5 second sleep between iterations.

**Servers**: localhost:8000, localhost:8001, localhost:8002
**Endpoints**: /, /io_task, /cpu_task, /random_sleep, /random_status, /chain, /error_test

## Choosing the Right Tool

| Use Case | Recommended Tool |
|----------|-----------------|
| Quick smoke test | curl / trace.sh |
| Moderate sustained load | Locust |
| Performance benchmarking | k6 |
| Simple concurrent requests | siege |
| Known trace ID testing | trace.sh |
| Weighted endpoint distribution | Locust |
| Multi-server coverage | k6 |
