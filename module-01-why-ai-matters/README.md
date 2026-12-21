# Module 01: Why AI Matters for Cloud, DevOps & SRE Engineers

**Video:** about 23 minutes | **Level:** Beginner | **Hands-on:** Lab setup + your first AI call

## Overview

AI is no longer a separate discipline sitting next to infrastructure. It is showing up inside the tools you use, in the systems you are asked to host, and in the job descriptions you read. This module explains what is changing, why infrastructure engineers are well placed to lead it, and what you'll build during this course.

## Learning Objectives

By the end of this module, you will be able to:

- Explain how AI is changing Cloud, DevOps, SRE and Platform Engineering roles
- Describe emerging roles such as MLOps, LLMOps, AIOps and AI Platform Engineer
- Identify which of your existing skills transfer directly to AI work
- Understand the course roadmap and the capstone project
- Install the lab tools on Windows, macOS or Linux
- Run an AI model on your own machine and use it to explain a real Kubernetes error

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 1.1 | Welcome and who this course is for | - |
| 1.2 | How AI is changing infra roles | - |
| 1.3 | New roles on the market | - |
| 1.4 | Course roadmap, capstone preview and lab setup overview | - |
| 1.5 | How to use this course and its resources | the course [README](../README.md) |
| 1.6 | Set up your lab machine: Windows (WSL2) | - |
| 1.7 | Set up your lab machine: macOS | - |
| 1.8 | Set up your lab machine: Linux (Ubuntu) | - |
| 1.9 | Finish the setup: cluster, models and course files | repo root: `SETUP.md`, `requirements.txt`, `.env.example`, `scripts/check-setup.sh` |
| 1.10 | Your first AI call | commands only (in the module notes) |

Watch **only one** of lectures 1.6, 1.7 or 1.8: the one for your operating system.

## Key Concepts

**Where AI shows up in infra work today**

- **Copilots and assistants** that generate code, IaC and pipeline configs
- **AIOps**: anomaly detection, alert correlation, noise reduction
- **Platform teams hosting models**: someone has to deploy, scale, secure and monitor them
- **AI features inside existing tools**: observability platforms, CI/CD systems, cloud consoles

**Emerging roles**

| Role | Focus | What transfers from DevOps |
|------|-------|----------------------------|
| MLOps Engineer | Pipelines for training, deploying and monitoring ML models | CI/CD, automation, monitoring |
| LLMOps Engineer | Operating LLM applications: prompts, evals, cost, latency | Observability, release management |
| AIOps Engineer | Using ML to improve IT operations | Incident management, alerting |
| AI Platform Engineer | Internal platforms for GPU compute, model serving and AI tooling | Kubernetes, IaC, platform engineering |

**Where AI shows up, at a glance**

```mermaid
flowchart LR
    AI[AI in infra work] --> A[AI helpers<br/>write code and configs]
    AI --> B[AIOps<br/>anomalies and alert noise]
    AI --> C[Hosting models<br/>deploy, scale, secure]
    AI --> D[AI inside tools<br/>monitoring, CI, cloud]
```

**Your advantage:** most AI projects fail in production, not in notebooks. Deployment, scaling, reliability, security and cost control are exactly the skills you already have.

## Course Roadmap

```mermaid
flowchart LR
    M1[1. Why AI] --> M2[2-4. Concepts<br/>ML, LLMs, multimodal]
    M2 --> M3[5-7. Hands-on<br/>RAG, fine-tuning, agents]
    M3 --> M4[8. AI infra]
    M4 --> M5[9-10. Use cases<br/>and security]
    M5 --> M6[11. Capstone]
    M6 --> M7[12. Career]
```

## Capstone Preview

In Module 11 you will build an **AI Ops Assistant** that:

- Answers questions from your team's runbooks and postmortems (RAG)
- Fetches live cluster status through read-only tools (agent)
- Runs as a container on Kubernetes, deployed via GitHub Actions and ArgoCD
- Exposes token, latency and cost metrics to Prometheus and Grafana

## Set Up Your Lab Machine (Lectures 1.6 to 1.9)

Follow **[SETUP.md](../SETUP.md)** alongside the video for your operating system. It installs:

| Tool | Used for |
|------|----------|
| Git | Getting the course files |
| Docker | Containers, and the engine kind runs on |
| kubectl and kind | A local Kubernetes cluster |
| Ollama | Free local AI models |
| Python 3.10+ and VS Code | The labs from Module 5 onwards |

When you finish, this must pass from the course folder:

```bash
bash scripts/check-setup.sh
```

## Lab: Your First AI Call (Lecture 1.10)

**Goal:** Run a model on your own machine, for free, and ask it to explain a real Kubernetes error. No account or API key needed.

```mermaid
flowchart LR
    A[kubectl describe pod] --> B[error.txt]
    B --> C[Local model<br/>via Ollama]
    C --> D[Plain-English<br/>explanation and fix]
```

```bash
# 1. Pull a small model (about 2 GB); you installed Ollama in SETUP.md
ollama pull llama3.2:3b
ollama run llama3.2:3b "In one sentence, what is a Kubernetes pod?"

# 2. Break something on purpose: a pod with an image tag that does not exist
kubectl run demo --image=nginx:doesnotexist
sleep 20
kubectl describe pod demo | tail -n 15 > error.txt

# 3. Ask the model to explain it
ollama run llama3.2:3b "Explain this Kubernetes error in simple words and suggest one fix: $(cat error.txt)"

# 4. Clean up
kubectl delete pod demo
```

- **No cluster yet?** Skip steps 2 and 4 and run: `ollama run llama3.2:3b "Explain this Kubernetes error and suggest one fix: Failed to pull image nginx:doesnotexist: manifest unknown"`
- **Low on memory?** Use `llama3.2:1b` instead of `llama3.2:3b`.

**Think about it:** the answer is usually close, but would you run its fix without checking? That question runs through the whole course.

## Module Checklist

- [ ] I can name at least three ways AI is showing up in infrastructure roles
- [ ] I understand the difference between MLOps, LLMOps and AIOps
- [ ] I know what the capstone project will include
- [ ] I've installed the tools and `bash scripts/check-setup.sh` passes
- [ ] I've run a local model and had it explain a Kubernetes error

**Next:** [Module 02: Core AI Concepts, Without the Math](../module-02-core-ai-concepts/)
