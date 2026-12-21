# Module 12: Career Paths & What's Next

**Video:** about 14 minutes | **Level:** All | **Hands-on:** Personal skills roadmap

## Overview

You now understand how AI works, can build RAG applications and agents, can serve models on Kubernetes, and can deploy AI systems securely through CI/CD and GitOps. This final module helps you turn that into career progress: which paths are open to infrastructure engineers, what to learn next, and how to present your capstone project to employers.

## Learning Objectives

By the end of this module, you will be able to:

- Compare AI career paths available to infrastructure engineers
- Build a personal six-month learning roadmap
- Present your capstone project effectively in your portfolio and interviews
- Choose your next learning step

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 12.1 | AI career paths for infra engineers | - |
| 12.2 | A skills roadmap for the next six months | - |
| 12.3 | Showcasing the capstone in your portfolio and interviews | [`../module-11-capstone-ai-ops-assistant/ai-ops-assistant/`](../module-11-capstone-ai-ops-assistant/ai-ops-assistant/) `README.md` (a portfolio README to copy) |
| 12.4 | Where to go next | - |

## Career Paths

| Path | What you'd do | Skills to deepen |
|------|---------------|------------------|
| **MLOps Engineer** | Build pipelines to train, deploy and monitor ML models | ML pipelines, model registries, drift monitoring, feature stores |
| **LLMOps Engineer** | Operate LLM applications in production | Evals, prompt versioning, LLM observability, cost optimization |
| **AI Platform Engineer** | Build internal platforms for GPU compute and model serving | Kubernetes GPU scheduling, KServe/vLLM, multi-tenancy, FinOps |
| **AIOps Engineer** | Apply AI to IT operations | Anomaly detection, alert correlation, incident automation |
| **DevOps/SRE with AI skills** | Stay in your role but lead AI adoption in the team | Use cases from Module 9, security, internal tooling |

```mermaid
flowchart LR
    Y[You today:<br/>Cloud, DevOps, SRE] --> A[MLOps]
    Y --> B[LLMOps]
    Y --> C[AI Platform Eng]
    Y --> D[AIOps]
    Y --> E[AI lead in current team]
```

You don't need to change jobs to benefit. Many engineers start by becoming "the AI person" on their current team.

## Six-Month Roadmap Template

| Month | Focus | Outcome |
|-------|-------|---------|
| 1 | Finish and polish the capstone | Portfolio-ready repository |
| 2 | Pilot one AI use case at work (Module 9) | Measurable result to talk about |
| 3 | Go deeper on your chosen path | One advanced project in that area |
| 4 | Learn evaluation and observability in depth | Eval suite + dashboards for your projects |
| 5 | Share your work: blog post, talk or internal demo | Visibility and credibility |
| 6 | Update your resume and LinkedIn, then apply or propose a new role internally | Next career step |

```mermaid
timeline
    title Six-month AI roadmap
    Month 1 : Polish capstone on GitHub
    Month 2 : Pilot one AI use case at work
    Month 3 : Deep project in your chosen path
    Month 4 : Evaluation and observability in depth
    Month 5 : Share your work publicly or internally
    Month 6 : Update resume, apply or propose a role
```

Fill in your own version and revisit it monthly.

## Showcasing Your Capstone

**Resume bullet examples:**

- Built and deployed an AI Ops Assistant combining RAG and read-only Kubernetes tools, delivered via GitHub Actions and ArgoCD with Prometheus-based token and cost monitoring
- Implemented AI security controls including least-privilege RBAC, prompt injection defenses, secret redaction and full audit logging

**In interviews, be ready to discuss:**

- Why you chose RAG over fine-tuning
- How you prevent the agent from making harmful changes
- How you measure answer quality (your evaluation set)
- What it costs to run and how you'd reduce it
- How you'd scale it to 100 engineers

Interviewers care as much about **your trade-off reasoning** as about the code.

## Where to Go Next

Continue with the **MLOps course**, which covers Day-2 Operations for ML systems: model training pipelines, model registries, deployment strategies, drift detection, retraining and AIOps practices.

## Final Checklist

- [ ] I've chosen the career path that interests me most
- [ ] I've written my six-month roadmap
- [ ] My capstone repository is public and documented
- [ ] I've written at least two resume bullets based on this course
- [ ] I've identified one AI use case to pilot in my current role

**Congratulations on completing the course!**

**Previous:** [Module 11](../module-11-capstone-ai-ops-assistant/) | **Back to:** [Course overview](../README.md)
