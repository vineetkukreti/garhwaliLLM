# Global build arg: must be declared before ANY FROM to be usable in a FROM line.
ARG BASE_IMAGE=acrkafalai069557.azurecr.io/kafal-base:v4

# ==========================================
# Stage 1: Build Frontend (Vite + React)
# ==========================================
FROM node:20-alpine AS frontend-builder
WORKDIR /app/frontend

COPY frontend/package*.json ./
RUN npm ci

COPY frontend/ ./
RUN npm run build

# ==========================================
# Stage 2: Application layer on frozen base
#
# BASE_IMAGE carries PyTorch, Python deps, and the mT5-small v4 checkpoint.
# It is built separately from Dockerfile.base (see that file's header) because
# the 2.1GB checkpoint is gitignored and absent on CI runners.
# ==========================================
FROM ${BASE_IMAGE} AS runner

WORKDIR /app

# Application code — the only part that changes per commit.
COPY pyproject.toml /app/pyproject.toml
COPY src/ /app/src/
COPY backend/ /app/backend/
COPY resources/ /app/resources/
COPY configs/ /app/configs/

# Built frontend assets from stage 1
COPY --from=frontend-builder /app/frontend/dist /app/frontend/dist

# Fail the build rather than ship an image that would silently fall back to
# rule-based translation. Guards against a base image built without the model.
RUN test -f /app/artifacts/outputs/mt5-small-v4-production/best/config.json \
 && test -f /app/artifacts/outputs/mt5-small-v4-production/best/model.safetensors \
 || (echo "FATAL: mT5 v4 checkpoint missing from base image" && exit 1)

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
  CMD curl -f http://localhost:8000/v1/persistence/health || exit 1

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
