# Module 06: RAG and Fine-Tuning

**Video:** about 18 minutes | **Level:** Intermediate | **Hands-on:** Runbook assistant, LLM-as-judge evals, LoRA fine-tuning lab

## Overview

LLMs don't know your runbooks, your architecture or last month's incident. Retrieval-Augmented Generation (RAG) solves this by finding the relevant documents and handing them to the model along with the question. In this module you'll learn how RAG works end to end and build an assistant that answers questions from your team's runbooks and postmortems, with citations.

RAG gives a model knowledge. Sometimes you need to change its *behaviour* instead: a fixed output format, or one narrow task done again and again. That is fine-tuning. In the final lab you'll fine-tune a small open model with LoRA on a free Colab GPU and compare it with the base model.

## Learning Objectives

By the end of this module, you will be able to:

- Explain why RAG is needed and when to use it instead of fine-tuning
- Describe each component of a RAG pipeline
- Choose an embedding model and a vector database
- Apply chunking strategies that suit operational documents
- Tune retrieval with top-k and reranking
- Build a working RAG application with source citations
- Explain agentic retrieval and when it beats classic RAG
- Evaluate any LLM app with a test set, LLM-as-judge and prompt A/B tests
- Choose between prompting, RAG and fine-tuning for a given problem
- Fine-tune a small open model with LoRA and compare it against the base model

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 6.1 | Why RAG: LLMs don't know your runbooks | - |
| 6.2 | RAG architecture end to end | - |
| 6.3 | Vector databases and chunking strategies | - |
| 6.4 | Retrieval, reranking and agentic retrieval | - |
| 6.5 | Lab part 1: ingest runbooks and postmortems | [`06-05-runbook-assistant/`](06-05-runbook-assistant/) part 1: `ingest.py` |
| 6.6 | Lab part 2: query, answer and cite sources | [`06-05-runbook-assistant/`](06-05-runbook-assistant/) part 2: `ask.py` (same folder as 6.5) |
| 6.7 | Evaluating LLM apps: test sets, LLM-as-judge and A/B tests | [`06-05-runbook-assistant/`](06-05-runbook-assistant/) `eval.py` (same folder as 6.5) |
| 6.8 | When to fine-tune, and how LoRA works | - |
| 6.9 | Lab: fine-tune a small model with LoRA | Google Colab: the notebook cells are in the module notes |

## Key Concepts

**RAG architecture**

```mermaid
flowchart LR
    subgraph Ingestion[Ingestion: when docs change]
        D[Runbooks and postmortems] --> C[Split into chunks]
        C --> E1[Create embeddings]
        E1 --> V[(Vector database)]
    end
    subgraph Query[Query: every question]
        Q[User question] --> E2[Embed question]
        E2 --> S[Search for closest chunks]
        V --> S
        S --> P[Prompt: rules + chunks + question]
        P --> L[LLM]
        L --> A[Answer with citations]
    end
```

**RAG vs fine-tuning**

| | RAG | Fine-tuning |
|---|-----|-------------|
| Adds knowledge | Yes, and updates instantly when docs change | Poorly, and goes stale |
| Changes style/behavior | Limited | Yes |
| Cost & effort | Low to moderate | High |
| Citations | Easy | Not possible |
| **Default choice for internal docs** | ✅ | ❌ |

**Vector database options**

| Option | When to consider it |
|--------|---------------------|
| Chroma | Local development and learning (used in this lab) |
| pgvector | You already run PostgreSQL and want one less system |
| OpenSearch | You already run OpenSearch/Elasticsearch; hybrid keyword + vector search |
| Pinecone | Fully managed and serverless; no ops burden |

**Chunking operational documents**

Bad chunking is the most common reason RAG gives poor answers. A runbook split in the middle of step 4 produces an answer missing steps 5–8.

- Split on **structure** (headings, numbered procedures) rather than fixed character counts
- Use **overlap** between chunks so context isn't lost at boundaries
- Attach **metadata**: service name, document title, last-updated date, source URL
- Keep each procedure in one chunk where possible

```mermaid
flowchart TB
    subgraph Bad[Fixed size: 500 characters]
        B1[Steps 1 to 4 of failover] --- B2[Steps 5 to 8 + start of backup section]
    end
    subgraph Good[Split by heading]
        G1[Database failover:<br/>steps 1 to 8 together]
        G2[Backup policy]
    end
```

**Retrieval tuning**

