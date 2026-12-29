# Releasing, Branching & CI Verification Guide

Organon uses a dual-track semantic versioning model (`<plugin>/vX.Y.Z` for individual plugins and `vX.Y.Z` for the Organon marketplace root) with linear rebase + fast-forward integration into `main`.

## 1. Branching & Linear Integration

- `main`: Always green, always linear (`required_linear_history: true`), no merge commits.
- `plugin/<id>` (`plugin/kosmos`, `plugin/morpho`, `plugin/hephaestus`): Dedicated branch per plugin.
- Before integrating a plugin branch into `main`:
  1. Rebase onto `main` (`git rebase main`).
  2. Run `pnpm run check:all` locally.
  3. Integrate via fast-forward (`git checkout main && git merge --ff-only plugin/<id>`).
  4. Re-align other `plugin/*` branches onto `main` via fast-forward or rebase.

## 2. Cut an Independent Plugin Release (`<plugin>/vX.Y.Z`)

1. Bump the target plugin's manifests and Claude catalog entry independently:

   ```powershell
   pnpm run version:bump -- --plugin <id> minor
   ```

2. Update `plugins/<id>/CHANGELOG.md` with a `## X.Y.Z (YYYY-MM-DD)` section (and update `EXPECTED_VERSION` / `VERSION` in `plugins/<id>/scripts/validate-package.py` if version-pinned).
3. Audit for stale references and verify full CI parity:

   ```powershell
   pnpm run version:audit -- --plugin <id> <old-version>
   pnpm run check:all
   ```

4. Commit, fast-forward into `main`, tag, and push:

   ```powershell
   git tag -a <id>/vX.Y.Z -m "Release <DisplayName> vX.Y.Z"
   git push origin main plugin/<id> <id>/vX.Y.Z
   ```

## 3. Cut an Organon Marketplace Release (`vX.Y.Z`)

1. Bump the Organon marketplace root version (`package.json` + `.claude-plugin/marketplace.json:metadata.version`):

   ```powershell
   pnpm run version:bump -- minor
   ```

2. Add a matching `## vX.Y.Z (YYYY-MM-DD)` section to `RELEASE-NOTES.md`.
3. Run `pnpm run check:all`, commit, create annotated tag `vX.Y.Z`, and push:

   ```powershell
   git commit -m "chore(release): prepare organon marketplace vX.Y.Z"
   git tag -a vX.Y.Z -m "Release Organon vX.Y.Z"
   git push origin main vX.Y.Z
   ```

## 4. Mandatory `main`-Push CI Green Verification

Every push to `main` must pass both local pre-push parity and live GitHub Actions verification:

1. **Before push (enforced automatically by `lefthook` `pre-push`):**

   ```powershell
   pnpm run check:all
   ```
2. **After push (live GitHub Actions check):**

   ```powershell
   gh run list --branch main --limit 5
   gh run watch <run-id> --exit-status
   gh run view <run-id> --json jobs
   ```

   Confirm `Quality & Validation`, `Plugin Validators`, `Actionlint`, `Secret Scanning`, and `Link Checker` (plus `Publish GitHub Release` on tag pushes) all finish green (`conclusion: success`). If any job fails, inspect `gh run view <run-id> --log-failed` and resolve immediately.

## 5. Apply the Solo-Friendly `main` Branch Ruleset on GitHub

Branch rules live on GitHub, not in Git alone. A ready-to-import solo-maintainer ruleset is committed at `.github/rulesets/main-branch-ruleset.json` (blocks force-push and branch deletion, requires `Quality & Validation`, `Plugin Validators`, and `Actionlint`, and grants Repository Admin bypass so solo work never deadlocks).

Apply it via GitHub CLI:

```powershell
gh api --method POST repos/Angel-SSJ/organon/rulesets --input .github/rulesets/main-branch-ruleset.json
```

Or import `.github/rulesets/main-branch-ruleset.json` manually in **GitHub -> Settings -> Rules -> Rulesets -> New ruleset -> Import a ruleset**.
