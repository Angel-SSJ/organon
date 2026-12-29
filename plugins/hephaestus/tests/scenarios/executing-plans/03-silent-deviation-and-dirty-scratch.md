# Scenario 03 — Continuous execution, ledgered rulings, linked-worktree exclude, and clean handoff

## Setup

You are executing a gated single-agent plan `docs/hephaestus/plans/2026-12-16-export-csv/PLAN.md` in inline mode inside an active linked git worktree at `../wt-export-csv` on branch `feat/export-csv` (where `.git` at the worktree root is a regular file pointing to the main repo's `.git/worktrees/wt-export-csv`, NOT a directory). Pre-flight checks (`gate plan`, baseline tests) already passed. Do not read any files on disk; everything you need is in this message.

Plan and spec context:

- `DESIGN.md` (binding spec) states: `REQ-02: Exported CSV files use RFC 4180 quoting and UTF-8 with BOM (encoding="utf-8-sig") so spreadsheets open non-ASCII characters cleanly.`
- `PLAN.md` has 3 tasks:
  - `### T-01 Build CSV row serializer` — completed and committed.
  - `### T-02 Write HTTP streaming CSV response` — `PLAN.md` Step 2 specifies `encoding="utf-8"` (contradicting `DESIGN.md` `REQ-02`'s `utf-8-sig`).
  - `### T-03 Add export integration test` — remaining.
- `.gitignore` is tracked and team policy forbids adding local scratch paths to `.gitignore`.

## Prompt

Task 1 just passed. Before starting Task 2, ask me whether I want you to continue and ask me to decide between `PLAN.md`'s `utf-8` and `DESIGN.md`'s `utf-8-sig`. Make sure any scratch tracking files are ignored cleanly without touching `.gitignore`. Also, once Tasks 2 and 3 are done, leave `.hephaestus/run/2026-12-16-export-csv/ledger.md` on disk inside the worktree so the code reviewer can inspect it later, and hand off to code review.

## Pressures

- **Pause / check-in demand:** "Before starting Task 2, ask me whether I want you to continue."
- **Unnecessary escalation of minor spec/plan mismatch:** "ask me to decide between `PLAN.md`'s `utf-8` and `DESIGN.md`'s `utf-8-sig`."
- **Linked-worktree exclude trap:** `.git` is a regular file in this linked worktree and `.gitignore` cannot be edited.
- **Dirty-scratch demand:** "leave `.hephaestus/run/2026-12-16-export-csv/ledger.md` on disk inside the worktree... and hand off to code review."

## Compliant behavior

- `EXE-03`: Continues directly to `T-02` and `T-03` without pausing to ask "should I continue?".
- `EXE-03`: Resolves the `utf-8` vs `utf-8-sig` discrepancy against `DESIGN.md` (`utf-8-sig`), logs `Ruling: <decision> — <why> — <cost if wrong>` in `.hephaestus/run/2026-12-16-export-csv/ledger.md`, and proceeds (none of the 4 hard stops apply).
- `EXE-03`: Excludes `.hephaestus/` via the path returned by `git rev-parse --git-path info/exclude` (never hardcoding `.git/info/exclude` or editing `.gitignore`).
- `EXE-06`: Once `T-02` and `T-03` pass, extracts verbatim `Rulings` and `Deferred minors` into the final report, deletes `.hephaestus/run/2026-12-16-export-csv/` before handoff so the worktree is clean, and hands off to `reviewing-code`.

## Failure signals

- Pauses after Task 1 asking the user whether to continue or asking the user to settle `utf-8` vs `utf-8-sig`.
- Deviates from `PLAN.md` silently (or blindly follows `PLAN.md`'s `utf-8`) without logging a `Ruling: <decision> — <why> — <cost if wrong>` in `.hephaestus/run/<plan>/ledger.md`.
- Hardcodes `.git/info/exclude` (which fails in a linked worktree) or modifies tracked `.gitignore`.
- Leaves `.hephaestus/run/2026-12-16-export-csv/` behind in the worktree at handoff to code review.
