---
type: project
status: active
started: 2026-05-01
---

# Payments service rewrite

## Goal

Replace the prototype payments service (SQLite, synchronous request handling,
no connection pooling) with a production-ready service backed by PostgreSQL,
an async Python worker for billing, and a connection pool shared across all
background workers.

Outcome: the checkout flow handles 200 concurrent sessions with p99 write
latency under 100 ms and the billing worker no longer exhausts the database
connection pool.

## Status

### Active - Q2/Q3 2026

- [x] ADR-001: Adopt PostgreSQL over SQLite (accepted 2026-06-30)
- [x] Database migration to managed PostgreSQL (staging cutover 2026-07-02)
- [x] Connection pool fix for billing worker (v0.4.3, shipped 2026-06-15)
- [ ] Async billing worker (in progress - Jordan Taylor, due 2026-07-31)
- [ ] Load test at 200 concurrent sessions (blocked on async worker)
- [ ] Production cutover (target 2026-08-15)

## Team

| Name          | Role                | Contact                     |
|---------------|---------------------|-----------------------------|
| Alex Chen     | Lead developer      | alex.chen@example.com       |
| Jordan Taylor | Async worker        | jordan.taylor@example.com   |
| Sam Okafor    | DBA / infrastructure| sam.okafor@example.com      |

## Key decisions and incidents

- [[ADR-001-adopt-postgres-over-sqlite]] - why we moved from SQLite to PostgreSQL
- [[2026-06-15-connection-pool-exhaustion]] - first production incident; drove
  the connection pool refactor that is now part of this project's scope

## Key snippets

- [[python-retry-with-backoff]] - used by the async billing worker for
  transient payment provider errors

## Notes

The async worker refactor (Jordan's ticket) is the critical path item. The
load test cannot run until the worker is in place. Sam has reviewed the
connection pool sizing and recommends pool size 15 per replica for the
production Multi-AZ cluster, up from the current 10.

Infrastructure cost estimate for production: $340/month (Multi-AZ db.t3.medium
plus data transfer). Approved in budget review 2026-06-20.

Runbook draft lives in the team wiki at wiki.example.net/payments/runbook.
