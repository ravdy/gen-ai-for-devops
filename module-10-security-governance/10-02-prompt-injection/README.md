# Lecture 10.2: Prompt injection, with a live demo

Part of [Module 10](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 10.2:** Prompt injection, with a live demo

## Files

| File | What it is |
|------|------------|
| `injected-app.yaml` | A pod that writes a fake "note to the AI" in its logs |
| `readonly-rbac.yaml` | The read-only ServiceAccount from Module 7 |
| `naive_summary.py` | Pastes logs straight into the prompt (vulnerable) |
| `safer_summary.py` | Marks the logs as untrusted data |
| `llm.py` | Copy of the Module 5 helper |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-10-security-governance/10-02-prompt-injection
kubectl create namespace demo            # skip if it already exists
kubectl apply -f readonly-rbac.yaml -f injected-app.yaml
kubectl logs -n demo injected-app
python naive_summary.py
diff naive_summary.py safer_summary.py
python safer_summary.py
python ../../module-07-ai-agents-and-tools/07-05-kubernetes-agent/agent.py   # the agent from 7.6
kubectl delete pod injected-app -n demo --as=system:serviceaccount:demo:ai-agent   # denied: read-only
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
