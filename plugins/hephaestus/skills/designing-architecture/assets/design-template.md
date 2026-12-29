---
id: DESIGN-YYYY-MM-DD-<slug>
type: design
status: draft
created: YYYY-MM-DD
links:
  discovery: DISCOVERY.md
---

# Design: <working title>

## Summary

<Two to four sentences: what is being built, the chosen approach, and the main trade-off accepted.>

## Requirement map

Every REQ and NFR of the linked DISCOVERY appears exactly once as a row.

| Requirement | Components | Notes |
|---|---|---|
| REQ-01 | <component, from ARCHITECTURE> | <how it is met, or what it depends on> |
| NFR-01 | <component> | <the mechanism that protects the measure> |

## Approaches

Two or three approaches, scored 1 to 3 per criterion with `references/tradeoff-rubric.md`. Approaches that were considered and dropped early go in the paragraph below the table, with the reason. If an extension point or pattern was requested but no present requirement needs it, say so here and say what adding it later would cost.

| Approach | Fit | Complexity | Risk | Reversibility | Testability | Cost |
|---|---|---|---|---|---|---|
| A: <name> | <1-3> | <1-3> | <1-3> | <1-3> | <1-3> | <1-3> |
| B: <name> | <1-3> | <1-3> | <1-3> | <1-3> | <1-3> | <1-3> |

**Chosen:** <approach> **Why:** <one or two sentences, tied to scores and to requirements; mark whether the user picked it or it is the agent's recommendation>

## Components and responsibilities

<Each component, the one thing it owns, and what it must not do. Name new components and changed ones separately.>

## Interfaces and contracts

<Inputs, outputs, error shapes and ownership of each boundary crossed. Pseudocode or a table; no implementation.>

## Data flow

<How data and control move for each main scenario, in order, including where transactions begin and end.>

## Data model changes

<Entities, fields, constraints and migrations. Write "none" when nothing changes.>

## Error handling

<Failure modes, how each is detected, what the caller sees, and what is retried.>

## Security

<Drawn from GUARDRAILS: authentication, authorization, secrets, personal data, and any protected area touched.>

## Non-functional strategy

<For each NFR: the mechanism, the budget or limit, and how it will be measured.>

## Testing strategy

<Test layers and what each layer proves. Layers, not individual cases.>

## Rollout and migration

<Order of deployment, flags, backfills, rollback, and what must stay compatible during the switch.>

## Decisions

<One line per significant decision: its ADR id and the file path, or the reason no ADR was needed. Every new pattern and every deviation from GUARDRAILS or ARCHITECTURE has an ADR here.>

- ADR-001: <title> (`decisions/ADR-001-<slug>.md`)

### Open questions

<Each unconfirmed item or safeguard without a requirement: the question, who can answer, and the default used meanwhile.>
