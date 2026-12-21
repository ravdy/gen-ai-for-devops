# AI Ops Assistant

Answers on-call questions from runbooks and live Kubernetes status, read-only by design.

## Architecture
question -> router (local model) -> docs: RAG over runbooks, with citations
                                 -> live: agent with read-only Kubernetes tools
                                 -> both: agent + runbook context
Shipped with Helm, CI eval gate, trivy scan, ArgoCD. Metrics: tokens, cost, latency.

## Example
Q: Which pods are failing in demo?
A: worker-oom is OOMKilled (exit 137, 100Mi limit). Raise the limit or reduce allocation.

## Run it locally
python ingest/ingest.py
cd app && uvicorn main:app --port 8000
curl -s localhost:8000/ask -d '{"question": "How do I fail over Redis?"}' -H 'Content-Type: application/json'

## Design decisions
- RAG, not fine-tuning: runbooks change weekly; re-indexing takes seconds.
- Read-only RBAC: the agent cannot change the cluster, even if a prompt tricks it.
- Eval gate in CI: refusal cases must pass; a softened prompt fails the build.
- Cost: docs questions run on a local model (free); live questions about 3 to 5 cents each (measured).
