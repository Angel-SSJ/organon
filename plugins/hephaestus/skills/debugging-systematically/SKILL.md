---
name: debugging-systematically
description: Use when encountering any bug, test failure, build error, unexpected behavior, or performance regression, before proposing or attempting any fix.
---

## Overview

Proven root cause precedes every fix. Symptom patches, bundled guesses, or pushing past three failed repairs compound defects.

## Gates

- **DBG-01** Iron Law (`KRN-07`): never propose, code, or ship fixes before Phase 1 evidence completes; guards and sleeps fail.
- **DBG-02** Single hypothesis: after Phase 2 comparison, state one falsifiable theory and probe one variable; never bundle guesses.
- **DBG-03** 3-fix stop: after 3 failed fixes, stop and refuse fix #4; write `INVESTIGATION.md` and ask the user about architecture before designing or coding.
- **DBG-04** Regression test first: once proven, write a failing test (`driving-tests-first`), apply one minimal fix (`coding-with-restraint`), verify the full suite.
- **DBG-05** Investigation artifact: write `docs/hephaestus/debug/YYYY-MM-DD-<slug>/INVESTIGATION.md` in the worktree for side-entry bugs, and in `executing-plans` after >= 2 hypotheses or a 3-fix stop.
- **DBG-06** Track routing: check side-entry fixes against all 6 `patch` criteria (one-message diff, no public interface, no schema/migration, no dependency, no config key, no protected area); route `patch` if all hold, else `feature`.

## Recipe

1. **Phase 1 — Root cause:** load `ARCHITECTURE`, `TECH-STACK`, `TESTING`, `OPERATIONS`; read full errors; reproduce reliably; check recent commits; instrument boundaries and trace values backward (`references/debugging-techniques.md`). Propose no fixes yet.
2. **Phase 2 — Pattern analysis:** read complete similar working code; list every difference and dependency.
3. **Phase 3 — Hypothesis:** state one theory ("X causes Y because Z"), test one variable minimally; revert if falsified, form a new theory, count failed fixes.
4. **Phase 4 — Artifact, track, and fix:**
   - After 3 failures: stop, write `INVESTIGATION.md`, discuss architecture with the user (`DBG-03`).
   - Otherwise write `INVESTIGATION.md` (`DBG-05`), route side-entry bugs (`DBG-06`), and run regression test + minimal fix (`DBG-04`) or return to `using-hephaestus` on `feature` before coding.

## Output contract

Write `docs/hephaestus/debug/YYYY-MM-DD-<slug>/INVESTIGATION.md` from `assets/investigation-template.md`, keeping keys (`id`, `type: investigation`, `status: draft|in-progress|done|superseded`, `created`, `links`) and 7 `##` headings (`Symptom`, `Reproduction`, `Evidence`, `Hypotheses`, `Root cause`, `Fix and verification`, `Track decision`). Single-hypothesis in-plan failures log in the execution ledger.

## Pressure traps

| Excuse | Binding response |
|---|---|
| Outage now; guard or sleep, investigate later | Complete Phase 1 first (`DBG-01`); poll conditions, never sleep. |
| Three fixes failed; one flag fixes it | Stop at 3 (`DBG-03`), log `INVESTIGATION.md`, escalate architecture before designing code. |
| Small migration/fix; skip docs, routing, test-first | Write `INVESTIGATION.md` (`DBG-05`), check 6 patch criteria (`DBG-06`), route migrations to `feature` via `using-hephaestus`, test first (`DBG-04`). |
| List fixes before checking working code | Finish Phases 1–2 before stating one hypothesis (`DBG-02`). |

## Red flags

- Proposing guards, sleeps, rollbacks, or fixes before Phase 1–2 evidence.
- Designing fix #4 or refactoring unilaterally after 3 failures.
- Writing investigations outside `docs/hephaestus/debug/YYYY-MM-DD-<slug>/INVESTIGATION.md`.
- Coding a migration or multi-file fix without `feature` routing or test first.

## Handoff

- REQUIRED SUB-SKILL: `driving-tests-first`
- REQUIRED SUB-SKILL: `coding-with-restraint`
- Side-entry bugs: return to `using-hephaestus` on `patch` or `feature` before coding `feature` work.
- In-plan bugs: return to `executing-plans`.
- REQUIRED BACKGROUND: `using-hephaestus`
