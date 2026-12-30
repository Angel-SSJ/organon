# Mandatory Pre-Push & Post-Push CI Green Gate

Reference for `deploying-organon` (`DEP-05`). Every push to `main` or release tags must be verified both locally before push and live on GitHub Actions after push.

## 1. Local Pre-Push Parity Gate

`lefthook.yml` enforces `pnpm run check:all` automatically on `pre-push`. Before pushing any release or `main` update, run:

```powershell
pnpm run check:all
pnpm run package:codex
```

Also verify zero untracked/unintended changes (`git status --short`), clean commit headers (`commitlint`), and zero broken relative links in new/edited docs.

## 2. Live Post-Push GitHub Actions Verification

GitHub Actions executes 5 jobs in `.github/workflows/ci.yml` on `main` pushes (`Quality & Validation`, `Plugin Validators`, `Actionlint`, `Secret Scanning`, `Link Checker`) plus `Publish GitHub Release` in `.github/workflows/release.yml` on tag pushes. Three of these (`Actionlint`, `Secret Scanning`, `Link Checker`) run **only** on GitHub Actions—local checks alone never prove CI is green.

Immediately after every push to `main` or tags, run:

```powershell
gh run list --branch main --limit 5
gh run list --workflow release.yml --limit 5
gh run watch <ci-run-id> --exit-status
gh run view <ci-run-id> --json workflowName,headBranch,status,conclusion,jobs --jq '"\(.workflowName) [\(.headBranch)]: \(.status) / \(.conclusion)\n" + (.jobs | map("  - \(.name): \(.conclusion)") | join("\n"))'
```

For tag pushes, also watch every triggered `Release` run and verify the published release:

```powershell
gh run watch <release-run-id> --exit-status
gh release list --limit 6
```

## 3. Green Completion Criteria

A deployment or push to `main` is complete **only** when:
- `Quality & Validation`: `success`
- `Plugin Validators`: `success`
- `Actionlint`: `success`
- `Secret Scanning`: `success`
- `Link Checker`: `success`
- `Publish GitHub Release` (for every pushed tag): `success`
- All `plugin/*` branches are aligned to the final `main` tip.

If ANY job concludes `failure`, inspect logs immediately with `gh run view <run-id> --log-failed` and enter `references/rollback-and-recovery.md`.
