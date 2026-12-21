# Runbook: PostgreSQL Primary Failover

Service: payments-db · Owner: Platform team · Last reviewed: 2026-10-12

## When to use this runbook

Use it when the primary database `payments-db-0` is down or unreachable for more than 2 minutes and the replica `payments-db-1` is healthy.

## Before you start

1. Announce in #incident-payments that you are starting a database failover.
2. Check replica lag is below 10 seconds: `SELECT now() - pg_last_xact_replay_timestamp();`
3. If lag is higher, page the database owner before continuing.

## Failover steps

1. Stop writes: `kubectl -n payments scale deploy/payments-api --replicas=0`
2. Promote the replica: on `payments-db-1`, run `SELECT pg_promote();`
3. Update DNS: point the record `payments-db.internal` to the new primary's IP (TTL is 60 seconds).
4. Start writes again: `kubectl -n payments scale deploy/payments-api --replicas=3`
5. Verify: the error-rate dashboard drops below 1% and `SELECT 1;` works through the app.
6. After the incident, build a new replica from the new primary.

## Rollback

If the promoted replica is unhealthy, stop writes again, point DNS back to `payments-db-0` once it is healthy, and escalate to the database owner.

## Escalation

Database owner on-call: see the "payments-db" schedule in the paging tool.
