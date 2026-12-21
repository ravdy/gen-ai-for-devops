# Lecture 9.5: Use case: AI code review in CI with GitHub Actions

Part of [Module 09](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 9.5:** Use case: AI code review in CI with GitHub Actions

## Files

| File | What it is |
|------|------------|
| `make-infra-repo.sh` | Creates a tiny local repo with a risky change on a branch |
| `_feature.tf` | `_Dockerfile`: the risky change it adds |
| `github-actions/review.py` | Sends the diff to a model with a review checklist |
| `github-actions/ai-review.yaml` | The GitHub Actions workflow; copy it into your own repo |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-09-ai-in-your-role/09-05-ai-code-review-in-ci
./make-infra-repo.sh
cd infra-repo && git diff main...HEAD -- '*.tf' '*.yaml' '*.yml' 'Dockerfile' > ../diff.txt; cd ..
python github-actions/review.py diff.txt
```

`review.py` uses a hosted model (`ANTHROPIC_API_KEY`). In GitHub, store the key in Actions secrets, never in the repo.

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
