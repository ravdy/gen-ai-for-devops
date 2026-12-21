# Lecture 9.6: Use case: postmortem drafting

Part of [Module 09](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 9.6:** Use case: postmortem drafting

## Files

| File | What it is |
|------|------------|
| `incident-timeline.txt` | A raw incident timeline |
| `draft_postmortem.py` | Drafts a blameless postmortem from it |
| `llm.py` | Copy of the Module 5 helper |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-09-ai-in-your-role/09-06-postmortem-drafting
python draft_postmortem.py incident-timeline.txt > draft.md
cat draft.md
```

A human edits and owns the final postmortem.

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
