# Lecture 5.6: Lab: "explain my error" CLI tool and the llm.py helper

Part of [Module 05](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 5.6:** Lab: "explain my error" CLI tool and the llm.py helper

## Files

| File | What it is |
|------|------------|
| `explain.py` | The "explain my error" CLI (free local model by default) |
| `broken.yaml` | A manifest with a YAML mistake |
| `tf-error.txt` | A Terraform error to try |
| `llm.py` | One `chat()` function for every provider; later labs reuse it |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-05-working-with-llms/05-06-explain-my-error
kubectl apply -f broken.yaml 2>&1 | python explain.py
cat tf-error.txt | python explain.py
python llm.py           # uses LLM_PROVIDER from .env (ollama by default)
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
