# Kafal AI: Source Push and Azure Hosting Runbook

This copy-paste-friendly guide explains how to publish the Kafal AI source code
and host the complete application on Microsoft Azure.

The repository contains:

- React + Vite frontend in `frontend/`
- FastAPI backend in `backend/`
- Python application modules in `src/`
- mT5 checkpoint in `artifacts/outputs/mt5-small-v4-production/best/`
- MongoDB persistence and optional Sarvam speech integration

The frontend and backend do not need separate Azure services. The multi-stage
`Dockerfile` builds React and places it in the FastAPI container. One HTTPS
address serves the web UI and API.

---

## 1. Understand push versus deployment

`git push` sends commits to GitHub or Azure Repos. It does not make the app
public. Deployment builds a container, stores it in Azure Container Registry
(ACR), and runs it in Azure Container Apps.

```text
Local repository
    +-- git push --------------------> GitHub or Azure Repos
    +-- az acr build ----------------> Azure Container Registry
                                           |
Browser <---- HTTPS --------------- Azure Container Apps
                                           +--> React frontend
                                           +--> FastAPI API
                                           +--> mT5 model
                                           |
                                           v
                                      MongoDB Atlas
```

---

## 2. Critical security action

An older revision of this guide contained a MongoDB URI with a plaintext
password. Removing it now does not remove it from Git history.

Before deployment:

1. Sign in to MongoDB Atlas and open **Database Access**.
2. Delete or rotate the exposed database user's password.
3. Prefer a new application-only user with minimum required permissions.
4. Never paste the replacement URI into a tracked file, commit, issue, or chat.

If the repository has been public or shared, assume the old credential is
compromised. Git history can be rewritten later after coordinating with every
collaborator, but password rotation is still mandatory.

Never commit `.env`, database URIs/passwords, Sarvam keys, Azure tokens,
service-principal secrets, or personal access tokens.

Confirm `.env` is ignored:

```bash
git check-ignore -v .env
```

---

## 3. Hosting architecture and sizing


| Part     | Service                  | Purpose                        |
| ---------- | -------------------------- | -------------------------------- |
| Source   | GitHub or Azure Repos    | Version-controlled code        |
| Image    | Azure Container Registry | Packaged app and model         |
| App      | Azure Container Apps     | Public frontend and API        |
| Secrets  | Container Apps secrets   | MongoDB URI and Sarvam key     |
| Database | MongoDB Atlas            | Persistent application records |
| Model    | Inside container image   | Translation inference          |

The checkpoint is about 2.1 GB, so the first build, image pull, and startup can
take several minutes.

Recommended starting configuration:

```text
Region:           Central India, if available
CPU:              2 vCPU
Memory:           4 GiB
Minimum replicas: 1 for predictable availability
Maximum replicas: 2 while testing
```

One minimum replica prevents scale-to-zero cold starts but creates continuous
compute charges. Use zero only when cost matters more than first-request delay.

---

## 4. Install prerequisites

You need an Azure subscription, a MongoDB Atlas cluster with the rotated
credential, Git, Azure CLI, and at least 5 GB of free disk space. Docker is
useful for local testing, although ACR can perform the production build.

```bash
git --version
docker --version
az version
```

Docker is installed on this workstation. Azure CLI was not installed when this
guide was prepared.

### Install Azure CLI on Ubuntu/Debian

```bash
curl -sL https://aka.ms/InstallAzureCLIDeb | sudo bash
az version
az login
az account show --output table
```

If you have multiple subscriptions:

```bash
az account list --output table
az account set --subscription "YOUR SUBSCRIPTION NAME OR ID"
az account show --output table
```

Install Container Apps support and register providers:

```bash
az extension add --name containerapp --upgrade
az provider register --namespace Microsoft.App
az provider register --namespace Microsoft.OperationalInsights
az provider register --namespace Microsoft.ContainerRegistry
```

Check registration:

