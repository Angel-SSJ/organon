# Rollback, Fix-Forward & Worktree Recovery

Reference for `deploying-organon` (`DEP-06`).

## 1. Failed CI Job on Protected `main` (Fix-Forward Only)

Never run `git commit --amend` or `git push --force` on `main` after pushing. Instead:

1. Capture the exact failure log:
   ```powershell
   gh run view <failed-run-id> --log-failed
   ```
2. Open a linked worktree from `origin/main` (`fix/<ci-issue>`):
   ```powershell
   git fetch origin main
   git worktree add -b fix/<ci-issue> ../organon-wt-fix origin/main
   ```
3. Apply the minimal root-cause fix (e.g., `shellcheck`-clean YAML block for `Actionlint`, `.lycheeignore` entry for `Link Checker`, or formatting/schema fix).
4. Verify locally (`pnpm run check:all`), commit with Conventional Commit (`fix(ci): ...`), fast-forward `main`, push `main`, and re-watch CI (`gh run watch <new-run-id> --exit-status`).
5. Fast-forward all `plugin/*` branches (`plugin/kosmos`, `plugin/morpho`, `plugin/hephaestus`) to the new green `main` tip and push them.

## 2. Failed Tag / Release Workflow Recovery

- **If `release.yml` failed BEFORE creating the GitHub Release** (e.g., `CHANGELOG.md` heading mismatch or version mismatch):
  1. Fix the root cause via a fix-forward commit on `main` (verified green in CI).
  2. Cut the next patch version (recommended) OR—only if explicitly authorized by the maintainer before anyone consumed the tag—move the unpublished tag to the fixed `main` commit and push the tag.
- **If a GitHub Release was already published with broken release notes:**
  - Edit the release notes in place via `gh release edit <tag> --notes-file release-body.md` without rewriting Git history.
- **If a bad release shipped code defects:**
  - Ship a forward patch release (`<id>/vX.Y.(Z+1)` or `vX.Y.(Z+1)`) rather than deleting published tags/releases.

## 3. Safe Worktree Cleanup

Never delete a dirty or unpushed worktree (`--force`, `rm`, `git clean`, `git stash` are forbidden). After changes are integrated and verified green, remove cleanly via `managing-worktrees` (`git worktree remove <path> && git worktree prune`).
