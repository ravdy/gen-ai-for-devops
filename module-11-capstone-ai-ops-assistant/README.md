# Module 11: Capstone, the AI Ops Assistant

**Video:** about 29 minutes | **Level:** Intermediate | **Hands-on:** End-to-end build and deployment

## Overview

This capstone brings the whole course together. You'll build an **AI Ops Assistant** that answers questions from runbooks and postmortems, checks live Kubernetes status through read-only tools, and runs like a real production service: containerized, deployed with Helm through GitHub Actions and ArgoCD, monitored with Prometheus and Grafana, and hardened using the security practices from Module 10.

When you're done, you'll have a portfolio project that shows both AI skills **and** production engineering skills, which is exactly the combination hiring managers are looking for.

## Learning Objectives

By the end of this module, you will be able to:

- Design the architecture of a production-style AI application
- Combine RAG and agent tools in one service
- Containerize and package an AI application with Helm
- Deploy it through CI/CD and GitOps
- Instrument it with AI-specific metrics and dashboards
- Apply security hardening and present the finished project

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 11.1 | Architecture walkthrough | - |
| 11.2 | Build the RAG component | [`ai-ops-assistant/`](ai-ops-assistant/) `ingest/`, `app/ask.py`, `app/main.py`, `app/eval.py` |
| 11.3 | Add agent tools for live cluster status | [`ai-ops-assistant/`](ai-ops-assistant/) `app/router.py`, `app/agent.py`, `app/redact.py` |
| 11.4 | Containerize the application | [`ai-ops-assistant/`](ai-ops-assistant/) `Dockerfile`, `.dockerignore`, `.trivyignore` |
| 11.5 | Helm chart and Kubernetes deployment | [`ai-ops-assistant/`](ai-ops-assistant/) `chart/` |
| 11.6 | CI/CD with GitHub Actions and ArgoCD | [`ai-ops-assistant/`](ai-ops-assistant/) `.github/workflows/ci.yaml`, `deploy/argocd-app.yaml` |
| 11.7 | Monitoring with Prometheus and Grafana | [`ai-ops-assistant/`](ai-ops-assistant/) `app/metrics.py`, `monitoring/`, `chart/templates/servicemonitor.yaml` |
| 11.8 | Security hardening and final demo | [`ai-ops-assistant/`](ai-ops-assistant/) `chart/templates/networkpolicy.yaml` |

## Architecture

```mermaid
flowchart TB
    U[User or Slack] --> API[AI Ops Assistant<br/>FastAPI service]
    API --> RT{Router: docs, live status, or both}
    RT --> RAG[RAG component]
    RT --> AG[Agent tools<br/>read-only RBAC]
    RAG --> VDB[(Vector DB:<br/>runbooks, postmortems)]
    AG --> K8S[(Kubernetes API)]
    RAG --> LLM[LLM provider<br/>Bedrock, API or self-hosted]
    AG --> LLM
    API -- /metrics --> PROM[Prometheus] --> GRAF[Grafana]
    SEC[External Secrets] -.API key.-> API
```

```mermaid
flowchart LR
    Dev[git push] --> GHA[GitHub Actions:<br/>test, eval gate, build, scan]
    GHA --> REG[Container registry]
    GHA --> GITOPS[GitOps repo:<br/>new image tag]
    GITOPS --> ARGO[ArgoCD]
    ARGO --> K[Kubernetes cluster]
```


## Build Guide

**Reference solution:** the full, tested project from the videos is in [`ai-ops-assistant/`](ai-ops-assistant/). Build your own first, then compare.

**Starting point:** create a new folder (or a new GitHub repo) called `my-ai-ops-assistant`, then copy in the pieces you already built. Run this from the root of your copy of the course repo:

```bash
mkdir -p my-ai-ops-assistant/app my-ai-ops-assistant/ingest my-ai-ops-assistant/docs
cp module-06-rag/06-05-runbook-assistant/{ask.py,llm.py} my-ai-ops-assistant/app/
cp module-06-rag/06-05-runbook-assistant/ingest.py my-ai-ops-assistant/ingest/
cp module-06-rag/06-05-runbook-assistant/sample-docs/*.md my-ai-ops-assistant/docs/
cp module-07-ai-agents-and-tools/07-05-kubernetes-agent/agent.py my-ai-ops-assistant/app/
cp module-10-security-governance/10-03-secrets-and-pii-redaction/redact.py my-ai-ops-assistant/app/
```

