# Generative AI for DevOps, SRE & Cloud Engineers: LLMs, RAG, Agents & MCP

A hands-on, beginner-friendly course that teaches AI through the concepts infrastructure engineers already know. A model is an artifact, inference is a service, tokens are a cost and latency metric, and GPUs are a capacity-planning problem.

By the end of this course you will understand how AI, generative AI and LLMs work, build RAG applications, fine-tune a small model, build AI agents, serve models on Kubernetes, and deploy a production-style **AI Ops Assistant** using CI/CD, GitOps and observability.

## Start Here

```mermaid
flowchart LR
    A[1. Set up your machine<br/>SETUP.md] --> B[2. Get the course files<br/>git clone]
    B --> C[3. Check your setup<br/>check-setup.sh]
    C --> D[4. Start Module 01]
```

1. **Set up your machine** with [SETUP.md](SETUP.md): step-by-step for Windows, macOS and Linux (30 to 45 minutes, once).
2. **Get the course files:**

   ```bash
   git clone https://github.com/<your-github-username>/ai-fundamentals-for-devops.git
   cd ai-fundamentals-for-devops
   python3 -m venv .venv && source .venv/bin/activate
   pip install -r requirements.txt
   cp .env.example .env
   ```

3. **Check your setup:** `bash scripts/check-setup.sh` (every required line should say `OK`).
4. **Start with [Module 01](module-01-why-ai-matters/)** and follow the modules in order.

## Who This Course Is For

- Cloud, DevOps, SRE and Platform engineers who want to understand AI fundamentals
- Engineers who want to bring AI into their current role
- Anyone planning a move toward MLOps, LLMOps, AIOps or AI Platform Engineering

## Prerequisites

- A laptop with 8 GB RAM (16 GB recommended) and 20 GB free disk; install the tools with [SETUP.md](SETUP.md)
- Comfortable with Linux, Git and the command line
- Basic Python (reading and running scripts)
- Familiarity with Docker and Kubernetes (needed for Modules 8 and 11)
- Optional: an AWS account and paid LLM API keys. **Every lab has a free track** (see below)
- **No math or data science background required**

## Course Modules