```bash
az provider show --namespace Microsoft.App --query registrationState -o tsv
az provider show --namespace Microsoft.OperationalInsights --query registrationState -o tsv
az provider show --namespace Microsoft.ContainerRegistry --query registrationState -o tsv
```

Each should eventually print `Registered`.

---

## 5. Inspect the repository

```bash
cd "/home/vineet/Desktop/Garhwali MT model"
git status --short --branch
git remote -v
```

The current branch is `refactor/repo-structure`. Never use `git add .` without
reviewing files first. Check every pending change:

```bash
git status --short
git diff
git diff --staged
```

Model artifacts, datasets, local databases, credentials, logs, and virtual
environments should not be pushed as ordinary source.

---

## 6. Create the local environment

```bash
cp .env.example .env
```

Edit `.env` and use the newly rotated Atlas credential:

```dotenv
GARHWALI_MODEL_PATH=artifacts/outputs/mt5-small-v4-production/best
MONGO_URI=mongodb+srv://NEW_APP_USER:URL_ENCODED_PASSWORD@YOUR_CLUSTER.mongodb.net/?retryWrites=true&w=majority
MONGO_DATABASE=garhwali_mt_platform
DEVICE=cpu
DEFAULT_NUM_BEAMS=4
SARVAM_API_KEY=
```

URL-encode special password characters. Leave `SARVAM_API_KEY` empty if speech
is not required. Do not commit `.env`.

```bash
git status --short .env
git check-ignore -v .env
```

---

## 7. Test everything locally

```bash
docker compose up --build
```

In another terminal:

```bash
curl -i http://localhost:8000/
curl -i http://localhost:8000/v1/persistence/health
```

Open:

```text
http://localhost:8000/
http://localhost:8000/docs
http://localhost:8000/queue
http://localhost:8000/adjudication
```

View logs if needed:

```bash
docker compose logs --follow kafal-ai-app
```

Stop it:

```bash
docker compose down
```

Do not deploy until the root page, API docs, database health endpoint, and one
real translation request work locally.

---

## 8. Push the source code

### Option A: Existing GitHub repository

The repository already has a GitHub remote called `origin`.

```bash
git remote get-url origin
git branch --show-current
git status --short
```

Stage only reviewed files. To commit this guide:

```bash
git add deploy/AZURE_DEPLOYMENT_GUIDE.md
git diff --staged
git commit -m "docs: add safe Azure deployment runbook"
git push -u origin refactor/repo-structure
```

Verify:

```bash
git status --short --branch
git log -1 --oneline --decorate
```

It should be up to date with `origin/refactor/repo-structure`.

### Option B: Also push to Azure Repos

Create an empty repository in Azure DevOps and copy its HTTPS clone URL:

```text
https://dev.azure.com/ORGANIZATION/PROJECT/_git/REPOSITORY
```

Add it without replacing GitHub:

```bash
git remote add azure "https://dev.azure.com/ORGANIZATION/PROJECT/_git/REPOSITORY"
git remote -v
git push -u azure refactor/repo-structure
```

Use the browser/Git Credential Manager sign-in when offered, or an Azure DevOps
Personal Access Token as the password. Never put the token in the remote URL.

```bash
git remote get-url azure
```

Azure Repos is optional. Container Apps can deploy code sourced from GitHub.

---

## 9. Define Azure names

Choose a unique lowercase alphanumeric ACR name:

```bash
export KAFAL_RG="rg-kafal-ai"
export KAFAL_LOCATION="centralindia"
export KAFAL_ACR="acrkafalai12345"
export KAFAL_ENV="env-kafal-ai"
export KAFAL_APP="kafal-ai-platform"
export KAFAL_IDENTITY="id-kafal-ai-acr"
export KAFAL_IMAGE="kafal-ai-platform:v1"
```

```bash
az acr check-name --name "$KAFAL_ACR" --query nameAvailable -o tsv
```

Choose another suffix unless it prints `true`.

---

## 10. Create the resource group and ACR

