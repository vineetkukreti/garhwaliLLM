# Automated Deployment Guide — Local Git Action

Deployments to Azure Container Apps run via a **local Git pre-push hook** (`.githooks/pre-push`) and the deployment script (`deploy/deploy.sh`). GitHub Actions was removed due to GitHub account runner minute/billing limits.

Whenever code is pushed to `main`, git automatically runs the local deployment script, builds the lightweight container image, pushes to ACR, updates Azure Container Apps, and runs health + neural inference tests.

---

## How It Works

```
git push origin main
       │
       ▼
Git pre-push hook (.githooks/pre-push)
       │
       ▼
deploy/deploy.sh
  1. Pulls latest / checks sync
  2. Builds Docker image on top of frozen kafal-base:v4
  3. Pushes image to ACR (acrkafalai069557.azurecr.io)
  4. Updates Container App (kafal-ai-platform in rg-kafal-ai)
  5. Probes /health and tests /v1/translate neural inference
       │
       ▼
Git push to GitHub remote completes
```

---

## Usage

### 1. Automatic on push (Default)
Simply commit your changes and push to `main`:
```bash
git push origin main
```
The pre-push hook will intercept the push to `main`, run the full Azure deployment pipeline, verify live inference, and push your commit to GitHub.

### 2. Manual direct deploy
You can deploy at any time without waiting for a git push:
```bash
./deploy/deploy.sh
```

### 3. Pushing without deploying (Bypass)
If you want to push code to GitHub without triggering an Azure deployment (e.g. documentation-only edits or work in progress):
```bash
git push --no-verify
```

---

## Base Image Architecture (Two-Layer Docker)

The production checkpoint (`artifacts/outputs/mt5-small-v4-production/best`) is **2.1 GB and gitignored**.

To make builds fast (~1-2 minutes) and eliminate model upload overhead:

| File | Contains | Built by | When |
|---|---|---|---|
| `Dockerfile.base` | OS pkgs, PyTorch CPU, Python deps, **the 2.1 GB checkpoint** | Manually | Only when deps change or retraining |
| `Dockerfile` | `FROM kafal-base:v4` + application code + built frontend | Local deploy | Every deploy to `main` |

### Rebuilding the base image (only after retraining)
```bash
az acr login --name acrkafalai069557
docker build -f Dockerfile.base -t acrkafalai069557.azurecr.io/kafal-base:v4 .
docker push acrkafalai069557.azurecr.io/kafal-base:v4
```

---

## Azure Resources

| Resource | Value |
|---|---|
| Resource group | `rg-kafal-ai` |
| Registry | `acrkafalai069557.azurecr.io` |
| Container App | `kafal-ai-platform` |
| Live URL | https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io |
