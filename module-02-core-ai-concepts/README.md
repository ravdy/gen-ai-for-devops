# Module 02: Core AI Concepts, Without the Math

**Duration:** ~41 minutes | **Level:** Beginner | **Hands-on:** Quiz (8 questions)

## Overview

This module builds the mental model you need for the rest of the course. You'll learn how AI, ML, Deep Learning and GenAI relate to each other, how machines "learn" from data, and the single most important distinction for infrastructure engineers: **training vs inference**. Every concept is explained with an operations example instead of equations.

## Learning Objectives

By the end of this module, you will be able to:

- Distinguish between AI, Machine Learning, Deep Learning and Generative AI
- Explain data, features and labels in plain language
- Describe supervised and unsupervised learning with ops examples, and know what reinforcement learning is
- Explain the difference between training and inference and why it matters for infrastructure
- Describe what a model physically is: files, weights, formats and size

## Lectures

| # | Lecture | Duration |
|---|---------|----------|
| 2.1 | AI vs ML vs Deep Learning vs GenAI | 8 min |
| 2.2 | How machines learn: data, features, labels | 6 min |
| 2.3 | Supervised learning | 6 min |
| 2.4 | Unsupervised learning (plus a quick word on reinforcement learning) | 6 min |
| 2.5 | Training vs inference, the key distinction | 8 min |
| 2.6 | What a model physically is | 7 min |

## Key Concepts

**The nested circles**

```mermaid
flowchart TB
    subgraph AI[Artificial Intelligence: systems that act smart]
        subgraph ML[Machine Learning: learns from examples]
            subgraph DL[Deep Learning: large neural networks]
                GEN[Generative AI and LLMs:<br/>create text, code, images]
            end
        end
    end
```

**How supervised learning works**

```mermaid
flowchart LR
    A[Past alerts<br/>with labels] --> B[Training]
    B --> C[Model]
    D[New alert<br/>no label] --> C
    C --> E[Prediction:<br/>actionable or noise]
```

**Types of learning, with ops examples**

| Type | How it learns | Ops example |
|------|---------------|-------------|
| Supervised | From labeled examples | Classify alerts as "actionable" or "noise" using past on-call decisions |
| Unsupervised | Finds patterns in unlabeled data | Detect CPU anomalies; cluster similar log lines |
| Reinforcement | Learns through trial, error and reward | Autoscaling policies that learn from outcomes |

**Training vs inference**

| | Training | Inference |
|---|----------|-----------|
| DevOps analogy | Build time | Runtime |
| What happens | Model learns from data | Model makes predictions on new input |
| Frequency | Occasional (hours to weeks) | Continuous (every request) |
| Compute | Very heavy, bursty | Lighter per request, but always on |
| Who runs it | Usually data science / ML teams, or the model vendor | **Usually you**: the platform and SRE team |

```mermaid
flowchart LR
    subgraph Training[Training: build time]
        D[Data] --> T[Train] --> MA[Model artifact]
    end
    subgraph Inference[Inference: runtime]
        R[User request] --> S[Model server] --> P[Response]
    end
    MA --> S
```

Most infra engineers will spend far more time operating **inference** than training.

**What a model physically is**

A model is an **artifact**: a set of files containing learned numbers called *weights* or *parameters*.

| Format | Common use |
|--------|------------|
| `safetensors` | Hugging Face models; safe, fast loading |
| `GGUF` | Quantized models for local and CPU inference (Ollama, llama.cpp) |
| `ONNX` | Portable format across frameworks and runtimes |
| `.pt` / `.pth` | PyTorch checkpoints |

Size scales with parameters. A 7-billion-parameter model at 16-bit precision is roughly 14 GB on disk. Treat models like container images: version them, store them in a registry, and scan them.

## Glossary

- **Model**: a file of learned parameters that maps inputs to outputs
- **Feature**: an input variable (e.g. CPU %, request rate)
- **Label**: the correct answer in training data (e.g. "incident" or "no incident")
- **Parameters / weights**: the numbers a model learns during training
- **Inference**: using a trained model to make a prediction

## Module Checklist

- [ ] I can explain the difference between AI, ML, DL and GenAI
- [ ] I can give an ops example of supervised and unsupervised learning
- [ ] I can explain training vs inference using a build/runtime analogy
- [ ] I know that a model is a versioned artifact with a size and format
- [ ] I've completed the module quiz

**Previous:** [Module 01](../module-01-why-ai-matters/) | **Next:** [Module 03: The ML Lifecycle Through a DevOps Lens](../module-03-ml-lifecycle-devops-lens/)
