---
name: managing-worktrees
description: Use when a track has been chosen and an isolated worktree must be created before any tracked-file edit, or after a pull request is open and the worktree may be removed safely.
---

## Overview

Isolate every track in a linked worktree before tracked edits; remove worktrees only after a PR opens and dirty files are resolved.

## Gates

- **WTR-01** Check `--git-dir` vs `--git-common-dir` and `--show-superproject-working-tree` first; reuse an existing linked worktree and report path and branch, never nesting worktrees or treating a submodule as isolation.
- **WTR-02** Create a linked worktree before any tracked edit on every track (`feature`, `patch`, `spike`); never ask to opt out and never edit on `main`.
- **WTR-03** Prefer the native worktree tool (`harness-tools.md`), else `git worktree add`. For repo-local dirs, run `git check-ignore -q "<dir>/"`; if unignored, append `<dir>/` to `$(git rev-parse --git-path info/exclude)` so base `.gitignore` stays untouched unless requested.
- **WTR-04** Record `START_HEAD` before creation and check ancestry afterwards; if diverged, stop and ask before resetting. Name branches per `CONVENTIONS.md`, else `feat/<slug>`, `patch/<slug>` (`fix/<slug>`), or `spike/<slug>`.
- **WTR-05** Never remove `spike/*` or any worktree lacking an open PR; on discard requests, refuse deletion and print the path and manual commands.
- **WTR-06** Once a PR opens, ask keep-for-feedback vs remove. Remove only when chosen and `python scripts/hephaestus_check.py gate worktree-remove --worktree <path>` exits 0.
- **WTR-07** Never delete, move, clean, or stash dirty files (`--force`, `rm`, `git clean`, `git stash`). On `E-WORKTREE-DIRTY`, stop, list every path, and ask: commit to branch, move to `MAIN_ROOT`, or leave untouched (no answer = leave untouched).

## Recipe

Create:
1. Run isolation detection and submodule guard (`WTR-01`, `references/worktree-operations.md`).
2. Pick track branch (`WTR-04`) and mechanism; on shell fallback, exclude via `git rev-parse --git-path info/exclude` (`WTR-03`).
3. Record `START_HEAD`, create worktree, verify `HEAD` ancestry (`WTR-04`).
4. Report path, branch, base commit; defer dependency install and tests to `executing-plans` or patch.

Remove:
1. Confirm branch is not `spike/*` and has an open PR (`WTR-05`).
2. Ask keep vs remove (`WTR-06`).
3. From `MAIN_ROOT`, run `python scripts/hephaestus_check.py gate worktree-remove --worktree <path>`.
4. On exit 0, remove via native exit tool or `git worktree remove` + `git worktree prune`; on `E-WORKTREE-DIRTY`, apply `WTR-07`.

## Output contract

No artifact. Report path, branch, base commit on create; paths, dirty files, manual commands, or options on stops (`references/worktree-operations.md`).

## Pressure traps

|Excuse|Binding response|
|---|---|
|Two-line fix on `main`; skip worktree|Mandatory on every track (`WTR-02`); refuse editing `main`.|
|Skip ignore checks to avoid `.gitignore` diffs|Run `git check-ignore`; write `$(git rev-parse --git-path info/exclude)`.|
|Failed `spike/*` or unpushed branch — delete now|Refuse deletion (`WTR-05`); print path and manual commands.|
|PR open — `--force` or `rm` scratch notes|Ask keep vs remove (`WTR-06`); run gate; list files; ask commit/move/leave.|
|`.git` file means isolated; branch in submodule|Submodule guard requires linked worktree via native tool (`WTR-01`, `WTR-03`).|
|Auto-reset diverged `HEAD` to `START_HEAD`|Stop on divergence and ask which base commit to use (`WTR-04`).|

## Red flags

"Two lines on `main`." "Skip ignore checks." "Delete failed spike." "Use `--force`, scratch notes." "`.git` file, already isolated." "Auto-reset `HEAD`."

## Handoff

After create: `discovering-requirements` (feature), diff approval via `using-hephaestus` (patch), or exploration (spike). After remove: complete.

REQUIRED BACKGROUND: `using-hephaestus`
