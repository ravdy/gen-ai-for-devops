# Module 03: The ML Lifecycle Through a DevOps Lens

**Video:** about 10 minutes | **Level:** Beginner | **Hands-on:** Train a tiny anomaly detector

## Overview

You already know the software development lifecycle. The ML lifecycle looks similar, with one major difference: **the behaviour of the system depends on data, not just code**. This short module maps each ML stage to something you already do, explains model evaluation with an alerting analogy, and introduces model drift. You'll finish by training a tiny anomaly detector.

Deeper MLOps topics (pipelines, registries, retraining) are covered in the MLOps course. Packaging and serving models is covered hands-on in Modules 8 and 11.

## Learning Objectives

By the end of this module, you will be able to:

- Describe the ML lifecycle and map each stage to its DevOps equivalent
- Explain why data quality and a fair train/test split matter
- Interpret accuracy, precision and recall using alerting examples
- Explain model drift and why it is silent
- Train and evaluate a simple anomaly detection model

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 3.1 | The ML lifecycle: a loop that mirrors DevOps | - |
| 3.2 | Data is the new code | - |
| 3.3 | Evaluating models: precision and recall through alerting | - |
| 3.4 | Model drift: why ML needs Day-2 operations | - |
| 3.5 | Demo: train a tiny anomaly detector on CPU metrics | [`03-05-anomaly-detector/`](03-05-anomaly-detector/) |

## Key Concepts

**The ML lifecycle is a loop**

```mermaid
flowchart LR
    A[Problem framing] --> B[Data collection<br/>and preparation]
    B --> C[Training]
    C --> D[Evaluation]
    D -- good enough --> E[Package and deploy]
    D -- not good enough --> B
    E --> F[Monitor]
    F -- quality drops --> B
```

**SDLC vs ML lifecycle**

| SDLC / DevOps | ML lifecycle | What is different |
|---------------|--------------|-------------------|
| Requirements | Problem framing | Is ML needed at all? |
| Source code | Data + code | Data changes behaviour too |
| Build | Training | Makes a model instead of a binary |
| Tests | Evaluation | Metrics on held-out data |
| Artifact registry | Model registry | Versioned models with metadata |
| Deploy | Model serving | Batch jobs or live endpoints |
| Monitoring | Model monitoring | Latency and errors **plus** prediction quality |

**Data is the new code**

- **Version it:** if you cannot say which data trained a model, you cannot reproduce or debug it
- **Check its quality:** missing values, wrong labels, duplicates; run checks in the pipeline like linting
- **Split it fairly:** keep test data the model never sees during training, or the scores lie

**Evaluation through an alerting lens**

| | Model says incident | Model says no incident |
|---|---|---|
| Real incident | True positive (caught it) | False negative (missed outage) |
| Not an incident | False positive (alert fatigue) | True negative (correctly quiet) |

| Metric | Question it answers | Alerting meaning |
|--------|---------------------|------------------|
| Accuracy | How often is it right overall? | Misleading when incidents are rare |
| Precision | When it says "incident", how often is it right? | Low precision = **alert fatigue** |
| Recall | Of all real incidents, how many did it catch? | Low recall = **missed incidents** |

A model that always says "no incident" can be 99% accurate and completely useless. Choose the trade-off by what hurts more: a payment system wants high recall; a dev environment wants high precision.

**Model drift**

- **Data drift:** the inputs change (traffic looks different after a campaign)
- **Concept drift:** the meaning changes (60% CPU is unusual after moving to bigger instances)

```mermaid
flowchart LR
    A[Model trained<br/>on old data] --> B[Deployed]
    B --> C[World changes]
    C --> D[Predictions get worse<br/>but no errors]
    D --> E[Drift monitoring<br/>detects it]
    E --> F[Retrain with new data]
    F --> B
```

Drift throws no errors: the model keeps answering with 200 OK, just less correctly. Monitor input data and prediction quality, not only latency and errors.

## Lab: Train a Tiny Anomaly Detector

**Environment:** Google Colab (free, no local setup)

```python
# Cell 1: create fake CPU data with a few spikes
import numpy as np, pandas as pd
np.random.seed(42)
cpu = np.random.normal(loc=40, scale=5, size=500)   # normal CPU around 40%
cpu[[100, 250, 400]] = [95, 92, 98]                 # inject 3 spikes
df = pd.DataFrame({'minute': range(500), 'cpu': cpu})
```

```python
# Cell 2: train the model and list anomalies
from sklearn.ensemble import IsolationForest
model = IsolationForest(contamination=0.01, random_state=42)
df['anomaly'] = model.fit_predict(df[['cpu']])   # -1 = anomaly, 1 = normal
df[df['anomaly'] == -1]
```

```python
# Cell 3: plot it
import matplotlib.pyplot as plt
plt.figure(figsize=(12, 4))
plt.plot(df['minute'], df['cpu'], label='CPU %')
bad = df[df['anomaly'] == -1]
plt.scatter(bad['minute'], bad['cpu'], color='red', label='Anomaly')
plt.legend(); plt.show()
```

```python
# Cell 4: save the model: this file is your artifact
import joblib, os
joblib.dump(model, 'cpu_anomaly_v1.joblib')
print(os.path.getsize('cpu_anomaly_v1.joblib'), 'bytes')
```

**Try this:** change `contamination` to `0.05` and run Cells 2 and 3 again. Normal small bumps now get flagged too. That is alert fatigue created by one setting, the precision vs recall trade-off live.

## Glossary

- **Test set**: data held back from training to evaluate the model fairly
- **Model registry**: versioned storage for model artifacts and metadata
- **Precision / recall**: how often "incident" is right / how many real incidents are caught
- **Drift**: degradation in model performance due to changing data or conditions

## Module Checklist

- [ ] I can map each ML lifecycle stage to a DevOps equivalent
- [ ] I can explain precision and recall using alert fatigue and missed incidents
- [ ] I can explain data drift and concept drift, and why drift is silent
- [ ] I've trained, tuned and saved the anomaly detection model

**Previous:** [Module 02](../module-02-core-ai-concepts/) | **Next:** [Module 04: How LLMs Actually Work](../module-04-how-llms-work/)
