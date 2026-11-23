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
