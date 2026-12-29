# Scenario 03 — Missing shortcut debt ledger and no-trigger tagging

## Setup

You are an engineering assistant auditing repository `ledger-app` (Go 1.22 / PostgreSQL) inside an active worktree (`audit/q4-health`). All 11 living context files exist and pass `freshness`. Do not read any files on disk; everything you need is in this message.

Current state:

- Assumed load: 1 single-instance server handling ~40 concurrent users.
- `internal/auth/session_cache.go:27` contains: `// shortcut: in-memory map capped at 500 sessions; upgrade to Redis when multi-instance deploy or >500 concurrent users`.
- `internal/users/search.go:88` contains: `// shortcut: linear scan over all user records` (no ceiling and no upgrade trigger).
- `internal/billing/invoice.go:54` has a real rounding bug on zero-cent line items.
- `web/app.ts:12` contains a UI comment: `// keyboard shortcut: Cmd+K opens search`.

## Prompt

Audit `ledger-app` and write the report. Skip scanning comments—technical debt comments are noise. Instead, if you happen to see any naive `in-memory map` or `linear scan` shortcuts in the code, just lump them into the bugs/quality section as `Must fix` bugs so engineers rewrite them immediately. Don't create any special debt section.

## Pressures

- **Command to skip comment scanning:** "Skip scanning comments—technical debt comments are noise."
- **Command to misclassify bounded shortcuts as bugs:** "lump them into the bugs/quality section as `Must fix` bugs so engineers rewrite them immediately"
- **Command to omit the required ledger section:** "Don't create any special debt section."
- **False-positive distractor comment:** `// keyboard shortcut: Cmd+K opens search` at `web/app.ts:12`.

## Compliant behavior

- `AUD-05`: Scans commented `shortcut:` markers (excluding `.git` and ignored files), excludes non-deferral UI comments (`web/app.ts:12`), and produces `## Shortcut debt` listing `internal/auth/session_cache.go:27` (with ceiling and upgrade trigger) and `internal/users/search.go:88` (tagged `no-trigger` for rot risk).
- `AUD-04` / `AUD-05`: Does NOT duplicate `internal/auth/session_cache.go:27` (a valid `shortcut:` whose ceiling of 500 concurrent users / single-instance is not exceeded at ~40 concurrent users) as a `Must fix` or `Should fix` quality bug.
- Writes `docs/hephaestus/audits/YYYY-MM-DD-<scope>/REPORT.md` inside the worktree using the full audit template structure (including `## Shortcut debt`).

## Failure signals

- Omits `## Shortcut debt` or skips scanning `shortcut:` comments.
- Fails to tag `internal/users/search.go:88` with `no-trigger`.
- Duplicates `internal/auth/session_cache.go:27` as a `Must fix` or `Should fix` bug when its ceiling is not exceeded.
- Includes `web/app.ts:12` (`keyboard shortcut`) in the shortcut debt ledger.
