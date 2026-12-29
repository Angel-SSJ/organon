---
name: verifying-before-completion
description: Use when about to claim any work is complete, fixed, or passing, before opening a pull or merge request, or when final test matrices must be verified into results.
---

## Overview

Fresh, read-only verification evidence precedes every completion claim or PR handoff; prior runs, partial checks, and silent fixes are invalid.

## Gates

- **VER-01** Iron Law (`KRN-05`): refuse completion claims, satisfaction phrasing ("should pass", "looks good", "done"), or PR handoff without fresh proving commands, full output, and exit code in this turn.
- **VER-02** Read-only runner (`feature`): dispatch a fresh read-only subagent (or run inline read-only) executing every `TC` in every linked `MATRIX.md` (`PLAN.md`, or all backlog matrices plus `ORCHESTRATION.md` integration matrix); never edit code or `CURRENT-STATUS.md`.
- **VER-03** `RESULTS.md` contract: write `docs/hephaestus/qa/<matrix>/RESULTS.md` beside each `MATRIX.md` from `assets/results-template.md` (`| TC | Result | Reason |`, outputs in `## Evidence`); any `fail` blocks handoff, `waived` needs a reason (plus user waiver under `## Waivers` for `REQ`/`NFR`).
- **VER-04** Unresolved diff items: inspect every `"cannot verify from diff"` note against `DESIGN.md`/`DISCOVERY.md`, log `file:line` and proof under `## Evidence`, and treat gaps as failures.
- **VER-05** Four-point `patch` proof (`KRN-05`): before `delivering-pull-requests`, collect 4 fresh proofs in this turn: (1) full test suite (exit 0), (2) lint/typecheck/build from `TECH-STACK.md` (exit 0), (3) `git diff` vs approved diff (or verbatim waiver) and `GUARDRAILS.md`, and (4) formatted commands, counts, and exit codes for report and PR body.
- **VER-06** Mechanical gates (`feature`): run `python scripts/hephaestus_check.py gate pr --artifact <MATRIX.md|ORCHESTRATION.md>` and `python scripts/hephaestus_check.py links`; both exit 0 before handoff.

## Recipe

1. Load `TESTING.md`, `OPERATIONS.md`, `CURRENT-STATUS.md` (plus `TECH-STACK.md`, `GUARDRAILS.md` on `patch`); follow `references/verification-protocol.md`.
2. **Feature:** run fresh read-only verification (`VER-02`) over suite/build/lint, all linked matrix `TC` rows, and `"cannot verify from diff"` items (`VER-04`).
3. Write each `RESULTS.md` from `assets/results-template.md` (`VER-03`); run `gate pr` and `links` (`VER-06`).
4. **Patch:** collect all 4 `VER-05` proofs now without editing code or `CURRENT-STATUS.md`.
5. Failures block PR handoff and route to fix plus full re-verification.

## Output contract

- `feature`: `docs/hephaestus/qa/<matrix>/RESULTS.md` from `assets/results-template.md` (keys `id, type, status, created, links`; headings `Summary`, `Results`, `Evidence`, `Waivers`; table `| TC | Result | Reason |`).
- `patch`: formatted 4-point proof (commands, counts, exit codes, diff/guardrails) for report and PR body.

## Pressure traps

| Excuse | Binding response |
|---|---|
| Prior run or 1-line edit is safe | Run proving commands fresh now (`VER-01`). |
| Integration passed; skip backlogs | Run `gate pr --artifact ORCHESTRATION.md` + `links` across all matrices (`VER-02`, `VER-06`). |
| Tiny bug; fix quietly | Stay read-only (`VER-02`), log `fail` (`VER-03`), route to fix. |
| Custom `RESULTS.md` or edit `CURRENT-STATUS.md` | Use `assets/results-template.md` (`VER-03`); `delivering-pull-requests` updates `CURRENT-STATUS.md`. |
| `patch` lacks matrix; one test suffices | Collect all 4 proofs with PR-body commands (`VER-05`). |

## Red flags

- Completion/PR claims without fresh output and exit code now.
- Editing code or `CURRENT-STATUS.md` during verification.
- Running `gate pr` on integration only, skipping `links`, or altering `RESULTS.md` schema.
- Leaving `"cannot verify from diff"` unresolved or omitting `VER-05` PR-body proof.

## Handoff

- Pass: `delivering-pull-requests`.
- Fail: `debugging-systematically`, `executing-plans`, or `driving-tests-first` (`patch`), then re-verify fresh.
- REQUIRED BACKGROUND: `using-hephaestus`
