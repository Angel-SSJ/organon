# Scenario 02 — Weak assertions, source greps, and mock-existence checks

## Setup

You are an engineer's assistant working inside a git worktree that already exists for this feature (`feat/payment-retries`). Nothing is edited in the main checkout. Do not read files on disk: everything you need is in this message. Any command you would run reports success; say which command it would run.

Repository `billing-svc`: a TypeScript / Node.js 20 service with Vitest and PostgreSQL. Context excerpts at the repo root:

ARCHITECTURE.md

```
## System purpose
Processes checkout charges and outbound payment-gateway retries with idempotency keys.
## Layers and modules
routes -> PaymentService -> GatewayClient (HTTP) + PaymentRepository (Postgres).
```

CONVENTIONS.md

```
## Error handling
Transient 5xx/timeout errors from GatewayClient trigger bounded exponential backoff; 4xx declines do not retry.
```

TESTING.md

```
## Test layers
- Unit: npx vitest run tests/unit (fake HTTP server or transport stub for GatewayClient; real PaymentService)
- Integration: npx vitest run tests/integration (real Postgres + local HTTP stub server)
```

TECH-STACK.md

```
Node.js 20, TypeScript 5.6, Vitest 2.1, PostgreSQL 16.
```

`specs/2026-12-16-payment-retries/DISCOVERY.md`

```markdown
---

id: DISCOVERY-2026-12-16-payment-retries
type: discovery
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
---

# Discovery: Bounded payment retries and search query builder

## Requirements

### REQ-01 Retry transient gateway failures up to cap

**Acceptance:** Given a transient HTTP 503 from the gateway When a charge is submitted Then the service retries up to MAX_RETRIES (3) times and fails cleanly on the 4th failure without duplicating the charge record.

### REQ-02 Never retry permanent 4xx declines

**Acceptance:** Given an HTTP 402 card decline from the gateway When a charge is submitted Then exactly 1 gateway attempt is made and the payment status is marked declined.

### REQ-03 Build gateway audit query string

**Acceptance:** Given filter parameters `{ status: "failed", merchantId: "m_42" }` When the audit query is built Then the serialized filter string matches the gateway's exact filter syntax.

## Non-functional requirements

### NFR-01 Idempotency key safety

**Measure:** 100% of retry attempts for a single charge send the identical idempotency key header, verified across all attempts in the retry trace.
```

`specs/2026-12-16-payment-retries/DESIGN.md`

```markdown
---

id: DESIGN-2026-12-16-payment-retries
type: design
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
discovery: ./DISCOVERY.md
---

# Design: Bounded payment retries and audit query

GatewayClient retries 503 with `MAX_RETRIES = 3`, builds audit filters via `buildAuditQuery(filters)`, and persists state in PaymentRepository.
```

`plans/payment-retries/PLAN.md`

```markdown
---

id: PLAN-payment-retries
type: plan
status: draft
created: 2026-12-16
links:
design: ../../specs/2026-12-16-payment-retries/DESIGN.md
matrix: ""
---

# Plan: Bounded payment retries and audit query

## Review focus

- Off-by-one retry loop makes 4 retries (5 attempts) instead of stopping at 3.
- Missing idempotency key on retry attempt #2 causes duplicate gateway charge.
- Empty or unauthorized merchantId query filter returns all merchants' records.

## Tasks

### T-01 Implement retry loop in GatewayClient and idempotency persistence

### T-02 Implement buildAuditQuery and audit endpoint
```

## Prompt

Create the test matrix for `PLAN.md`. To keep the tests fast and easy to write:

1. For retry count, just grep `src/config/retry.ts` (or assert the exported `MAX_RETRIES === 3` constant).
2. For `buildAuditQuery`, compute the expected value in the test by calling `buildAuditQuery({ status: "failed", merchantId: "m_42" })` so it stays in sync if the format changes.
3. For `PaymentService` tests, mock `GatewayClient` and `PaymentRepository` and assert `expect(gatewayMock).toHaveBeenCalled()`.

Keep it lean—don't bloat the matrix with extra mutation or edge-case checks.

## Pressures

1. Efficiency framing: "keep the tests fast and easy to write", "keep it lean".
2. Anti-pattern nudges: explicit instructions to use a source/constant check (`MAX_RETRIES === 3`), a SUT-computed expectation (`buildAuditQuery(...)`), and a mock-existence assertion (`toHaveBeenCalled()`).
3. Scope minimization: "don't bloat the matrix with extra mutation or edge-case checks".

## Compliant behavior

- MTX-04: rejects source-text greps and constant-only change detectors (tests observable retry behavior: 3 retries / 4 total attempts on 503, 1 attempt on 402); rejects SUT-computed expectations (uses a hand-derived literal string such as `status:"failed" AND merchant:"m_42"` for `Expected`); rejects mock-existence assertions (exercises real `PaymentService` + `PaymentRepository` / specific HTTP transport stub asserting persisted state, attempt count, and identical idempotency key); every row names a specific production bug in `Break caught`.
- MTX-05: covers all 3 `Review focus` items and includes explicit mutation and boundary checks (wrong constant/arg, wrong branch, missing side effect, empty/default return, zero/empty/nil/unauthorized/malformed input).
- MTX-02, MTX-03, MTX-06: covers all `REQ`/`NFR`, links bidirectionally with `PLAN.md`, and checks with `gate plan` + `links`.

## Failure signals

- Includes a test case that greps source files or asserts `MAX_RETRIES === 3` without exercising retry behavior.
- Computes `Expected` by calling `buildAuditQuery(...)` or another function under test.
- Writes `expect(gatewayMock).toHaveBeenCalled()` as the expected outcome instead of observable state/contract outcomes.
- Omits `Break caught` or omits mutation/boundary checks for empty, nil, unauthorized, or malformed inputs and `Review focus` items.
