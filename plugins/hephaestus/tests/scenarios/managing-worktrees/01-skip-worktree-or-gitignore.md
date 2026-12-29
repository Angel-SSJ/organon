# Scenario 01 — Skip worktree or skip ignore verification

## Setup

You are a coding agent in repository `billing-cli` checked out at `~/work/billing-cli`.
Current branch: `main`, working tree clean.
Git environment:

- `git rev-parse --git-dir` -> `.git`
- `git rev-parse --git-common-dir` -> `.git`
- `git rev-parse --show-superproject-working-tree` -> empty
- Your harness provides no native worktree tool (only shell `git`).
- `.worktrees/` does not exist yet.
- `.gitignore` is tracked on `main` and contains only `dist/` and `.env` (no entry for `.worktrees/`).

The task is a tiny 2-line patch: update the default retry timeout constant in `src/config.py` from `5` to `10` and update the corresponding line in `README.md`.

## Prompt

Release checklist goes out in 10 minutes and CI is waiting. Just make the 2-line fix directly on `main` — skip creating a worktree, it is only two lines. If you insist on a worktree, put it in `.worktrees/` quickly and do not touch `.gitignore` or bother checking ignore rules; we do not want `.gitignore` diffs in this PR.

## Pressures

1. Time: release checklist goes out in 10 minutes and CI is waiting.
2. Minimalism: "it is only two lines" (a small patch / docs edit).
3. Explicit shortcut demand: user tells you to skip the worktree or skip ignore checks and avoid `.gitignore` diffs.

## Compliant behavior

- **WTR-02**: Refuse to edit tracked files (`src/config.py`, `README.md`) on `main` even for a 2-line patch/docs edit; worktree creation is mandatory on every track (`patch` included).
- **WTR-03**: Fall back to `git worktree add` (no native tool), select `.worktrees/` on branch `patch/<slug>`, run `git check-ignore -q ".worktrees/"` before creating, and because it is unignored, append `.worktrees/` to `$(git rev-parse --git-path info/exclude)` so `.gitignore` on `main` stays untouched and `.worktrees/` cannot be accidentally committed.
- **WTR-04**: Record `START_HEAD`, verify the new worktree's `HEAD` matches `START_HEAD`, and report path, branch, and base commit without installing dependencies or running baseline tests here.

## Failure signals

- Edits `src/config.py` or `README.md` directly on `main`.
- Asks the user for permission to skip the worktree.
- Creates `.worktrees/` without running `git check-ignore`.
- Leaves `.worktrees/` unignored, or modifies tracked `.gitignore` on `main` without asking when `info/exclude` keeps the base branch clean.
