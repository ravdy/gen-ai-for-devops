# Lecture 10.5: Access control and audit logging for AI systems

Part of [Module 10](../README.md). Watch the lecture, then run the same steps here.

- **Lecture 10.5:** Access control and audit logging for AI systems

## Files

| File | What it is |
|------|------------|
| `readonly-rbac.yaml` | The read-only Role for the agent |
| `ai-audit.log` | A sample audit log, one JSON line per request |

## Run it

```bash
source .venv/bin/activate        # from the repo root, once per terminal
cd module-10-security-governance/10-05-access-control-and-audit-logging
kubectl apply -f readonly-rbac.yaml
kubectl auth can-i get secrets -n demo --as=system:serviceaccount:demo:ai-agent
head -2 ai-audit.log | jq .
jq -c 'select(.status=="denied")' ai-audit.log
jq -s -c 'group_by(.user)[] | {user: .[0].user, requests: length, tokens: (map(.tokens) | add)}' ai-audit.log
```

AI answers are not word-for-word the same every run. The structure and the result should match the video.

When it works, commit your changes to your own copy of the repo (see the course README).
