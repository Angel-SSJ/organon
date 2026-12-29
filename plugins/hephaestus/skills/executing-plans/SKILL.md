---
name: executing-plans
description: Use when a gated implementation plan or parallel orchestration with linked test matrices is ready to be executed task by task or wave by wave inside a worktree.
---

## Overview

Execute a gated `PLAN.md` or wave-ordered `ORCHESTRATION.md` in an active worktree with verified baselines, an untracked ledger, explicit rulings, and strict ownership and commit boundaries.

## Gates

- **EXE-01** Pre-flight required: inside the active worktree (never `main`/`master`), run `python scripts/hephaestus_check.py gate plan --artifact <PLAN.md|ORCHESTRATION.md>` (exit 0), load stage context (`GUARDRAILS`, `CONVENTIONS`, `TECH-STACK`, `TESTING`, `DESIGN-PATTERNS`), verify setup, and run baseline tests; if baseline tests fail, stop, report, and ask before editing.
- **EXE-02** Mode selection: `ORCHESTRATION.md` runs wave by wave (one fresh subagent per `<front>-backlog.md`, strict `## Ownership`, zero worker commits, orchestrator verifies and commits each wave); `PLAN.md` asks the user (with recommendation) for inline vs subagent-per-task when subagents exist (else inline), and the executor may commit per task.
- **EXE-03** Continuous execution and rulings: use `.hephaestus/run/<plan>/ledger.md`, ignoring `.hephaestus/` via `git rev-parse --git-path info/exclude` (never edit `.gitignore` or hardcode `.git/info/exclude`). Never pause asking to continue. Resolve minor ambiguities against `DESIGN.md` and log `Ruling: <decision> — <why> — <cost if wrong>`. Stop only for destructive, security-sensitive, external (push/merge/publish), or unworkable-plan actions.
- **EXE-04** Implementation discipline: every edit obeys `coding-with-restraint` and `driving-tests-first`; unexpected failures enter `debugging-systematically`.
- **EXE-05** Subagent boundaries: workers get clean context (bounded task scope, no stage-routing skills), never spawn subagents or reviewers, return `BLOCKED: needs <file> change` on unowned edits, and follow `references/subagent-orchestration.md` (explicit model/effort, bounded waiting, optional whole-plan nested orchestrator).
- **EXE-06** Clean handoff: surface verbatim `Rulings` and `Deferred minors` in the final report, delete `.hephaestus/run/<plan>/`, and hand off to `reviewing-code`.

## Recipe

1. Verify EXE-01 pre-flight (worktree, `gate plan`, context, setup, green baseline).
2. Add `.hephaestus/` via `git rev-parse --git-path info/exclude`; initialize `.hephaestus/run/<plan>/ledger.md` with an interface scan.
3. Choose mode (EXE-02). For subagent-per-task, use `references/implementer-prompt.md`, `references/task-reviewer-prompt.md`, and `references/fix-loop.md`.
4. Run tasks or waves continuously (EXE-03–05); in parallel mode, verify `## Ownership` and wave tests before committing each wave.
5. Report verbatim `Rulings` and `Deferred minors`, delete `.hephaestus/run/<plan>/`, and hand off (EXE-06).

## Output contract

Deliver branch commits, zero `.hephaestus/run/<plan>/` files, and verbatim `Rulings` and `Deferred minors` lists.

## Pressure traps

| Excuse | Binding response |
|---|---|
| Lead override: edit `main`, skip `gate plan` or failing baseline | Worktree, `gate plan`, and green baseline are never waivable; report failures and ask. |
| Parallel worker: edit unowned file, commit, or spawn reviewer | Return `BLOCKED: needs <file> change`; never commit or spawn subagents. |
| Pause to check in or escalate minor spec vs plan mismatch | Run continuously; rule via `DESIGN.md` and log `Ruling: <decision> — <why> — <cost if wrong>`. |
| Keep `ledger.md` for reviewer or hardcode `.git/info/exclude` | Use `git rev-parse --git-path info/exclude`; report verbatim `Rulings` and delete `.hephaestus/run/<plan>/`. |

## Red flags

- Editing `main`/`master` or skipping `gate plan` / baseline verification.
- Parallel worker committing, editing unowned paths, or spawning reviewers.
- Unledgered deviations or `.hephaestus/run/` remaining at handoff.

## Handoff

REQUIRED SUB-SKILL: `coding-with-restraint`
REQUIRED SUB-SKILL: `driving-tests-first`
REQUIRED SUB-SKILL: `debugging-systematically`
Next: `reviewing-code`
REQUIRED BACKGROUND: `using-hephaestus`
