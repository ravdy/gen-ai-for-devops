# Lecture 10.3: Data leakage: secrets and PII in prompts

Part of [Module 10](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 10.3:** Data leakage: secrets and PII in prompts

## Files

| File | What it is |
|------|------------|
| `leaky.log` | A log with secrets and personal data in it |
| `redact.py` | Masks secrets and PII before text goes to a model |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-10-security-governance/10-03-secrets-and-pii-redaction
cat leaky.log
python redact.py leaky.log
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
