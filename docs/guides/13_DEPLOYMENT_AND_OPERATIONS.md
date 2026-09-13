# 13 · Deployment, CI/CD, and Cloud Operations Guide

This guide details the deployment architecture, cloud infrastructure, local automated CI/CD pipeline, and repository hygiene standards for the **Kafal AI (Garhwali MT)** platform.

---

## 1. System Architecture & Cloud Infrastructure

The Kafal AI platform is hosted on Microsoft Azure using a containerized microservices architecture with unified ingress:

```
[ Developer Local Machine ]
       │
       ├─ git push origin main ────────────► [ GitHub Repository ]
       │       │                                (Source Code & History)
       │       ▼ (Local Pre-Push Hook)
       ├─ Docker Multi-Stage Build
       │       │
       ├─ Push Image Layers ──────────────► [ Azure Container Registry (ACR) ]
       │                                        acrkafalai069557.azurecr.io
       │                                        ├─ kafal-base:v4 (2.1GB frozen base)
       │                                        └─ kafal-ai-platform:<sha> (App code)
       │                                                    │
       └─ az containerapp update ──────────► [ Azure Container Apps (ACA) ]
                                                rg-kafal-ai / kafal-ai-platform
                                                ├─ React SPA (Port 8000 /)
                                                ├─ FastAPI Translation API (/v1/*)
                                                ├─ mT5-small v4 Neural Engine (CPU)
                                                │
                                                ▼
                                         [ MongoDB Atlas ]
                                         (Annotations, Review Queue, Logs)
```

### Live Cloud Endpoints
* **Production Web & API URL:** `https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io`
* **Health Check Endpoint:** `https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io/health`
* **Inference Endpoint:** `https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io/v1/translate`

---

## 2. Two-Layer Container Strategy

The production model checkpoint (`artifacts/outputs/mt5-small-v4-production/best`) is **2.1 GB and gitignored**. Storing gigabytes of binary weights in Git causes repository bloat and breaks cloud CI runners.

To achieve fast, lightweight deployments (~1–2 minutes) without re-uploading the 2.1 GB checkpoint every commit, the container build is divided into two distinct layers:

| Layer | File | Contents | Frequency of Build | Built By |
|---|---|---|---|---|
| **Layer 1: Frozen Base Image** | `Dockerfile.base` | Alpine/Debian OS pkgs, PyTorch CPU, Python dependencies, and the **2.1 GB mT5-small v4 checkpoint** | Only upon model retraining (e.g. v5) or major Python dependency changes | Manually on workstation holding weights |
| **Layer 2: Application Container** | `Dockerfile` | Multi-stage: builds React SPA via Node 20 Alpine, layers backend FastAPI code and static assets on top of `kafal-base:v4` | Every commit / release to `main` | Automated via local deploy action |

### Checkpoint Protection Guard
`Dockerfile` includes a build-time assertion:
```dockerfile
RUN test -f /app/artifacts/outputs/mt5-small-v4-production/best/config.json \
 && test -f /app/artifacts/outputs/mt5-small-v4-production/best/model.safetensors \
 || (echo "FATAL: mT5 v4 checkpoint missing from base image" && exit 1)
```
This fails the build immediately if the model weights are missing, preventing silent fallbacks to rule-based string substitution.

---

## 3. Local Automated CI/CD (Git Hook Action)

### Why Local Action Replaced GitHub Actions
GitHub Actions was removed from the repository (`.github/workflows/deploy.yml`) because cloud runner minute quotas were exhausted on GitHub, resulting in immediate billing lockouts. 

Instead, a robust **local Git pre-push hook** (`.githooks/pre-push`) acts as your automated CI/CD pipeline right from your terminal.

### How the Local Pipeline Operates

