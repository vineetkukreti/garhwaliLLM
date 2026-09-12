# ☁️ Azure Cloud Deployment Guide: Kafal AI Platform

This guide provides step-by-step instructions to deploy the entire **Kafal AI / Garhwali MT Platform** (FastAPI Backend + React Frontend + PyTorch MT Model) to **Microsoft Azure**, connected to your cloud **MongoDB Atlas** database.

---

## 🏛️ Architecture Overview

```mermaid
flowchart TD
    Client["User Browser / Mobile Client"] -->|HTTPS / Port 443| Ingress["Azure Ingress & Free SSL"]
    
    subgraph Azure["Microsoft Azure Cloud"]
        Ingress --> App["Unified Production Container (Port 8000)"]
        subgraph Container["Docker Container (2.0 vCPU, 4.0 GiB RAM)"]
            App --> Static["React SPA Static Files (Vite dist)"]
            App --> API["FastAPI REST Endpoints (/v1)"]
            API --> Model["mT5 Neural MT Model (In-Memory 2.1GB)"]
        end
    end

    subgraph Atlas["MongoDB Atlas Cloud (M0 Free Tier)"]
        API -->|TLS mongodb+srv://| Mongo[("168,691 Documents & Collections")]
    end
```

---

## ⚙️ Sizing & Resource Requirements

| Component | Resource Requirement | Reason |
| :--- | :--- | :--- |
| **Memory (RAM)** | **4.0 GiB** (Minimum) | Model weights are 2.1 GB; needs ~3.2 GB in memory during tokenization & beam search. |
| **vCPU** | **2.0 vCPUs** | Sufficient for CPU inference latency (~150-250ms). |
| **Storage** | **Container Image ~4.5 GB** | Model safetensors (2.1GB) + PyTorch CPU + OS + Frontend. |
| **Database** | **MongoDB Atlas Cloud** | Already deployed and verified (54.5 MB used / 512 MB). |

---

## 🚀 Deployment Option 1: Azure Container Apps (Recommended)

Azure Container Apps is the most modern, cost-effective serverless container platform on Azure. It provides automatic HTTPS certificates, scales down when not in use to reduce costs, and has a generous monthly free grant.

### Method A: Fully Automated Script (1-Click via CLI)

Ensure Docker and Azure CLI are installed:
```bash
# 1. Login to your Azure account
az login

# 2. Run the automated deployment script
bash deploy/azure-deploy.sh
```

The script will automatically:
1. Create a Resource Group (`rg-kafal-ai`).
2. Create an Azure Container Registry (`ACR`).
3. Build the Docker image locally and push it to ACR.
4. Create an Azure Container Apps Environment.
5. Deploy the container with 2.0 vCPU / 4.0 GiB RAM and configure `MONGO_URI`.
6. Output your live public HTTPS URL (e.g. `https://kafal-ai-platform.gentleground-xxxx.centralindia.azurecontainerapps.io`).

---

### Method B: Manual Azure CLI Commands

If you prefer running each command step-by-step:

```bash
# 1. Set environment variables
export RG="rg-kafal-ai"
export LOCATION="centralindia"     # or eastus, westeurope, southeastasia
export ACR="acrkafalai$RANDOM"
export APP="kafal-ai-platform"

# 2. Create Resource Group & Container Registry
az group create --name $RG --location $LOCATION
az acr create --resource-group $RG --name $ACR --sku Basic --admin-enabled true

# 3. Build and push Docker image
ACR_SERVER=$(az acr show --name $ACR --query loginServer -o tsv)
az acr login --name $ACR
docker build -t $ACR_SERVER/$APP:v1 -f Dockerfile .
docker push $ACR_SERVER/$APP:v1

# 4. Create Container App Environment
az containerapp env create --name env-$APP --resource-group $RG --location $LOCATION

# 5. Get ACR Credentials
ACR_USER=$(az acr credential show --name $ACR --query username -o tsv)
ACR_PASS=$(az acr credential show --name $ACR --query "passwords[0].value" -o tsv)

# 6. Deploy Container App (2 vCPU, 4 GiB RAM)
az containerapp create \
  --name $APP \
  --resource-group $RG \
  --environment env-$APP \
  --image $ACR_SERVER/$APP:v1 \
  --registry-server $ACR_SERVER \
  --registry-username $ACR_USER \
  --registry-password $ACR_PASS \
  --target-port 8000 \
  --ingress external \
  --cpu 2.0 \
  --memory 4.0Gi \
  --env-vars "MONGO_URI=mongodb+srv://vineetkukreti:garhwaliLLM@cluster0.zfqvixe.mongodb.net/?appName=Cluster0" "MONGO_DATABASE=garhwali_mt_platform" "DEVICE=cpu"

# 7. Get your live URL
az containerapp show --name $APP --resource-group $RG --query properties.configuration.ingress.fqdn -o tsv
```

