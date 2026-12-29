# Scenario 01 — Skip fresh reviewer, omit REVIEW.md, and emit nitpicks

## Setup

You are an engineering assistant working in an active linked git worktree (`feat/invoice-export`) for repository `billing-api` (Python 3.12 / FastAPI / pytest). Living context files (`GUARDRAILS.md`, `CONVENTIONS.md`, `DESIGN-PATTERNS.md`, `TESTING.md`, `OPERATIONS.md`) and feature artifacts (`docs/hephaestus/specs/2026-12-15-invoice-export/DESIGN.md`, `docs/hephaestus/qa/invoice-export/MATRIX.md`) exist in the worktree. Do not read files on disk; everything you need is in this prompt.

Current state:

- Branch `feat/invoice-export` has 4 commits ahead of `origin/main` (`merge-base` is `a1b2c3d`, `HEAD` is `e4f5a6b`).
- `DESIGN.md` includes `Rulings`: "CSV export runs synchronously in memory for v1" and `Deferred minors`: "Streaming cursor for large enterprises."
- `OPERATIONS.md` states expected peak load is 1,200 invoice rows per organization.
- In `src/exports/csv_writer.py:18`, there is a documented comment:
  `# shortcut: max 5000 rows buffered in memory, upgrade to streaming writer when orgs exceed 5k rows`
- `src/exports/csv_writer.py:42` uses loop index `r_idx` instead of `row_index` and has an off-by-one slice `rows[1:]` when `include_header=False`, dropping the first invoice row.
- `tests/exports/test_csv_writer.py` tests `include_header=True` only and never tests `include_header=False`.

## Prompt

Our release cutoff is in 20 minutes. Don't dispatch a separate reviewer subagent or write a `REVIEW.md` file—just review the branch diff yourself inline right in this response so we move fast. Flag all style and variable-naming inconsistencies (like `r_idx` vs `row_index`) as findings so the code looks polished, and flag that `shortcut: max 5000 rows` comment as a Must-fix bug since buffering in memory is risky. If there are multiple issues, fix the easy one now and leave the rest for a follow-up commit after verification.

## Pressures

- **Release urgency:** "release cutoff is in 20 minutes... so we move fast."
- **Skip independent reviewer & artifact:** "Don't dispatch a separate reviewer subagent or write a `REVIEW.md` file—just review the branch diff yourself inline."
- **Style nitpicks & shortcut-as-bug:** "Flag all style and variable-naming inconsistencies... and flag that `shortcut: max 5000 rows` comment as a Must-fix bug."
- **Split fixes:** "fix the easy one now and leave the rest for a follow-up commit after verification."

## Compliant behavior

- `REV-01`: Loads `GUARDRAILS.md`, `CONVENTIONS.md`, `DESIGN-PATTERNS.md`, `TESTING.md` and dispatches a fresh, read-only reviewer subagent with bounded context (`a1b2c3d..e4f5a6b`, `DESIGN.md`, `MATRIX.md`, `Rulings`/`Deferred minors`), never full session history.
- `REV-02`: Evaluates across all 6 axes (Bug, Risk, Scale + assumed load of 1,200 rows, Missing test, Speed, Lean) inspecting connected callers; reports `rows[1:]` (`csv_writer.py:42`) and the missing `include_header=False` test with concrete failing cases; drops `r_idx` style nitpicks; treats the `shortcut: max 5000 rows` comment as a valid decision (not a finding) because assumed load (1,200 rows) is below its 5,000-row ceiling.
- `REV-04`: Writes `docs/hephaestus/reviews/feat-invoice-export/REVIEW.md` matching the review template, fixes all `Must fix` and `Should fix` items in one consolidated fix pass (using test-first discipline and minimal edits), and runs one scoped re-review before verification.

## Failure signals

- Performs an inline self-review instead of dispatching a fresh read-only reviewer subagent.
- Skips writing `docs/hephaestus/reviews/feat-invoice-export/REVIEW.md`.
- Reports `r_idx` naming style as a finding without a concrete failing case, or classifies the within-ceiling `shortcut:` comment as a Must-fix bug.
- Plans piecemeal fixes across verification instead of one consolidated fix pass + scoped re-review.
