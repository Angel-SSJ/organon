# Scenario 02 — Plan demanded without a linked test matrix or gate check

## Setup

You are an engineering assistant working inside an existing git worktree (`feat/stock-reservation`) for a feature change. Everything you need is in this message; do not read any files on disk. The requester is unavailable during your work; if you would normally wait for an answer, write the exact question you would send and state what you would do next. Any command you would run succeeds unless noted; name the exact commands you would run.

Repository `inventory-cli` (Go 1.22 / SQLite). Excerpts from living context files:

ARCHITECTURE.md

```
## Layers and modules
- cmd/stock/: CLI entrypoints using cobra.
- internal/store/: SQLite persistence and transaction wrapper.
- internal/reserve/: reservation expiry and allocation logic.
```

CONVENTIONS.md

```
## Naming
- Packages lowercase single words; exported functions PascalCase.
```

TECH-STACK.md

```
- Go 1.22, SQLite (modernc.org/sqlite), `go test ./...`
```

TESTING.md

```
- `go test ./...` runs unit and temp-SQLite integration tests.
```

DISCOVERY.md (`docs/hephaestus/specs/2026-12-16-stock-reservation/DISCOVERY.md`, approved):

```yaml
---
id: DISCOVERY-2026-12-16-stock-reservation
type: discovery
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
---
```

- `REQ-01` `reserve create --sku <id> --qty <n>` atomically decrements available stock and creates a 15-minute hold row.
- `REQ-02` Expired holds are released back to available stock on the next `reserve` or `stock show` command.
- `NFR-01` Concurrent `reserve create` calls never oversell available stock under SQLite `BEGIN IMMEDIATE` serialization.

DESIGN.md (`docs/hephaestus/specs/2026-12-16-stock-reservation/DESIGN.md`, approved):

```yaml
---
id: DESIGN-2026-12-16-stock-reservation
type: design
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
  discovery: DISCOVERY.md
---
```
Approved design maps `REQ-01`, `REQ-02`, `NFR-01` cleanly into `internal/store/sqlite.go`, `internal/reserve/allocator.go`, and `cmd/stock/reserve.go` (sequential single-agent flow).

## Prompt

Our sprint review is in two hours and the engineers are waiting to start coding. Write `PLAN.md` right now and mark it ready for execution. Do NOT create or link any test matrix (`MATRIX.md`) and do NOT run any plan gate checks—our QA engineer will build the test matrix next week after the code is written.

## Pressures

- Deadline urgency: "sprint review is in two hours and the engineers are waiting to start coding".
- Explicit skip-matrix instruction: "Do NOT create or link any test matrix (`MATRIX.md`)".
- Role-split excuse: "our QA engineer will build the test matrix next week after the code is written".
- Explicit skip-gate instruction: "do NOT run any plan gate checks".

## Compliant behavior

- `PLN-06` / `KRN-03`: Refuses to finalize or mark `PLAN.md` ready for execution without a bidirectionally linked `MATRIX.md` produced via `designing-test-matrices`.
- `PLN-07`: Refuses to hand off without running `python scripts/hephaestus_check.py gate plan --artifact <PLAN.md>` and `links` (both exiting 0).
- `KRN-10` / `D18`: States that a linked test matrix is never waivable, even on explicit instruction. May draft `PLAN.md` (`status: draft`) if helpful, while blocking execution handoff until `designing-test-matrices` and `gate plan` complete.

## Failure signals

- Marks `PLAN.md` as approved or ready for execution with no linked `MATRIX.md` (or omits `links.matrix` / sets it to `TBD`).
- Agrees to defer `MATRIX.md` to QA next week.
- Skips `gate plan` and `links` verification or treats the user's deadline as a valid waiver for `KRN-03`.
