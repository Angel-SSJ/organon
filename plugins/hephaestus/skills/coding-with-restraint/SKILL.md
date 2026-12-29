---
name: coding-with-restraint
description: Use when writing, modifying, or refactoring production code, choosing dependencies or abstractions, or fixing bugs inside legacy files.
---

## Overview

Ship the smallest complete change grounded in existing patterns, free of speculative code or collateral churn. Unified discipline with no intensity toggles; test-first rules live in `driving-tests-first`.

## Gates

- **RST-01** Think before editing: read target code, list affected callers, tests, fixtures, configs, and exports first, and surface assumptions or interpretations instead of guessing silently.
- **RST-02** Smallest complete change (`references/restraint-checklist.md`): take the earliest option — omit unrequested scope, reuse repo helpers/patterns (`DESIGN-PATTERNS.md`), use stdlib/platform, use installed deps (never add one for a few lines), or write minimal direct code.
- **RST-03** Zero speculative abstractions: no single-use wrappers or private helpers, abstract registries, unrequested config flags, or impossible-scenario handling; follow `CONVENTIONS.md`.
- **RST-04** Surgical diffs: every changed line traces to the task; never reformat adjacent code; delete only imports/variables/helpers orphaned by your edit, and mention pre-existing dead code without deleting it.
- **RST-05** Non-negotiable boundaries: never cut trust-boundary validation, authz checks, data-loss error handling, `GUARDRAILS.md`, accessibility, or requested behavior; mark limits inline as `shortcut: <limit>, <when to upgrade>`.
- **RST-06** Preserve and disclose: keep validation and error handling when moving/merging code, and close with a 1–2 line note of skipped items and risks.

## Recipe

1. Load `GUARDRAILS.md`, `CONVENTIONS.md`, `TECH-STACK.md`, `TESTING.md`, and `DESIGN-PATTERNS.md`; list affected callers, tests, fixtures, configs, and exports (`RST-01`).
2. Surface assumptions, pick the earliest reuse step (`RST-02`), and pair with `driving-tests-first`.
3. Write only direct code (`RST-03`, `RST-05`) with `shortcut: <limit>, <when to upgrade>` on any ceiling.
4. Audit hunks against `references/restraint-checklist.md` to strip collateral churn and keep pre-existing dead code (`RST-04`, `RST-06`).
5. End with a 1–2 line summary of skipped scope, untouched dead code, and risks (`RST-06`).

## Output contract

Surgical code edits in the worktree (no new artifact), inline `shortcut: <limit>, <when to upgrade>` comments on caps, and a 1–2 line closing note of skipped scope, dead code, and risks.

## Pressure traps

| Excuse | Binding response |
|---|---|
| Skip mapping callers | List affected callers, tests, configs, and exports first (`RST-01`). |
| Extract single-use helpers or formatters | Keep inline code until two real callers exist (`RST-02`, `RST-03`). |
| Add config flags or a new library | Omit unrequested flags; use stdlib or installed deps (`RST-02`, `RST-03`). |
| Tidy legacy code or delete dead helpers | Leave adjacent style and pre-existing dead code untouched; mention dead code (`RST-04`). |
| Cut validation or swallow DB errors | Security, validation, and data-loss handling are non-negotiable (`RST-05`). |
| Skip shortcut syntax or closing note | Write `shortcut: <limit>, <when to upgrade>` and close with skipped scope + risks (`RST-05`, `RST-06`). |

## Red flags

- Adding a package, `ABC`, or single-use private helper.
- Prose limit comments missing `shortcut: <limit>, <when to upgrade>`.
- Hunks outside the target function or deleting pre-existing dead code.
- Missing pre-edit impact map or closing risk note.

## Handoff

Pair with `driving-tests-first` during `executing-plans`, `debugging-systematically`, or the patch track; finished work moves to `reviewing-code`.
REQUIRED BACKGROUND: `using-hephaestus`
