# Lectures 7.5 and 7.6

Part of [Module 07](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 7.5:** Hands-on: turn your tools into an MCP server
- **Lecture 7.6:** Lab: read-only Kubernetes troubleshooting agent

## Files

| File | What it is |
|------|------------|
| `broken-apps/` | Four apps that fail on purpose: bad image, missing ConfigMap, failing probe, OOMKilled |
| `readonly-rbac.yaml` | Read-only ServiceAccount, Role and RoleBinding |
| `k8s_mcp.py` | A read-only MCP server (lecture 7.5) |
| `mcp_client.py` | Connects to the MCP server, lists its tools and calls one (lecture 7.5) |
| `agent.py` | The troubleshooting agent with a 10-step limit (lecture 7.6) |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-07-ai-agents-and-tools/07-05-kubernetes-agent
# once: a demo namespace with broken apps
kubectl create namespace demo            # skip if it already exists
kubectl apply -n demo -f broken-apps/
kubectl apply -f readonly-rbac.yaml

# 7.5: the MCP server
python mcp_client.py demo

# 7.6: the agent
python agent.py | tee report.txt
for v in 'get pods' 'delete pods' 'patch deployments'; do echo "$v: $(kubectl auth can-i $v -n demo --as=system:serviceaccount:demo:ai-agent)"; done
```

`agent.py` uses a hosted model (set `ANTHROPIC_API_KEY` in `.env`), because small local models are unreliable at multi-step tool use. Lectures 9.3 and 10.2 reuse this folder.

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