| # | Module | Duration | Hands-On |
|---|--------|----------|----------|
| 01 | [Why AI Matters for Cloud, DevOps & SRE Engineers](module-01-why-ai-matters/) | ~63 min (you watch one setup video, ~45 min) | Lab setup + your first AI call |
| 02 | [Core AI Concepts, Without the Math](module-02-core-ai-concepts/) | ~41 min | Quiz |
| 03 | [The ML Lifecycle Through a DevOps Lens](module-03-ml-lifecycle-devops-lens/) | ~35 min | Anomaly detector demo |
| 04 | [How LLMs Actually Work](module-04-how-llms-work/) | ~66 min | Tokenizer, cost calculation, vision demo |
| 05 | [Working with LLMs Hands-On](module-05-working-with-llms/) | ~98 min | Structured output + "explain my error" CLI |
| 06 | [RAG and Fine-Tuning](module-06-rag/) | ~102 min | Runbook assistant, LLM-as-judge evals, LoRA fine-tuning |
| 07 | [AI Agents & Tool Use](module-07-ai-agents-and-tools/) | ~75 min | Kubernetes agent + MCP server |
| 08 | [AI Infrastructure Fundamentals](module-08-ai-infrastructure/) | ~91 min | Serve a model on Kubernetes + run an AI gateway |
| 09 | [Bringing AI Into Your Current Role](module-09-ai-in-your-role/) | ~77 min | 4 real-world use-case demos |
| 10 | [Security, Governance & Responsible AI](module-10-security-governance/) | ~50 min | Prompt injection demo |
| 11 | [Capstone: AI Ops Assistant](module-11-capstone-ai-ops-assistant/) | ~100 min | End-to-end build and deploy |
| 12 | [Career Paths & What's Next](module-12-career-paths/) | ~25 min | Skills roadmap |

**Total: ~13.5 hours** (each learner watches only the setup video for their own operating system)

## Learning Path

```mermaid
flowchart LR
    A[01 Why AI] --> B[02-04 Concepts<br/>ML, LLMs, multimodal]
    B --> C[05-07 Hands-on<br/>APIs, RAG, fine-tuning, agents, MCP]
    C --> D[08 AI infra<br/>GPUs, serving]
    D --> E[09-10 Use cases<br/>and security]
    E --> F[11 Capstone<br/>AI Ops Assistant]
    F --> G[12 Career]
```

## What's New (December 2026 Update)

- **Smooth start:** new setup lectures 1.5 to 1.7 (Windows, macOS, Linux) and [SETUP.md](SETUP.md); every lab now ships its code in a `labs/` folder
- **Hands-on from the first hour:** new lecture 1.8, *Your first AI call*, runs a local model and explains a real Kubernetes error
- **Faster path to generative AI:** Module 02 trimmed (reinforcement learning is now a short mention) and Module 03 cut from ~57 to ~35 minutes
- **Module 04:** transformers shortened; temperature merged into a single lecture on randomness and hallucinations
- **Module 05:** prompt engineering reframed as *context engineering*; native structured outputs taught first; Azure OpenAI moved to a README reference; new `llm.py` helper so every lab can switch providers
- **Module 06:** new lecture on evaluating LLM apps (test sets, LLM-as-judge, prompt A/B tests) and a note on agentic retrieval
- **Module 07:** agent frameworks moved to README notes; MCP specification details kept in the README so videos stay current
- **Module 08:** new lecture and lab on **AI gateways**; GPU instance specifics moved to the README
- **Free lab track:** every lab runs on Ollama and Google Colab at no cost; paid APIs and Bedrock are optional

## Earlier Updates (November 2026)

- **Module 04:** reasoning (thinking) models, prompt caching, and a new lecture on multimodal, image-generation and speech models
- **Module 06:** renamed *RAG and Fine-Tuning*, with a new hands-on LoRA fine-tuning lab in Google Colab
- **Module 07:** MCP updated for the 2026-07-28 specification (stateless core, extensions such as MCP Apps and Tasks), plus a new lab that builds an MCP server
- **Module 08:** Dynamic Resource Allocation (DRA) and the Gateway API Inference Extension / llm-d
- **Module 09:** AI coding agents for IaC, with a safe PR-based workflow
- **Module 10:** OWASP Top 10 for LLM Applications (2026 edition) and OWASP Top 10 for Agentic Applications (ASI01-ASI10)
- All modules now use **Mermaid diagrams** that render directly on GitHub

## Repository Structure

```
ai-fundamentals-for-devops/
├── README.md                 # You are here
├── SETUP.md                  # Install the tools (Windows, macOS, Linux)
├── requirements.txt          # Python packages for all local labs
├── .env.example              # Copy to .env (free track needs no keys)
├── scripts/
│   └── check-setup.sh        # Checks your tools are ready
├── module-01-why-ai-matters/
│   └── README.md
├── module-05-working-with-llms/
│   ├── README.md
│   └── labs/                 # Code for this module's labs
├── module-06-rag/
│   ├── README.md
│   └── labs/
│       └── sample-docs/      # Sample runbooks and a postmortem
├── module-07-ai-agents-and-tools/
│   ├── README.md
│   └── labs/
│       └── broken-apps/      # Kubernetes apps that fail on purpose
├── ...
└── module-12-career-paths/
    └── README.md
```

Each module folder has a `README.md` with objectives, lectures, key concepts, lab steps and a checklist. Modules with hands-on work also have a `labs/` folder with ready-to-run code. Modules 3 and 6 (fine-tuning) run in Google Colab, so their code is in the README.

## How to Use This Repository

1. Follow the modules in order. Each one builds on the previous.
2. Watch the lectures, then complete the lab. Run each lab from its module's `labs/` folder, with the virtual environment active (`source .venv/bin/activate`).
3. Use the **Module Checklist** at the end of each README to confirm you're ready to move on.
4. Keep your API keys out of Git. Use environment variables or a `.env` file listed in `.gitignore`.

## Free Lab Track

You can finish every lab without paying for anything:

- **Local models with Ollama** for all LLM calls (`LLM_PROVIDER=ollama`)
- **Google Colab** (free GPU) for the anomaly detector and the fine-tuning lab
- **kind, minikube or k3d** for every Kubernetes lab

Module 5 gives you `llm.py`, a small helper with one `chat()` function. Where a later lab shows the Anthropic client, call `chat()` instead and it works with whichever provider you set. Hosted APIs and AWS Bedrock are **optional** and usually give better answers. Paid steps cost a few cents; set spending limits and **always delete cloud resources after each lab.**

Small local models are weaker at multi-step tool use, so the Module 7 agent works best with a larger local model or a hosted one.

## Where Fast-Changing Details Live

Videos teach ideas that last. Details that change often (model IDs, prices, GPU instance names, MCP specification versions, agent framework names) live in the module READMEs and are updated there.

## What's Next

After this course, continue with the **MLOps course**, which covers Day-2 Operations for ML systems.
