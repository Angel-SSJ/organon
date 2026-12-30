---
name: deploying-organon
description: Use when branching, patching, rebasing, fast-forwarding to main, cutting dual-track plugin or marketplace releases, pushing tags to GitHub, synchronizing plugin branches, or verifying live GitHub Actions CI green status in Organon.
---

## Overview

Execute Organon's linear rebase + fast-forward deployment lifecycle, dual-track SemVer releases (`<plugin>/vX.Y.Z` and `vX.Y.Z`), patches/hotfixes, and mandatory live GitHub Actions green verification.

## Gates

- **DEP-01** Worktree and linear history (`references/branching-and-sync.md`): author every tracked edit in a linked git worktree (`plugin/<id>`, `feat/<slug>`, or `fix/<slug>`)—never on `main`. Integrate into `main` strictly via `git rebase main` + `git merge --ff-only` (never `--no-ff`, never `--squash`).
- **DEP-02** Atomic Conventional Commits: every commit passes `commitlint.config.js` (`<= 100` chars, kebab-case scopes, author `Angel Ramirez <angelramirez.c247@gmail.com>`) and `lefthook` hooks without `--no-verify`.
- **DEP-03** Dual-track versioning and Codex parity (`references/dual-track-releasing.md`):
  - Plugin release (`<id>/vX.Y.Z`): run `pnpm run version:bump -- --plugin <id> <semver>`, update `plugins/<id>/CHANGELOG.md`, `scripts/validate-package.py`, plugin docs, and `<id>`'s version row in root `README.md`—WITHOUT bumping root `package.json` or tagging root `vX.Y.Z`.
  - Marketplace release (`vX.Y.Z`): run `pnpm run version:bump -- <semver>` and update `RELEASE-NOTES.md` from `assets/release-notes-template.md`.
  - Run `pnpm run version:audit`, `pnpm run check:all`, and `pnpm run package:codex` before pushing.
- **DEP-04** Tagging and push order (`references/dual-track-releasing.md`): create annotated tags (`git tag -a`) on integrated `main`. Push plugin tags (`<id>/v*`) FIRST and root `vX.Y.Z` LAST so GitHub's `Latest` badge tracks Organon.
- **DEP-05** Live CI green gate and branch sync (`references/ci-green-gate.md`): after EVERY push to `main` or tags, run `gh run watch` and `gh run view --json jobs` until all 5 CI jobs (`Quality & Validation`, `Plugin Validators`, `Actionlint`, `Secret Scanning`, `Link Checker`) and `Publish GitHub Release` runs finish `success`. Fast-forward all `plugin/*` branches to the final `main` tip.
- **DEP-06** Fix-forward recovery (`references/rollback-and-recovery.md`): on any failed CI job on `main`, inspect `gh run view <id> --log-failed` and ship a fix-forward commit from a linked worktree—NEVER `git commit --amend` or `git push --force` on `main`.

## Recipe

1. Open or confirm a linked worktree (`DEP-01`).
2. Author atomic commits (`DEP-02`) and dual-track version/doc edits (`DEP-03`).
3. Run `pnpm run check:all` and `pnpm run package:codex` (`assets/release-checklist.md`).
4. Rebase onto `main`, fast-forward `main`, tag, and push in order (`DEP-01`, `DEP-04`).
5. Run `gh run watch` + `gh run view --json jobs`, fix failures forward (`DEP-06`), and fast-forward all `plugin/*` branches to `main` (`DEP-05`).

## Output contract

Deliver linear `main` commits, annotated tags, green CI + Release evidence (`assets/release-checklist.md`), and aligned `plugin/*` branches.

## Pressure traps

| Excuse | Binding response |
|---|---|
| "Local checks passed; skip watching CI" | Forbidden (`DEP-05`); `Actionlint`, `Secret Scanning`, `Link Checker`, and `Release` run only on GitHub. |
| "Bump root `package.json` for plugin patch" | Dual-track rule (`DEP-03`): update root `README.md` row only; keep `package.json` unchanged. |
| "1-line CI fix; `--amend` + `--force` on `main`" | Forbidden (`DEP-06`); fix forward from a linked worktree. |
| "Quick `--no-ff` or `--squash` merge" | `main` requires linear history (`DEP-01`): `git rebase main` + `git merge --ff-only`. |

## Red flags

- Editing on `main`, using `--no-ff`/`--squash`, or pushing without `pnpm run check:all`.
- Closing before `gh run watch` confirms green, or leaving `plugin/*` branches behind `main`.

## Handoff

REQUIRED SUB-SKILL: `managing-worktrees`
Related: `managing-plugins`
