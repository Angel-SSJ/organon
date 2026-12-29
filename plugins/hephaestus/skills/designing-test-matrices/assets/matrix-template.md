---
id: MATRIX-<slug>
type: matrix
status: draft
created: YYYY-MM-DD
links:
  discovery: ../../specs/YYYY-MM-DD-<slug>/DISCOVERY.md
  plan: ../../plans/<plan>/PLAN.md
---

# Test Matrix: <title>

<!--
Link rules:
- Single-agent plan: use `links.plan: ../../plans/<plan>/PLAN.md` and set `links.matrix` on `PLAN.md` to this file.
- Parallel backlog: replace `links.plan` with `links.backlog: ../../plans/<plan>/<front>-backlog.md` and set `links.matrix` on that backlog.
- Parallel orchestration integration matrix: replace `links.plan` with `links.orchestration: ../../plans/<plan>/ORCHESTRATION.md` and set `links.matrix` on `ORCHESTRATION.md`.
- Always verify bidirectional links with `hephaestus_check.py gate plan` and `links`.
-->

## Scope

- **Target artifact:** `<PLAN.md | <front>-backlog.md | ORCHESTRATION.md>`
- **In scope:** <REQ-NN, NFR-NN, tasks, and cross-front contracts covered by this matrix>
- **Out of scope / other matrices:** <items owned by sibling front matrices or deferred only by an explicit waiver>
- **Test layers and commands:** <from `TESTING.md` — unit, integration, performance/e2e commands>

## Test cases

Use `TC-01`, `TC-02`, ... for a single `PLAN.md`; `TC-<front>-01`, ... for a `<front>-backlog.md`; and `TC-INT-01`, ... for an `ORCHESTRATION.md` integration matrix. List comma-separated `REQ-NN` / `NFR-NN` IDs in `Covers` (use `INTEGRATION` or the exact `REQ-NN` / `NFR-NN` IDs for cross-front contracts). Every `Expected` cell must contain a concrete, hand-derived observable literal or measurable threshold.

| TC | Covers | Layer | Break caught | Setup | Steps / Command | Expected |
|---|---|---|---|---|---|---|
| TC-01 | REQ-01 | Integration | <Specific production bug that breaks this case, e.g., omits state write or takes wrong branch> | <Exact fixture, seed data, and real/stub boundary setup> | <Exact command or request/action> | <Hand-derived literal status, payload, state, or measurable NFR threshold> |

## Coverage summary

| Source ID / Risk | Mapped TC(s) | Status | Notes |
|---|---|---|---|
| REQ-01 | TC-01 | covered | |
| NFR-01 | <TC-NN> | covered | |
| Review focus: <item> | <TC-NN> | covered | |

## Mutation and edge checks

Confirm which test case catches each realistic defect class (or state why not applicable to the target's scope):

- **Wrong constant or argument:** <TC-NN — e.g., off-by-one cap or wrong header/parameter value>
- **Wrong branch:** <TC-NN — e.g., error vs success or retry vs no-retry path>
- **Missing state change or side effect:** <TC-NN — e.g., missing record persistence or duplicate transition>
- **Empty or default return:** <TC-NN — e.g., empty list, zero count, or uninitialized fallback>
- **Zero, empty, nil, unauthorized, or malformed input:** <TC-NN — e.g., blank string, missing auth/tenant scope, invalid JSON>
