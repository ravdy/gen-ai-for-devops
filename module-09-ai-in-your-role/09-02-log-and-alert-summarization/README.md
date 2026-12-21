# Lecture 9.2: Use case: log and alert summarization

Part of [Module 09](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 9.2:** Use case: log and alert summarization

## Files

| File | What it is |
|------|------------|
| `checkout.log` | A noisy application log |
| `sample-errors.txt` | The same errors, already deduplicated |
| `summarize.py` | Log and alert summarizer |
| `llm.py` | Copy of the Module 5 helper |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-09-ai-in-your-role/09-02-log-and-alert-summarization
grep -iE 'error|warn' checkout.log | cut -d' ' -f2- | sort | uniq -c | sort -rn | head -50 > errors.txt
python summarize.py errors.txt
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