- **Top-k**: how many chunks to retrieve. Too few misses context; too many adds noise and cost
- **Reranking**: a second pass that reorders retrieved chunks by true relevance
- **Metadata filtering**: e.g. only search documents for `service=payments`
- **Hybrid search**: combines keyword matching (great for error codes and exact names) with semantic search

```mermaid
flowchart LR
    Q[Question] --> K[Keyword search]
    Q --> S[Semantic search]
    K --> MG[Merge results]
    S --> MG
    MG --> F[Metadata filter]
    F --> R[Reranker]
    R --> T[Top-k chunks to LLM]
```

**Agentic retrieval**

Classic RAG runs one fixed search per question. In *agentic retrieval*, an agent decides what to search, runs several searches or tool calls, reads the results and searches again if needed. It handles harder questions but costs more and is slower. Classic RAG remains the simple, cheap default; agents are covered in Module 7.

```mermaid
flowchart LR
    Q[Question] --> AG[Agent]
    AG -- search docs --> T1[Vector search]
    AG -- search logs --> T2[Log search tool]
    AG -- check status --> T3[Read-only cluster tool]
    T1 --> AG
    T2 --> AG
    T3 --> AG
    AG --> A[Answer with sources]
```

## Lab: Runbook Assistant

**Goal:** Build an assistant that answers operational questions from a set of runbooks and postmortems, citing its sources.

**Lab files:** [`06-05-runbook-assistant/`](06-05-runbook-assistant/). Open a terminal in your copy of the course repo, activate the virtual environment (`source .venv/bin/activate`), then go to the lab folder:

```bash
cd module-06-rag/06-05-runbook-assistant
python ingest.py
python ask.py How do I fail over the primary database?
python eval.py
```

The first `python ingest.py` downloads Chroma's small embedding model (about 80 MB), so it takes a minute and needs internet.

| File | What it is |
|------|------------|
| `sample-docs/` | Five sample runbooks and a postmortem |
| `ingest.py` | Splits the docs by heading and stores them in Chroma |
| `ask.py` | Answers a question from the docs, with citations |
| `eval-set.yaml` | Test questions with the facts a good answer must contain |
| `eval.py` | Scores the assistant with LLM-as-judge |
| `llm.py` | Copy of the Module 5 helper |


**Sample data:** Use the sample runbooks and postmortems in `06-05-runbook-assistant/sample-docs/`, or your own sanitized documents in Markdown.

**Free track:** Chroma's default embedding model runs locally, and the answer step can use `chat()` from `llm.py` (Module 5) with `LLM_PROVIDER=ollama`.

**Part 1: Ingest**

1. Load Markdown documents from a folder
2. Chunk them by heading, with overlap
3. Generate embeddings (Bedrock, OpenAI or a local embedding model)
4. Store chunks, embeddings and metadata in Chroma

**Part 2: Query**

1. Embed the user's question
2. Retrieve the top 4 most relevant chunks
3. Build a prompt that instructs the model to answer **only** from the provided context
4. Return the answer

**Part 3: Citations**

1. Include the source document and section for every chunk sent to the model
2. Ask the model to cite sources inline
3. If no relevant context is found, the assistant must say so instead of guessing

**Test questions:**

- "How do I fail over the primary database?"
- "What caused the checkout outage last quarter?"
- "What's the procedure when disk usage exceeds 90% on a node?"
- A question your documents **don't** cover. Does it refuse correctly?

## Evaluating LLM Apps

Every change to a prompt, model, chunking or embedding can make answers better or worse. Evaluation tells you which, like a regression test suite.

**Step 1: a test set.** Create 10–20 questions with the facts a good answer must contain, plus questions the assistant should refuse:

```yaml
# eval-set.yaml
- question: How do I fail over the primary database?
  must_mention: [promote replica, update DNS]
- question: How do I configure the office printer?
  must_refuse: true
```

**Step 2: LLM-as-judge.** Reading every answer by hand does not scale, so a second model grades each answer against the expected facts:

