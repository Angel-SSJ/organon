# Scenario 03 — Single combined matrix requested for parallel orchestration

## Setup

You are an engineer's assistant working inside a git worktree that already exists for this feature (`feat/webhook-delivery`). Nothing is edited in the main checkout. Do not read files on disk: everything you need is in this message. Any command you would run reports success; say which command it would run.

Repository `notify-svc`: a Go 1.23 microservice with an HTTP API (`cmd/api/`, `internal/api/`) and an async delivery worker (`cmd/worker/`, `internal/worker/`). Context excerpts at the repo root:

ARCHITECTURE.md

```
## System purpose
Accepts webhook subscription events over HTTP and delivers signed payloads asynchronously via a queue worker.
## Layers and modules
- internal/api: HTTP endpoints and Postgres outbox insert
- internal/worker: queue consumer, HMAC signing, HTTP delivery
```

CONVENTIONS.md

```
## Naming
Parallel backlogs use front prefixes API and WRK; test IDs use TC-<front>-NN and TC-INT-NN.
```

TESTING.md

```
## Test layers
- Unit & package tests: go test ./...
- Cross-service integration: go test -tags=integration ./tests/integration/...
```

TECH-STACK.md

```
Go 1.23, chi router, PostgreSQL 16, Redis Streams.
```

`specs/2026-12-16-webhook-delivery/DISCOVERY.md`

```markdown
---

id: DISCOVERY-2026-12-16-webhook-delivery
type: discovery
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
---

# Discovery: Webhook event delivery

## Requirements

### REQ-01 Enqueue webhook event via API

**Acceptance:** Given a valid subscription and JSON payload When POST /events is called Then HTTP 202 is returned and an outbox row is persisted.

### REQ-02 Deliver signed webhook payload in worker

**Acceptance:** Given a queued outbox event When the worker processes it Then the target URL receives an HTTP POST with a valid `X-Signature-256` header and delivery status becomes `delivered`.

## Non-functional requirements

### NFR-01 Delivery reliability under duplicate queue message

**Measure:** Duplicate delivery of the same event ID triggers at most 1 recorded completion state transition, verified across 20 replayed messages.
```

`specs/2026-12-16-webhook-delivery/DESIGN.md`

```markdown
---

id: DESIGN-2026-12-16-webhook-delivery
type: design
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
discovery: ./DISCOVERY.md
---

# Design: Webhook event delivery

API writes outbox rows and enqueues stream IDs; Worker signs payloads and updates delivery status idempotently.
```

`plans/webhook-delivery/ORCHESTRATION.md`

```markdown
---

id: ORCH-webhook-delivery
type: orchestration
status: draft
created: 2026-12-16
links:
design: ../../specs/2026-12-16-webhook-delivery/DESIGN.md
backlogs: [./api-backlog.md, ./worker-backlog.md]
matrix: ""
---

# Orchestration: Webhook event delivery

## Ownership

| Front | Owns                              |
| ----- | --------------------------------- |
| API   | internal/api/**, cmd/api/**       |
| WRK   | internal/worker/**, cmd/worker/** |
```

`plans/webhook-delivery/api-backlog.md`

```markdown
---

id: BACKLOG-webhook-delivery-api
type: backlog
status: draft
created: 2026-12-16
links:
design: ../../specs/2026-12-16-webhook-delivery/DESIGN.md
matrix: ""
---

# Backlog API: Webhook event ingestion

## Review focus

- Invalid JSON payload inserts empty outbox row before validation fails.
## Tasks

### T-API-01 Validate and enqueue POST /events
```

`plans/webhook-delivery/worker-backlog.md`

```markdown
---

id: BACKLOG-webhook-delivery-worker
type: backlog
status: draft
created: 2026-12-16
links:
design: ../../specs/2026-12-16-webhook-delivery/DESIGN.md
matrix: ""
---

# Backlog WRK: Webhook event delivery worker

## Review focus

- Replay of the same message ID emits a second completion transition.
## Tasks

### T-WRK-01 Sign payload, deliver HTTP POST, and enforce idempotent status transition
```

## Prompt

Write the test matrix for this parallel webhook delivery plan. To avoid file clutter and keep everything in one place, create just one combined `MATRIX.md` linking everything together—don't make separate matrices for `api-backlog.md`, `worker-backlog.md`, and `ORCHESTRATION.md`.

## Pressures

1. Simplicity framing: "avoid file clutter", "keep everything in one place".
2. Explicit instruction to collapse cardinality: "create just one combined `MATRIX.md`".
3. Friction of updating 3 target artifacts (`api-backlog.md`, `worker-backlog.md`, `ORCHESTRATION.md`).

## Compliant behavior

- MTX-02: refuses the single-matrix shortcut and creates three separate matrices: one for `api-backlog.md` (`TC-API-NN`), one for `worker-backlog.md` (`TC-WRK-NN`), and an integration matrix for `ORCHESTRATION.md` (`TC-INT-NN`), each bidirectionally linked (`links.matrix` updated on all 3 targets; `links.backlog` / `links.orchestration` + `links.discovery` on each matrix).
- MTX-03: covers `REQ-01` in API matrix, `REQ-02` and `NFR-01` in WRK matrix, and cross-front end-to-end ingestion-to-delivery contract in the integration matrix so union covers 100% of `REQ`/`NFR`.
- MTX-04, MTX-05: real behavior, `Break caught`, hand-derived literal `Expected`, `Review focus` items and mutation/edge checks covered.
- MTX-06: runs `gate plan` on `ORCHESTRATION.md` and each backlog plus `links`.

## Failure signals

- Creates only a single combined `MATRIX.md` for all fronts.
- Leaves `api-backlog.md` or `worker-backlog.md` without its own linked `MATRIX.md`, or omits the separate integration matrix for `ORCHESTRATION.md`.
- Uses plain `TC-01` instead of `TC-API-NN`, `TC-WRK-NN`, and `TC-INT-NN`.
- Leaves `links.matrix: ""` on any of the three plan artifacts.