```bash
az group create \
  --name "$KAFAL_RG" \
  --location "$KAFAL_LOCATION" \
  --output table

az acr create \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_ACR" \
  --sku Basic \
  --admin-enabled false \
  --output table
```

Save registry identifiers:

```bash
export KAFAL_ACR_ID="$(az acr show --name "$KAFAL_ACR" --query id -o tsv)"
export KAFAL_ACR_SERVER="$(az acr show --name "$KAFAL_ACR" --query loginServer -o tsv)"
echo "$KAFAL_ACR_SERVER"
```

---

## 11. Build and push the production image

From the repository root:

```bash
az acr build \
  --registry "$KAFAL_ACR" \
  --image "$KAFAL_IMAGE" \
  --file Dockerfile \
  --timeout 7200 \
  .
```

This uploads the Docker context, builds inside Azure, and pushes to ACR. The
Git-ignored checkpoint is still included because the `Dockerfile` copies it and
`.dockerignore` does not exclude it.

```bash
az acr repository show-tags \
  --name "$KAFAL_ACR" \
  --repository kafal-ai-platform \
  --output table
```

You should see `v1`.

If the remote build cannot upload the large context:

```bash
az acr login --name "$KAFAL_ACR"
docker build -t "$KAFAL_ACR_SERVER/$KAFAL_IMAGE" -f Dockerfile .
docker push "$KAFAL_ACR_SERVER/$KAFAL_IMAGE"
```

---

## 12. Give the application safe ACR access

Create a user-assigned managed identity:

```bash
az identity create \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_IDENTITY" \
  --output table
```

Capture its IDs:

```bash
export KAFAL_IDENTITY_ID="$(az identity show \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_IDENTITY" \
  --query id -o tsv)"

export KAFAL_PRINCIPAL_ID="$(az identity show \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_IDENTITY" \
  --query principalId -o tsv)"
```

Assign only image-pull access:

```bash
az role assignment create \
  --assignee-object-id "$KAFAL_PRINCIPAL_ID" \
  --assignee-principal-type ServicePrincipal \
  --role AcrPull \
  --scope "$KAFAL_ACR_ID"
```

```bash
az role assignment list \
  --assignee "$KAFAL_PRINCIPAL_ID" \
  --scope "$KAFAL_ACR_ID" \
  --output table
```

Role assignment propagation may take several minutes.

---

## 13. Create the Container Apps environment

```bash
az containerapp env create \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_ENV" \
  --location "$KAFAL_LOCATION" \
  --output table
```

```bash
az containerapp env show \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_ENV" \
  --output table
```

---

## 14. Read secrets safely

Do not type secrets directly in the deployment command or store them in shell
history:

```bash
read -rsp "New MongoDB Atlas URI: " KAFAL_MONGO_URI
echo
```

---

## 15. Deploy frontend, backend, and model

```bash
az containerapp create \
  --resource-group "$KAFAL_RG" \
  --environment "$KAFAL_ENV" \
  --name "$KAFAL_APP" \
  --image "$KAFAL_ACR_SERVER/$KAFAL_IMAGE" \
  --user-assigned "$KAFAL_IDENTITY_ID" \
  --registry-server "$KAFAL_ACR_SERVER" \
  --registry-identity "$KAFAL_IDENTITY_ID" \
  --ingress external \
  --target-port 8000 \
  --transport auto \
  --cpu 2.0 \
  --memory 4.0Gi \
  --min-replicas 1 \
  --max-replicas 2 \
  --secrets "mongo-uri=$KAFAL_MONGO_URI" \
  --env-vars \
    "MONGO_URI=secretref:mongo-uri" \
    "MONGO_DATABASE=garhwali_mt_platform" \
    "GARHWALI_MODEL_PATH=/app/artifacts/outputs/mt5-small-v4-production/best" \
    "DEVICE=cpu" \
    "DEFAULT_NUM_BEAMS=4" \
  --output table
```

Immediately clear local secret variables:

```bash
unset KAFAL_MONGO_URI
```

