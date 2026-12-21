# Lecture 9.3: Use case: incident triage assistant

Part of [Module 09](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 9.3:** Use case: incident triage assistant

This lecture has no new files. It combines two folders you already have:

- the runbook assistant: [`module-06-rag/06-05-runbook-assistant/`](../../module-06-rag/06-05-runbook-assistant/)
- the broken apps: [`module-07-ai-agents-and-tools/07-05-kubernetes-agent/broken-apps/`](../../module-07-ai-agents-and-tools/07-05-kubernetes-agent/broken-apps/)

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
kubectl create namespace payments        # skip if it already exists
kubectl apply -n payments -f module-07-ai-agents-and-tools/07-05-kubernetes-agent/broken-apps/oom.yaml

# the cluster half: read-only checks
kubectl get pods -n payments
kubectl describe pod -n payments -l app=worker-oom | grep -A5 'Last State'

# the runbook half: ask the Module 6 assistant
cd module-06-rag/06-05-runbook-assistant
python ask.py 'Alert CheckoutHighErrorRate: checkout-api pods OOMKilled after the 13:55 deploy. What is the quickest safe fix?'
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.
