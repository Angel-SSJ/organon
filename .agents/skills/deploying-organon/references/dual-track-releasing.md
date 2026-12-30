# Dual-Track Releasing & Patch/Hotfix Protocol

Reference for `deploying-organon` (`DEP-03`, `DEP-04`). Organon decouples per-plugin SemVer (`<plugin>/vX.Y.Z`) from marketplace root SemVer (`vX.Y.Z`).

## 1. Independent Plugin Release (`<id>/vX.Y.Z`)

Use for plugin features, fixes, or patches (`patch`, `minor`, `major`):

1. Inside the linked worktree on `plugin/<id>` (rebased onto `main`), bump the plugin independently:
   ```powershell
   pnpm run version:bump -- --plugin <id> <patch|minor|major|X.Y.Z>
   ```
   This updates all 6 manifests, `resource-manifest.json` (if present), and `.claude-plugin/marketplace.json`. Root `package.json` stays untouched.
2. Update manual version touchpoints:
   - `plugins/<id>/scripts/validate-package.py` (`EXPECTED_VERSION` / `VERSION`)
   - `plugins/<id>/CHANGELOG.md` (add `## X.Y.Z (YYYY-MM-DD)` section — parsed automatically by `.github/workflows/release.yml`)
   - `plugins/<id>/README.md`, `plugins/<id>/GUIDE.md`, `plugins/<id>/.antigravity-plugin/README.md`
   - **Root `README.md`:** update ONLY `<id>`'s version cell in the `Available Plugins` table (do NOT bump `package.json` or create a root `vX.Y.Z` tag).
3. Audit stale versions and run full local parity + Codex ZIP check:
   ```powershell
   pnpm run version:audit -- --plugin <id> <old-version>
   pnpm run format
   pnpm run check:all
   pnpm run package:codex -- --plugin <id>
   ```
   *(If `plugins/<id>/resource-manifest.json` exists, normalize LF and run `pnpm run format` BEFORE regenerating SHA-256 hashes, then re-run `pnpm run check:all`.)*
4. Commit with `chore(release): prepare <id> vX.Y.Z`, fast-forward `main`, create annotated tag on `main`:
   ```powershell
   git tag -a <id>/vX.Y.Z -m "Release <DisplayName> vX.Y.Z"
   ```
5. Push `main`, aligned `plugin/*` branches, and `<id>/vX.Y.Z` (`.github/workflows/release.yml` publishes `<DisplayName> vX.Y.Z` with `--latest=false`).

## 2. Organon Marketplace Root Release (`vX.Y.Z`)

Use for repository-wide infrastructure releases, catalog additions/retirements, or milestone rollups:

1. Inside a linked worktree (`chore/release-vX.Y.Z`), bump root targets (`package.json` + `.claude-plugin/marketplace.json:metadata.version`):
   ```powershell
   pnpm run version:bump -- <patch|minor|major|X.Y.Z>
   ```
2. Add a matching `## vX.Y.Z (YYYY-MM-DD)` section to `RELEASE-NOTES.md` using `assets/release-notes-template.md`.
3. Run `pnpm run format`, `pnpm run check:all`, and `pnpm run package:codex`.
4. Commit with `chore(release): prepare organon marketplace vX.Y.Z`, fast-forward `main`, create annotated tag `vX.Y.Z` on `main`.
5. Push `main`, aligned `plugin/*` branches, and `vX.Y.Z` (`.github/workflows/release.yml` publishes `Organon vX.Y.Z` with `--latest`).

## 3. Multi-Track Tag Push Ordering

When shipping both plugin tag(s) and a root `vX.Y.Z` tag together:
1. Push plugin tags first: `git push origin kosmos/vX.Y.Z morpho/vX.Y.Z hephaestus/vX.Y.Z`
2. Push root tag last: `git push origin vX.Y.Z`
This guarantees GitHub's `Latest` badge always points to `Organon vX.Y.Z`.

## 4. Patch & Hotfix Routing

- **Plugin bugfix:** worktree on `plugin/<id>` -> fix + test -> `patch` release (`<id>/vX.Y.(Z+1)`) -> ff `main` -> align sibling `plugin/*`.
- **Root CI / script / schema bugfix:** worktree on `fix/<slug>` -> fix + test -> ff `main` -> optional root `vX.Y.(Z+1)` tag -> align all `plugin/*` branches.
