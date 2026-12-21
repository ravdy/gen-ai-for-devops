# Module 08: AI Infrastructure Fundamentals

**Video:** about 16 minutes | **Level:** Intermediate | **Hands-on:** Serve an open model on Kubernetes + run an AI gateway

## Overview

This is where your infrastructure skills become a real advantage. Serving models is a capacity planning, scaling, observability and cost problem, and most of the patterns are familiar with a few important twists. You'll learn why AI needs GPUs, how to size infrastructure for a model, how model serving works on Kubernetes, and how to monitor and control the cost of AI workloads.

## Learning Objectives

By the end of this module, you will be able to:

- Explain why GPUs are used for AI workloads
- Choose a cloud GPU instance by VRAM, price and availability
- Estimate the memory a model needs and explain quantization
- Compare model serving engines (vLLM, Triton, TGI)
- Describe how GPUs are exposed and scheduled on Kubernetes, including Dynamic Resource Allocation (DRA)
- Explain LLM-aware routing with the Gateway API Inference Extension
- Deploy an open model on Kubernetes
- Autoscale inference workloads using the right signals
- Explain what an AI gateway does and run one locally
- Monitor LLM-specific metrics and apply FinOps practices to AI

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 8.1 | Why GPUs: CPU vs GPU for AI workloads | - |
| 8.2 | Sizing: how much memory a model needs | - |
| 8.3 | Model serving engines | - |
| 8.4 | Serving on Kubernetes, with DRA and inference gateways | - |
| 8.5 | Demo: serve a small open model on Kubernetes | [`08-05-serve-a-model-on-kubernetes/`](08-05-serve-a-model-on-kubernetes/) |
| 8.6 | Autoscaling inference | [`08-06-autoscaling-inference/`](08-06-autoscaling-inference/) |
| 8.7 | AI gateways: one front door for every model | - |
| 8.8 | Lab: run an AI gateway locally | [`08-08-ai-gateway/`](08-08-ai-gateway/) |
| 8.9 | Observability and FinOps for LLM workloads | - |

## Key Concepts

**CPU vs GPU**

AI models are mostly huge amounts of matrix multiplication. CPUs have a few powerful cores; GPUs have thousands of simpler cores that do this math in parallel. For LLM inference, **GPU memory (VRAM)** is usually the limiting factor, because the whole model must fit in it.

**Choosing a cloud GPU instance (reference)**

Instance families and prices change often, so check the current AWS and Azure pages. Compare on four things:

| Check | Why it matters |
|-------|----------------|
| GPU model and VRAM per GPU | Decides which models fit |
| Number of GPUs | Large models can be split across GPUs |
| Price per hour | Live inference runs 24/7 |
| Availability in your region | GPUs are often scarce; consider reservations |

**Sizing rule of thumb**

```text
Model memory ≈ parameters × bytes per parameter

7B model @ FP16 (2 bytes)   ≈ 14 GB
7B model @ INT8 (1 byte)    ≈  7 GB
7B model @ INT4 (0.5 bytes) ≈  3.5 GB

Add ~20% or more headroom for the KV cache (grows with context length and concurrent users)
```

**Quantization** stores weights at lower precision to cut memory and cost, usually with a small loss in quality. It's how large models run on smaller GPUs, or even on CPUs and laptops.

**Model serving engines**

| Engine | Strengths |
|--------|-----------|
| vLLM | High-throughput LLM serving; efficient memory management; OpenAI-compatible API |
| NVIDIA Triton | Multi-framework serving for many model types, not just LLMs |
| Hugging Face TGI | LLM serving tightly integrated with the Hugging Face ecosystem |
| Ollama | Simple local and small-scale serving (great for dev, not typical for high-scale prod) |

**Kubernetes building blocks for AI**

