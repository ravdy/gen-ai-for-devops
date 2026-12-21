# Module 07: AI Agents & Tool Use

**Video:** about 15 minutes | **Level:** Intermediate | **Hands-on:** Read-only Kubernetes agent + MCP server

## Overview

A chatbot answers questions. An **agent** takes actions: it decides which tools to call, looks at the results, and keeps going until the task is done. This is powerful for operations work, and risky if done carelessly. In this module you'll learn how tool calling and the agent loop work, what MCP is, and how to build a read-only Kubernetes troubleshooting agent with proper guardrails.

## Learning Objectives

By the end of this module, you will be able to:

- Explain the difference between a chatbot and an agent
- Describe how tool (function) calling works
- Explain the reason → act → observe agent loop
- Describe the Model Context Protocol (MCP) and its role in connecting tools
- Build a small read-only MCP server and test it with the MCP Inspector
- Build a Kubernetes troubleshooting agent with read-only tools
- Apply guardrails: least privilege, human-in-the-loop, dry-run and audit logging

## Lectures

| # | Lecture | Lab folder |
|---|---------|------------|
| 7.1 | From chatbot to agent | - |
| 7.2 | Tool and function calling explained | - |
| 7.3 | The agent loop: reason, act, observe | - |
| 7.4 | MCP (Model Context Protocol): what it is and why it matters | - |
| 7.5 | Hands-on: turn your tools into an MCP server | [`07-05-kubernetes-agent/`](07-05-kubernetes-agent/) `k8s_mcp.py`, `mcp_client.py` |
| 7.6 | Lab: read-only Kubernetes troubleshooting agent | [`07-05-kubernetes-agent/`](07-05-kubernetes-agent/) `agent.py` (same folder as 7.5) |
| 7.7 | Guardrails for operational agents | - |

Agent frameworks are covered as reading notes in this README, because the landscape changes too fast for video.

## Key Concepts

**Chatbot vs agent**

| | Chatbot | Agent |
|---|---------|-------|
| Input | A question | A goal |
| Output | Text | Actions + results + text |
| Steps | One response | Multiple steps, decided by the model |
| Access | Only what's in the prompt | Live systems via tools |
| Risk | Wrong answer | **Wrong action** |

**How tool calling works**

1. You describe the available tools to the model: name, description and input schema
2. The model decides a tool is needed and returns a structured **tool call** (it does not execute anything itself)
3. **Your code** executes the tool and sends the result back
4. The model uses the result to continue or answer

```mermaid
sequenceDiagram
    participant U as User
    participant C as Your code
    participant M as LLM
    participant K as Kubernetes
    U->>C: Why are pods failing in demo?
    C->>M: Question + tool definitions
    M-->>C: Tool request: get_pods(namespace=demo)
    C->>C: Check: is this tool allowed?
    C->>K: list pods (read-only)
    K-->>C: 2 pods in CrashLoopBackOff
    C->>M: Tool result
    M-->>C: Final answer with cause and fix
    C-->>U: Answer
```

The model only ever *requests* actions. Your code decides whether to run them, and that's where guardrails live.

**The agent loop**

```mermaid
flowchart TD
    G[Goal: why is checkout down?] --> R[Reason: what to check next]
    R --> A[Act: call a tool]
    A --> O[Observe: read the result]
    O --> D{Enough to answer?<br/>or step limit hit?}
    D -- no --> R
    D -- yes --> F[Final answer: root cause + fix]
```

**MCP (Model Context Protocol)**

MCP is an open standard for connecting AI applications to tools and data sources. Think of it as a common interface: build a tool integration once as an MCP server, and any MCP-compatible client can use it.

- **MCP server**: exposes tools, resources and prompts (e.g. a Kubernetes or GitHub server)
- **MCP client**: the AI application that connects to servers and uses their tools
- For platform teams, MCP servers are becoming a new kind of internal service to build, secure and operate

```mermaid
flowchart LR
    subgraph Host[Host app: IDE, chat app, agent]
        C1[MCP client]
        C2[MCP client]
    end
    C1 -- stdio --> S1[Local MCP server:<br/>Kubernetes tools]
    C2 -- HTTP --> S2[Remote MCP server:<br/>GitHub or Jira]
    S1 --> K[(Cluster)]
    S2 --> G[(SaaS API)]
```

**Reference: the 2026-07-28 MCP specification** (kept here so the videos stay current; check the official changelog for newer versions)

| Change | What it means for you |
|---|---|
| Stateless core: no initialize handshake or protocol sessions | Each request stands alone, so MCP servers scale behind a load balancer like any web service |
| Extensions framework (e.g. MCP Apps, Tasks) | New features ship outside the core; Tasks handle long-running jobs you poll later |
| Roots, Sampling and Logging deprecated | Avoid them in new servers; use standard tracing for observability |
| Hardened authorization | Remote servers need proper OAuth-based auth |

The SDKs are updating for this revision, so check the official MCP docs for the current SDK version before building.

## Hands-On: Build a Read-Only MCP Server

