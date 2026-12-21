# Lecture 4.5: Randomness and hallucinations: why output needs checking

Part of [Module 04](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 4.5:** Randomness and hallucinations: why output needs checking

## Files

| File | What it is |
|------|------------|
| `ask.sh` | One call to the local model: `./ask.sh "PROMPT" [temperature] [seed]` |
| `question.txt` | A question with one right answer |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-04-how-llms-work/04-05-randomness-and-hallucinations
cat question.txt
for s in 1 2 3; do ./ask.sh "$(cat question.txt)" 1 $s; done   # same question, three answers
```

Check each suggested command before you trust it. `kubectl restart pods` does not exist; `kubectl rollout restart deployment -n payments` does.

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
