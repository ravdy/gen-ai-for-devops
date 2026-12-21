# Lecture 4.2: Tokens, tokenization and context windows

Part of [Module 04](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 4.2:** Tokens, tokenization and context windows

## Files

| File | What it is |
|------|------------|
| `count-tokens.sh` | Counts tokens with the local model's own tokenizer (needs Ollama, `jq` and `bc`) |
| `sentence.txt` | One plain English sentence |
| `describe.txt` | `kubectl describe` output |
| `deploy.yaml` | A Kubernetes manifest |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-04-how-llms-work/04-02-tokens-and-context-windows
./count-tokens.sh sentence.txt describe.txt deploy.yaml
```

Compare the characters per token: English text, command output and YAML differ.

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
