---
type: debugging-log
date: 2026-06-15
resolved: true
tags: [postgres, python, payments-service]
---

# 2026-06-15: Connection pool exhaustion on payments-service replica 2

## Symptom

Sentry alert at 2026-06-15 09:14 UTC - `sqlalchemy.exc.TimeoutError: QueuePool
limit of size 10 overflow 0 reached, connection timed out, timeout 30.00` on
`payments-service` replica 2. Checkout flow returned 503 for approximately
4 minutes. PagerDuty P2 incident #1042 auto-created.

Reported via PagerDuty to the on-call rotation. Alex Chen (alex.chen@example.com)
acknowledged at 09:17 UTC.

## Environment

| Component     | Version / Detail                    |
|---------------|-------------------------------------|
| Service       | payments-service v0.4.2, commit a3f91e |
| Runtime       | Python 3.12.3                       |
| Database      | PostgreSQL 16.2 (managed, db.t3.medium) |
| ORM           | SQLAlchemy 2.0.30                   |
| Platform      | AWS us-east-1, 3 replicas behind ALB |

## Investigation

**09:17** - Pulled Grafana connection pool dashboard for the incident window.
Pool size 10, all 10 slots occupied on replica 2 from 09:12 to 09:18 UTC.
Replicas 1 and 3 showed pool utilization at 3-4 slots; only replica 2 was
exhausted.

**09:25** - Checked for slow queries during the window. Average query duration
was normal (under 20 ms). Ruled out a long-running query holding connections
open.

**09:35** - Pulled the ALB access logs. Replica 2 received normal checkout
traffic - no spike above baseline. The extra connection load was not from
checkout requests.

**09:42** - Checked the billing-worker cron schedule. Job fires at :14 past
every hour. The billing worker is deployed as a separate service but connects
to the same PostgreSQL instance. It was not respecting the connection pool;
it opened a new connection per thread (8 threads by default).

**09:50** - Confirmed: at 09:14 UTC the billing worker fired, opened 8
connections directly to the PostgreSQL instance, and the ALB happened to route
the concurrent checkout traffic to replica 2. Total connections from replica 2
plus the billing worker exceeded the `max_connections` limit configured in the
PostgreSQL parameter group (was set to 20; pool size 10 per replica plus 8
billing-worker threads = 28 attempted connections under the right timing).

Ruled out network partition, database CPU saturation, and memory pressure.

## Root Cause

The billing worker opened one database connection per thread (8 threads) on
every cron run, bypassing the connection pool. Combined with replica 2's 10-slot
application pool and a coincident traffic spike routed to that replica, the
PostgreSQL instance hit its `max_connections` limit and refused new connections
from the payments-service pool, causing `TimeoutError` at the ORM layer.

## Fix

Two changes deployed in v0.4.3 (PR #214, merged 2026-06-15 14:30 UTC):

1. **Billing worker**: refactored to use a shared SQLAlchemy pool (pool size 5,
   max overflow 2). The worker now borrows connections from the pool rather than
   opening one per thread.
2. **PostgreSQL parameter group**: `max_connections` raised from 20 to 50 to
   provide headroom for connection spikes. Applied via infrastructure change
   #88 with a rolling restart at 13:45 UTC.

Confirmed resolution: no `TimeoutError` events in the 24 hours following
deployment. Connection pool utilization across all replicas stayed under 60 %
during the next three billing-worker cron runs.

## Prevention / Follow-up

- [x] Add Grafana alert: "Pool utilization > 80 % for 2 min on any replica"
      (threshold alert added 2026-06-16).
- [x] Document connection pool sizing in the payments-service runbook.
- [ ] Add an integration test that fires the billing worker concurrently with
      checkout traffic to catch pool exhaustion in CI before it hits production.
- [ ] Review all background workers for direct connection usage (not just billing).
      See [[payments-service-rewrite]] for the broader refactor planned in Q3.
