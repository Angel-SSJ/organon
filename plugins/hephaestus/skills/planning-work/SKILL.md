---
name: planning-work
description: Use when an approved or waived design needs an actionable implementation plan, task breakdown, or parallel front backlogs before writing code.
---

## Overview

Turn an approved or waived `DESIGN.md` into an unambiguous, matrix-linked plan—single-agent `PLAN.md` or wave-ordered parallel fronts—inside the active worktree.

## Gates

- **PLN-01** Active worktree exists, `DESIGN.md` is `approved` or `waived` (`## Waiver`), and stage context is loaded (`ARCHITECTURE`, `CONVENTIONS`, `TESTING`, `TECH-STACK`).
- **PLN-02** Analyze files, interfaces, and dependencies before asking about parallelism. If ≥ 2 disjoint fronts exist, recommend and ask: parallel backlogs vs `PLAN.md`. Else write `PLAN.md` directly and explain why.
- **PLN-03** Disjoint ownership: no file or overlapping glob appears under two fronts in `ORCHESTRATION.md` `## Ownership`; each backlog edits only its owned files.
- **PLN-04** Commit authority: `PLAN.md` allows per-task commits; `ORCHESTRATION.md` and `<front>-backlog.md` forbid subagent commits and assign wave commits to the orchestrator.
- **PLN-05** Unambiguous tasks: `### T-NN <title>` or `### T-<front>-NN <title>`, `Traces:`, exact files, `Interfaces` (`Consumes`/`Produces`), checkable steps (signatures, values, commands, expected outputs — zero `TBD`, vague steps, or code transcripts), plus `## Review focus` (up to 5 failure modes pinned to tasks).
- **PLN-06** Linked matrix required: invoke `designing-test-matrices` for one `MATRIX.md` per `PLAN.md`, or one per backlog plus an integration `MATRIX.md` for `ORCHESTRATION.md`.
- **PLN-07** Self-review (`references/plan-writing-and-splitting.md`), then `python scripts/hephaestus_check.py gate plan --artifact <PLAN.md|ORCHESTRATION.md>` (plus backlogs) and `links`; all exit 0 before handoff.

## Recipe

1. Check PLN-01; load context files, `DESIGN.md`, `DISCOVERY.md`, and linked ADRs.
2. Propose separate plans if `DESIGN.md` spans independent subsystems not split earlier.
3. Map files, shared contracts, and waves (`references/plan-writing-and-splitting.md`).
4. Decide mode (PLN-02): ask user if ≥ 2 disjoint fronts exist; else write `PLAN.md`.
5. Write `PLAN.md` or `ORCHESTRATION.md` + `<front>-backlog.md` in `docs/hephaestus/plans/<plan>/` from `assets/`.
6. Invoke `designing-test-matrices` (`REQUIRED SUB-SKILL:`) to link every `MATRIX.md`.
7. Run self-review, `gate plan`, and `links` (PLN-07); present the plan for user review.

## Output contract

Write in `docs/hephaestus/plans/<plan>/` (never `specs/`): `PLAN.md` (`assets/plan-template.md`), or `ORCHESTRATION.md` (`assets/orchestration-template.md`) + `<front>-backlog.md` (`assets/backlog-template.md`), preserving keys, `##` headings, and `## Ownership`. Keep `status: draft` until matrices link, `gate plan` passes, and user approves (`approved`, never `ready`).

## Pressure traps

| Excuse | Binding response |
|---|---|
| Split into parallel agents now; skip analysis and asking | Analyze dependencies first, isolate shared files into waves or `PLAN.md`, then ask after presenting the map. |
| Share a router or schema across fronts | Forbidden. Put shared foundations in Wave 1 or central wiring in a later wave with one owner. |
| Ship `PLAN.md` ready; QA writes `MATRIX.md` later; skip `gate plan` | Matrices and `gate plan` are never waivable. Draft `PLAN.md`, run `designing-test-matrices`, and pass `gate plan` first. |
| Drop `Interfaces`, write `TBD`, let workers commit | Workers never commit. Keep `### T-<front>-NN`, `Interfaces`, checkable steps, and `## Review focus`. |

## Red flags

- Artifacts saved in `specs/` or marked `approved`/`ready` without `MATRIX.md`.
- Overlapping paths/globs in `## Ownership`.
- Worker `git commit` steps or nested worker worktrees.
- `"TBD"`, `"handle edge cases"`, or missing `Interfaces` / `Review focus`.

## Handoff

REQUIRED SUB-SKILL: `designing-test-matrices` (before `gate plan`), then `executing-plans` after user review.
REQUIRED BACKGROUND: `using-hephaestus`
