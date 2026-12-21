# Runbook: Node Disk Usage Above 90%

Applies to: all Kubernetes worker nodes · Owner: Platform team · Last reviewed: 2026-09-30

## Symptoms

- Alert `NodeDiskUsageHigh` fires (disk above 90% for 10 minutes)
- Pods are evicted with reason `DiskPressure`

## Procedure

1. Find the node: `kubectl get nodes` and `kubectl describe node <node> | grep -i pressure`
2. Check disk usage: `kubectl debug node/<node> -it --image=busybox -- df -h /host`
3. Prune unused images from inside the debug pod: `chroot /host crictl rmi --prune`
4. Look for very large container logs under `/host/var/log/pods` and fix log rotation for that app.
5. If usage is still above 90%, cordon and drain the node:
   `kubectl cordon <node>` then `kubectl drain <node> --ignore-daemonsets --delete-emptydir-data`
6. Replace the node through the node group, or increase the disk size in the node template.

## Prevention

Set image garbage collection thresholds on the kubelet and alert at 80% so there is time to act.
