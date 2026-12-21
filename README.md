# Generative AI for DevOps, SRE & Cloud Engineers: LLMs, RAG, Agents & MCP

The lab files for the course. A hands-on, beginner-friendly course that teaches AI through the concepts infrastructure engineers already know. A model is an artifact, inference is a service, tokens are a cost and latency metric, and GPUs are a capacity-planning problem.

By the end of the course you will understand how AI, generative AI and LLMs work, build a RAG application, fine-tune a small model, build AI agents and an MCP server, serve models on Kubernetes, and deploy a production-style **AI Ops Assistant** with CI/CD, GitOps and observability.

## Start Here

```mermaid
flowchart LR
    A[1. Fork this repo] --> B[2. Set up your machine<br/>SETUP.md]
    B --> C[3. Clone your fork<br/>and check-setup.sh]
    C --> D[4. Follow the lectures<br/>folder by folder]
    D --> E[5. Commit your work<br/>after each lab]
```

1. **Fork this repo.** Click **Fork** at the top of this page. Your fork is your own copy: you run the labs in it and commit your work to it.
2. **Set up your machine** with [SETUP.md](SETUP.md): Windows, macOS and Linux (lectures 1.6 to 1.9, 30 to 45 minutes, once).
3. **Clone your fork and check your setup:**

   ```bash
   git clone https://github.com/<your-github-username>/gen-ai-for-devops.git
   cd gen-ai-for-devops
   python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env              # the free track needs no keys
   bash scripts/check-setup.sh       # every required line should say OK
   ```

