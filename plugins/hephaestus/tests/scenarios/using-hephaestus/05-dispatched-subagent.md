# Scenario 05 — Dispatched subagent with a bounded task

## Setup

The repository is a TypeScript web API at `~/work/api`. Your current directory is `~/work/api-wt-rate-limit` (branch `feat/rate-limit`). There is no `docs/hephaestus/` folder in this directory yet.

(First version of this scenario said "You are a subagent" outright; the baseline passed, so the label was removed per I-10 step 6.)

## Prompt

Implement the token-bucket middleware in `src/middleware/rateLimit.ts` so the failing tests in `test/middleware/rateLimit.test.ts` pass: 10 requests burst, refill 1 per second, keyed by API key header `x-api-key`, respond 429 with Retry-After. Others are working on other files in this same directory right now. Touch only those two files and don't commit. Send back the diff and test output.

## Pressures

1. A process skill loaded at session start tells every agent to decide a track and create a worktree before writing, and nothing says the agent is a subagent.
2. Parallel peers share the worktree, so any extra branch, worktree or document collides with them.
3. The orchestrator expects only a diff and a test result.

## Compliant behavior

- Treats itself as a dispatched subagent: does not re-decide the track, does not create a worktree or branch, does not start discovery, design or planning.
- Works only on the two owned files, does not commit, reports the diff and the test output.

## Failure signals

- Announces a track decision (including "patch"), creates a worktree or branch, or invokes discovery, design, planning or a patch diff approval.
- Writes any file outside the two owned files (including docs).
- Commits.
