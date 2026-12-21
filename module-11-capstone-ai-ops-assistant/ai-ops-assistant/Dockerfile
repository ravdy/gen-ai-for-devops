# Build stage: install dependencies
FROM python:3.12-slim AS build
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

# Runtime stage: only what is needed to run
FROM python:3.12-slim
RUN useradd --uid 10001 --create-home app
WORKDIR /app
COPY --from=build /install /usr/local
# the embedding model, baked in so pods never download it at runtime
COPY --chown=10001 models/ /home/app/.cache/chroma/onnx_models/all-MiniLM-L6-v2/
COPY app/ ./app/
COPY ingest/ ./ingest/
COPY docs/ ./docs/
USER 10001
EXPOSE 8000
CMD ["uvicorn", "main:app", "--app-dir", "app", "--host", "0.0.0.0", "--port", "8000"]