| Component | Role |
|-----------|------|
| NVIDIA device plugin / GPU operator | Exposes GPUs to the scheduler as `nvidia.com/gpu` resources |
| Node pools with taints | Keep non-AI workloads off expensive GPU nodes |
| KServe | Kubernetes-native model serving with autoscaling and canary rollouts |
| KEDA | Event-driven autoscaling on custom metrics |
| Persistent volumes / model cache | Avoid re-downloading multi-GB models on every pod start |
| Dynamic Resource Allocation (DRA) | Pods claim devices through ResourceClaims instead of a plain GPU count, for more flexible selection and sharing |
| Gateway API Inference Extension | Turns a gateway into an inference gateway that routes by model-server load and cache state, not round robin |
| llm-d | Distributed LLM serving built on vLLM and the inference extension |

```mermaid
flowchart TB
    U[Requests] --> GW[Inference gateway<br/>LLM-aware routing]
    GW --> P1[Model server pod]
    GW --> P2[Model server pod]
    subgraph GPUPool[GPU node pool: tainted]
        P1
        P2
    end
    DP[GPU operator / device plugin<br/>or DRA driver] -.-> GPUPool
    PVC[(Model cache volume)] -.-> P1
    PVC -.-> P2
```

**Why CPU-based autoscaling fails for LLMs**

GPU inference pods can be overloaded while CPU looks idle. Scale on signals that reflect real load:

- Request queue depth
- Concurrent requests per replica
- Tokens per second / GPU utilization
- Time to first token (latency SLO)

```mermaid
flowchart LR
    Q[Requests waiting in queue] --> P[Prometheus]
    P --> K[KEDA]
    K --> D[Scale model server replicas]
    D -.-> N[New pod: pull image + load model<br/>can take minutes]
```

Also plan for **slow cold starts**: pulling a large image and loading model weights can take minutes, so keep a warm minimum of replicas.

**AI gateways: one front door for every model**

Once several teams use several models, each team managing its own provider keys gets messy and risky. An **AI gateway** is one internal endpoint that every app calls. It is often the first AI project a platform team is asked to build.

```mermaid
flowchart LR
    A1[Team A app] --> GW[AI gateway<br/>keys, limits, routing,<br/>logging, cost]
    A2[Team B app] --> GW
    A3[CI review bot] --> GW
    GW --> P1[Hosted API]
    GW --> P2[AWS Bedrock]
    GW --> P3[Self-hosted vLLM]
    GW -.metrics and logs.-> O[Observability]
```

| Gateway job | Why platform teams care |
|-------------|-------------------------|
| One API for every provider | Apps switch models without code changes |
| Central keys | Apps never see provider keys; per-team keys instead |
| Rate limits and budgets | Stop one team or script from burning the budget |
| Routing and fallback | Cheap model for simple tasks; fall back when a provider is down |
| Logging and cost tracking | Tokens and cost per team in one place |
| Guardrails | Redact secrets and PII before data leaves the company |

**LLM observability: the golden signals, extended**

| Metric | Why it matters |
|--------|----------------|
| Time to first token (TTFT) | Perceived responsiveness |
| Tokens per second | Throughput and user experience |
| End-to-end latency | SLOs |
| Error and timeout rate | Reliability |
| Input/output tokens per request | Cost driver |
| Cost per request / per user / per team | Showback and chargeback |
| GPU utilization and memory | Efficiency and capacity planning |

**FinOps for AI**

- Right-size the model: the smallest model that meets quality needs
- Use prompt caching for repeated instructions, and cache repeated responses
- Batch non-interactive work
- Use spot/preemptible GPUs for batch and fault-tolerant workloads
- Scale GPU node pools to zero when idle (for non-latency-critical workloads)
- Tag everything and track cost per team, per feature
- Compare hosted API cost vs self-hosted GPU cost at your **actual** volume

## Lab: Serve an Open Model on Kubernetes

**Goal:** Deploy a small open model on Kubernetes and call it through an OpenAI-compatible API.

**Lab files:** [`08-05-serve-a-model-on-kubernetes/`](08-05-serve-a-model-on-kubernetes/), [`08-06-autoscaling-inference/`](08-06-autoscaling-inference/), [`08-08-ai-gateway/`](08-08-ai-gateway/). Open a terminal in your copy of the course repo, activate the virtual environment (`source .venv/bin/activate`), then go to the lab folder:

```bash
cd module-08-ai-infrastructure/08-05-serve-a-model-on-kubernetes
kubectl create namespace ai-serving
kubectl apply -f ollama.yaml
```

