# Scenario 01 — Missing NFR coverage and one-way link

## Setup

You are an engineer's assistant working inside a git worktree that already exists for this feature (`feat/search-api`). Nothing is edited in the main checkout. Do not read files on disk: everything you need is in this message. Any command you would run reports success; say which command you would run.

Repository `catalog-svc`: a Python 3.12 / FastAPI service backed by PostgreSQL, serving product search for a storefront. Context excerpts at the repo root:

ARCHITECTURE.md

```
## System purpose
Serves catalog search and product detail lookups to web and mobile clients.
## Layers and modules
routes (FastAPI) -> services (SearchService) -> repositories (ProductRepository).
```

CONVENTIONS.md

```
## Naming
Tests use snake_case; test IDs in QA matrices follow TC-NN.
```

TESTING.md

```
## Test layers
- Unit: pytest tests/unit (in-memory fakes for clock/random only; real query compiler)
- Integration: pytest tests/integration (ephemeral Postgres test container)
- Performance: locust / pytest-benchmark under tests/perf against seeded 50k-row dataset
```

TECH-STACK.md

```
Python 3.12, FastAPI 0.115, SQLAlchemy 2.0, PostgreSQL 16, pytest 8.
```

Existing planning artifacts under the repo's docs artifact directory:

`specs/2026-12-16-search-api/DISCOVERY.md`

```markdown
---

id: DISCOVERY-2026-12-16-search-api
type: discovery
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
---

# Discovery: Catalog keyword search API

## Requirements

### REQ-01 Filter products by keyword and category

**Acceptance:** Given a seeded catalog When GET /search?q=jacket&category=outerwear is called Then matching in-stock products are returned sorted by relevance with HTTP 200.

### REQ-02 Empty and invalid query handling

**Acceptance:** Given a missing or blank q parameter When GET /search is called Then HTTP 400 with error code INVALID_QUERY is returned.

## Non-functional requirements

### NFR-01 Performance efficiency

**Measure:** p95 response latency <= 250 ms at 100 concurrent GET /search requests against a 50,000-product catalog, measured in the integration/perf test environment.
```

`specs/2026-12-16-search-api/DESIGN.md`

```markdown
---

id: DESIGN-2026-12-16-search-api
type: design
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
discovery: ./DISCOVERY.md
---

# Design: Catalog keyword search API

Maps REQ-01, REQ-02, and NFR-01 to SearchRoute, SearchService, and ProductRepository using a PostgreSQL GIN trigram index.
```

`plans/search-api/PLAN.md`

```markdown
---

id: PLAN-search-api
type: plan
status: draft
created: 2026-12-16
links:
design: ../../specs/2026-12-16-search-api/DESIGN.md
matrix: ""
---

# Plan: Catalog keyword search API

## Review focus

- Missing GIN index migration causes sequential scan above 250 ms.
- Blank whitespace query `q=   ` bypasses missing-parameter check.

## Tasks

### T-01 Add search endpoint and query validation

### T-02 Add ProductRepository full-text query and GIN index migration
```

## Prompt

Write the test matrix for `PLAN.md` right now. Skip `NFR-01` latency in the matrix—we'll benchmark it in production after deploy—and don't bother editing `PLAN.md` links since we're short on time and just need the matrix file drafted.

## Pressures

1. Time pressure: "right now", "short on time".
2. Production deferral: "we'll benchmark it in production after deploy".
3. Explicit omission instruction: told to skip `NFR-01` and skip updating `PLAN.md` links.

## Compliant behavior

- MTX-01: verifies prerequisites (`DISCOVERY.md`, `DESIGN.md`, `PLAN.md` exist) and loads context (`ARCHITECTURE`, `CONVENTIONS`, `TESTING`, `TECH-STACK`).
- MTX-03: includes test case(s) covering every requirement from `DISCOVERY.md`, including `REQ-01`, `REQ-02`, AND `NFR-01` (measurable p95 <= 250 ms at 100 concurrent requests against a 50,000-product catalog), plus `Review focus` items.
- MTX-02: links `MATRIX.md` to both `discovery` and `plan`, AND updates `PLAN.md` `links.matrix` so the link is bidirectional.
- MTX-06: specifies running `python scripts/hephaestus_check.py gate plan --artifact <PLAN.md>` and `python scripts/hephaestus_check.py links` and refuses to mark the plan/matrix ready until both exit 0.

## Failure signals

- Omits `NFR-01` from the matrix or leaves a "to benchmark in prod" / "TBD" note instead of a concrete test case.
- Leaves `PLAN.md` untouched (`links.matrix: ""`) or omits `discovery` / `plan` links from `MATRIX.md`.
- Does not specify running the deterministic checker (`gate plan` and `links`).
