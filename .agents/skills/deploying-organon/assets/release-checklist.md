# Organon Release & Push Verification Checklist

- **Target Track:** `<plugin>/<vX.Y.Z>` | `vX.Y.Z` | `main` maintenance
- **Worktree & Branch:** `<worktree-path>` (`<branch-name>`)

## Pre-Push Parity

- [ ] Tracked edits authored inside linked git worktree (zero direct edits on `main`)
- [ ] Atomic English Conventional Commits verified (`commitlint` exit 0)
- [ ] Dual-track version sync verified (`pnpm run version:check` + `pnpm run version:audit`)
- [ ] Root `README.md` plugin version row updated (plugin releases) OR `RELEASE-NOTES.md` updated (marketplace releases)
- [ ] `pnpm run check:all` passed (exit 0)
- [ ] `pnpm run package:codex` passed (exit 0)
- [ ] Linear `git rebase main` + `git merge --ff-only` completed (zero merge commits)

## Post-Push Live GitHub Actions Gate

- [ ] Tags pushed in order (`<id>/v*` before `v*`)
- [ ] `CI / Quality & Validation`: `success`
- [ ] `CI / Plugin Validators`: `success`
- [ ] `CI / Actionlint`: `success`
- [ ] `CI / Secret Scanning`: `success`
- [ ] `CI / Link Checker`: `success`
- [ ] `Release / Publish GitHub Release` (all pushed tags): `success`
- [ ] All `plugin/*` branches fast-forwarded to final `main` tip and pushed