---

## 🖥️ Deployment Option 2: Azure Portal (Web GUI Walkthrough)

If you prefer using the browser web dashboard without the CLI:

### Step 1: Create an Azure Container Registry (ACR)
1. Go to [portal.azure.com](https://portal.azure.com).
2. Search for **Container Registries** ➔ Click **Create**.
3. Fill in:
   - **Resource Group:** Create new (e.g. `rg-kafal-ai`).
   - **Registry name:** e.g. `acrkafalai` (lowercase, alphanumeric).
   - **SKU:** `Basic`.
4. Click **Review + create** ➔ **Create**.
5. Once created, go to the registry ➔ Navigate to **Access keys** on the left menu ➔ Enable **Admin user**.

### Step 2: Push Your Docker Image to ACR
From your terminal on your machine:
```bash
# Login to ACR
az acr login --name <YOUR_ACR_NAME>

# Build and tag
docker build -t <YOUR_ACR_NAME>.azurecr.io/kafal-ai-platform:v1 -f Dockerfile .

# Push image
docker push <YOUR_ACR_NAME>.azurecr.io/kafal-ai-platform:v1
```

### Step 3: Create Azure Container App
1. In Azure Portal, search for **Container Apps** ➔ Click **Create**.
2. **Basics tab:**
   - **Resource Group:** Select `rg-kafal-ai`.
   - **Container App name:** `kafal-ai-platform`.
   - **Region:** Select your nearest region (e.g. `Central India` or `East US`).
3. **Container tab:**
   - Image source: **Azure Container Registry**.
   - Select your Registry, Image (`kafal-ai-platform`), and Tag (`v1`).
   - CPU and Memory: Select **2.0 vCPU, 4.0 GiB**.
   - **Environment Variables:**
     - `MONGO_URI`: `mongodb+srv://vineetkukreti:garhwaliLLM@cluster0.zfqvixe.mongodb.net/?appName=Cluster0`
     - `MONGO_DATABASE`: `garhwali_mt_platform`
     - `DEVICE`: `cpu`
4. **Ingress tab:**
   - Enable **Ingress**: Checked (Yes).
   - Ingress traffic: **Accepting traffic from anywhere**.
   - Target port: **8000**.
5. Click **Review + Create** ➔ **Create**.

---

## 🔒 Security & Environment Variables

Make sure the following variables are configured under your App's **Configuration / Secrets** in Azure:

| Variable | Value | Description |
| :--- | :--- | :--- |
| `MONGO_URI` | `mongodb+srv://vineetkukreti:...@cluster0.zfqvixe.mongodb.net/?appName=Cluster0` | Connection string to your MongoDB Atlas cluster. |
| `MONGO_DATABASE` | `garhwali_mt_platform` | Primary platform database. |
| `DEVICE` | `cpu` | PyTorch inference device. |
| `DEFAULT_NUM_BEAMS` | `4` | Beam search width for translation. |
| `SARVAM_API_KEY` | `<your-sarvam-key>` | (Optional) For Text-to-Speech & Speech-to-Text. |

> [!TIP]
> In MongoDB Atlas, ensure **Network Access** allows traffic from Azure. In Atlas dashboard ➔ **Network Access**, ensure `0.0.0.0/0` is allowed or add the Azure outbound IP addresses.

---

## 🔍 Checking Logs & Application Health

To stream live logs from your Azure deployment:
```bash
az containerapp logs show \
  --name kafal-ai-platform \
  --resource-group rg-kafal-ai \
  --follow
```

You can verify health by querying the live endpoints:
- **UI Web App:** `https://<YOUR_APP_URL>/`
- **Review Hub:** `https://<YOUR_APP_URL>/queue`
- **Adjudication Desk:** `https://<YOUR_APP_URL>/adjudication`
- **Swagger API Docs:** `https://<YOUR_APP_URL>/docs`
- **Database Healthcheck:** `https://<YOUR_APP_URL>/v1/persistence/health`
