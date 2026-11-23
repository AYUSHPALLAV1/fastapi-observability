# CI/CD Pipeline Documentation

## GitHub Actions Workflow

**File**: `.github/workflows/build.yaml`

### Purpose
Automatically builds and pushes multi-architecture Docker images for the FastAPI application whenever changes are pushed to the `main` branch.

### Trigger Conditions

| Trigger | Condition |
|---------|-----------|
| `push` | To `main` branch, only if files in `fastapi_app/**` are modified |
| `workflow_dispatch` | Manual trigger from GitHub Actions UI |

### Pipeline Steps

```
┌─────────────────┐     ┌───────────────────┐     ┌──────────────────┐     ┌───────────────────┐
│  Checkout Code   │ ──► │  Setup Buildx      │ ──► │  Login to GHCR    │ ──► │  Build & Push      │
│  (actions/       │     │  (docker/setup-     │     │  (docker/login-   │     │  (docker/build-    │
│   checkout@v2)   │     │   buildx-action@v1) │     │   action@v1)      │     │   push-action@v2)  │
└─────────────────┘     └───────────────────┘     └──────────────────┘     └───────────────────┘
```

### Step Details

#### 1. Check out code
```yaml
uses: actions/checkout@v2
```
Clones the repository into the GitHub Actions runner.

#### 2. Set up Docker Buildx
```yaml
uses: docker/setup-buildx-action@v1
```
Configures Docker Buildx for multi-platform builds (required for building both amd64 and arm64 images in a single workflow).

#### 3. Login to GitHub Container Registry
```yaml
uses: docker/login-action@v1
with:
  registry: ghcr.io
  username: ${{ github.actor }}
  password: ${{ secrets.REGISTRY_TOKEN }}
```
Authenticates with GitHub Container Registry using a repository secret `REGISTRY_TOKEN`.

#### 4. Build and push Container image
```yaml
uses: docker/build-push-action@v2
with:
  context: ./fastapi_app
  push: true
  tags: ghcr.io/${{ github.repository }}/app:latest
  platforms: linux/amd64,linux/arm64
```
- **Context**: Build from the `fastapi_app/` directory
- **Push**: Pushes to GHCR after build
- **Tags**: `ghcr.io/<username>/<repo>/app:latest`
- **Platforms**: Builds for both Intel/AMD (amd64) and ARM (arm64) architectures

### Docker Image

The resulting image is publicly available at:
```
ghcr.io/blueswen/fastapi-observability/app:latest
```

This is the image referenced in `docker-compose.yaml` for all three app services.

### Setting Up for Your Own Repository

To use this CI/CD pipeline in your own fork:

1. Go to Repository → Settings → Secrets and Variables → Actions
2. Add a new secret: `REGISTRY_TOKEN` with a GitHub Personal Access Token that has `write:packages` scope
3. Push changes to `fastapi_app/` on the `main` branch
4. The workflow will automatically build and push your Docker image

### Image Architecture

The pipeline produces a multi-architecture manifest:
- `linux/amd64` — For Intel/AMD servers and development machines
- `linux/arm64` — For Apple Silicon Macs (M1/M2/M3/M4) and ARM servers (AWS Graviton, etc.)

Docker automatically pulls the correct architecture when you run `docker pull`.