Then follow the steps below to turn them into one service.

### 11.2 RAG Component

- Reuse the ingestion and query code from Module 6
- Load documents from a `docs/` folder or a Git repository
- Run ingestion as a separate job (Kubernetes Job or CronJob), not at app startup
- Return answers with citations

### 11.3 Agent Tools

- Reuse the read-only tools from Module 7
- Add a routing step: a small, fast model decides whether a question needs docs, live status or both
- Enforce a step limit and a timeout per request

### 11.4 Containerize

- Multi-stage Dockerfile with a slim base image
- Run as a non-root user
- No secrets baked into the image
- Health endpoints: `/healthz` (liveness) and `/readyz` (readiness)
- Scan the image in CI

### 11.5 Helm Chart

The chart should include:

- Deployment with resource requests/limits and probes
- Service (and optional Ingress)
- ServiceAccount + read-only ClusterRole + binding
- ConfigMap for non-secret settings (model ID, top-k, max steps)
- ExternalSecret or Secret reference for API credentials
- Job for document ingestion
- ServiceMonitor for Prometheus

### 11.6 CI/CD and GitOps

**GitHub Actions (CI):**

1. Lint and test the Python code
2. Run the RAG evaluation set from Module 6 as a quality gate
3. Build and scan the container image
4. Push to the container registry
5. Update the image tag in the GitOps repository

**ArgoCD (CD):**

- Watches the GitOps repo and syncs the Helm release to the cluster
- Changes to prompts, model settings or config go through Git and PR review, just like code

### 11.7 Monitoring

Expose these custom Prometheus metrics:

| Metric | Type |
|--------|------|
| `assistant_requests_total{route, status}` | Counter |
| `assistant_request_duration_seconds` | Histogram |
| `assistant_llm_tokens_total{direction="input/output", model}` | Counter |
| `assistant_llm_cost_usd_total{model}` | Counter |
| `assistant_tool_calls_total{tool, status}` | Counter |
| `assistant_rag_no_context_total` | Counter |

Build a Grafana dashboard showing request rate, p95 latency, error rate, tokens per hour, estimated daily cost and tool usage. Add alerts for error rate spikes and daily cost above budget.

### 11.8 Security Hardening

Walk through the Module 10 security checklist:

- [ ] Read-only RBAC for the agent's ServiceAccount
- [ ] Allow-listed tools only
- [ ] Secrets from a secrets manager, never in Git or the image
- [ ] Redaction of secrets and PII before model calls
- [ ] Retrieved content treated as untrusted
- [ ] Rate limiting and token limits
- [ ] Every request and tool call logged
- [ ] NetworkPolicy restricting egress to required endpoints only

## Final Demo Script

Record or present a 5-minute walkthrough:

1. Show the architecture diagram
2. Ask a runbook question → answer with citation
3. Break a deployment → ask "What's wrong in the demo namespace?" → agent diagnoses it
4. Show the prompt injection attempt failing safely
5. Push a config change → watch GitHub Actions and ArgoCD deploy it
6. Show the Grafana dashboard with token and cost metrics

## Submission Checklist

- [ ] Public GitHub repository with a clear README and architecture diagram
- [ ] Working Dockerfile and Helm chart
- [ ] GitHub Actions workflow with a RAG evaluation quality gate
- [ ] ArgoCD application manifest
- [ ] Grafana dashboard JSON committed to the repo
- [ ] Security checklist completed and documented
- [ ] Demo video or screenshots

## Ideas to Extend the Project

- Slack integration using the ChatOps pattern from Module 9
- Support for multiple LLM providers with automatic fallback
- Response caching to cut cost
- Canary rollouts of new prompts or models with Argo Rollouts
- Additional read-only tools for AWS (e.g. CloudWatch alarms, EC2 status)

**Previous:** [Module 10](../module-10-security-governance/) | **Next:** [Module 12: Career Paths & What's Next](../module-12-career-paths/)
