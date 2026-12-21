# Module 09: Bringing AI Into Your Current Role

**Video:** about 25 minutes | **Level:** Intermediate | **Hands-on:** 4 real-world use-case demos

## Overview

This module is about impact at work. You'll learn a simple framework for picking AI use cases that are valuable and safe, then walk through practical examples that DevOps, SRE and Platform teams can adopt quickly. For each one, we cover how it works, the risks, how to validate the output, and how to measure whether it's worth it. You'll finish with a playbook for proposing AI initiatives to your manager.

## Learning Objectives

By the end of this module, you will be able to:

- Evaluate AI use cases by value, risk and ease of verification
- Build a log and alert summarization workflow
- Design an incident triage assistant
- Use AI assistants and AI coding agents to generate IaC and pipeline code safely
- Add AI-assisted code review to a CI pipeline
- Draft postmortems with AI support
- Build a basic ChatOps bot
- Measure ROI and pitch an AI initiative to your manager

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 9.1 | A framework for picking good AI use cases | - |
| 9.2 | Use case: log and alert summarization | [`09-02-log-and-alert-summarization/`](09-02-log-and-alert-summarization/) |
| 9.3 | Use case: incident triage assistant | [`09-03-incident-triage-assistant/`](09-03-incident-triage-assistant/) reuses your 6.5 and 7.5 folders |
| 9.4 | Use case: generating Terraform, Helm and pipeline code safely | [`09-04-generating-iac-safely/`](09-04-generating-iac-safely/) |
| 9.5 | Use case: AI code review in CI with GitHub Actions | [`09-05-ai-code-review-in-ci/`](09-05-ai-code-review-in-ci/) |
| 9.6 | Use case: postmortem drafting | [`09-06-postmortem-drafting/`](09-06-postmortem-drafting/) |
| 9.7 | Use case: a Slack ChatOps bot | [`09-07-slack-chatops-bot/`](09-07-slack-chatops-bot/) runs inside your 6.5 folder |
| 9.8 | Measuring ROI and pitching AI to your manager | - |

## Key Concepts

**Use-case selection framework**

Score each idea from 1 to 5:

| Factor | Question |
|--------|----------|
| Value | How much time or pain does this save, and how often? |
| Risk | What's the worst outcome if the AI is wrong? |
| Verifiability | How easily can a human or tool check the output? |
| Data readiness | Is the needed data accessible and allowed to be sent to a model? |

```mermaid
quadrantChart
    title Pick high value, low risk first
    x-axis Low risk --> High risk
    y-axis Low value --> High value
    quadrant-1 Later, with guardrails
    quadrant-2 Start here
    quadrant-3 Skip
    quadrant-4 Avoid
    Alert summaries: [0.2, 0.8]
    Postmortem drafts: [0.15, 0.6]
    AI code review: [0.3, 0.65]
    Auto-restart pods: [0.75, 0.6]
    Auto-apply Terraform: [0.9, 0.7]
```

**Start with:** high value, low risk, easy to verify. Summaries, drafts and read-only analysis are ideal first projects. Autonomous production changes are not.

**Use-case summary**

| Use case | Value | Risk | How to validate |
|----------|-------|------|-----------------|
| Log & alert summarization | Faster understanding during incidents | Low: read-only | Link every summary to the raw logs |
| Incident triage assistant | Faster time to diagnosis | Low–medium | Suggestions only; the on-call engineer decides |
| IaC & pipeline generation | Faster authoring | Medium | Linting, `terraform plan`, policy checks, PR review |
| AI code review in CI | Catches issues earlier | Low: advisory only | Comments don't block merges at first |
| Postmortem drafting | Saves hours per incident | Low | Human edits and owns the final document |
| ChatOps bot | Self-service answers for the team | Low–medium | Read-only tools, RBAC, audit logs |

## Demos

**Lab files:** [`09-02-log-and-alert-summarization/`](09-02-log-and-alert-summarization/), [`09-04-generating-iac-safely/`](09-04-generating-iac-safely/), [`09-05-ai-code-review-in-ci/`](09-05-ai-code-review-in-ci/), [`09-06-postmortem-drafting/`](09-06-postmortem-drafting/), [`09-07-slack-chatops-bot/`](09-07-slack-chatops-bot/). Open a terminal in your copy of the course repo, activate the virtual environment (`source .venv/bin/activate`), then go to the lecture's folder:

