# Lecture 8.5: Demo: serve a small open model on Kubernetes

Part of [Module 08](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 8.5:** Demo: serve a small open model on Kubernetes

## Files

| File | What it is |
|------|------------|
| `ollama.yaml` | PVC, Deployment and Service for Ollama on Kubernetes (CPU) |
| `llm.py` | Copy of the Module 5 helper |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-08-ai-infrastructure/08-05-serve-a-model-on-kubernetes
kubectl create namespace ai-serving
kubectl apply -f ollama.yaml
kubectl -n ai-serving rollout status deploy/ollama
kubectl -n ai-serving exec deploy/ollama -- ollama pull llama3.2:1b
kubectl -n ai-serving port-forward svc/ollama 11435:11434 &
curl -s localhost:11435/v1/chat/completions -d '{"model":"llama3.2:1b","messages":[{"role":"user","content":"What is a Kubernetes readiness probe? One sentence."}]}' | jq
OLLAMA_HOST=http://localhost:11435 OLLAMA_MODEL=llama3.2:1b python llm.py
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
