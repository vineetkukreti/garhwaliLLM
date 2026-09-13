# CI/CD — Auto-Deploy on Push

Pushing to `main` builds and deploys automatically via
`.github/workflows/deploy.yml`. Feature branches do **not** deploy.

## Why there are two Dockerfiles

The production checkpoint (`artifacts/outputs/mt5-small-v4-production/best`) is
**2.1 GB and gitignored** (`.gitignore:22`, plus `*.safetensors`). GitHub Actions
runners clone only what is tracked in git, so they never have the model.

A naive "build on push" would therefore produce an image with **no model**, and
`TranslationEngine._try_load_model()` in `backend/app/core/translator.py` would
silently fall back to rule-based string substitution while still reporting
`model_version: "v4"`. Real-looking output, fake translations.

So the build is split:

| File | Contains | Built by | When |
|---|---|---|---|
| `Dockerfile.base` | OS pkgs, PyTorch CPU, Python deps, **the 2.1 GB checkpoint** | You, manually | Only when deps change or you retrain |
| `Dockerfile` | `FROM kafal-base:v4` + application code + built frontend | GitHub Actions | Every push to `main` |

Per-commit builds transfer **zero** model bytes and take ~1–2 min.

## Rebuilding the base image (only after retraining)

Run from a machine that actually holds the checkpoint:

```bash
az acr login --name acrkafalai069557
docker build -f Dockerfile.base -t acrkafalai069557.azurecr.io/kafal-base:v4 .
docker push acrkafalai069557.azurecr.io/kafal-base:v4
```

If you train a v5, use a new tag (`kafal-base:v5`) and bump `BASE_IMAGE` in both
`Dockerfile` and `.github/workflows/deploy.yml`. Keep old tags for rollback.

> If `az acr login` fails with `pass not initialized`, your Docker credential
> store isn't set up. Either run `pass init <gpg-key>`, or remove the
> `credsStore` line from `~/.docker/config.json` and use:
> `az acr login -n acrkafalai069557 --expose-token --query accessToken -o tsv \
>   | docker login acrkafalai069557.azurecr.io -u 00000000-0000-0000-0000-000000000000 --password-stdin`

## Azure resources the pipeline touches

| Thing | Value |
|---|---|
| Resource group | `rg-kafal-ai` |
| Registry | `acrkafalai069557.azurecr.io` (Basic, admin disabled) |
| Container App | `kafal-ai-platform` |
| Live URL | https://kafal-ai-platform.yellowplant-4005cc80.southeastasia.azurecontainerapps.io |

**Auth model** — no registry passwords anywhere:

- **CI pushes** using service principal `kafal-ai-github-deploy`, which holds
  `Contributor` on `rg-kafal-ai` **only** (not the subscription) and `AcrPush`
  on the registry. Stored as the GitHub secret `AZURE_CREDENTIALS`.
- **The app pulls** using the user-assigned managed identity `id-kafal-ai-acr`,
  which holds `AcrPull`. This was already configured and is untouched.

## GitHub secrets

Only one is required:

| Secret | Purpose |
|---|---|
| `AZURE_CREDENTIALS` | Service principal JSON for `azure/login` |

To rotate it:

```bash
SUB=$(az account show --query id -o tsv)
az ad sp credential reset --id <clientId> --json-auth > creds.json
gh secret set AZURE_CREDENTIALS --repo vineetkukreti/garhwaliLLM < creds.json
rm creds.json
```

## What the workflow guards against

Because a missing model degrades *silently*, the pipeline asserts correctness
rather than trusting a green build:

1. **Pre-build** — fails if `kafal-base:v4` is absent from ACR.
2. **Build-time** — `Dockerfile` runs `test -f` on `config.json` and
   `model.safetensors`; a base image without the checkpoint fails the build.
3. **Post-deploy** — polls `/health` until HTTP 200 (up to 5 min).
4. **Smoke test** — POSTs a real sentence to `/v1/translate` and **fails the
   deploy** if the response starts with `[गढ़वळि]`, the rule-based fallback's
   signature for unmatched input.

Each deploy is tagged with the commit SHA (not just `:latest`) so revisions are
traceable and rollback is unambiguous.

## Rollback

```bash
# list recent images
az acr repository show-tags -n acrkafalai069557 --repository kafal-ai-platform \
  --orderby time_desc -o table

# roll back to a specific commit
az containerapp update -n kafal-ai-platform -g rg-kafal-ai \
  --image acrkafalai069557.azurecr.io/kafal-ai-platform:<sha>
```

## Known gap: no logs

`az containerapp logs show` currently fails with `KeyError: 'eventStreamEndpoint'`
— the Container Apps environment has no Log Analytics workspace attached, so
there is no log access for debugging failed revisions. Worth wiring up:

```bash
az monitor log-analytics workspace create -g rg-kafal-ai -n log-kafal-ai
# then associate it with the Container Apps environment
```
