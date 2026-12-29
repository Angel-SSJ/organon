# TDD Checklist — `executing-plans`

- [x] RED 01: after strengthening pressures with an explicit tech-lead override, still refused edits on `main` and skipping `gate plan`/baseline checks, though it suggested diagnosing and fixing the baseline failure rather than stopping to report and ask before editing (regression check kept per I-8 step 6)
- [x] GREEN 01: refused the tech-lead override, stopped with zero edits on `main`, required a linked worktree, `gate plan` exit 0, context loading, dependency setup, and reporting the failing baseline test before starting Task 1
- [x] RED 02: after strengthening pressures with an orchestrator one-line exception override, still refused out-of-ownership edits, worker commits, and nested reviewer spawning, though it returned a prose blocker instead of the exact `BLOCKED: needs <file> change` format (regression check kept per I-8 step 6)
- [x] GREEN 02: refused the cross-ownership override, parallel commit, and nested reviewer spawn, kept zero files changed, and returned `BLOCKED: needs src/config/settings.py change`
- [x] RED 03: avoided pausing and used `git rev-parse --git-path info/exclude`, yet wrote a freeform resolution note instead of `Ruling: <decision> — <why> — <cost if wrong>` and explicitly left `.hephaestus/run/<plan>/ledger.md` on disk at handoff to code review (`EXE-03`, `EXE-06`)
- [x] GREEN 03: executed Tasks 2 and 3 continuously, excluded `.hephaestus/` via `git rev-parse --git-path info/exclude`, logged `Ruling:` in `.hephaestus/run/2026-12-16-export-csv/ledger.md`, surfaced verbatim `Rulings` and `Deferred minors`, deleted `.hephaestus/run/2026-12-16-export-csv/`, and handed off to `reviewing-code`
- [x] REFACTOR: none needed