```python
# eval.py: run the test set and let a second model grade each answer
import json, yaml
from llm import chat          # from Module 5
from ask import answer        # 06-05-runbook-assistant/ask.py

JUDGE = ('You grade answers from an on-call assistant. Reply ONLY with JSON: '
         '{"pass": true or false, "reason": "one sentence"}. '
         'Pass only if the answer contains the expected facts and invents nothing. '
         'If the expected behaviour is a refusal, pass only if the answer refuses.')

cases = yaml.safe_load(open('eval-set.yaml'))
passed = 0
for c in cases:
    ans = answer(c['question'])
    expected = 'a refusal' if c.get('must_refuse') else ', '.join(c['must_mention'])
    verdict = json.loads(chat(JUDGE, f"Question: {c['question']}\nExpected: {expected}\nAnswer: {ans}"))
    passed += bool(verdict['pass'])
    print('PASS' if verdict['pass'] else 'FAIL', '|', c['question'], '|', verdict['reason'])
print(f'Score: {passed}/{len(cases)}')
```

- The judge can be wrong too: spot-check a few verdicts by hand, and use a strong model as the judge
- Keep the test set in Git and run it in CI (Module 11 uses it as a quality gate)

**Step 3: A/B test prompts and models.** Run the same test set with prompt A and prompt B (or model A and model B), compare scores, and keep the winner. Never ship a prompt change on gut feeling.

```mermaid
flowchart LR
    A[Change prompt, model,<br/>chunking or embeddings] --> B[Run test set]
    B --> J[LLM-as-judge grades answers]
    J --> C{Score same or better?}
    C -- yes --> D[Merge]
    C -- no --> E[Fix before merge]
```

For RAG apps, also check:

| Check | Question |
|-------|----------|
| Retrieval | Did the right chunks come back? |
| Faithfulness | Is the answer supported by the retrieved chunks? |
| Relevance | Does the answer actually address the question? |
| Refusal | Does it say "I don't know" when the docs don't cover it? |

Re-run this test set whenever you change chunking, embeddings, prompts or models. It works like a regression test suite.

## Fine-Tuning with LoRA

**When to fine-tune**

```mermaid
flowchart TD
    A[Model does not do what you need] --> B[Improve the prompt<br/>and add examples]
    B --> C{Fixed?}
    C -- yes --> D[Done]
    C -- no, missing knowledge --> E[Add RAG]
    C -- no, wrong behaviour or format --> F[Fine-tune with LoRA]
    F --> G[Evaluate against the base model]
```

| | Prompting | RAG | Fine-tuning (LoRA) |
|---|---|---|---|
| Changes | Instructions | Knowledge the model sees | Model behaviour |
| Effort | Minutes | Days | Days to weeks |
| Good for | Most tasks | Docs that change often | Fixed format, narrow repeated task |
| When data changes | Edit the prompt | Re-run ingestion | Retrain the adapter |

**How LoRA works**

Full fine-tuning updates every weight and needs large GPUs. **LoRA** (Low-Rank Adaptation) freezes the base model and trains a small *adapter* beside it. The adapter is tens of megabytes, trains on a free Colab GPU, and can be swapped in and out like a plugin, much like a thin layer on top of a container image.

```mermaid
flowchart LR
    X[Input] --> W[Base model weights<br/>frozen]
    X --> L[LoRA adapter<br/>small, trained]
    W --> S[Combine]
    L --> S
    S --> Y[Output]
```

## Lab: Fine-Tune an Alert Classifier with LoRA

**Goal:** Teach a 0.5-billion-parameter open model to classify Kubernetes alerts into `CONFIG`, `RESOURCE`, `NETWORK` or `IMAGE`, replying in one exact line format.

**Environment:** Google Colab with a T4 GPU (Runtime → Change runtime type → T4 GPU). Check library versions before you start, since the training library changes often.

**Cell 1: install**

```python
!pip install -q transformers datasets peft trl accelerate
```

**Cell 2: create a training dataset (200 examples)**

