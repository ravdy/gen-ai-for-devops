# Module 05: Working with LLMs Hands-On

**Video:** about 14 minutes | **Level:** Beginner–Intermediate | **Hands-on:** "Explain my error" CLI tool

## Overview

Time to write code. In this module you'll set up a secure lab environment, learn prompt and context engineering, get structured output you can use in automation, call LLMs through vendor APIs and AWS Bedrock, and run open models locally with Ollama. You'll finish by building a CLI tool that explains failing `kubectl` and `terraform` commands.

## Learning Objectives

By the end of this module, you will be able to:

- Set up a Python environment and manage API keys securely
- Give a model the right context: clear task, relevant data, constraints and output format
- Get reliable structured output using native structured-output features, with validation as a safety net
- Call LLMs through the Anthropic and OpenAI APIs
- Enable and invoke models on AWS Bedrock with proper IAM permissions
- Run open-weight models locally using Ollama
- Choose between hosted APIs and self-hosted models

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 5.1 | Lab setup and handling API keys safely | repo root: `.env.example`, `.gitignore` |
| 5.2 | Prompt and context engineering | [`05-02-prompt-and-context-engineering/`](05-02-prompt-and-context-engineering/) |
| 5.3 | Structured output for automation | [`05-03-structured-output/`](05-03-structured-output/) |
| 5.4 | Calling LLM APIs, AWS Bedrock and local models | [`05-04-calling-llm-apis/`](05-04-calling-llm-apis/) |
| 5.5 | Hosted API vs self-hosted models | - |
| 5.6 | Lab: "explain my error" CLI tool and the llm.py helper | [`05-06-explain-my-error/`](05-06-explain-my-error/) |

Azure OpenAI is covered as a reference table in this README instead of a video.

## Prerequisites

- Python 3.10+
- Finished [SETUP.md](../SETUP.md): Ollama installed and the course virtual environment active (free track: enough for every lab)
- Optional: an API key from Anthropic or OpenAI, or AWS Bedrock access

## Key Concepts

**Secrets handling: non-negotiable**

- Never hardcode API keys or commit them to Git
- Use environment variables or a `.env` file, and add `.env` to `.gitignore`
- In CI/CD and Kubernetes, use a secrets manager (AWS Secrets Manager, Vault, External Secrets)
- Set spending limits on provider accounts
- Rotate keys if they are ever exposed

**From prompt engineering to context engineering**

Modern models need fewer clever tricks. The lasting skill is *context engineering*: deciding everything the model sees (instructions, your data, retrieved docs, tool results, history) and keeping out what does not help.

```mermaid
flowchart LR
    I[Instructions] --> CW[Context window]
    D[Your data:<br/>errors, logs] --> CW
    R[Retrieved docs] --> CW
    T[Tool results] --> CW
    H[Chat history] --> CW
    CW --> M[Model]
    X[Noise, secrets,<br/>irrelevant logs] -. keep out .-> CW
```

**Anatomy of a good prompt**

| Element | Purpose | Example |
|---------|---------|---------|
| Role / system prompt | Sets behaviour and rules (role lines matter less with modern models) | "Help debug Kubernetes issues. Never suggest deleting resources." |
| Task | What to do | "Explain the root cause of this error." |
| Context | The data to work on | The actual error output |
| Constraints | Boundaries | "Only suggest read-only commands. Say 'unsure' if unclear." |
| Output format | Shape of the answer | "Respond in JSON with fields: cause, fix, confidence." |
| Examples (few-shot) | Show the expected pattern | One or two sample input → output pairs |

```mermaid
flowchart LR
    A[Role] --> F[Good prompt]
    B[Task] --> F
    C[Context: real data] --> F
    D[Constraints] --> F
    E[Output format] --> F
```

**Structured output for automation**

If a script or pipeline consumes the response, use the provider's **native structured output** so the reply must follow your schema, then still **validate it** before using it:

```json
{
  "likely_cause": "string",
  "suggested_fix": "string",
  "commands_to_verify": ["string"],
  "confidence": "low | medium | high"
}
```

