# Postmortem: Checkout Outage, 2026-08-14

Severity: SEV-2 · Duration: 13 minutes · Status: Action items in progress

## Summary

Version 2.3 of `checkout-api` added an in-memory cache. Its memory limit stayed at 256Mi, so pods were OOMKilled under normal traffic and checkouts failed until the release was rolled back.

## Impact

About 4% of checkout attempts failed for 13 minutes.

## Timeline

- 14:02 Deploy of checkout-api v2.3 starts
- 14:05 Error-rate alert fires for checkout
- 14:09 On-call sees pods OOMKilled with exit code 137
- 14:15 Rollback to v2.2 completes; errors drop to normal

## Root cause

The new cache increased memory use, but the memory limit was not raised. Load tests ran with a smaller cache size than production.

## What went well

Alerting fired within 3 minutes, and the memory-limits runbook made the rollback quick.

## Action items

1. Raise the checkout-api memory limit and load-test with production cache size
2. Alert when pods use more than 85% of their memory limit
3. Add a memory check to the release checklist
