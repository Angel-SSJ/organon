# Plugin CRUD Checklists

Reference for `managing-plugins` (`CRUD-01`, `CRUD-05`). Always execute inside a linked git worktree (`plugin/<id>` or `feat/<slug>`), never directly on `main`.

## 1. Create a New Plugin

1. Scaffold base files with the built-in CLI:
   ```powershell
   pnpm run plugin:new -- --id <kebab-id> --name "<Display Name>" --category <category> --description "<description>"
   ```
2. Verify all 6 manifests (`plugin.json`, `.antigravity-plugin/plugin.json`, `.claude-plugin/plugin.json`, `.codex-plugin/plugin.json`, `.cursor-plugin/plugin.json`, `.kimi-plugin/plugin.json`) and 3 MCP configs (`mcp.json`, `.mcp.json`, `mcp_config.json`) against `references/provider-matrix.md`.
3. Update `.codex-plugin/plugin.json` (`interface.category` in `OPENAI_CANONICAL_CATEGORIES`, `shortDescription <= 30` chars, `./assets/logo.svg` for `logo` and `composerIcon`).
4. Author harness-agnostic `skills/<skill>/SKILL.md` files (`name` matches directory, `description` starts with `Use when`, `<= 1024` char frontmatter) and standalone `scripts/validate-package.py` supporting `--self-test`.
5. Create `assets/logo.svg` and `assets/banner.svg` via `REQUIRED SUB-SKILL: organic-figures-svg` and format with Biome.
6. Author all 5 plugin docs from `assets/*-template.md` (`README.md`, `GUIDE.md`, `.antigravity-plugin/README.md`, `CHANGELOG.md`, `SOURCES.md`) and update root `README.md`, `docs/CATALOG.md`, `PRIVACY.md`, `tests/opencode-plugin.test.ts`, and `tests/package-codex-zip.test.ts`.
7. Add any required fixture/template/example exclusions in `biome.json`, `taplo.toml`, `tsconfig.json`, `scripts/lint-html.ts`, `.lycheeignore`, and `.github/workflows/ci.yml`.
8. Normalize LF, run `pnpm run format`, run `pnpm run check:all`, and run `pnpm run package:codex -- --plugin <id>`.

## 2. Read / Audit an Existing Plugin

1. Run repository and plugin validators:
   ```powershell
   pnpm run check:all
   pnpm run package:codex -- --plugin <id>
   ```
2. Inspect `plugins/<id>/` for:
   - Manifest version parity across all 6 manifests, `resource-manifest.json` (if present), `.claude-plugin/marketplace.json`, and `scripts/validate-package.py`.
   - Zero emojis in docs, zero external skill collection references, zero machine paths (`C:\Users\...`, `/Users/...`), zero tracked `__pycache__` or `.pyc` files.
   - All relative links in `README.md`, `GUIDE.md`, and `SKILL.md` resolving on disk.

## 3. Update an Existing Plugin

1. Open/use a linked worktree on `plugin/<id>` rebased onto `main`.
2. Edit target skills, scripts, tests, manifests, or docs (delegate SVG changes to `REQUIRED SUB-SKILL: organic-figures-svg`).
3. If `plugins/<id>/resource-manifest.json` exists (e.g., `morpho`):
   - Normalize all modified text files to LF FIRST.
   - Run `pnpm run format` FIRST.
   - Recompute SHA-256 digests from the formatted LF bytes and update `resource-manifest.json`.
   - Format `resource-manifest.json` with Biome.
4. Keep `GUIDE.md`, `README.md`, `.antigravity-plugin/README.md`, `CHANGELOG.md`, and root `README.md` synchronized with any skill count, command name, or version change.
5. Run `pnpm run check:all` and `pnpm run package:codex -- --plugin <id>`.

## 4. Delete or Deprecate a Plugin

Execute every touchpoint below inside a linked worktree (`feat/retire-<id>`):

1. Remove directory: `git rm -rf plugins/<id>`.
2. Remove `<id>` entries from all 4 root marketplace catalogs:
   - `.claude-plugin/marketplace.json`
   - `.cursor-plugin/marketplace.json`
   - `.agents/plugins/marketplace.json`
   - `.kimi-plugin/marketplace.json`
3. Update active root documentation & visuals:
   - `docs/CATALOG.md` (remove row; restore `_(none yet)_` only if 0 plugins remain)
   - `README.md` (remove from intro, table, tree, install/update commands, workflows, verification block)
   - `PRIVACY.md` (remove plugin-specific MCP/privacy section)
   - `docs/RELEASING.md` (remove `<id>` examples if referenced)
   - `assets/banner.svg` (remove `<id>` pill via `REQUIRED SUB-SKILL: organic-figures-svg`)
4. Update hardcoded test assertions:
   - `tests/opencode-plugin.test.ts` (expected plugin dir count & skill count)
   - `tests/package-codex-zip.test.ts` (expected plugin ID array)
5. Remove plugin-specific exclusions (if any) from `biome.json`, `tsconfig.json`, `taplo.toml`, and `.lycheeignore`.
6. Run `pnpm run format` and `pnpm run check:all` (verify zero broken links, zero failing tests).
7. **Branch & Archive Policy (NON-NEGOTIABLE):**
   - Delete local and remote `plugin/<id>` branch (`git branch -D plugin/<id>` and `git push origin --delete plugin/<id>`) after `main` integrates the retirement.
   - **NEVER delete historical `<id>/v*` Git tags or GitHub Releases.** Preserve them as an immutable archive; optionally prepend a deprecation notice to the latest `<id>/v*` GitHub Release via `gh release edit`.
   - Preserve historical `RELEASE-NOTES.md` entries; document the retirement in the next Organon marketplace release entry.
