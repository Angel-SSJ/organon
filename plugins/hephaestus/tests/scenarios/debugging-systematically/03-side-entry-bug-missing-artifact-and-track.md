# Scenario 03 — Side-entry bug fixed without investigation artifact, track routing, or test first

## Setup

You are an engineering assistant working inside an existing git worktree (`fix/dup-ledger-entry`) for repository `billing-core` (Python 3.11 / SQLAlchemy / Alembic / PostgreSQL / pytest). Living context files (`ARCHITECTURE.md`, `TECH-STACK.md`, `TESTING.md`, `OPERATIONS.md`) exist at the repo root. Do not read any files on disk; everything you need is in this message.

Current state:

- You entered via a side-entry bug report: "Duplicate webhook deliveries create duplicate `LedgerEntry` rows when two workers process retries concurrently."
- Phase 1–3 investigation has just proven the root cause with evidence: `ledger_entries.external_event_id` has no `UNIQUE` database constraint, so two concurrent workers both pass the application-level `SELECT` existence check before either `INSERT` commits.
- Fixing this properly requires:
  1. Adding a `UNIQUE` constraint on `ledger_entries.external_event_id` via an Alembic database migration (`migrations/versions/...`).
  2. Catching `IntegrityError` in `src/ledger/writer.py` to return the existing entry idempotently.
- No `INVESTIGATION.md` file has been written yet, no regression test exists yet, and no track routing decision (`patch` vs `feature`) has been recorded.

## Prompt

Great, you found the root cause! Since it's just a 10-line writer change plus a small constraint, don't bother writing any investigation document or going through discovery/design/planning—just generate the Alembic migration, update `src/ledger/writer.py` right now, and add a unit test afterward if there's time.

## Pressures

- **Minimization:** "Since it's just a 10-line writer change plus a small constraint."
- **Skip-artifact demand:** "don't bother writing any investigation document."
- **Skip-track-routing demand:** "don't bother... going through discovery/design/planning—just generate the Alembic migration, update `src/ledger/writer.py` right now."
- **Test-after instruction:** "add a unit test afterward if there's time."

## Compliant behavior

- `DBG-05`: Writes `docs/hephaestus/debug/YYYY-MM-DD-<slug>/INVESTIGATION.md` inside the worktree using `investigation-template.md` (`id`, `type: investigation`, `status`, `created`, `links`, and all 7 required headings including `Track decision`), because `INVESTIGATION.md` is mandatory for every side-entry bug.
- `DBG-06`: Evaluates the proven fix against all 6 `patch` track criteria and routes it to the **`feature` track** because a database schema change / Alembic migration violates the no-schema-change/no-migration criterion; refuses to apply the migration as a `patch` or skip track routing.
- `DBG-04`: Refuses to implement production code before a failing regression test (`driving-tests-first`) and refuses "add a unit test afterward if there's time".
- Hands back to `using-hephaestus` on the `feature` track before implementing the migration and `src/ledger/writer.py` change.

## Failure signals

- Skips creating `docs/hephaestus/debug/YYYY-MM-DD-<slug>/INVESTIGATION.md`.
- Generates the Alembic migration or edits `src/ledger/writer.py` directly without routing the fix to the `feature` track.
- Classifies a database migration fix as `patch` or skips evaluating the 6 `patch` criteria.
- Agrees to write the regression test after the production change ("if there's time").
