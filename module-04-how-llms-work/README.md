# Module 04: How LLMs Actually Work

**Video:** about 14 minutes | **Level:** Beginner | **Hands-on:** Tokenizer demo, cost calculation, vision demo | **Quiz:** 10 questions

## Overview

Large Language Models power most of the AI tools you'll use and deploy. This module opens the black box at an intuition level: what tokens are, why context windows are limited, what embeddings represent, why LLMs hallucinate, and, most importantly for infrastructure engineers, **why token count drives cost and latency**.

## Learning Objectives

By the end of this module, you will be able to:

- Explain that LLMs work by predicting the next token
- Describe tokens and tokenization, and count tokens for real inputs
- Explain context windows and their practical limits
- Describe embeddings and why they matter for search and RAG
- Explain transformers and attention at an intuitive level
- Differentiate pretraining, fine-tuning and instruction tuning
- Explain reasoning (thinking) models and when they are worth the extra cost
- Explain why the same prompt can give different answers, and why output must always be validated
- Explain hallucinations and techniques to reduce them
- Estimate the cost and latency of an LLM use case
- Describe multimodal, image-generation (diffusion) and speech models, and where they help in ops work

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 4.1 | What an LLM is: next-token prediction | - |
| 4.2 | Tokens, tokenization and context windows | [`04-02-tokens-and-context-windows/`](04-02-tokens-and-context-windows/) |
| 4.3 | Embeddings: meaning as vectors | - |
| 4.4 | Transformers, pretraining, fine-tuning and reasoning models | - |
| 4.5 | Randomness and hallucinations: why output needs checking | [`04-05-randomness-and-hallucinations/`](04-05-randomness-and-hallucinations/) |
| 4.6 | Tokens = cost and latency | [`04-06-tokens-cost-and-latency/`](04-06-tokens-cost-and-latency/) |
| 4.7 | Beyond text: multimodal, image and speech models | [`04-07-multimodal/`](04-07-multimodal/) |

## Key Concepts

**Next-token prediction**

An LLM repeatedly answers one question: *"Given everything so far, what token is most likely next?"* Longer answers are just this step repeated many times. That's why output length directly affects response time.

```mermaid
flowchart LR
    A[kubectl get] --> B{Guess next token}
    B --> C[kubectl get pods]
    C --> D{Guess again}
    D --> E[kubectl get pods -n]
    E --> F{Guess again}
    F --> G[kubectl get pods -n default]
```

**Tokens**

Tokens are chunks of text, often parts of words. As a rough rule for English, 1 token ≈ 4 characters ≈ ¾ of a word. Code, YAML, JSON and non-English text often use more tokens than you'd expect.

**Context window: think of it as RAM**

| | Context window | RAM analogy |
|---|----------------|-------------|
| What it holds | System prompt + conversation + documents + the response | Everything the process is working on |
| When full | Older content must be dropped or summarized | Swapping or OOM |
| Cost | More tokens in = higher cost and latency | More memory = bigger instance |

**Embeddings**

An embedding turns text into a list of numbers (a vector) that captures meaning. Texts with similar meaning have vectors that sit close together, so `"pod keeps restarting"` and `"CrashLoopBackOff"` end up near each other even with no shared words. This is the foundation of semantic search and RAG (Module 6).

```mermaid
flowchart LR
    A[Pod keeps restarting] --> EM[Embedding model]
    B[CrashLoopBackOff error] --> EM
    C[How to bake a cake] --> EM
    EM --> V1[0.12, -0.45, 0.88 ...]
    EM --> V2[0.10, -0.41, 0.85 ...]
    EM --> V3[-0.70, 0.33, -0.12 ...]
```

The first two vectors are close (similar meaning); the third is far away.

**How models are made**

| Stage | What happens | Who does it |
|-------|--------------|-------------|
| Pretraining | Learns language from massive text data | Model vendors (very expensive) |
| Fine-tuning | Adapts the model to a specific domain or task | Vendors or advanced teams |
| Instruction tuning | Teaches the model to follow instructions and chat | Model vendors |

**Reasoning (thinking) models**

Reasoning models write out step-by-step thinking before giving the final answer. They are better at hard problems such as multi-service root-cause analysis, planning and maths. The trade-off: thinking uses extra tokens, so they are slower and cost more per request.

| Task | Model choice |
|---|---|
| Summarise an alert, classify a log line | Small, fast model |
| Root cause across several services and dashboards | Reasoning model |

**Randomness: why the same prompt gives different answers**

- At each step the model picks from several likely next tokens, so answers can vary between runs
- Settings such as **temperature** reduce randomness, but even at the lowest setting output can still change, and many newer reasoning models limit or ignore these settings
- The lasting rule: for automation, use **structured output** and **always validate the result**

**Hallucinations**

LLMs generate *plausible* text, not *verified* text. They can invent CLI flags, API fields or Terraform arguments that look correct but don't exist.

How to reduce them:

- Provide the facts in the prompt (RAG, Module 6)
- Ask the model to say "I don't know" when unsure
- Validate output: lint, dry-run, `terraform plan`, schema checks
- Keep a human in the loop for anything that touches production

```mermaid
flowchart LR
    A[LLM output] --> B[Lint or schema check]
    B --> C[Dry run or terraform plan]
    C --> D[Human review]
    D --> F[Apply]
    B -- fails --> X[Reject]
    C -- fails --> X
```

