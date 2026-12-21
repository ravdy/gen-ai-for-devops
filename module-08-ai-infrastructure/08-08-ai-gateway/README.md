# Lecture 8.8: Lab: run an AI gateway locally

Part of [Module 08](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 8.8:** Lab: run an AI gateway locally

## Files

| File | What it is |
|------|------------|
| `config.yaml` | LiteLLM gateway config: two models and a fallback |
| `config-broken.yaml` | The same config with the main model broken, to test the fallback |
| `call_gateway.py` | Calls the gateway like any OpenAI-compatible API |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-08-ai-infrastructure/08-08-ai-gateway
pip install 'litellm[proxy]'
litellm --config config.yaml --port 4000 &          # the gateway
python call_gateway.py

# fallback: the broken config still answers, served by the fallback model
litellm --config config-broken.yaml --port 4001 &
GATEWAY_URL=http://localhost:4001 python call_gateway.py
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
