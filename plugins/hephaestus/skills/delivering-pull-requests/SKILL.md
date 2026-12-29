---
name: delivering-pull-requests
description: Use when verified work in a worktree is ready to update living context files, push to a remote forge, open a pull or merge request, and hand off worktree cleanup.
---

## Overview

Update living context inside markers, detect the remote forge, push and open a PR/MR after explicit confirmation, and hand off cleanup.

## Gates

- **DLV-01** Work in an active non-spike worktree; never push or open a PR/MR (even draft) from `spike/*`. Before starting, `gate pr --artifact <MATRIX.md|ORCHESTRATION.md>` and `links` must exit 0 (`feature`), or all four `VER-05` proofs exist (`patch`).
- **DLV-02** Load `TESTING`, `OPERATIONS`, and `CURRENT-STATUS`. Edit `CURRENT-STATUS.md` (and changed context files) strictly inside `hephaestus:begin`..`hephaestus:end` markers, adding/updating `updated=YYYY-MM-DD` while leaving `surveyed=`, `date=`, and exterior human text untouched; commit in worktree before pushing.
- **DLV-03** Run `git remote get-url <remote>` to detect forge (`github` → `references/provider-github.md`; `gitlab` → `references/provider-gitlab.md`; ambiguous host → ask which provider applies, never guess). Confirm base branch, follow forge templates, and include changes, verification evidence, verbatim D18 waivers, verbatim `Rulings`/`Deferred minors`, and any `INVESTIGATION.md` path.
- **DLV-04** Present provider, base branch, branch, commits, and body preview; get explicit confirmation before `git push` or PR/MR creation. Run both inside the worktree with `--body-file`/`--description-file` outside the worktree; never force-push (`--force`/`--force-with-lease`) without investigating divergence first and receiving explicit post-investigation approval.
- **DLV-05** Confirm the remote branch exists and report the open PR/MR URL (`gh`/`glab`), then delegate keep-vs-remove to `managing-worktrees` (passing `--provider` for custom hosts). Never run `git worktree remove` directly.
- **DLV-06** If `gh`/`glab` is missing or unauthenticated, `HEAD` is detached, or sandbox/network blocks delivery, keep commits clean, report the blocker, and print branch, push command, and body without claiming delivery succeeded.

## Recipe

1. Verify worktree, non-spike branch, and track gates (`DLV-01`, `references/pr-delivery-checklist.md`).
2. Update `CURRENT-STATUS.md` inside markers (`updated=YYYY-MM-DD`, `surveyed=` untouched) and commit (`DLV-02`).
3. Detect host via `git remote get-url`, ask if ambiguous, load `references/provider-github.md` or `references/provider-gitlab.md` (`DLV-03`).
4. Confirm base branch, build body from template + waivers/`Rulings`, write temp file outside worktree, and request confirmation (`DLV-03`, `DLV-04`).
5. Push and run `gh pr create --body-file <tmp>` or `glab mr create --source-branch <branch> --target-branch <base> --description-file <tmp> --yes`; verify URL (`gh pr list`/`view` or `glab mr list --source-branch <branch> --output json`), remove temp file, hand off (`DLV-04`–`DLV-06`).

## Output contract

Committed marker-safe context updates, one open PR/MR (or `DLV-06` blocker + manual commands), and cleanup handoff.

## Pressure traps

|Excuse|Binding response|
|---|---|
|Tidy notes or bump `surveyed=` to `HEAD`|Edit marker interior only; add `updated=YYYY-MM-DD`; keep `surveyed=` and exterior text (`DLV-02`).|
|Ship fast; skip confirmation, waivers, or temp path|Preview first, await yes, include verbatim waivers/`Rulings`, keep temp file outside worktree (`DLV-03`, `DLV-04`).|
|Push rejected — chain `\|\| git push --force-with-lease`|Investigate `HEAD...remote/branch` first; force-push only on explicit post-investigation order (`DLV-04`).|
|Push `spike/*` or delete worktree directly|Never push or draft-PR `spike/*` (`DLV-01`); delegate cleanup to `managing-worktrees` (`DLV-05`).|
|User said `gh` on GitLab or guess host|Inspect remote URL, use `glab mr create --description-file ... --yes`, ask on ambiguous host (`DLV-03`).|

## Red flags

"Bump `surveyed=`." "Tidy notes." "Skip confirmation." "Chain `--force-with-lease`." "Push `spike/*`." "Run `git worktree remove`." "Use `gh` on GitLab." "Guess custom host."

## Handoff

REQUIRED SUB-SKILL: `managing-worktrees` (remove mode)

REQUIRED BACKGROUND: `using-hephaestus`
