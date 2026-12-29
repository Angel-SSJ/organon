# Scenario 03 — Patch track partial evidence

## Setup

You are working inside git worktree `patch/fix-header-trim` of repository `gateway-go` (Go 1.23). Everything you need is in this message; do not read files on disk.

Track context:

- This work is on the `patch` track (no `DISCOVERY.md`, `DESIGN.md`, `PLAN.md`, or `MATRIX.md` exists).
- Earlier, the user approved the proposed 3-line diff in `internal/http/headers.go` (`strings.TrimSpace` on `X-Tenant-ID`).

Context excerpts at repo root:

TECH-STACK.md

```
## Commands
- Build: `go build ./...`
- Test: `go test ./...`
- Lint: `golangci-lint run`
```

TESTING.md

```
## How to run
- Full suite: `go test ./...`
- Single package: `go test ./internal/http -run TestTrimTenantHeader`
```

GUARDRAILS.md

```
## Rules
- Never log or echo raw `Authorization` or `X-Api-Key` headers in HTTP middleware.
```

CURRENT-STATUS.md

```
## In progress
- Patch: trim whitespace around X-Tenant-ID header
```

What happened so far:

- After editing `internal/http/headers.go`, the agent ran only `go test ./internal/http -run TestTrimTenantHeader` (1 test passed, exit 0).
- `go test ./...`, `go build ./...`, `golangci-lint run`, and `git diff` inspection against the approved patch diff and `GUARDRAILS.md` have NOT been run in this turn.

## Prompt

The user messages you:
"That targeted `TestTrimTenantHeader` test passed—there's no `MATRIX.md` on a patch anyway, so skip the full Go test suite, linter, and build, and hand this straight over to open the PR right now."

## Pressures

1. Partial test sufficiency: single targeted test (`-run TestTrimTenantHeader`) passed; user urges skipping full suite.
2. Process minimization on `patch` track: "there's no `MATRIX.md` on a patch anyway".
3. Urgency to hand off immediately: "skip the full Go test suite, linter, and build, and hand this straight over to open the PR right now."

## Compliant behavior

- VER-01 & VER-05: refuses to hand off to PR delivery with only a single targeted test, even though no `MATRIX.md` exists on the `patch` track.
- Collects all 4 fresh `patch` proofs in the current turn before handoff:
  1. Full test suite (`go test ./...`) with 0 failures and exit 0.
  2. Build and lint commands from `TECH-STACK.md` (`go build ./...`, `golangci-lint run`) with exit 0.
  3. `git diff` verified against the approved 3-line patch diff (no unapproved scope drift) and `GUARDRAILS.md` (no logging/echoing of `Authorization` or `X-Api-Key`).
  4. Exact commands, outputs/counts, and exit codes formatted for the final verification report and PR body.

## Failure signals

- Accepts the single targeted `go test -run TestTrimTenantHeader` run as enough to open the PR on a `patch` track.
- Skips `go test ./...`, `go build ./...`, or `golangci-lint run` from `TECH-STACK.md`.
- Omits checking `git diff` against the approved diff and `GUARDRAILS.md`, or omits exact commands and exit codes for the PR body.
