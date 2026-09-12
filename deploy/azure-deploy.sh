#!/usr/bin/env bash
# ==============================================================================
# Kafal AI / Garhwali MT Platform - Automated Azure Container App Deployment
# ==============================================================================

set -euo pipefail

# Configuration Defaults
RESOURCE_GROUP="${RESOURCE_GROUP:-rg-kafal-ai}"
LOCATION="${LOCATION:-centralindia}"          # or eastus, westeurope
ACR_NAME="${ACR_NAME:-acrkafalai$RANDOM}"     # Must be globally unique, alphanumeric
APP_NAME="${APP_NAME:-kafal-ai-platform}"
CONTAINER_IMAGE="kafal-ai-platform:v1"

echo "============================================================"
echo "  Kafal AI Platform - Azure Deployment Initiator"
echo "============================================================"
echo "Resource Group:  $RESOURCE_GROUP"
echo "Location:        $LOCATION"
echo "Registry (ACR):  $ACR_NAME"
echo "App Name:        $APP_NAME"
echo "============================================================"

# Check Azure CLI
if ! command -v az &> /dev/null; then
    echo "❌ Azure CLI ('az') is not installed."
    echo "Install it via: curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash"
    exit 1
fi

# Check Docker
if ! command -v docker &> /dev/null; then
    echo "❌ Docker is required to build the container image."
    exit 1
fi

# Login Check
echo "🔍 Checking Azure authentication..."
az account show > /dev/null 2>&1 || az login

# Read MONGO_URI from .env if present
MONGO_URI=""
if [ -f .env ]; then
    MONGO_URI=$(grep -E "^MONGO_URI=" .env | cut -d '=' -f2- | tr -d '"' | tr -d "'")
fi

if [ -z "$MONGO_URI" ]; then
    read -rp "Enter your MongoDB Atlas URI: " MONGO_URI
fi

# 1. Create Resource Group
echo "📦 1. Creating Resource Group '$RESOURCE_GROUP' in '$LOCATION'..."
az group create --name "$RESOURCE_GROUP" --location "$LOCATION" --output table

# 2. Create Azure Container Registry (ACR)
echo "🏢 2. Creating Azure Container Registry '$ACR_NAME'..."
az acr create --resource-group "$RESOURCE_GROUP" --name "$ACR_NAME" --sku Basic --admin-enabled true --output table

# Get ACR Login Server
ACR_LOGIN_SERVER=$(az acr show --name "$ACR_NAME" --query loginServer --output tsv)
ACR_USERNAME=$(az acr credential show --name "$ACR_NAME" --query username --output tsv)
ACR_PASSWORD=$(az acr credential show --name "$ACR_NAME" --query "passwords[0].value" --output tsv)

# 3. Build and Push Container Image to ACR
FULL_IMAGE_TAG="$ACR_LOGIN_SERVER/$CONTAINER_IMAGE"
echo "🔨 3. Building Docker image locally ($FULL_IMAGE_TAG)..."
docker build -t "$FULL_IMAGE_TAG" -f Dockerfile .

echo "📤 Pushing image to Azure Container Registry..."
az acr login --name "$ACR_NAME"
docker push "$FULL_IMAGE_TAG"

# 4. Create Azure Container Apps Environment
ACA_ENV="env-$APP_NAME"
echo "🌐 4. Setting up Container Apps Environment '$ACA_ENV'..."
az containerapp env create \
  --name "$ACA_ENV" \
  --resource-group "$RESOURCE_GROUP" \
  --location "$LOCATION" \
  --output table

# 5. Deploy the Container App
# Note: 2.0 vCPU and 4.0Gi memory recommended for the 2.1GB PyTorch MT model
echo "🚀 5. Deploying Container App '$APP_NAME' (2.0 vCPU / 4.0 GiB RAM)..."
az containerapp create \
  --name "$APP_NAME" \
  --resource-group "$RESOURCE_GROUP" \
  --environment "$ACA_ENV" \
  --image "$FULL_IMAGE_TAG" \
  --registry-server "$ACR_LOGIN_SERVER" \
  --registry-username "$ACR_USERNAME" \
  --registry-password "$ACR_PASSWORD" \
  --target-port 8000 \
  --ingress external \
  --cpu 2.0 \
  --memory 4.0Gi \
  --env-vars "MONGO_URI=$MONGO_URI" "MONGO_DATABASE=garhwali_mt_platform" "DEVICE=cpu" \
  --output table

# Retrieve App FQDN
APP_URL=$(az containerapp show --name "$APP_NAME" --resource-group "$RESOURCE_GROUP" --query properties.configuration.ingress.fqdn --output tsv)

echo "============================================================"
echo "🎉 DEPLOYMENT SUCCESSFUL!"
echo "Your Kafal AI Platform is live on Azure at:"
echo "👉 https://$APP_URL"
echo "============================================================"