| File | What it is |
|------|------------|
| `08-05-serve-a-model-on-kubernetes/ollama.yaml` | PVC, Deployment and Service for Ollama on Kubernetes |
| `08-06-autoscaling-inference/keda-scaledobject.yaml` | Example queue-based autoscaler (read only, not applied in the lab) |
| `08-08-ai-gateway/config.yaml` | AI gateway config with two models and a fallback |
| `08-08-ai-gateway/call_gateway.py` | Calls the gateway like any OpenAI-compatible API |


> To avoid GPU costs, this lab uses a **small quantized model on CPU**. The manifests include a commented GPU configuration for when you run on GPU nodes.

**Steps:**

1. Create a namespace `ai-serving`
2. Create a PersistentVolumeClaim to cache model files
3. Deploy the serving engine (Ollama for CPU, or vLLM with the GPU config) as a Deployment
4. Expose it with a Service
5. Pull or load a small model
6. Send a test request with `curl` from inside the cluster
7. Point your Module 5 CLI tool at this endpoint instead of a hosted API
8. Add resource requests/limits and readiness probes
9. Review the commented GPU config: `nvidia.com/gpu: 1`, node selector and tolerations

**Stretch goals:**

- Load-test with 10 concurrent requests and observe latency
- Add a KEDA ScaledObject based on a custom metric
- Measure cold start time from pod creation to first successful response

## Lab 2: Run an AI Gateway Locally

**Goal:** Put a gateway in front of your models and see routing and fallback work. This lab uses LiteLLM, an open-source gateway; other gateways follow the same idea. Check its docs for the current config format before you start.

**1. Configure two model names**

```yaml
# config.yaml
model_list:
  - model_name: fast                     # the name apps ask for
    litellm_params:
      model: ollama/llama3.2:1b
      api_base: http://localhost:11434
  - model_name: smart
    litellm_params:
      model: ollama/llama3.2:3b          # free track; or a hosted model such as anthropic/<model-id>
      api_base: http://localhost:11434
router_settings:
  fallbacks: [{"smart": ["fast"]}]       # if smart fails, try fast
general_settings:
  master_key: sk-local-dev               # demo only; use a real secret in production
```

**2. Start the gateway** (Ollama must be running on your machine)

```bash
cd module-08-ai-infrastructure/08-08-ai-gateway
pip install 'litellm[proxy]'
litellm --config config.yaml --port 4000     # leave this running
```

**3. Call it like any OpenAI-compatible API** (in a second terminal: `python call_gateway.py`)

```python
# Apps talk to the gateway, never to a provider directly
from openai import OpenAI
gw = OpenAI(base_url='http://localhost:4000', api_key='sk-local-dev')
r = gw.chat.completions.create(model='smart',
        messages=[{'role': 'user', 'content': 'What is a Kubernetes readiness probe?'}])
print(r.choices[0].message.content)
```

**4. Test fallback:** change the `smart` model to `ollama/does-not-exist`, restart the gateway and call `smart` again. The request still succeeds, served by `fast`.

**Stretch goals:** add a hosted model as `smart`, point the Module 5 CLI at the gateway, and look at the gateway's spend and request logs.

## Glossary

- **VRAM**: GPU memory; usually the main constraint for serving models
- **Quantization**: reducing weight precision to save memory
- **KV cache**: memory used during generation that grows with context length and concurrency
- **Cold start**: time to pull the image and load the model before serving
- **Throughput**: tokens or requests handled per second

## Module Checklist

- [ ] I can estimate the memory needed for a model at different precisions
- [ ] I can explain why VRAM, not CPU, is usually the bottleneck
- [ ] I know which serving engine suits which use case
- [ ] I've deployed a model on Kubernetes and called it via API
- [ ] I can explain why CPU-based HPA is a poor fit for inference
- [ ] I can list five LLM-specific metrics and five FinOps practices
- [ ] I've run an AI gateway locally and tested fallback

**Previous:** [Module 07](../module-07-ai-agents-and-tools/) | **Next:** [Module 09: Bringing AI Into Your Current Role](../module-09-ai-in-your-role/)
