# Per-Plugin Documentation Contract

Reference for `managing-plugins` (`CRUD-04`). Every Organon plugin maintains five synchronized English documentation files built from `assets/*-template.md`, plus root catalog entries.

## 1. Non-Negotiable Content Rules

- **Language:** Clear, direct technical English.
- **Zero emojis:** No Unicode emojis anywhere in `README.md`, `GUIDE.md`, `.antigravity-plugin/README.md`, `CHANGELOG.md`, `SOURCES.md`, `docs/*.md`, or `RELEASE-NOTES.md`.
- **Zero external skill references:** Never cite external skill collections or third-party agent skill repositories anywhere in docs, notices, or scripts. Cite only public normative standards (e.g., W3C WCAG 2.2, APCA-W3, W3C DTCG 2025.10, ISO/IEC 25010, Agent Skills, Agent Plugins 1.0).
- **Verified links only:** Every relative Markdown link (`./GUIDE.md`, `./CHANGELOG.md`, `./SOURCES.md`, `./assets/banner.svg`, `../../LICENSE`) must exist on disk so Lychee (`Link Checker`) passes green.

## 2. Synchronized Documentation Matrix

| File | Template | Purpose & Sync Rules |
| :--- | :--- | :--- |
| `plugins/<id>/README.md` | `assets/plugin-readme-template.md` | Human landing page: banner (`./assets/banner.svg`), version badge in intro, TOC, How It Works, Getting Started by Provider (all 6 + Agent Plugins 1.0), Workflows, Additional Documentation, License. |
| `plugins/<id>/GUIDE.md` | `assets/plugin-guide-template.md` | Technical specification: exact metadata (`ID`, `Category`, `Version`, `Providers` including `OpenCode` and `Agent Plugins 1.0`), skill inventory, runtime layout, validation commands. |
| `plugins/<id>/.antigravity-plugin/README.md` | `assets/antigravity-readme-template.md` | Pre-install detail card rendered in Antigravity Marketplace UI. Must reflect exact shipped skill count, current version, and `./plugins/<id>` install commands (never `./<id>`). |
| `plugins/<id>/CHANGELOG.md` | `assets/changelog-template.md` | Release history parsed automatically by `.github/workflows/release.yml` on `<id>/vX.Y.Z` tags. Top heading MUST match `## X.Y.Z (YYYY-MM-DD)`. |
| `plugins/<id>/SOURCES.md` | `assets/sources-template.md` | Normative technical standards and baselines only; zero external skill repository references. |
| Root `README.md` & `docs/CATALOG.md` | Root repository files | Keep plugin table row (`version`, `category`, `skill count`, summary) synchronized on Create, Update, Release, and Delete. |

## 3. Version Touchpoints on Any Plugin Version Change

When bumping `<id>` to `X.Y.Z`:
1. Automated via `pnpm run version:bump -- --plugin <id> <semver>`: all 6 manifests, `resource-manifest.json` (if present), and `.claude-plugin/marketplace.json`.
2. Manual sync:
   - `plugins/<id>/scripts/validate-package.py` (`EXPECTED_VERSION` / `VERSION`)
   - `plugins/<id>/CHANGELOG.md` (new `## X.Y.Z (YYYY-MM-DD)` section)
   - `plugins/<id>/README.md` (intro version)
   - `plugins/<id>/GUIDE.md` (`Version` metadata line)
   - `plugins/<id>/.antigravity-plugin/README.md` (version string if present)
   - Root `README.md` (`Available Plugins` table row — without forcing a root `v0.1.x` tag)
3. Verify with `pnpm run version:audit -- --plugin <id> <old-version>`.
