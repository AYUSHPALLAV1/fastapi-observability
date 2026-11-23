# Deployment Guide

## Prerequisites

Before deploying this project, ensure you have the following installed:

| Tool | Minimum Version | Purpose |
|------|-----------------|---------|
| Docker | 20.10+ | Container runtime |
| Docker Compose | 2.0+ | Multi-container orchestration |
| Docker (Loki plugin) | 3.3.2 | Log shipping to Loki |

## Step-by-Step Deployment

### 1. Install Loki Docker Driver

The Loki Docker Driver is a Docker plugin that ships container logs directly to Loki. It must be installed on the Docker daemon before starting the services.

**For ARM64 (Apple Silicon, ARM servers)**:
```bash
docker plugin install grafana/loki-docker-driver:3.3.2-arm64 --alias loki --grant-all-permissions
```

**For AMD64 (Intel/AMD x86_64)**:
```bash
docker plugin install grafana/loki-docker-driver:3.3.2-amd64 --alias loki --grant-all-permissions
```

**Verify installation**:
```bash
docker plugin ls
```

### 2. Start All Services

```bash
docker compose up -d
```

This will:
- Pull all required Docker images (Grafana, Prometheus, Tempo, Loki, FastAPI app)
- Create a Docker network for inter-service communication
- Start all 7 services in the background

**Expected output**:
```
[+] Running 7/7
 ✔ Container loki         Started
 ✔ Container app-a        Started
 ✔ Container app-b        Started
 ✔ Container app-c        Started
 ✔ Container prometheus   Started
 ✔ Container tempo        Started
 ✔ Container grafana      Started
```

### 3. Verify Services

Check all containers are running:
```bash
docker compose ps
```

Test the API:
```bash
curl http://localhost:8000/
# Expected: {"Hello":"World"}

curl http://localhost:8000/chain
# Expected: {"path":"/chain"}
```

Access Grafana:
- URL: http://localhost:3000
- Username: `admin`
- Password: `admin`

### 4. Generate Test Traffic

**Option A: Using curl/siege scripts**
```bash
bash request-script.sh
bash trace.sh
```

**Option B: Using Locust**
```bash
pip install locust
locust -f locustfile.py --headless --users 10 --spawn-rate 1 -H http://localhost:8000
```

**Option C: Using k6**
```bash
k6 run --vus 1 --duration 300s k6-script.js
```

### 5. View Dashboard

Open http://localhost:3000 and navigate to the **FastAPI Observability** dashboard. You should see:
- Request rate graphs
- Response time histograms
- Error rate percentages
- Status code distributions

## Building from Source

If you want to build the FastAPI app Docker image locally instead of using the pre-built one:

### 1. Modify docker-compose.yaml

Change the app services to build from source:
```yaml
app-a:
  build: ./fastapi_app/   # Uncomment this line
  # image: ghcr.io/blueswen/fastapi-observability/app:latest  # Comment this line
```

### 2. Build and start

```bash
docker compose up -d --build
```

## Stopping the Stack

```bash
docker compose down
```

To also remove volumes:
```bash
docker compose down -v
```

## Troubleshooting

### Loki Driver Issues

**Error**: `Error response from daemon: error looking up logging plugin loki`

**Solution**:
```bash
docker plugin enable loki
```

**Error**: `plugin loki not found`

**Solution**: Install the Loki Docker Driver (Step 1 above)

### Port Conflicts

If a port is already in use, modify the port mapping in `docker-compose.yaml`:
```yaml
ports:
  - "8080:8000"  # Map to different host port
```

### Image Pull Failures

If the pre-built image fails to pull, build from source:
```bash
docker compose build
docker compose up -d
```

### Container Logs

View logs for any service:
```bash
docker compose logs app-a
docker compose logs -f grafana  # Follow mode
```