```bash
cd module-09-ai-in-your-role/09-02-log-and-alert-summarization
python summarize.py sample-errors.txt
```

| File | What it is |
|------|------------|
| `09-02-.../summarize.py` | Log and alert summarizer (free track via `llm.py`) |
| `09-02-.../sample-errors.txt` | Sample deduplicated error lines to try it on |
| `09-05-.../github-actions/` | AI code review workflow and script; copy into your own repo |
| `09-07-.../slackbot.py` | Slack ChatOps bot; copy it into your Module 6 `06-05-runbook-assistant/` folder and run it there |
| `llm.py` | Copy of the Module 5 helper, in each folder that needs it |

Every folder has a `README.md` with the exact commands from its lecture.


### 9.2 Log & Alert Summarization

Pipe a burst of alerts or a log excerpt to the model and get back:

- What is happening, in 2–3 sentences
- Affected services
- Likely starting point and time
- Suggested first checks

**Tip:** deduplicate and trim logs before sending. It improves quality and cuts token cost.

### 9.3 Incident Triage Assistant

Combine the Module 6 RAG runbook assistant with the Module 7 read-only agent:

```mermaid
flowchart LR
    A[Alert fires] --> B[Triage assistant]
    B --> C[RAG: find matching runbook]
    B --> D[Agent: read-only cluster checks]
    C --> E[Triage note]
    D --> E
    E --> F[On-call engineer decides]
```

1. Alert fires → assistant receives the alert payload
2. Retrieves relevant runbooks
3. Checks live status with read-only tools
4. Posts a triage summary: likely cause, relevant runbook, suggested next steps

### 9.5 AI Code Review in CI

A GitHub Actions workflow that runs on pull requests:

1. Collect the diff for Terraform, Kubernetes YAML and Dockerfiles
2. Send it to a model with a review checklist (security, cost, reliability, best practices)
3. Post findings as a PR comment
4. **Advisory only**: doesn't fail the build; humans decide

Keep the diff size limited, store the API key in GitHub Secrets, and be mindful of sending proprietary code to external APIs. Check your company policy first.

### 9.7 Slack ChatOps Bot

A bot that answers questions in a team channel:

- "What's the runbook for Redis failover?" → RAG answer with citation
- "Status of pods in checkout?" → read-only agent tool
- Restrict which channels and users can use it, and log every request

## IaC Generation: Safe Workflow

```mermaid
flowchart LR
    A[AI drafts code<br/>chat or coding agent] --> B[Lint and validate]
    B --> C[Security and policy scan]
    C --> D[terraform plan / dry-run]
    D --> E[Human review in PR]
    E --> F[Merge via normal CI/CD]
```

**AI coding agents** can now work directly in your terminal or repository: editing files, running commands and opening pull requests. Treat them like a new team member: work on a branch, no credentials for real environments, and every change goes through a PR.

AI-generated code goes through **exactly the same** pipeline as human-written code. No shortcuts.

## Measuring ROI

Track before and after:

- Time spent per task (e.g. postmortem writing, PR review)
- Mean time to acknowledge / diagnose (MTTA / MTTD)
- Number of alerts needing human attention
- Monthly AI cost (tokens and infra)
- Engineer satisfaction (a quick survey)

## Pitching to Your Manager: One-Page Template

1. **Problem:** what hurts today, with numbers
2. **Proposal:** the specific AI use case
3. **Scope:** read-only / advisory pilot, one team, 4–6 weeks
4. **Risks & controls:** data handling, validation, human-in-the-loop
5. **Cost:** estimated monthly spend
6. **Success metrics:** what you'll measure and the target
7. **Next step:** what approval you need

## Module Checklist

- [ ] I've scored at least three AI use cases from my own work
- [ ] I've built the log/alert summarization demo
- [ ] I understand how the triage assistant combines RAG and agents
- [ ] I've set up an advisory AI review step in a CI pipeline
- [ ] I have a safe workflow for AI-generated IaC
- [ ] I've drafted a one-page proposal for an AI pilot in my team

**Previous:** [Module 08](../module-08-ai-infrastructure/) | **Next:** [Module 10: Security, Governance & Responsible AI](../module-10-security-governance/)