When you execute `git push origin main`:
1. **Trigger:** Git calls `.githooks/pre-push`.
2. **Detection:** The hook checks if `main` is the target branch. (Feature branches are skipped and push instantly).
3. **Pre-flight Checks:** Verifies Azure CLI authentication (`az account show`) and Docker daemon status (`docker info`).
4. **Build:** Runs Docker multi-stage build, tagging the image with the specific Git commit SHA and `:latest`.
5. **Registry Push:** Authenticates with ACR (`az acr login --name acrkafalai069557`) and pushes the application image layers.
6. **Azure Rollout:** Updates the Container App (`az containerapp update`) to point to the new immutable commit tag.
7. **Health Verification:** Probes `https://<fqdn>/health` with exponential retries until HTTP 200 is confirmed.
8. **Inference Smoke Test:** Sends an actual Hindi sentence (`"किताब मेज़ पर रखी है"`) to `/v1/translate` and verifies that the neural mT5 model generates the authentic Garhwali translation (`"किताब मेज पर धर्युं च।"`).
9. **Push Completion:** Once the deployment and verification succeed, Git transmits the commit to GitHub.

---

## 4. Developer Deployment Commands

### Standard Deployment (Automatic on Push)
Make your code changes, commit, and push to `main`:
```bash
git add .
git commit -m "feat: description of changes"
git push origin main
```
*The pre-push hook will build, deploy, verify on Azure, and finish pushing.*

### Standalone Direct Deployment (Without Git Push)
To deploy the current local state directly to Azure without making a Git push:
```bash
./deploy/deploy.sh
```

### Fast Push Without Deploying (Bypass Hook)
For documentation updates, README edits, or minor non-production changes:
```bash
git push --no-verify
```

---

## 5. Repository Hygiene & .gitignore Rules

To prevent repository bloat, security leaks, and cross-platform compilation errors, the following rules are strictly enforced in `.gitignore`:

### Must NEVER be committed to Git:
1. **`frontend/node_modules/`**: Contains OS-specific binary executables (e.g. `tsc`, native `.node` bindings like `rolldown` and `lightningcss`). Installing on Linux places Linux binaries that break on macOS/Windows. Docker installs clean dependencies via `RUN npm ci`.
2. **`frontend/dist/` / `dist/`**: Compiled frontend bundles with cryptographic chunk hashes. Committing dist pollutes Git diffs on every build. Docker builds frontend fresh in Stage 1.
3. **`*.tsbuildinfo`**: Local TypeScript incremental compilation caches.
4. **`frontend/test-results/` / `playwright-report/`**: Test failure screenshots, trace archives, and video recordings.
5. **Model Checkpoints (`*.safetensors`, `*.pt`, `*.bin`, `*.ckpt`)**: Neural model weights belong in Azure Container Registry base images or private Hugging Face repositories.
6. **Secrets & Credentials (`.env`, `*.env`)**: API keys, database connection strings, and tokens must remain in untracked `.env` files. Only `.env.example` templates may be committed.
7. **Editor & Backup Files (`*.bak`, `*.bak_*`, `*~`, `.DS_Store`)**: Ad-hoc snapshots and OS metadata.

### How to Safely Untrack Files (Keeping Local Copy)
If unwanted files were accidentally committed previously, untrack them without deleting them from your local disk:
```bash
git rm -r --cached path/to/folder/
git commit -m "chore: untrack folder"
```

---

## 6. Verification and Health Probes

### 1. Endpoint Health Probe
```bash
curl -sSL https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io/health
```
Expected output:
```json
{"status":"ok","app":"Garhwali MT Unified Backend API","version":"1.0.0"}
```

### 2. Neural Translation Verification
```bash
curl -sSL -X POST https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io/v1/translate \
  -H "Content-Type: application/json" \
  -d '{"text":"किताब मेज़ पर रखी है","source_lang":"hi","target_lang":"gbm"}'
```
Expected output:
```json
{
  "source_text": "किताब मेज़ पर रखी है",
  "source_lang": "hi",
  "target_lang": "gbm",
  "translation": "किताब मेज पर धर्युं च।",
  "latency_ms": 1237.72,
  "num_beams": 4,
  "model_version": "v4",
  "grammar_flags": [],
  "warnings": []
}
```

---

## 7. Rollback Procedures

If a deployment introduces regressions, rollback to a known good revision immediately via Azure CLI:

```bash
# 1. List past revisions
az containerapp revision list \
  --name kafal-ai-platform \
  --resource-group rg-kafal-ai \
  --output table

# 2. Point traffic to a previous stable commit tag
az containerapp update \
  --name kafal-ai-platform \
  --resource-group rg-kafal-ai \
  --image "acrkafalai069557.azurecr.io/kafal-ai-platform:<PREVIOUS_COMMIT_SHA>"
```
