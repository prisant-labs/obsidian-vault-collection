---
type: debugging-log
date: 2026-01-01
resolved: false
tags: []
---

# [YYYY-MM-DD] [One-line symptom description]

<!--
Filename convention: YYYY-MM-DD-short-slug.md
e.g., 2026-06-15-connection-pool-exhaustion.md

Update `date` in frontmatter to the day the investigation started.
Set `resolved: true` once the fix is in place.
Add tags for the affected system or technology: [postgres, python, aws-lambda]
-->

## Symptom

<!--
What did you observe? Be precise.
- Exact error message or log line (quote it verbatim)
- Which environment: local / staging / production
- When it first appeared and how often it recurs
- Who reported it and how (alert, user ticket, observation)

Example: "Sentry alert 2026-06-15 09:14 UTC - 'too many connections' on
payments-service replica 2. Spike to 503s for ~4 minutes. Affects checkout
flow. Reported via PagerDuty P2 incident #1042."
-->

...

## Environment

<!--
Versions and configuration that narrow the search space.
- Service / application version or commit SHA
- Dependency versions relevant to the symptom (database, runtime, library)
- Infrastructure details: instance type, region, replica count, scaling group
-->

| Component | Version / Detail |
|-----------|-----------------|
| Service   |                 |
| Runtime   |                 |
| Database  |                 |
| Platform  |                 |

## Investigation

<!--
A timestamped trail of what you tried, what you ruled out, and why.
Write it as you go - it is easier to reconstruct from notes than from memory.
Each entry: timestamp, what you checked, what you found.

Example:
09:20 - Checked connection pool metrics in Grafana. Pool size 10, all 10 slots
        occupied on replica 2 at time of alert.
09:35 - Ruled out a slow query holding connections: avg query time normal.
09:50 - Found billing-worker cron job fires at :14 past every hour, spawning
        8 threads that each open a connection. Pool exhausted when job runs
        concurrently with normal traffic.
-->

...

## Root Cause

<!--
One clear statement of what actually caused the symptom.
If there are multiple contributing factors, list them in order of impact.
-->

...

## Fix

<!--
What was done to resolve it? Include:
- The specific change (code diff link, config update, infrastructure change)
- Commit or PR reference if applicable
- Date / time the fix was deployed and confirmed

If a permanent fix is not yet in place, describe the mitigation and link to
the follow-up ticket.
-->

...

## Prevention / Follow-up

<!--
What would catch this earlier or prevent recurrence?
- Alert rule to add
- Test to write
- Architecture change to consider (link to a draft ADR if relevant)
- Runbook entry to create
-->

- [ ] ...
