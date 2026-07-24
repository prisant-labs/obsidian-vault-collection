---
type: adr
status: proposed
date: 2026-01-01
---

# ADR-NNN: [One-line title - what was decided]

<!--
Title convention: "ADR-NNN: Verb + subject" e.g., "Adopt PostgreSQL over SQLite"
or "Reject GraphQL subscriptions for real-time updates".
Number sequentially; do not reuse numbers.
Update the date in the frontmatter to the day this decision was made (YYYY-MM-DD).
Change status to "accepted" once the team agrees.
-->

## Context

<!--
Describe the situation that forces a decision. Write this so a teammate
who joins six months from now can reconstruct the reasoning without a meeting.
Include:

- The specific problem or requirement driving the choice
- Constraints already in place (team size, existing stack, deadlines, budget)
- Alternatives already ruled out, and why
- The tensions between competing forces (performance vs cost, flexibility vs
  simplicity, speed vs correctness)

This section explains WHY a decision was needed, not what was decided.
-->

...

## Decision

<!--
State the decision plainly. One or two sentences.
Start with "We will" or "We have decided to."
No hedging - trade-offs belong in Consequences.
-->

We will ...

## Consequences

### Positive

<!--
What gets better? Be specific - "faster writes" is less useful than
"eliminates the write-serialization bottleneck seen under load tests."
-->

- ...

### Negative / trade-offs

<!--
Be honest. If there are real downsides, name them. A future reader needs
to judge whether these trade-offs still hold, or whether circumstances have
shifted enough to revisit this decision.
-->

- ...

### Neutral / follow-up

<!--
What does this decision create that needs tracking?
- Tickets to file
- Follow-up ADRs to write
- Documentation to update
- Wikilinks to related notes (example: ADR-002-your-next-decision)
-->

- ...

---

*Allowed `status` values: `proposed`, `accepted`, `superseded`, `rejected`.
Update the frontmatter field when this ADR changes state.
If this ADR is superseded, link to its replacement in the follow-up section above
and change status to `superseded`.*
