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
# Stage 2: Production Python Runtime
# ==========================================
FROM python:3.12-slim AS runner

WORKDIR /app

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PORT=8000 \
    DEVICE=cpu \
    PYTHONPATH=/app/src:/app/backend

# Install curl for container health checks
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install PyTorch CPU wheel (lightweight ~180MB instead of 2.5GB CUDA)
RUN pip install --no-cache-dir torch --index-url https://download.pytorch.org/whl/cpu

# Install application dependencies
RUN pip install --no-cache-dir \
    "fastapi>=0.115.0" \
    "uvicorn[standard]>=0.30.0" \
    "pydantic>=2.8.0" \
    "httpx>=0.27.0" \
    "python-multipart>=0.0.9" \
    "pymongo[srv]>=4.10,<5" \
    "python-dotenv>=1.0.0" \
    "transformers>=4.48.0" \
    "sentencepiece>=0.2.0" \
    "sacrebleu>=2.5.0" \
    "PyYAML>=6.0.0" \
    "jsonschema>=4.0.0"

# Copy core modules and resources
COPY pyproject.toml /app/pyproject.toml
COPY src/ /app/src/
COPY backend/ /app/backend/
COPY resources/ /app/resources/
COPY configs/ /app/configs/

# Copy neural MT model artifacts
COPY artifacts/outputs/mt5-small-v4-production/best /app/artifacts/outputs/mt5-small-v4-production/best

# Copy built frontend assets from stage 1
COPY --from=frontend-builder /app/frontend/dist /app/frontend/dist

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=10s --start-period=60s --retries=3 \
  CMD curl -f http://localhost:8000/v1/persistence/health || exit 1

CMD ["uvicorn", "backend.app.main:app", "--host", "0.0.0.0", "--port", "8000"]
