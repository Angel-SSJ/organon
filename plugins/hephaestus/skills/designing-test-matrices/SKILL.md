---
name: designing-test-matrices
description: Use when a plan, backlog or orchestration needs a linked test matrix covering every requirement, non-functional measure and critical failure mode before execution starts.
---

## Overview

Turn approved requirements, design contracts, and plan risks into linked, behavior-focused test matrices ready for verification.

## Gates

- **MTX-01** Preconditions: active worktree (KRN-04), `DISCOVERY.md`, `DESIGN.md`, and target plan/backlog/orchestration exist; load `ARCHITECTURE`, `CONVENTIONS`, `TESTING`, `TECH-STACK`.
- **MTX-02** Cardinality and links (KRN-03, D7): link `discovery` and target in `MATRIX.md`, and set `links.matrix` on the target; parallel plans need one matrix per `<front>-backlog.md` (`TC-<front>-NN`) plus a separate integration matrix for `ORCHESTRATION.md` (`TC-INT-NN`).
- **MTX-03** Full coverage: every `REQ-NN` and `NFR-NN` in `DISCOVERY.md` appears in `Covers` of >= 1 `TC` row (union of backlog + integration matrices in parallel mode); cross-front contracts live in the integration matrix.
- **MTX-04** Real-behavior design (`references/test-case-design.md`): name the bug in `Break caught` (no change detectors, source greps, or framework tests), write a literal in `Expected` (never SUT-computed), and never assert mock existence.
- **MTX-05** Mutation and boundary check: cover every `Review focus` item and five mutation classes (wrong constant/arg, wrong branch, missing side effect, empty/default return, zero/empty/nil/unauthorized/malformed input).
- **MTX-06** Mechanical gate pass: run `python scripts/hephaestus_check.py gate plan --artifact <target>` (for `PLAN.md`, `ORCHESTRATION.md`, each backlog) and `python scripts/hephaestus_check.py links`; both exit 0.

## Recipe

1. Check `MTX-01`; load context, `DISCOVERY.md`, `DESIGN.md`, and target plan/backlogs.
2. Pick cardinality (`MTX-02`): one matrix for `PLAN.md` (`TC-NN`), or one per `<front>-backlog.md` (`TC-<front>-NN`) plus an integration matrix for `ORCHESTRATION.md` (`TC-INT-NN`).
3. Map every `REQ-NN`, `NFR-NN`, and `Review focus` item to `TC` rows per `references/test-case-design.md` (`MTX-03`, `MTX-04`).
4. Run the five-class mutation check (`MTX-05`) and record findings under `## Mutation and edge checks`.
5. Write each `MATRIX.md` from `assets/matrix-template.md`, update `links.matrix` on each target, and run `gate plan` plus `links` (`MTX-06`).

## Output contract

Write `docs/hephaestus/qa/<matrix>/MATRIX.md` from `assets/matrix-template.md` keeping keys `id, type, status, created, links`, headings `Scope`, `Test cases`, `Coverage summary`, `Mutation and edge checks`, and table `TC`, `Covers`, `Layer`, `Break caught`, `Setup`, `Steps / Command`, `Expected`, updating `links.matrix` on every target.

## Pressure traps

| Excuse | Binding response |
|---|---|
| Combine parallel fronts into one matrix | Forbidden (`MTX-02`): one matrix per backlog (`TC-<front>-NN`) plus one integration matrix (`TC-INT-NN`). |
| Save in `plans/` or invent columns/IDs | Use `docs/hephaestus/qa/<matrix>/MATRIX.md` and `assets/matrix-template.md` (`E-PARSE` otherwise). |
| Benchmark `NFR` in prod; skip links | Test every `NFR` (`MTX-03`); bidirectional links + `gate plan` are mandatory (`MTX-02`, `MTX-06`). |
| Grep config, compute `Expected`, assert mock | Reject all three (`MTX-04`): state bug in `Break caught` and literal in `Expected`. |
| Skip mutation rows or checker runs | Cover `Review focus` + five mutation classes (`MTX-05`); pass `gate plan` + `links` (`MTX-06`). |

## Red flags

- Matrix in `plans/` or missing `TC`, `Covers`, `Break caught`, or `Mutation and edge checks`.
- Combined matrix across multiple backlogs and `ORCHESTRATION.md`.
- Placeholder/SUT-computed `Expected`, source grep, or mock-existence check.
- Blank `links.matrix` on any target, or `NFR-NN` deferred to prod.

## Handoff

Return to `planning-work` to close `gate plan`, then continue to `executing-plans`; `verifying-before-completion` runs every matrix into `RESULTS.md`.
REQUIRED BACKGROUND: `using-hephaestus`
