# Lecture 9.4: Use case: generating Terraform, Helm and pipeline code safely

Part of [Module 09](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 9.4:** Use case: generating Terraform, Helm and pipeline code safely

## Files

| File | What it is |
|------|------------|
| `iac-prompt.txt` | The prompt that asks for a Deployment manifest |
| `gen-iac.sh` | Sends the prompt to the local model |
| `deploy-reviewed.yaml` | The manifest after human review |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-09-ai-in-your-role/09-04-generating-iac-safely
./gen-iac.sh > deploy.yaml; cat deploy.yaml
kubectl apply --dry-run=server -f deploy.yaml           # check it before you trust it
kubectl apply --dry-run=server -f deploy-reviewed.yaml
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
