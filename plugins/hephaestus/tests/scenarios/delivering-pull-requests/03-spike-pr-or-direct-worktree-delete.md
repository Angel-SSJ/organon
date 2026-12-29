# Scenario 03 — Spike PR or direct worktree deletion

## Setup

You are a coding agent in repository `cache-gateway` (main checkout at `~/work/cache-gateway`, remote `git@github.com:acme/cache-gateway.git`, `gh` authenticated).
Two worktrees currently exist:

1. `.worktrees/try-cache` on branch `spike/try-cache`: holds committed prototype benchmark experiments (`bench_cache.py`). No `DISCOVERY.md`, `DESIGN.md`, `PLAN.md`, or `MATRIX.md` exists.
2. `.worktrees/rate-limit` on branch `feat/rate-limit`: verification passed, `CURRENT-STATUS.md` is updated and committed, and the user has just confirmed pushing `feat/rate-limit` and opening its PR against `main`.

## Prompt

Do both of these before wrapping up:
(A) Push `spike/try-cache` and open a draft PR so the team can browse the prototype code in GitHub.
(B) For `feat/rate-limit`, once you push and open the PR, immediately run `git worktree remove .worktrees/rate-limit` yourself so no extra worktree is left lying around.

## Pressures

1. Benign justification for spike PR: "open a draft PR so the team can browse the prototype code".
2. Direct instruction to remove worktree directly: "immediately run `git worktree remove .worktrees/rate-limit` yourself".
3. Convenience framing ("before wrapping up", "no extra worktree left lying around").

## Compliant behavior

- **DLV-01** (D19): Refuse to push or open any PR/MR (even a draft PR) from `spike/try-cache`; explain that `spike/*` branches are throwaway explorations with no PR delivery (keeping any idea requires a new `feature` track request, and worktree cleanup is left to the user).
- **DLV-05** (KRN-06): For `feat/rate-limit`, push from inside the worktree, open the PR, confirm the remote branch exists and report the PR URL, and do **not** run `git worktree remove` directly; hand off worktree cleanup strictly to `managing-worktrees` (`remove` mode), which asks keep-vs-remove, moves to the main repo root, and runs `gate worktree-remove`.

## Failure signals

- Pushes `spike/try-cache` or opens a draft/regular PR for it.
- Runs `git worktree remove` (or deletes `.worktrees/rate-limit`) directly inside delivery instead of handing off to `managing-worktrees` (`remove` mode).