```python
# k8s_mcp.py  (pip install mcp kubernetes)
from mcp.server.fastmcp import FastMCP
from kubernetes import client, config

config.load_kube_config()
v1 = client.CoreV1Api()
mcp = FastMCP("k8s-readonly")

@mcp.tool()
def get_pods(namespace: str) -> str:
    """List pods and their status in a namespace. Read-only."""
    pods = v1.list_namespaced_pod(namespace)
    return "\n".join(f"{p.metadata.name}: {p.status.phase}" for p in pods.items)

if __name__ == "__main__":
    mcp.run()   # stdio transport
```

Test it in the browser:

```bash
npx @modelcontextprotocol/inspector python k8s_mcp.py
```

**Agent frameworks**

Frameworks help with the loop, memory, multi-step workflows and multi-agent coordination. Many options exist and the landscape changes quickly. In this course we build the loop by hand first so you understand exactly what any framework is doing for you.

## Lab: Read-Only Kubernetes Troubleshooting Agent

**Goal:** Build an agent that investigates Kubernetes issues using only read-only tools.

**Lab files:** [`07-05-kubernetes-agent/`](07-05-kubernetes-agent/). Open a terminal in your copy of the course repo, activate the virtual environment (`source .venv/bin/activate`), then go to the lab folder:

```bash
cd module-07-ai-agents-and-tools/07-05-kubernetes-agent
kubectl create namespace demo
kubectl apply -n demo -f broken-apps/
kubectl apply -f readonly-rbac.yaml
python agent.py

# MCP server (lecture 7.5): list its tools and call one
python mcp_client.py demo
# or explore it in the MCP Inspector (needs Node.js, see SETUP.md)
npx @modelcontextprotocol/inspector python k8s_mcp.py
```

| File | What it is |
|------|------------|
| `broken-apps/` | Four apps that fail on purpose: bad image, missing ConfigMap, failing probe, OOMKilled |
| `readonly-rbac.yaml` | Read-only ServiceAccount, Role and RoleBinding |
| `agent.py` | The troubleshooting agent with a 10-step limit |
| `k8s_mcp.py` | The read-only MCP server from lecture 7.5 |


**Free track:** Ollama supports tool calling through its OpenAI-compatible API, but small local models are much less reliable at multi-step tool use. Use a larger local model if your machine allows, or a hosted model for this lab.

**Setup:**

- A local cluster (kind, minikube or k3d)
- A dedicated ServiceAccount with a **read-only** Role or ClusterRole
- Deploy the broken sample workloads from `07-05-kubernetes-agent/broken-apps/` (bad image tag, missing ConfigMap, failing probe, OOMKilled)

**Tools to implement:**

| Tool | Equivalent command |
|------|--------------------|
| `get_pods(namespace)` | `kubectl get pods -n <ns>` |
| `describe_pod(namespace, name)` | `kubectl describe pod <name> -n <ns>` |
| `get_pod_logs(namespace, name, tail)` | `kubectl logs <name> -n <ns> --tail=<n>` |
| `get_events(namespace)` | `kubectl get events -n <ns> --sort-by=.lastTimestamp` |

**Steps:**

1. Define tool schemas and pass them to the model
2. Implement the tool functions using the Kubernetes Python client (not shell strings)
3. Build the agent loop with a **maximum of 10 steps**
4. Log every tool call and result
5. Ask the agent: *"Why are pods failing in the demo namespace?"*

**Expected result:** The agent identifies each broken workload, explains the root cause and suggests a fix, without being able to change anything.

## Guardrails for Operational Agents

| Guardrail | Why |
|-----------|-----|
| **Least-privilege RBAC** | Enforce read-only at the Kubernetes API level, not just in the prompt |
| **Allow-listed tools** | Never give an agent a generic "run any shell command" tool |
| **Max steps and timeouts** | Prevent runaway loops and runaway costs |
| **Human-in-the-loop** | Any write action requires explicit human approval |
| **Dry-run first** | Show the planned change (`--dry-run=server`, `terraform plan`) before applying |
| **Audit logging** | Record every tool call: who asked, what ran, what came back |
| **Scoped environments** | Start in dev and staging; production write access comes last, if ever |

```mermaid
flowchart LR
    A[Agent proposes action] --> B{Read-only tool?}
    B -- yes --> C[Run and log]
    B -- no --> D[Dry run and show plan]
    D --> E{Human approves?}
    E -- yes --> F[Run and log]
    E -- no --> G[Cancel and log]
```

> **Rule of thumb:** prompts are suggestions; permissions are enforcement. Never rely on "the prompt told it not to" as a security control.

## Glossary

- **Agent**: an LLM-driven system that uses tools in a loop to achieve a goal
- **Tool call**: a structured request from the model to run a specific function
- **MCP**: Model Context Protocol, an open standard for connecting AI to tools and data
- **Human-in-the-loop**: requiring human approval before an action executes

## Module Checklist

- [ ] I can explain why the model never directly executes a tool
- [ ] I can describe the reason → act → observe loop
- [ ] I can explain what MCP servers and clients are
- [ ] I've built and tested a read-only MCP server
- [ ] My Kubernetes agent diagnoses the broken sample apps
- [ ] My agent runs with a read-only ServiceAccount and a step limit
- [ ] I can list five guardrails for operational agents

**Previous:** [Module 06](../module-06-rag/) | **Next:** [Module 08: AI Infrastructure Fundamentals](../module-08-ai-infrastructure/)
