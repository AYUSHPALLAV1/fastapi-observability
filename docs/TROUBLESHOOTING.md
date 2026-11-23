# Troubleshooting Guide

## Common Issues

### Loki Docker Driver Not Found

**Error**: `Error response from daemon: error looking up logging plugin loki`

**Solution**:
```bash
# Install the plugin
docker plugin install grafana/loki-docker-driver:3.3.2-amd64 --alias loki --grant-all-permissions

# Or enable if already installed
docker plugin enable loki
```

### Port Already in Use

**Error**: `Bind for 0.0.0.0:8000 failed: port is already allocated`

**Solution**:
1. Find the process using the port: `lsof -i :8000` (Linux/Mac) or `netstat -ano | findstr :8000` (Windows)
2. Stop the conflicting process
3. Or change the port mapping in `docker-compose.yaml`

### No Traces Appearing in Tempo

**Possible causes**:
1. Tempo is not running — check with `docker compose ps`
2. OTLP endpoint is misconfigured — verify `OTLP_GRPC_ENDPOINT` environment variable
3. Tempo receiver not listening — check `etc/tempo/tempo.yml` has `0.0.0.0:4317`
4. Network issue — ensure app containers can reach `tempo:4317`

### No Metrics in Prometheus

**Possible causes**:
1. Prometheus cannot reach app — check `etc/prometheus/prometheus.yml` targets
2. App `/metrics` endpoint not responding — test with `curl http://localhost:8000/metrics`
3. Wrong content type — ensure OpenMetrics format is used (not standard Prometheus format)

### Exemplars Not Showing in Grafana

**Possible causes**:
1. Prometheus not started with `--enable-feature=exemplar-storage`
2. Using `prometheus_client.generate_latest` instead of `prometheus_client.openmetrics.exposition.generate_latest`
3. Grafana Prometheus data source missing `exemplarTraceIdDestinations` config
4. Need to enable "Exemplars" toggle in Grafana query editor

### Logs Not Appearing in Loki

**Possible causes**:
1. Loki Docker Driver not installed or disabled
2. `loki-url` incorrect in `x-logging` anchor
3. Loki service not running
4. Pipeline stages regex not matching log format

### Cross-Correlation Links Not Working

**Metrics → Traces**:
- Check Prometheus data source has `exemplarTraceIdDestinations` with Tempo UID

**Traces → Logs**:
- Check Tempo data source has `tracesToLogsV2` with Loki UID
- Verify tag mapping: `service.name` → `compose_service`

**Logs → Traces**:
- Check Loki data source has derived field with regex `(?:trace_id)=(\w+)`
- Verify derived field links to Tempo UID
