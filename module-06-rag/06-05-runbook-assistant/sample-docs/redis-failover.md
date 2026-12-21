# Runbook: Redis Failover (Sentinel)

Service: session-cache · Owner: Platform team · Last reviewed: 2026-08-20

## When to use this runbook

The Redis master is down or very slow, and Sentinel has not failed over by itself within 1 minute.

## Failover steps

1. Check who Sentinel thinks is master: `redis-cli -p 26379 SENTINEL get-master-addr-by-name mymaster`
2. Force a failover: `redis-cli -p 26379 SENTINEL failover mymaster`
3. Check the new master address with the command from step 1.
4. Restart clients that cache the old address: `kubectl -n web rollout restart deploy/session-api`
5. Verify: the cache hit-rate dashboard recovers within 5 minutes.

## Escalation

If no replica is healthy, page the platform on-call and enable the "no-cache" fallback flag.
