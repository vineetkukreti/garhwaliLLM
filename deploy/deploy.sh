#!/usr/bin/env bash
# ==============================================================================
# Kafal AI / Garhwali MT Platform - Local Auto-Deploy to Azure Container Apps
# ==============================================================================
# Replaces GitHub Actions: builds Docker container locally on top of frozen
# kafal-base:v4, pushes to ACR, updates Azure Container App, and verifies health.
# ==============================================================================

set -euo pipefail

# Configuration
RESOURCE_GROUP="${RESOURCE_GROUP:-rg-kafal-ai}"
ACR_NAME="${ACR_NAME:-acrkafalai069557}"
ACR_SERVER="${ACR_SERVER:-acrkafalai069557.azurecr.io}"
APP_NAME="${APP_NAME:-kafal-ai-platform}"
IMAGE_REPO="kafal-ai-platform"

SKIP_PULL=false
SKIP_PUSH=false
SKIP_SMOKE_TEST=false

for arg in "$@"; do
    case "$arg" in
        --skip-pull)
            SKIP_PULL=true
            ;;
        --skip-push)
            SKIP_PUSH=true
            ;;
        --skip-smoke-test)
            SKIP_SMOKE_TEST=true
            ;;
        *)
            ;;
    esac
done

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$REPO_ROOT"

echo "============================================================"
echo "  Kafal AI Platform - Local Azure Deployment"
echo "============================================================"
echo "Resource Group: $RESOURCE_GROUP"
echo "ACR Server:     $ACR_SERVER"
echo "Container App:  $APP_NAME"
echo "============================================================"

# 1. Sync remote if requested
if [ "$SKIP_PULL" = false ]; then
    echo "📥 Pulling latest changes from origin main..."
    git pull --rebase origin main || {
        echo "❌ Failed to pull latest changes. Please resolve merge conflicts first."
        exit 1
    }
fi

# 2. Pre-flight checks
echo "🔍 Checking Azure and Docker prerequisites..."
if ! command -v az &> /dev/null; then
    echo "❌ Azure CLI ('az') is not installed."
    exit 1
fi

if ! command -v docker &> /dev/null; then
    echo "❌ Docker is required to build the container image."
    exit 1
fi

if ! docker info &> /dev/null; then
    echo "❌ Docker daemon is not running. Please start Docker first."
    exit 1
fi

# Ensure Azure CLI is authenticated
az account show > /dev/null 2>&1 || az login

# Get commit SHA
COMMIT_SHA=$(git rev-parse HEAD)
SHORT_SHA=$(git rev-parse --short HEAD)
IMAGE_TAG_SHA="$ACR_SERVER/$IMAGE_REPO:$COMMIT_SHA"
IMAGE_TAG_LATEST="$ACR_SERVER/$IMAGE_REPO:latest"

echo "📌 Target Commit: $SHORT_SHA ($COMMIT_SHA)"

# 3. Log into Azure Container Registry
echo "🔐 Logging into ACR ($ACR_NAME)..."
az acr login --name "$ACR_NAME"

# 4. Build Docker image locally
echo "🔨 Building Docker image ($IMAGE_TAG_SHA)..."
docker build \
    -t "$IMAGE_TAG_SHA" \
    -t "$IMAGE_TAG_LATEST" \
    -f Dockerfile .

# 5. Push to ACR
echo "📤 Pushing image to Azure Container Registry..."
docker push "$IMAGE_TAG_SHA"
docker push "$IMAGE_TAG_LATEST"

# 6. Push git commit if requested
if [ "$SKIP_PUSH" = false ]; then
    echo "🚀 Pushing git commit to origin main..."
    git push origin main
fi

# 7. Update Container App
echo "🔄 Updating Azure Container App '$APP_NAME'..."
az containerapp update \
    --name "$APP_NAME" \
    --resource-group "$RESOURCE_GROUP" \
    --image "$IMAGE_TAG_SHA" \
    --output none

# 8. Verification & Health Probing
FQDN=$(az containerapp show -n "$APP_NAME" -g "$RESOURCE_GROUP" \
    --query properties.configuration.ingress.fqdn -o tsv)

echo "⏳ Probing revision health at https://$FQDN/health ..."
HEALTHY=false
for i in $(seq 1 30); do
    CODE=$(curl -s -o /dev/null -w '%{http_code}' --max-time 15 "https://$FQDN/health" || echo "000")
    if [ "$CODE" = "200" ]; then
        echo "✅ Application is healthy (attempt $i)."
        HEALTHY=true
        break
    fi
    echo "   Attempt $i: HTTP $CODE - retrying in 10s..."
    sleep 10
done

if [ "$HEALTHY" = false ]; then
    echo "⚠️ Warning: App did not return HTTP 200 within timeout."
fi

# 9. Smoke test neural translation
if [ "$SKIP_SMOKE_TEST" = false ]; then
    echo "🧪 Running neural inference smoke test on /v1/translate ..."
    RESPONSE=$(curl -s --max-time 30 -X POST "https://$FQDN/v1/translate" \
        -H 'Content-Type: application/json' \
        -d '{"text":"किताब मेज़ पर रखी है","source_lang":"hi","target_lang":"gbm"}' || echo "{}")

    echo "   Inference Response: $RESPONSE"
    echo "$RESPONSE" | python3 -c "
import json, sys
try:
    d = json.load(sys.stdin)
    t = d.get('translation', '')
    if not t:
        print('⚠️ Warning: Empty translation response.')
    elif t.startswith('[गढ़वळि]'):
        print('⚠️ Warning: Served rule-based fallback instead of neural model.')
    else:
        print(f'🎉 Model inference verified! Translation: {t}')
except Exception as e:
    print(f'⚠️ Warning: Could not parse response: {e}')
"
fi

echo "============================================================"
echo "🎉 DEPLOYMENT COMPLETE!"
echo "👉 Live URL:  https://$FQDN"
echo "👉 Revision:  $IMAGE_REPO:$SHORT_SHA"
echo "============================================================"
