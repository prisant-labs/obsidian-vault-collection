---
type: adr
status: accepted
date: 2026-06-30
---

# ADR-001: Adopt PostgreSQL over SQLite for the payments service

## Context

The payments-service prototype used SQLite for rapid iteration during the first
sprint. As we move toward a production deployment with multiple service replicas
and concurrent writes from the billing worker, three problems have surfaced:

- SQLite serializes all writes through a single file lock. Under load testing
  (simulated 200 concurrent checkout sessions), p99 write latency spiked to 4.2 s
  and the billing worker timed out on 11 % of attempts.
- We need to store per-transaction metadata that varies by payment method
  (credit card, ACH, wallet). A JSON column handles this cleanly; SQLite's JSON
  support is limited compared to PostgreSQL's JSONB.
- Our cloud provider offers a managed PostgreSQL service; there is no comparable
  managed SQLite offering.

Alternatives considered and ruled out:

- **MySQL** - ruled out. Team has stronger PostgreSQL expertise, and JSONB
  operators in PostgreSQL are more expressive for the metadata query patterns
  we have. No strong argument for MySQL over Postgres given team skill.
- **CockroachDB** - ruled out at this stage. Distributed SQL is not warranted for
  our current write volume; it would add operational complexity without benefit.

## Decision

We will use PostgreSQL 16 as the primary datastore for the payments service.
Local development uses a Docker Compose PostgreSQL container. Staging and
production use the managed cloud PostgreSQL offering (db.t3.medium, single-AZ
for staging, Multi-AZ for production).

## Consequences

### Positive

- Row-level locking eliminates the write-serialization bottleneck. Load tests
  against a local Postgres instance show p99 write latency under 80 ms at 200
  concurrent sessions.
- JSONB columns store arbitrary per-transaction metadata without a schema
  migration for every new payment method field.
- The team already knows PostgreSQL; no ramp-up time required.
- Managed cloud offering handles backups, minor-version upgrades, and failover.

### Negative / trade-offs

- Local development now requires Docker or a local PostgreSQL install. The
  zero-dependency developer setup (SQLite) is gone.
- Connection pool sizing becomes a tuning concern. We start with pool size 10
  per replica. See [[2026-06-15-connection-pool-exhaustion]] for the first
  incident we encountered when the billing worker exhausted that pool.
- The managed cloud tier adds ~$120/month to infrastructure costs at current
  load estimates.

### Neutral / follow-up

- Schema migrations will be managed with Alembic. A follow-up ADR will document
  the migration workflow for the staging environment.
- DBA review requested from Sam Okafor (sam.okafor@example.com) before the
  production cutover, specifically on the connection pool and JSONB index strategy.