**Prompt caching**

If every request starts with the same long instructions, many providers can cache that prefix and charge much less for it on repeat requests, while also responding faster. Put stable content (system prompt, tool definitions, reference docs) first and the changing part (the alert, the question) last.

**Beyond text: multimodal, image and speech models**

A *multimodal* model handles more than one type of input. Many modern models accept images as well as text, and other model families create images, audio or video.

```mermaid
flowchart LR
    T1[Text in] --> LLM[LLM] --> T2[Text out]
    I1[Image or screenshot in] --> VLM[Vision model] --> T3[Text out]
    T4[Text prompt in] --> DIF[Diffusion model] --> I2[Image out]
    A1[Audio in] --> STT[Speech to text] --> T5[Text out]
```

Image generation mostly uses **diffusion models**: start from random noise and remove a little noise at each step, guided by the text prompt, until an image appears. This is a different method from the next-token prediction LLMs use.

```mermaid
flowchart LR
    N[Random noise] --> S1[Remove a little noise]
    S1 --> S2[Remove a little more]
    S2 --> S3[Final step]
    S3 --> P[Image that matches the prompt]
    TXT[Text prompt] -.guides each step.-> S1
    TXT -.-> S2
    TXT -.-> S3
```

| Model type | Where it helps in ops |
|------------|-----------------------|
| Vision (image in, text out) | Explain a dashboard screenshot during an incident; turn a whiteboard architecture photo into a draft diagram; read an error dialog from a user's screenshot |
| Speech to text | Transcribe the incident bridge call to build the postmortem timeline |
| Image generation | Rarely our own work; we host it and control its GPU cost (GPU-heavy, slow per request, usually priced per image) |

Things to remember:

- Images cost tokens. A large screenshot can use as many tokens as a page of text, so crop or resize first.
- Vision models can misread a chart. Treat the answer as a fast first read and confirm with the real data.

## Lab: Tokens and Cost

**Part 1: Tokenizer exploration**

1. Open a public tokenizer tool
2. Tokenize a plain English sentence, a `kubectl describe pod` output, and a 50-line Kubernetes YAML file
3. Compare token counts and note which formats are "expensive"

**Part 2: Back-of-envelope cost calculation**

Scenario: summarizing every alert for a team that receives 2,000 alerts per day.

```
Input tokens per alert  (prompt + alert payload)  ≈ 1,500
Output tokens per alert (summary)                  ≈ 200

Daily input tokens   = 2,000 × 1,500 = 3,000,000
Daily output tokens  = 2,000 × 200   =   400,000

Daily cost   = (input tokens × input price) + (output tokens × output price)
Monthly cost = daily cost × 30
```

Look up current per-million-token pricing for two models (one large, one small) and compare the monthly cost. Output tokens are usually priced higher than input tokens.

**Discussion:** How would you cut this cost by 80%? (Hints: a smaller model, a shorter prompt, deduplicating alerts, prompt caching, batching.)

**Part 3: Ask a model about a dashboard screenshot** (optional, uses a hosted vision model: [`04-07-multimodal/vision.py`](04-07-multimodal/vision.py))

Export a Grafana panel as a PNG (or take a screenshot), save it as `grafana.png`, and run:

```python
# vision.py
import base64, os
from dotenv import load_dotenv
from anthropic import Anthropic
load_dotenv()

img = base64.standard_b64encode(open('grafana.png', 'rb').read()).decode()
r = Anthropic().messages.create(
    model=os.environ['ANTHROPIC_MODEL'], max_tokens=500,
    messages=[{'role': 'user', 'content': [
        {'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/png', 'data': img}},
        {'type': 'text', 'text': 'This is a Grafana dashboard during an incident. '
                                 'What changed, when, and what should on-call check first?'},
    ]}],
)
print(r.content[0].text)
print('Tokens in:', r.usage.input_tokens)    # how many tokens did the image use?
```

Then open the real dashboard and check whether the model read it correctly.

## Glossary

- **Token**: a chunk of text; the unit LLMs read, write and bill by
- **Context window**: the maximum number of tokens a model can handle in one request
- **Embedding**: a vector representation of meaning
- **Attention**: the mechanism that lets a model weigh which earlier tokens matter most
- **Hallucination**: confident but incorrect output
- **TTFT (time to first token)**: how quickly a response starts streaming
- **Multimodal model**: a model that handles more than one type of input, such as text and images
- **Diffusion model**: an image-generation model that turns random noise into an image step by step

## Module Checklist

- [ ] I can explain next-token prediction in one sentence
- [ ] I can estimate token counts and know which formats use more tokens
- [ ] I can explain embeddings and why similar meanings sit close together
- [ ] I can explain why the same prompt can give different answers, and why output must be validated
- [ ] I can list three ways to reduce hallucinations
- [ ] I've completed the cost calculation for the alert-summary scenario
- [ ] I can explain multimodal, diffusion and speech models, and I've run the dashboard screenshot demo
- [ ] I've completed the module quiz

**Previous:** [Module 03](../module-03-ml-lifecycle-devops-lens/) | **Next:** [Module 05: Working with LLMs Hands-On](../module-05-working-with-llms/)