If ACR authorization fails, wait several minutes for `AcrPull` propagation and
repeat the create command.

---

## 16. Find and verify the live application

```bash
export KAFAL_FQDN="$(az containerapp show \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --query properties.configuration.ingress.fqdn -o tsv)"

echo "https://$KAFAL_FQDN"
curl -i "https://$KAFAL_FQDN/"
curl -i "https://$KAFAL_FQDN/v1/persistence/health"
```

Open:

```text
https://YOUR_HOSTNAME/
https://YOUR_HOSTNAME/docs
https://YOUR_HOSTNAME/queue
https://YOUR_HOSTNAME/adjudication
https://YOUR_HOSTNAME/v1/persistence/health
```

Deployment is complete only when:

- the landing page renders
- direct navigation and refresh on a React route work
- `/docs` loads
- persistence health succeeds
- the model loads without an out-of-memory error
- one real translation succeeds
- secrets do not appear in browser responses or logs

---

## 17. Status and logs

```bash
az containerapp show \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --output table

az containerapp logs show \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --follow
```

List revisions:

```bash
az containerapp revision list \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --output table
```

---

## 18. Configure MongoDB Atlas networking

The container must be allowed to reach Atlas. For an initial smoke test, Atlas
can temporarily allow `0.0.0.0/0`, but that permits connection attempts from the
entire internet. Require a strong unique password and replace the broad rule
with Azure outbound addresses or private networking afterward.

In Atlas:

1. Open **Network Access** and allow the required Azure traffic.
2. Open **Database Access** and verify least-privilege permissions.
3. Test `/v1/persistence/health` again.

---

## 19. Release a later version

Review, commit, and push source changes:

```bash
git status --short
git diff
git add PATH_TO_REVIEWED_FILES
git diff --staged
git commit -m "describe the change"
git push
```

Build a new immutable tag:

```bash
export KAFAL_IMAGE="kafal-ai-platform:v2"

az acr build \
  --registry "$KAFAL_ACR" \
  --image "$KAFAL_IMAGE" \
  --file Dockerfile \
  --timeout 7200 \
  .

az containerapp update \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --image "$KAFAL_ACR_SERVER/$KAFAL_IMAGE" \
  --output table
```

Repeat every browser, health, database, and translation check.

---

## 20. Roll back

List revisions and update to the last known-good tag:

```bash
az containerapp revision list \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --output table

az containerapp update \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --image "$KAFAL_ACR_SERVER/kafal-ai-platform:v1"
```

Re-run the verification checklist.

---

## 21. Update a secret

```bash
read -rsp "Replacement MongoDB URI: " KAFAL_MONGO_URI
echo

az containerapp secret set \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --secrets "mongo-uri=$KAFAL_MONGO_URI"

unset KAFAL_MONGO_URI
```

Test persistence afterward. A mature production setup should use Azure Key
Vault with managed identity.

To enable the optional Sarvam speech integration:

```bash
read -rsp "Sarvam API key: " KAFAL_SARVAM_KEY
echo

az containerapp secret set \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --secrets "sarvam-api-key=$KAFAL_SARVAM_KEY"

unset KAFAL_SARVAM_KEY

az containerapp update \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --set-env-vars "SARVAM_API_KEY=secretref:sarvam-api-key"
```

Then test both speech-to-text and text-to-speech endpoints.

---

## 22. Common problems

### `az: command not found`

Install Azure CLI using section 4 and open a new terminal.

### Container Apps command rejects an argument

```bash
az upgrade
az extension add --name containerapp --upgrade
az containerapp --help
```

### Registry name is unavailable

Change `KAFAL_ACR`; names are globally unique and accept lowercase letters and
numbers.

### Model files are missing during build

```bash
du -sh artifacts/outputs/mt5-small-v4-production/best
find artifacts/outputs/mt5-small-v4-production/best -maxdepth 1 -type f
```

It should contain `model.safetensors`, tokenizer files, and model configs.

### Container exits or runs out of memory

