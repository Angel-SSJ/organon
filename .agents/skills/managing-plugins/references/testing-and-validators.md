# Testing, Validators & Linter Hygiene

Reference for `managing-plugins` (`CRUD-03`).

## 1. Repository Verification Stack (`pnpm run check:all`)

`pnpm run check:all` executes both `pnpm run check` and `pnpm run check:plugins` (matching GitHub Actions `Quality & Validation` and `Plugin Validators` jobs):

1. `pnpm run lint:biome` (`biome check .`): formats/lints JS, TS, JSON, YAML, Markdown, HTML, and SVG.
2. `pnpm run lint:toml` (`taplo check`): validates TOML syntax and entity schemas.
3. `pnpm run lint:html` (`node scripts/lint-html.ts`): runs `html-validate` on standalone HTML assets.
4. `pnpm run validate:data` (`node scripts/validate.ts`): validates all 5 root registries, enum files, TOML/YAML entities, all 6 per-plugin manifests (`antigravity`, `claude`, `codex`, `cursor`, `kimi`, `portable`), `mcp.json`, `mcp_config.json`, `hooks.json`, `rules/*.md`, `agents/*.md`, every `SKILL.md` frontmatter repo-wide, and SVG XML well-formedness.
5. `pnpm run typecheck` (`tsc --noEmit`): strict TypeScript 7 check across scripts, tests, OpenCode plugin, and non-excluded plugin JS/TS.
6. `pnpm run test` (`node --test "tests/**/*.test.{ts,js}"`): runs `bump-version`, `new-plugin`, `opencode-plugin`, `package-codex-zip`, and `validate` suites.
7. `pnpm run version:check` (`node scripts/bump-version.ts --check`): verifies marketplace targets (`package.json` + `.claude-plugin/marketplace.json:metadata.version`) and every plugin's internal manifest parity independently.
8. `pnpm run check:plugins` (`node scripts/check-plugins.ts`): discovers every `plugins/*/scripts/validate-package.py` and runs **both** `python <validator>` and `python <validator> --self-test`, plus `node plugins/kosmos/skills/task-writing/scripts/vocabulary.mjs` and `python -m unittest discover -s plugins/hephaestus/tests/checker -v`.

## 2. Known Validator & Linter Traps

- **Hephaestus `--self-test` early return:** Passing `--self-test` to `plugins/hephaestus/scripts/validate-package.py` runs *only* its 16 synthetic fixture tests and skips validating the real package. Always run BOTH `python plugins/hephaestus/scripts/validate-package.py` AND `--self-test` (`scripts/check-plugins.ts` enforces this automatically).
- **Morpho SHA-256 hash order (Windows vs Linux CI):** `.gitattributes` enforces `* text=auto eol=lf`. On Windows, always normalize CRLF -> LF and run `pnpm run format` **BEFORE** regenerating SHA-256 digests in `plugins/morpho/resource-manifest.json`; otherwise Linux CI checkouts will fail every hash check.
- **YAML frontmatter vs Biome Markdown formatter:** Biome 2.x inserts a blank line after `---` in Markdown files. Keep `**/SKILL.md`, `.agents/skills/**/*.md`, `plugins/*/skills/**/*.md`, `plugins/*/agents/**/*.md`, and `plugins/*/rules/**/*.md` in `biome.json` `overrides[0].includes` (`formatter.enabled: false`, `linter.enabled: false`).
- **Synthetic test fixtures & HTML templates/showcases:**
  - `biome.json`: exclude fixture/example/template folders without trailing `/**` (`!**/plugins/<id>/...`).
  - `taplo.toml` & `scripts/validate.ts`: exclude `**/tests/**` and `**/fixtures/**` from entity TOML/YAML schema checks.
  - `tsconfig.json`: exclude `plugins/*/skills/*/templates`, `plugins/*/assets/examples`, and `plugins/*/tests/scenarios/**/fixtures`.
  - `scripts/lint-html.ts` & `.github/workflows/ci.yml` (Lychee): exclude `plugins/*/assets/examples` and `plugins/*/skills/*/templates`.
- **No tracked Python caches:** Never stage `__pycache__/` or `*.py[cod]` files (ignored by `.gitignore`; verify with `git ls-files`).
- **Lychee schema/placeholder URLs:** Any non-GET JSON Schema `$id` or synthetic example URL inside plugin files must be registered in `.lycheeignore` before pushing to `main`.
