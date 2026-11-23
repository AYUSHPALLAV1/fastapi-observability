# Project Overview: FastAPI with Observability

## What Is This Project?

This project is a **production-grade observability demo** that shows how to instrument a Python FastAPI application with the **three pillars of observability**: Traces, Metrics, and Logs. It deploys three identical FastAPI microservices behind a complete Grafana observability stack, demonstrating how modern cloud-native applications are monitored in real-world production environments.

## Purpose

The primary purpose of this project is to demonstrate:

1. **Distributed Tracing** — Track requests as they flow across multiple services using OpenTelemetry and Grafana Tempo
2. **Metrics Collection** — Collect and visualize application performance metrics using Prometheus with exemplars
3. **Centralized Logging** — Aggregate logs from all services using Grafana Loki with Docker log driver
4. **Correlation Between Pillars** — Navigate seamlessly between traces, metrics, and logs using Grafana's correlation features (exemplars, derived fields, trace-to-logs)

## Why Observability Matters

In modern microservices architectures, understanding what's happening inside your system is critical:

- **Debugging**: When something goes wrong, you need to trace a request across multiple services
- **Performance**: You need metrics to understand latency, throughput, and error rates
- **Root Cause Analysis**: Correlating traces, metrics, and logs helps identify the root cause of issues quickly
- **Alerting**: Metrics-based alerts notify you before users are impacted
- **Capacity Planning**: Historical metrics help plan for future load

## Who Should Use This Project?

- **Backend Developers** learning how to instrument FastAPI applications
- **DevOps Engineers** setting up observability infrastructure
- **SREs (Site Reliability Engineers)** wanting a reference architecture for observability
- **Students** learning about distributed systems monitoring
- **Teams** evaluating the Grafana observability stack (Tempo, Loki, Prometheus, Grafana)

## Key Features

- ✅ Full OpenTelemetry SDK integration with FastAPI
- ✅ Distributed trace propagation across microservices
- ✅ Prometheus metrics with exemplars (trace ID in metrics)
- ✅ Structured logging with trace ID and span ID injection
- ✅ Pre-configured Grafana dashboards
- ✅ Automatic data source provisioning
- ✅ Docker Compose single-command deployment
- ✅ Multiple load testing options (Locust, k6, siege)
- ✅ CI/CD pipeline for Docker image builds
- ✅ Cross-correlation: Metrics → Traces → Logs → Traces

## How It Works (High Level)

1. **Three FastAPI apps** (app-a, app-b, app-c) run as Docker containers
2. Each app sends **trace spans** to Tempo via gRPC (OpenTelemetry OTLP)
3. Each app exposes **Prometheus metrics** on `/metrics` endpoint
4. Prometheus **scrapes** metrics from all three apps every 5 seconds
5. The **Loki Docker Driver** ships container logs to Loki automatically
6. **Grafana** connects to all three backends and provides unified visualization
7. **Exemplars** in metrics contain trace IDs, enabling metric-to-trace navigation
8. **Derived fields** in Loki logs extract trace IDs, enabling log-to-trace navigation
9. **Trace-to-logs** configuration in Tempo enables trace-to-log navigation