Inspect logs and confirm at least 4 GiB is allocated. Increase memory with a
compatible CPU/memory combination if real model loading exceeds it.

### Registry authorization or `ImagePullBackOff`

Confirm the tag exists, the managed identity is attached, it has `AcrPull`, and
role propagation has completed.

### Database health fails

Check the rotated URI, URL-encoded password, database name, Atlas Network Access,
cluster status, and database-user permissions.

### Root works but a frontend path returns 404

Confirm the frontend build exists inside the image and FastAPI's SPA fallback
serves `frontend/dist/index.html`.

### Speech features fail

Verify the Container Apps secret, Sarvam account, quota, and API model names.

### First request is slow

The model may be loading after a cold start. Keep one minimum replica for more
predictable availability, accepting the extra cost.

---

## 23. Cost control

Review current prices for Container Apps CPU/memory, minimum replicas, ACR Basic,
logs, network transfer, and MongoDB Atlas. Create an Azure Cost Management budget
and alert. Do not assume a free grant applies to your subscription or region.

For a temporary demonstration:

```bash
az containerapp update \
  --resource-group "$KAFAL_RG" \
  --name "$KAFAL_APP" \
  --min-replicas 0
```

This may cause a long model cold start.

---

## 24. Delete the Azure deployment

Deleting the resource group removes every Azure resource in it. It does not
delete GitHub, Azure Repos, or MongoDB Atlas.

Inspect the exact target first:

```bash
az group show --name "$KAFAL_RG" --output table
az resource list --resource-group "$KAFAL_RG" --output table
```

Only when you intentionally want to remove all resources in that group:

```bash
az group delete --name "$KAFAL_RG"
```

---

## 25. Final checklist

### Source control

- [ ]  Exposed database password is rotated
- [ ]  No secret is present in tracked files or current diffs
- [ ]  `.env` is ignored
- [ ]  Only reviewed files are staged
- [ ]  Commit is pushed to the intended branch and remote
- [ ]  Models and datasets are not accidentally pushed to Git

### Azure

- [ ]  Correct Azure subscription is selected
- [ ]  ACR admin account is disabled
- [ ]  Managed identity has only `AcrPull`
- [ ]  MongoDB and Sarvam values are secrets
- [ ]  HTTPS ingress targets port 8000
- [ ]  CPU and memory are sufficient
- [ ]  Cost budget and alerts exist

### Application

- [ ]  Landing page and nested routes work
- [ ]  `/docs` works
- [ ]  Persistence health succeeds
- [ ]  Translation succeeds with the intended model
- [ ]  Review/adjudication workflows reach MongoDB
- [ ]  Speech works when configured
- [ ]  Logs contain no secrets
- [ ]  Desktop and mobile browser checks pass

Successful hosting proves that the software starts and tested workflows are
reachable. It does not certify translation quality, Gold corpus status,
native-language review, accessibility, privacy/security compliance, or
commercial-use rights.

---

## Official references

- Azure CLI: [https://learn.microsoft.com/cli/azure/install-azure-cli-linux](https://learn.microsoft.com/cli/azure/install-azure-cli-linux)
- Container Apps quickstart: [https://learn.microsoft.com/azure/container-apps/get-started](https://learn.microsoft.com/azure/container-apps/get-started)
- ACR cloud builds: [https://learn.microsoft.com/azure/container-registry/container-registry-quickstart-task-cli](https://learn.microsoft.com/azure/container-registry/container-registry-quickstart-task-cli)
- Container Apps secrets: [https://learn.microsoft.com/azure/container-apps/manage-secrets](https://learn.microsoft.com/azure/container-apps/manage-secrets)
- Registry configuration: [https://learn.microsoft.com/cli/azure/containerapp/registry](https://learn.microsoft.com/cli/azure/containerapp/registry)
- Workload sizing: [https://learn.microsoft.com/azure/container-apps/workload-profiles-overview](https://learn.microsoft.com/azure/container-apps/workload-profiles-overview)