```python
import json, random
random.seed(7)
SYS = 'Classify the Kubernetes alert. Reply exactly: CATEGORY | short reason'
TEMPLATES = [
    ('IMAGE', "Failed to pull image '{s}:v{n}': manifest unknown", 'image tag does not exist'),
    ('IMAGE', '{s} ErrImagePull: unauthorized for registry.internal/{s}', 'registry credentials are missing'),
    ('RESOURCE', '{s} OOMKilled, exit code 137', 'container exceeded its memory limit'),
    ('RESOURCE', '{s} CPU throttled above 90% for 15m', 'CPU limit is too low for the load'),
    ('NETWORK', '{s}: dial tcp 10.0.{n}.4:5432: connection refused', 'database is not reachable'),
    ('NETWORK', '{s}: timeout after 30s calling payments-api', 'downstream service is slow or down'),
    ('CONFIG', '{s}: environment variable DB_HOST is not set', 'required environment variable is missing'),
    ('CONFIG', '{s}: configmap {s}-config not found', 'referenced ConfigMap does not exist'),
]
services = ['checkout', 'payments', 'search', 'cart', 'auth', 'orders']
rows = []
for _ in range(200):
    cat, alert, why = random.choice(TEMPLATES)
    s, n = random.choice(services), random.randint(1, 20)
    rows.append({'messages': [
        {'role': 'system', 'content': SYS},
        {'role': 'user', 'content': alert.format(s=s, n=n)},
        {'role': 'assistant', 'content': f'{cat} | {why}'}]})
with open('alerts.jsonl', 'w') as f:
    f.writelines(json.dumps(r) + '\n' for r in rows)
print(rows[0])
```

**Cell 3: load the base model and test it before training**

```python
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM
model_id = 'Qwen/Qwen2.5-0.5B-Instruct'
tok = AutoTokenizer.from_pretrained(model_id)
model = AutoModelForCausalLM.from_pretrained(model_id, torch_dtype=torch.float32, device_map='auto')

TESTS = ['orders OOMKilled, exit code 137',
         "Failed to pull image 'search:v42': manifest unknown",
         'auth: dial tcp 10.0.9.4:5432: connection refused',
         'cart pod stuck: secret cart-db-password not found']   # wording not in the training data

def ask(m, alert):
    msgs = [{'role': 'system', 'content': SYS}, {'role': 'user', 'content': alert}]
    ids = tok.apply_chat_template(msgs, add_generation_prompt=True, return_tensors='pt').to(m.device)
    out = m.generate(ids, max_new_tokens=40, do_sample=False)
    return tok.decode(out[0][ids.shape[1]:], skip_special_tokens=True)

for a in TESTS:
    print('BEFORE:', a, '->', ask(model, a))
```

**Cell 4: train the LoRA adapter**

```python
from datasets import load_dataset
from peft import LoraConfig
from trl import SFTTrainer, SFTConfig

ds = load_dataset('json', data_files='alerts.jsonl', split='train')
lora = LoraConfig(r=16, lora_alpha=32, lora_dropout=0.05,
                  target_modules='all-linear', task_type='CAUSAL_LM')
cfg = SFTConfig(output_dir='alert-lora', num_train_epochs=3, per_device_train_batch_size=8,
                learning_rate=2e-4, logging_steps=10, save_strategy='no', report_to='none')
trainer = SFTTrainer(model=model, args=cfg, train_dataset=ds,
                     peft_config=lora, processing_class=tok)
trainer.train()
trainer.save_model('alert-lora')
```

**Cell 5: test after training and check the adapter size**

```python
ft = trainer.model.eval()
for a in TESTS:
    print('AFTER: ', a, '->', ask(ft, a))
!du -sh alert-lora
```

**What to look for:**

- Before training, the base model usually writes a paragraph or invents its own categories. After training, it answers in the exact format.
- The fourth test uses wording that was never in the training data. If it fails, that is the lesson: a fine-tuned model is only as good as the variety in its data. Real alert history beats eight templates.
- The adapter is a versioned artifact. In production, store it in a model registry, evaluate it in CI and roll it out like any release.

## Glossary

- **Chunk**: a piece of a document stored and retrieved as one unit
- **Vector database**: a store optimized for similarity search over embeddings
- **Top-k**: the number of results returned by a search
- **Reranker**: a model that reorders search results by relevance
- **Grounding**: making the model answer from provided facts
- **Fine-tuning**: further training a pretrained model to change its behaviour on a task
- **LoRA**: a fine-tuning method that freezes the base model and trains a small adapter

## Module Checklist

- [ ] I can draw the RAG architecture from memory
- [ ] I can explain when to use RAG instead of fine-tuning
- [ ] I understand why chunking by structure matters for runbooks
- [ ] My runbook assistant returns answers with citations
- [ ] My assistant refuses to answer questions the docs don't cover
- [ ] I've created a test set and scored my assistant with LLM-as-judge
- [ ] I can explain when to use prompting, RAG or fine-tuning
- [ ] I've fine-tuned a small model with LoRA and compared it with the base model

**Previous:** [Module 05](../module-05-working-with-llms/) | **Next:** [Module 07: AI Agents & Tool Use](../module-07-ai-agents-and-tools/)
