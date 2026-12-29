---
id: ORCHESTRATION-<plan-slug>
type: orchestration
status: draft
created: YYYY-MM-DD
links:
  design: ../../specs/YYYY-MM-DD-<slug>/DESIGN.md
  backlogs: [<front-a>-backlog.md, <front-b>-backlog.md]
  matrix: ../../qa/<integration-matrix-slug>/MATRIX.md
---

# Parallel Orchestration: <title>

> **Parallel commit & ownership banner (D6 / KRN-08):** Front subagents **NEVER commit** (`git add` / `git commit` are forbidden to workers). Every file belongs to at most one front at a time. The orchestrator reviews each wave and commits changes in wave order inside the active worktree.

## Goal

<One or two sentences describing the feature/system being built across parallel fronts, citing the approved DESIGN.md and integration strategy.>

## Global constraints

- All work happens inside the single active worktree; workers never create nested worktrees or switch branches.
- Subagents never run `git commit`; only the orchestrator commits, sequentially by wave after verification.
- Each front edits only the files listed under its `Owns` cell in `## Ownership`.
- Every `<front>-backlog.md` must link to its own `<front>` `MATRIX.md`, and this `ORCHESTRATION.md` links to the integration `MATRIX.md` covering cross-front behavior.
- <Project-specific constraints from DESIGN.md.>

## Waves

| Wave | Fronts (parallel within wave) | Prerequisite | Gate before next wave |
|---|---|---|---|
| 1 | `<front-a>`, `<front-b>` | Approved `DESIGN.md`, `gate plan` pass | Front reports received, tests pass, orchestrator commits Wave 1 |
| 2 | `<front-c>` | Wave 1 committed | Integration checks pass, orchestrator commits Wave 2 |

## Ownership

| Front | Owns | Wave | Backlog | Matrix |
|---|---|---|---|---|
| `<front-a>` | `<path/or/glob-a>, <path/to/test-a>` | 1 | `<front-a>-backlog.md` | `../../qa/<front-a-matrix>/MATRIX.md` |
| `<front-b>` | `<path/or/glob-b>, <path/to/test-b>` | 1 | `<front-b>-backlog.md` | `../../qa/<front-b-matrix>/MATRIX.md` |

## Shared interfaces

<Frozen contracts, types, schemas, or message formats that cross front boundaries. Note which file defines them (must already exist or be frozen in an earlier wave) and which fronts consume them.>

## Front report format

Every front worker returns this exact summary on completion or block:

```text
STATUS: DONE | BLOCKED
FILES: <exact paths created or modified>
CHECKS: <commands run and observed pass/fail summary>
NOTES: <contract clarifications, deviations, or blocker details>
```

## Integration and QA

1. Verify every front stayed within its `Owns` list (`git status` / diff check) and resolve any boundary mismatches before committing that wave.
2. Commit Wave N files cleanly in front order on the active worktree branch before starting Wave N+1.
3. After all waves land, run the integration test suite and proceed to verification (`verifying-before-completion`) across every backlog `MATRIX.md` and the integration `MATRIX.md`, closing with `gate pr`.
