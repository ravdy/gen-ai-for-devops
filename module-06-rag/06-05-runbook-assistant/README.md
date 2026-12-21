# Lectures 6.5, 6.6 and 6.7

Part of [Module 06](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 6.5:** Lab part 1: ingest runbooks and postmortems
- **Lecture 6.6:** Lab part 2: query, answer and cite sources
- **Lecture 6.7:** Evaluating LLM apps: test sets, LLM-as-judge and A/B tests

## Files

| File | What it is |
|------|------------|
| `sample-docs/` | Sample runbooks and a postmortem |
| `ingest.py` | Splits the docs by heading and stores them in Chroma (lecture 6.5) |
| `ask.py` | Answers a question from the docs, with citations (lecture 6.6) |
| `eval-set.yaml` | Test questions and the facts a good answer must contain (lecture 6.7) |
| `eval.py` | Scores the assistant with LLM-as-judge (lecture 6.7) |
| `llm.py` | Copy of the Module 5 helper |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-06-rag/06-05-runbook-assistant
# 6.5: ingest
python ingest.py
ls vectordb

# 6.6: ask, with citations
python ask.py How do I fail over the primary database
python ask.py How do I configure the office printer     # not in the docs: it should say so

# 6.7: evaluate
python eval.py
```

This one folder is used by lectures 6.5, 6.6 and 6.7, and again in 9.3 and 9.7. The first `python ingest.py` downloads a small embedding model (about 80 MB).

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
