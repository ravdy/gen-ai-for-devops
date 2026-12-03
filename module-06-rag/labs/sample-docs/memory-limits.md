# Runbook: Pods OOMKilled (Out of Memory)

Applies to: all services · Owner: Platform team · Last reviewed: 2026-09-05

## Symptoms

- `kubectl get pods` shows restarts or `CrashLoopBackOff`
- `kubectl describe pod <pod>` shows `Last State: Terminated, Reason: OOMKilled, Exit Code: 137`

## Quick fix

1. Check if a deploy happened just before: `kubectl rollout history deploy/<name>`
2. If yes, roll back first: `kubectl rollout undo deploy/<name>`
3. Confirm pods are stable: `kubectl get pods -w`

## Proper fix

1. Compare memory use with the limit: `kubectl top pod <pod>`
2. Raise the memory limit in the Helm values file through a pull request, not by hand.
3. Ask the service owner if the new version added caching or bigger batches.

## Prevention

Load-test memory before release, and alert when a pod uses more than 85% of its memory limit.
