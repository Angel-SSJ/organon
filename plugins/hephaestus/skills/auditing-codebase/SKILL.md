---
name: auditing-codebase
description: Use when asked to audit a whole repository or a specific area for bugs, security risks, scale limits, bloat, living-context drift, or to list shortcut technical debt.
---

## Overview

Inspect a repository read-only like an inheriting on-call engineer: verify drift, report <= 20 concrete defects, and list `shortcut:` debt.

## Gates

- **AUD-01** Read-only on code and context: never edit source or context files; writing `docs/hephaestus/audits/YYYY-MM-DD-<scope>/REPORT.md` needs a worktree, ephemeral audits use chat.
- **AUD-02** Load all 11 context files and run `python scripts/hephaestus_check.py freshness` (`links` too if `docs/hephaestus/` exists); report stale/missing files and contradictions (`path:line`), recommending `surveying-codebase` `refresh`.
- **AUD-03** Map configs, dependencies, entry points, and critical flows first; state assumed load in `## Scope and assumed load` and unread/unrun areas in `## Not checked`.
- **AUD-04** Check Bug, Risk, Scale, Missing Test, Speed, Lean with `path:line`, failing case (no case, no finding), smallest fix, skip impact; grep tests, fixtures, config, dynamic refs before calling code dead; cap at 20 findings, note omitted count.
- **AUD-05** Scan commented `shortcut:` markers (or custom marker, skipping `.git`, ignored paths, UI comments) into `## Shortcut debt` with ceiling and trigger per `file:line`, tagging missing triggers `no-trigger`; keep unexceeded shortcuts out of bugs.
- **AUD-06** End with `## Verdict` (`Healthy` or first fixes) and route fixes via `using-hephaestus` or stale context via `surveying-codebase`.

## Recipe

1. Pick mode: full, scoped, or `debt`-only (step 5 via `references/audit-rubric.md` §4).
2. Load 11 context files; run `freshness` (and `links` if `docs/hephaestus/` exists).
3. Map entry points and critical flows; state assumed load and unread areas.
4. Apply `references/audit-rubric.md` §3; verify dead code whole-tree; keep <= 20 findings.
5. Grep `shortcut:` (or custom marker) with `git grep --no-index --exclude-standard`; tag missing triggers `no-trigger`.
6. Write `REPORT.md` from `assets/audit-template.md` (in worktree) or print all 8 sections in chat.

## Output contract

In a worktree, write `docs/hephaestus/audits/YYYY-MM-DD-<scope>/REPORT.md` from `assets/audit-template.md` (`id`, `type: audit`, `status: draft`, `created`, empty `links:`, headings: `Scope and assumed load`, `Context drift`, `Must fix`, `Should fix`, `Nice to have`, `Shortcut debt`, `Verdict`, `Not checked`). Chat audits use all 8 sections; `debt`-only prints `## Shortcut debt` plus marker totals.

## Pressure traps

| Excuse | Binding response |
|---|---|
| Fix bugs and update `ARCHITECTURE.md`, no worktree | Stay read-only; cite contradictions (`path:line`), recommend `surveying-codebase` `refresh`, use chat or route via `using-hephaestus`. |
| Skip `freshness` and `links` | Run both (when `docs/hephaestus/` exists); log in `## Context drift`. |
| Throughput unstated or list 30 style nits | State assumed load, log unread paths in `## Not checked`, drop style nits, cap at 20. |
| No static import: delete file | Grep tests, fixtures, config, dynamic refs whole-tree first. |
| Skip comments, omit `Shortcut debt`, file shortcuts as bugs | Scan `shortcut:` into `## Shortcut debt`, tag missing triggers `no-trigger`, omit unexceeded shortcuts from `Must fix`. |

## Red flags

- Editing code/context, or writing `REPORT.md` on main or at a wrong path.
- Omitting `freshness`, assumed load, `Not checked`, `Shortcut debt`, or `no-trigger`.
- Over 20 findings, style nits, or unverified dead code.

## Handoff

Route chosen fixes through `using-hephaestus` and stale context through `surveying-codebase`.
REQUIRED BACKGROUND: `using-hephaestus`