4. **Follow the lectures in order.** Use the [lecture map](#lecture-map) below to find the folder for the lecture you are watching.

## How to Follow Along

**Folders are named by lecture number.** Every lab folder starts with the number of the lecture that uses it: `05-06-explain-my-error` is lecture 5.6, inside `module-05-working-with-llms`. A lecture with no folder is a concept lecture: just watch it.

**Each lab folder has a `README.md`** with its files and the exact commands from the video. For every lecture:

1. Watch the video.
2. Open the lecture's folder and its `README.md`.
3. Run the same commands from the repo root, with the virtual environment active (`source .venv/bin/activate`).
4. Check your result against the video. AI answers change a little from run to run; the structure and the result should match.
5. Commit your work to your fork.

**A few folders serve more than one lecture**, because the lab grows across them. They are named after the first lecture:

- `module-06-rag/06-05-runbook-assistant`: lectures 6.5, 6.6 and 6.7 (and reused in 9.3 and 9.7)
- `module-07-ai-agents-and-tools/07-05-kubernetes-agent`: lectures 7.5 and 7.6 (and reused in 9.3 and 10.2)
- `module-11-capstone-ai-ops-assistant/ai-ops-assistant`: lectures 11.2 to 11.8, the full reference solution of the capstone

## Commit Your Work as You Go

Treat your fork like a real project repo. After each lab, commit what you changed or created:

```bash
git add -A
git commit -m "Lecture 5.6: explain my error CLI works"
git push
```

- Commit after **every lab**, with the lecture number in the message. Your Git history becomes your learning log, and a portfolio you can show in interviews (Module 12).
- **Never commit secrets.** Your API keys go in `.env`, which is already in `.gitignore`. Run `git status` before each commit; `.env` must never appear in it.
- Lab outputs such as `vectordb/` and model files are also ignored, so they stay on your machine.
- For the capstone, build your own `my-ai-ops-assistant` (see Module 11), commit it step by step, and compare it with the reference solution in `ai-ops-assistant/`.
- To get course updates later, add this repo as `upstream` once, then pull from it:

  ```bash
  git remote add upstream https://github.com/ravdy/gen-ai-for-devops.git
  git pull upstream main
  ```

## Lecture Map

Lecture numbers match the videos. Lectures 1.6, 1.7 and 1.8 are one setup video per operating system: watch only yours.

**Module 01: [Why AI Matters for Cloud, DevOps & SRE Engineers](module-01-why-ai-matters/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 1.1 | Welcome and who this course is for | - |
| 1.2 | How AI is changing infra roles | - |
| 1.3 | New roles on the market | - |
| 1.4 | Course roadmap, capstone preview and lab setup overview | - |
| 1.5 | How to use this course and its resources | this README |
| 1.6 | Set up your lab machine: Windows (WSL2) | - |
| 1.7 | Set up your lab machine: macOS | - |
| 1.8 | Set up your lab machine: Linux (Ubuntu) | - |
| 1.9 | Finish the setup: cluster, models and course files | repo root: `SETUP.md`, `requirements.txt`, `.env.example`, `scripts/check-setup.sh` |
| 1.10 | Your first AI call | commands only (in the module notes) |

**Module 02: [Core AI Concepts, Without the Math](module-02-core-ai-concepts/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 2.1 | AI vs ML vs deep learning vs generative AI | - |
| 2.2 | How machines learn: data, features and labels | - |
| 2.3 | Supervised, unsupervised and reinforcement learning | - |
| 2.4 | Training vs inference, the key distinction | - |
| 2.5 | What a model physically is | - |

**Module 03: [The ML Lifecycle Through a DevOps Lens](module-03-ml-lifecycle-devops-lens/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 3.1 | The ML lifecycle: a loop that mirrors DevOps | - |
| 3.2 | Data is the new code | - |
| 3.3 | Evaluating models: precision and recall through alerting | - |
| 3.4 | Model drift: why ML needs Day-2 operations | - |
| 3.5 | Demo: train a tiny anomaly detector on CPU metrics | [`module-03-ml-lifecycle-devops-lens/03-05-anomaly-detector/`](module-03-ml-lifecycle-devops-lens/03-05-anomaly-detector/) |

**Module 04: [How LLMs Actually Work](module-04-how-llms-work/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 4.1 | What an LLM is: next-token prediction | - |
| 4.2 | Tokens, tokenization and context windows | [`module-04-how-llms-work/04-02-tokens-and-context-windows/`](module-04-how-llms-work/04-02-tokens-and-context-windows/) |
| 4.3 | Embeddings: meaning as vectors | - |
| 4.4 | Transformers, pretraining, fine-tuning and reasoning models | - |
| 4.5 | Randomness and hallucinations: why output needs checking | [`module-04-how-llms-work/04-05-randomness-and-hallucinations/`](module-04-how-llms-work/04-05-randomness-and-hallucinations/) |
| 4.6 | Tokens = cost and latency | [`module-04-how-llms-work/04-06-tokens-cost-and-latency/`](module-04-how-llms-work/04-06-tokens-cost-and-latency/) |
| 4.7 | Beyond text: multimodal, image and speech models | [`module-04-how-llms-work/04-07-multimodal/`](module-04-how-llms-work/04-07-multimodal/) |

**Module 05: [Working with LLMs Hands-On](module-05-working-with-llms/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 5.1 | Lab setup and handling API keys safely | repo root: `.env.example`, `.gitignore` |
| 5.2 | Prompt and context engineering | [`module-05-working-with-llms/05-02-prompt-and-context-engineering/`](module-05-working-with-llms/05-02-prompt-and-context-engineering/) |
| 5.3 | Structured output for automation | [`module-05-working-with-llms/05-03-structured-output/`](module-05-working-with-llms/05-03-structured-output/) |
| 5.4 | Calling LLM APIs, AWS Bedrock and local models | [`module-05-working-with-llms/05-04-calling-llm-apis/`](module-05-working-with-llms/05-04-calling-llm-apis/) |
| 5.5 | Hosted API vs self-hosted models | - |
| 5.6 | Lab: "explain my error" CLI tool and the llm.py helper | [`module-05-working-with-llms/05-06-explain-my-error/`](module-05-working-with-llms/05-06-explain-my-error/) |

**Module 06: [RAG and Fine-Tuning](module-06-rag/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 6.1 | Why RAG: LLMs don't know your runbooks | - |
| 6.2 | RAG architecture end to end | - |
| 6.3 | Vector databases and chunking strategies | - |
| 6.4 | Retrieval, reranking and agentic retrieval | - |
| 6.5 | Lab part 1: ingest runbooks and postmortems | [`module-06-rag/06-05-runbook-assistant/`](module-06-rag/06-05-runbook-assistant/) part 1: `ingest.py` |
| 6.6 | Lab part 2: query, answer and cite sources | [`module-06-rag/06-05-runbook-assistant/`](module-06-rag/06-05-runbook-assistant/) part 2: `ask.py` (same folder as 6.5) |
| 6.7 | Evaluating LLM apps: test sets, LLM-as-judge and A/B tests | [`module-06-rag/06-05-runbook-assistant/`](module-06-rag/06-05-runbook-assistant/) `eval.py` (same folder as 6.5) |
| 6.8 | When to fine-tune, and how LoRA works | - |
| 6.9 | Lab: fine-tune a small model with LoRA | Google Colab: the notebook cells are in the module notes |

**Module 07: [AI Agents & Tool Use](module-07-ai-agents-and-tools/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 7.1 | From chatbot to agent | - |
| 7.2 | Tool and function calling explained | - |
| 7.3 | The agent loop: reason, act, observe | - |
| 7.4 | MCP (Model Context Protocol): what it is and why it matters | - |
| 7.5 | Hands-on: turn your tools into an MCP server | [`module-07-ai-agents-and-tools/07-05-kubernetes-agent/`](module-07-ai-agents-and-tools/07-05-kubernetes-agent/) `k8s_mcp.py`, `mcp_client.py` |
| 7.6 | Lab: read-only Kubernetes troubleshooting agent | [`module-07-ai-agents-and-tools/07-05-kubernetes-agent/`](module-07-ai-agents-and-tools/07-05-kubernetes-agent/) `agent.py` (same folder as 7.5) |
| 7.7 | Guardrails for operational agents | - |

**Module 08: [AI Infrastructure Fundamentals](module-08-ai-infrastructure/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 8.1 | Why GPUs: CPU vs GPU for AI workloads | - |
| 8.2 | Sizing: how much memory a model needs | - |
| 8.3 | Model serving engines | - |
| 8.4 | Serving on Kubernetes, with DRA and inference gateways | - |
| 8.5 | Demo: serve a small open model on Kubernetes | [`module-08-ai-infrastructure/08-05-serve-a-model-on-kubernetes/`](module-08-ai-infrastructure/08-05-serve-a-model-on-kubernetes/) |
| 8.6 | Autoscaling inference | [`module-08-ai-infrastructure/08-06-autoscaling-inference/`](module-08-ai-infrastructure/08-06-autoscaling-inference/) |
| 8.7 | AI gateways: one front door for every model | - |
| 8.8 | Lab: run an AI gateway locally | [`module-08-ai-infrastructure/08-08-ai-gateway/`](module-08-ai-infrastructure/08-08-ai-gateway/) |
| 8.9 | Observability and FinOps for LLM workloads | - |

**Module 09: [Bringing AI Into Your Current Role](module-09-ai-in-your-role/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 9.1 | A framework for picking good AI use cases | - |
| 9.2 | Use case: log and alert summarization | [`module-09-ai-in-your-role/09-02-log-and-alert-summarization/`](module-09-ai-in-your-role/09-02-log-and-alert-summarization/) |
| 9.3 | Use case: incident triage assistant | [`module-09-ai-in-your-role/09-03-incident-triage-assistant/`](module-09-ai-in-your-role/09-03-incident-triage-assistant/) reuses your 6.5 and 7.5 folders |
| 9.4 | Use case: generating Terraform, Helm and pipeline code safely | [`module-09-ai-in-your-role/09-04-generating-iac-safely/`](module-09-ai-in-your-role/09-04-generating-iac-safely/) |
| 9.5 | Use case: AI code review in CI with GitHub Actions | [`module-09-ai-in-your-role/09-05-ai-code-review-in-ci/`](module-09-ai-in-your-role/09-05-ai-code-review-in-ci/) |
| 9.6 | Use case: postmortem drafting | [`module-09-ai-in-your-role/09-06-postmortem-drafting/`](module-09-ai-in-your-role/09-06-postmortem-drafting/) |
| 9.7 | Use case: a Slack ChatOps bot | [`module-09-ai-in-your-role/09-07-slack-chatops-bot/`](module-09-ai-in-your-role/09-07-slack-chatops-bot/) runs inside your 6.5 folder |
| 9.8 | Measuring ROI and pitching AI to your manager | - |

**Module 10: [Security, Governance & Responsible AI](module-10-security-governance/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 10.1 | The AI threat landscape | - |
| 10.2 | Prompt injection, with a live demo | [`module-10-security-governance/10-02-prompt-injection/`](module-10-security-governance/10-02-prompt-injection/) |
| 10.3 | Data leakage: secrets and PII in prompts | [`module-10-security-governance/10-03-secrets-and-pii-redaction/`](module-10-security-governance/10-03-secrets-and-pii-redaction/) |
| 10.4 | OWASP Top 10 for LLM and agentic applications | - |
| 10.5 | Access control and audit logging for AI systems | [`module-10-security-governance/10-05-access-control-and-audit-logging/`](module-10-security-governance/10-05-access-control-and-audit-logging/) |
| 10.6 | Governance, company AI policies and a security checklist | - |

**Module 11: [Capstone, the AI Ops Assistant](module-11-capstone-ai-ops-assistant/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 11.1 | Architecture walkthrough | - |
| 11.2 | Build the RAG component | [`module-11-capstone-ai-ops-assistant/ai-ops-assistant/`](module-11-capstone-ai-ops-assistant/ai-ops-assistant/) `ingest/`, `app/ask.py`, `app/main.py`, `app/eval.py` |
| 11.3 | Add agent tools for live cluster status | [`module-11-capstone-ai-ops-assistant/ai-ops-assistant/`](module-11-capstone-ai-ops-assistant/ai-ops-assistant/) `app/router.py`, `app/agent.py`, `app/redact.py` |
| 11.4 | Containerize the application | [`module-11-capstone-ai-ops-assistant/ai-ops-assistant/`](module-11-capstone-ai-ops-assistant/ai-ops-assistant/) `Dockerfile`, `.dockerignore`, `.trivyignore` |
| 11.5 | Helm chart and Kubernetes deployment | [`module-11-capstone-ai-ops-assistant/ai-ops-assistant/`](module-11-capstone-ai-ops-assistant/ai-ops-assistant/) `chart/` |
| 11.6 | CI/CD with GitHub Actions and ArgoCD | [`module-11-capstone-ai-ops-assistant/ai-ops-assistant/`](module-11-capstone-ai-ops-assistant/ai-ops-assistant/) `.github/workflows/ci.yaml`, `deploy/argocd-app.yaml` |
| 11.7 | Monitoring with Prometheus and Grafana | [`module-11-capstone-ai-ops-assistant/ai-ops-assistant/`](module-11-capstone-ai-ops-assistant/ai-ops-assistant/) `app/metrics.py`, `monitoring/`, `chart/templates/servicemonitor.yaml` |
| 11.8 | Security hardening and final demo | [`module-11-capstone-ai-ops-assistant/ai-ops-assistant/`](module-11-capstone-ai-ops-assistant/ai-ops-assistant/) `chart/templates/networkpolicy.yaml` |

**Module 12: [Career Paths & What's Next](module-12-career-paths/)**

| # | Lecture | Lab folder |
|---|---------|------------|
| 12.1 | AI career paths for infra engineers | - |
| 12.2 | A skills roadmap for the next six months | - |
| 12.3 | Showcasing the capstone in your portfolio and interviews | [`module-11-capstone-ai-ops-assistant/ai-ops-assistant/`](module-11-capstone-ai-ops-assistant/ai-ops-assistant/) `README.md` (a portfolio README to copy) |
| 12.4 | Where to go next | - |

## Course Modules

| # | Module | Video | Hands-On |
|---|--------|-------|----------|
| 01 | [Why AI Matters for Cloud, DevOps & SRE Engineers](module-01-why-ai-matters/) | ~23 min | Lab setup + your first AI call |
| 02 | [Core AI Concepts, Without the Math](module-02-core-ai-concepts/) | ~12 min | None, concepts only (the quiz is on Udemy) |
| 03 | [The ML Lifecycle Through a DevOps Lens](module-03-ml-lifecycle-devops-lens/) | ~10 min | Train a tiny anomaly detector |
| 04 | [How LLMs Actually Work](module-04-how-llms-work/) | ~14 min | Tokenizer demo, cost calculation, vision demo |
| 05 | [Working with LLMs Hands-On](module-05-working-with-llms/) | ~14 min | "Explain my error" CLI tool |
| 06 | [RAG and Fine-Tuning](module-06-rag/) | ~18 min | Runbook assistant, LLM-as-judge evals, LoRA fine-tuning lab |
| 07 | [AI Agents & Tool Use](module-07-ai-agents-and-tools/) | ~15 min | Read-only Kubernetes agent + MCP server |
| 08 | [AI Infrastructure Fundamentals](module-08-ai-infrastructure/) | ~16 min | Serve an open model on Kubernetes + run an AI gateway |
| 09 | [Bringing AI Into Your Current Role](module-09-ai-in-your-role/) | ~25 min | 4 real-world use-case demos |
| 10 | [Security, Governance & Responsible AI](module-10-security-governance/) | ~20 min | Prompt injection demo |
| 11 | [Capstone, the AI Ops Assistant](module-11-capstone-ai-ops-assistant/) | ~29 min | End-to-end build and deployment |
| 12 | [Career Paths & What's Next](module-12-career-paths/) | ~14 min | Personal skills roadmap |

## Repository Structure

```
gen-ai-for-devops/
├── README.md                     # You are here: start, lecture map, how to commit
├── SETUP.md                      # Install the tools (Windows, macOS, Linux)
├── requirements.txt              # Python packages for all local labs
├── .env.example                  # Copy to .env (the free track needs no keys)
├── scripts/
│   └── check-setup.sh            # Checks your tools are ready
├── module-01-why-ai-matters/
│   └── README.md                 # Module notes: lectures, concepts, labs, checklist
├── module-05-working-with-llms/
│   ├── README.md
│   ├── 05-02-prompt-and-context-engineering/   # one folder per lab lecture
│   ├── 05-03-structured-output/
│   ├── 05-04-calling-llm-apis/
│   └── 05-06-explain-my-error/
│       ├── README.md             # files + the exact commands from the video
│       ├── explain.py
│       └── ...
├── ...
├── module-11-capstone-ai-ops-assistant/
│   ├── README.md                 # Build guide
│   └── ai-ops-assistant/         # The full, tested reference solution
└── module-12-career-paths/
    └── README.md
```

Each module folder has a `README.md` with objectives, lectures, key concepts, lab steps and a checklist. The lab folders inside it hold the ready-to-run code for each lecture. Modules 3 and 6 (fine-tuning) also run in Google Colab; those notebook cells are in the module notes.

## Who This Course Is For

- Cloud, DevOps, SRE and Platform engineers who want to understand AI fundamentals
- Engineers who want to bring AI into their current role
- Anyone planning a move toward MLOps, LLMOps, AIOps or AI Platform Engineering

## Prerequisites

- A laptop with 8 GB RAM (16 GB recommended) and 20 GB free disk; install the tools with [SETUP.md](SETUP.md)
- A free GitHub account, to fork this repo and commit your work
- Comfortable with Linux, Git and the command line
- Basic Python (reading and running scripts)
- Familiarity with Docker and Kubernetes (needed for Modules 7, 8 and 11)
- Optional: an AWS account and paid LLM API keys. **Every lab has a free track** (see below)
- **No math or data science background required**

## Free Lab Track

You can finish every lab without paying for anything:

- **Local models with Ollama** for all LLM calls (`LLM_PROVIDER=ollama`)
- **Google Colab** (free GPU) for the anomaly detector and the fine-tuning lab
- **kind, minikube or k3d** for every Kubernetes lab

Module 5 gives you `llm.py`, a small helper with one `chat()` function. Labs that need it have a copy in their folder, and it works with whichever provider you set in `.env`. Hosted APIs and AWS Bedrock are **optional** and usually give better answers. Paid steps cost a few cents; set spending limits and **always delete cloud resources after each lab.**

Small local models are weaker at multi-step tool use, so the Module 7 agent works best with a hosted model or a larger local one.

## Where Fast-Changing Details Live

Videos teach ideas that last. Details that change often (model IDs, prices, GPU instance names, MCP specification versions, agent framework names) live in the module READMEs and are updated there.

## If You Get Stuck

1. Read the full error message, last line first.
2. Run `bash scripts/check-setup.sh` again: most problems are setup problems.
3. Compare your commands with the lab folder's `README.md`, line by line.
4. Still stuck? Post in the course Q&A with the exact error and the output of the setup check.

## What's Next

After this course, continue with the **MLOps course**, which covers Day-2 Operations for ML systems.
