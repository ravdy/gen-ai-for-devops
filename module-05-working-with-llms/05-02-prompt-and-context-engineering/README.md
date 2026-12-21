# Lecture 5.2: Prompt and context engineering

Part of [Module 05](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 5.2:** Prompt and context engineering

## Files

| File | What it is |
|------|------------|
| `ask-prompt.sh` | Sends a system prompt and a user prompt to the local model, JSON reply |
| `system.txt` | The system prompt |
| `prompt.txt` | A good prompt: task, context, output format |
| `vague.txt` | A vague prompt, for comparison |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-05-working-with-llms/05-02-prompt-and-context-engineering
./ask-prompt.sh system.txt prompt.txt
./ask-prompt.sh system.txt vague.txt | jq keys
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