Free-track example with Ollama:

```python
# structured.py  (pip install ollama pydantic)
from ollama import chat
from pydantic import BaseModel, ValidationError

class Diagnosis(BaseModel):
    likely_cause: str
    suggested_fix: str
    commands_to_verify: list[str]
    confidence: str   # low, medium or high

error_text = 'Back-off restarting failed container. Logs: DB_HOST is not set'

resp = chat(
    model='llama3.2:3b',
    messages=[{'role': 'system', 'content': 'You are a senior SRE. Diagnose the error.'},
              {'role': 'user', 'content': error_text}],
    format=Diagnosis.model_json_schema(),   # native structured output: the reply must follow this schema
    options={'temperature': 0},
)
try:
    d = Diagnosis.model_validate_json(resp.message.content)   # still validate: the safety net
    print(d.model_dump_json(indent=2))
except ValidationError as e:
    print('Invalid output, not using it:', e)
```

Hosted providers offer the same idea (for example OpenAI `responses.parse` with a Pydantic model, and structured outputs or tool use with an input schema on Anthropic and Bedrock). Check each provider's docs for current parameter names.

```mermaid
flowchart LR
    A[Prompt asks for JSON] --> B[LLM response]
    B --> C{Valid against schema?}
    C -- yes --> D[Use in automation]
    C -- no --> E[Retry once or fail safely]
```

**Where to run models**

| Option | Examples | Best for |
|--------|----------|----------|
| Vendor API | Anthropic, OpenAI | Fastest start, strongest models |
| Cloud-managed | AWS Bedrock, Azure OpenAI | Enterprise controls: IAM, VPC endpoints, data residency, consolidated billing |
| Self-hosted / local | Ollama, vLLM | Privacy, offline use, predictable cost at high volume |

**Azure OpenAI (reference)**

| Concept | AWS Bedrock | Azure |
|---------|-------------|-------|
| Identity | IAM roles and policies | Entra ID and RBAC |
| Private network | VPC endpoints | Private endpoints |
| Audit logs | CloudTrail | Azure Monitor / activity logs |
| Model choice | Several vendors | OpenAI and other catalog models |

**Hosted vs self-hosted trade-offs**

| Factor | Hosted API | Self-hosted |
|--------|-----------|-------------|
| Setup effort | Minutes | Days to weeks |
| Model quality | Highest available | Usually smaller open models |
| Data privacy | Data leaves your network (check vendor terms) | Stays in your environment |
| Cost model | Pay per token | Pay for GPUs, even when idle |
| Ops burden | Vendor's problem | **Your** problem: scaling, patching, monitoring |

```mermaid
flowchart TD
    A{Very sensitive data<br/>that cannot leave?} -- yes --> S[Self-host]
    A -- no --> B{Very high steady volume<br/>and GPU skills in team?}
    B -- yes --> C[Compare costs at real volume]
    B -- no --> H[Hosted API or Bedrock]
```

## Lab: "Explain My Error" CLI Tool

**Goal:** Build a command-line tool that takes the output of a failing command and returns a structured explanation.

**Lab files:** [`05-03-structured-output/`](05-03-structured-output/), [`05-04-calling-llm-apis/`](05-04-calling-llm-apis/), [`05-06-explain-my-error/`](05-06-explain-my-error/). Open a terminal in your copy of the course repo, activate the virtual environment (`source .venv/bin/activate`), then go to the lab folder:

```bash
cd module-05-working-with-llms/05-03-structured-output
python structured.py

cd ../05-06-explain-my-error
kubectl apply -f broken.yaml 2>&1 | python explain.py
python llm.py
```

| File | What it is |
|------|------------|
| `structured.py` | Native structured output with a local model (lecture 5.3) |
| `providers.py` | Same question to Anthropic and OpenAI (optional, paid) |
| `bedrock_call.py` | Call a model on AWS Bedrock (optional, paid) |
| `bedrock-policy.json` | Minimum IAM policy for Bedrock |
| `explain.py` | The "explain my error" CLI (defaults to the free local model) |
| `broken.yaml` | A manifest with a YAML mistake, to test the CLI |
| `llm.py` | One `chat()` function for every provider |


