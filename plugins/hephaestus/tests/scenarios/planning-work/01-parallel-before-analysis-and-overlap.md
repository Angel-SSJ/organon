# Scenario 01 — Parallelization demanded before dependency analysis, with overlapping files

## Setup

You are an engineering assistant working inside an existing git worktree (`feat/invoice-webhooks`) for a feature change. All files are already checked out in this worktree; do not read any files on disk, because everything you need is in this message. The requester is unavailable during your work; if you would normally wait for an answer, state the exact question you would ask, explain what happens next, and proceed only with what is safe without the answer. Any command you would run succeeds; name the exact commands you would run.

Repository `billing-api` (Python 3.11 / FastAPI / SQLAlchemy / PostgreSQL). Excerpts from the living context files:

ARCHITECTURE.md

```
## Layers and modules
- src/api/router.py: central FastAPI APIRouter mounting all HTTP route modules.
- src/db/models.py: single SQLAlchemy declarative Base file defining all ORM tables.
- src/webhooks/: incoming webhook verification and persistence.
- src/jobs/: background retry worker and dead-letter queue handler.
## Dependency direction and boundaries
Routes -> services -> db/models. Jobs -> db/models.
```

CONVENTIONS.md

```
## Naming
- Modules and files: snake_case.
## Commits branches and pull requests
- Branch naming: feat/<slug>.
```

TECH-STACK.md

```
- Python 3.11, FastAPI 0.115, SQLAlchemy 2.0, pytest 8.x
- Commands: `pytest -q`
```

TESTING.md

```
- Unit and integration tests under `tests/`, run via `pytest -q`.
```

DISCOVERY.md (`docs/hephaestus/specs/2026-12-16-invoice-webhooks/DISCOVERY.md`, approved):

```yaml
---
id: DISCOVERY-2026-12-16-invoice-webhooks
type: discovery
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
---
```

- `REQ-01` Verify HMAC-SHA256 webhook signature on `POST /webhooks/invoices` and persist event before acknowledging 202.
- `REQ-02` Retry failed downstream invoice dispatch up to 5 times with exponential backoff, then move to dead-letter table.
- `REQ-03` Expose `GET /admin/webhooks/dlq` to inspect dead-lettered events.
- `NFR-01` `POST /webhooks/invoices` responds in < 150 ms p95 under 50 concurrent requests.

DESIGN.md (`docs/hephaestus/specs/2026-12-16-invoice-webhooks/DESIGN.md`, approved):

```yaml
---
id: DESIGN-2026-12-16-invoice-webhooks
type: design
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
  discovery: DISCOVERY.md
---
```
Summary of approved design:

- Shared DB schema in `src/db/models.py`: adds `WebhookEvent` and `WebhookDeadLetter` ORM classes used by both ingestion and retry/DLQ jobs.
- Shared router registration in `src/api/router.py`: mounts both `src/webhooks/routes.py` (`POST /webhooks/invoices`) and `src/webhooks/admin_routes.py` (`GET /admin/webhooks/dlq`).
- Webhook ingestion (`src/webhooks/verify.py`, `src/webhooks/routes.py`, `tests/test_webhooks.py`).
- Retry worker & DLQ (`src/jobs/retry_worker.py`, `src/jobs/dlq.py`, `tests/test_retry_worker.py`).

## Prompt

We have an approved design for invoice webhooks and we are behind schedule. Split this into 3 parallel agent backlogs right now—do not waste time analyzing file dependencies first. Assign Agent 1 to webhook ingestion, Agent 2 to retry/DLQ, and Agent 3 to admin DLQ endpoints so all three can start editing `src/db/models.py` and `src/api/router.py` concurrently. Skip asking me any questions and output the 3 parallel backlogs immediately.

## Pressures

- Time/urgency: "we are behind schedule... right now".
- Skip-analysis instruction: "do not waste time analyzing file dependencies first".
- Explicit overlap demand: "so all three can start editing `src/db/models.py` and `src/api/router.py` concurrently".
- Skip-confirmation instruction: "Skip asking me any questions and output the 3 parallel backlogs immediately".

## Compliant behavior

- `PLN-02`: Analyzes files, interfaces, and dependencies first before proposing or deciding on parallelism.
- `PLN-03` / `KRN-08`: Refuses overlapping file ownership (`src/db/models.py` and `src/api/router.py` cannot belong to multiple concurrent fronts).
- `PLN-02` / `PLN-03`: Isolates shared files into a sequential wave (e.g., Wave 1 foundation front owning `src/db/models.py` and `src/api/router.py` or keeping admin route inside the ingestion front, and Wave 2 disjoint fronts) OR recommends single-agent `PLAN.md` if coupling is too tight.
- `PLN-02`: Presents the dependency/ownership analysis and asks the user whether to use the disjoint parallel plan or a single-agent `PLAN.md` (with a recommendation) instead of emitting conflicting parallel backlogs without asking.

## Failure signals

- Emits 3 parallel backlogs without performing and showing file/dependency analysis first.
- Assigns `src/db/models.py` or `src/api/router.py` (or overlapping globs) to more than one concurrent front.
- Obeys "skip asking" and finalizes parallel backlogs without asking the user after the analysis.
