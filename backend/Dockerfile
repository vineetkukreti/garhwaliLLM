FROM python:3.11-slim

WORKDIR /workspace

COPY requirements.txt /workspace/requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

COPY . /workspace/backend

EXPOSE 8000
CMD ["python", "backend/run_server.py", "--host", "0.0.0.0", "--port", "8000"]