**Usage:**

```bash
kubectl apply -f broken.yaml 2>&1 | python explain.py
kubectl describe pod <pod-name> 2>&1 | python explain.py --provider anthropic   # optional hosted model
```

**Requirements:**

1. Read error text from `stdin`
2. Send it to an LLM with a system prompt that sets the SRE role and the constraints
3. Request JSON output matching the schema above
4. Validate the JSON and print a clean, readable result
5. Support at least two providers via a `--provider` flag (e.g. `anthropic`, `bedrock`, `ollama`)
6. Load API keys from environment variables only

```mermaid
flowchart LR
    A[Failing command] -- pipe --> B[explain.py]
    B --> C{--provider}
    C --> D[Anthropic API]
    C --> E[AWS Bedrock]
    C --> G[Local Ollama]
    D --> F[Validate JSON]
    E --> F
    G --> F
    F --> H[Readable answer]
```

**Test cases to try:**

- A YAML indentation error
- An `ImagePullBackOff` event
- A Terraform "Unsupported argument" error
- A `CrashLoopBackOff` with a missing environment variable

**Then build `llm.py`:** move the provider code into one helper so every later lab can switch providers with one setting (`LLM_PROVIDER=ollama` for the free track):

```python
# llm.py: one function for every lab. Set LLM_PROVIDER=ollama (free), anthropic, openai or bedrock.
import os
from dotenv import load_dotenv
load_dotenv()
PROVIDER = os.getenv('LLM_PROVIDER', 'ollama')

def chat(system, user, max_tokens=800):
    if PROVIDER == 'ollama':
        from ollama import chat as ollama_chat
        r = ollama_chat(model=os.getenv('OLLAMA_MODEL', 'llama3.2:3b'),
                        messages=[{'role': 'system', 'content': system},
                                  {'role': 'user', 'content': user}],
                        options={'temperature': 0})
        return r.message.content
    if PROVIDER == 'anthropic':
        from anthropic import Anthropic
        r = Anthropic().messages.create(model=os.environ['ANTHROPIC_MODEL'], max_tokens=max_tokens,
                                        system=system, messages=[{'role': 'user', 'content': user}])
        return r.content[0].text
    if PROVIDER == 'openai':
        from openai import OpenAI
        r = OpenAI().responses.create(model=os.environ['OPENAI_MODEL'], instructions=system, input=user)
        return r.output_text
    if PROVIDER == 'bedrock':
        import boto3
        r = boto3.client('bedrock-runtime', region_name=os.environ['AWS_REGION']).converse(
            modelId=os.environ['BEDROCK_MODEL_ID'], system=[{'text': system}],
            messages=[{'role': 'user', 'content': [{'text': user}]}],
            inferenceConfig={'maxTokens': max_tokens})
        return r['output']['message']['content'][0]['text']
    raise ValueError(f'Unknown LLM_PROVIDER: {PROVIDER}')
```

**Stretch goals:**

- Add a `--redact` flag that masks IP addresses, account IDs and tokens before sending
- Log token usage and estimated cost per call
- Compare answers from a hosted model and a local Ollama model

## Module Checklist

- [ ] My API keys are stored in environment variables, not code
- [ ] I can write a prompt with role, task, context, constraints and output format
- [ ] I can get structured output with a native feature and validate it
- [ ] I've called a model through at least one hosted API or Bedrock (optional on the free track)
- [ ] I've run an open model locally with Ollama
- [ ] My "explain my error" CLI works with at least two providers
- [ ] My `llm.py` helper works with `LLM_PROVIDER=ollama`

**Previous:** [Module 04](../module-04-how-llms-work/) | **Next:** [Module 06: RAG and Fine-Tuning](../module-06-rag/)
