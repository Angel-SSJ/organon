# Multi-Provider & Codex ZIP Contract Matrix

Reference for `managing-plugins` (`CRUD-02`). All Organon plugins ship one harness-agnostic `skills/<skill>/SKILL.md` core alongside thin manifests for 6 native providers plus Agent Plugins 1.0.

## 1. Per-Plugin Manifests & Root Registries

| Provider | Root Catalog / Registry | Per-Plugin Manifest | MCP Config | Mandatory Rules |
| :--- | :--- | :--- | :--- | :--- |
| **Agent Plugins 1.0** | `plugins/<id>/` | `plugin.json` | `mcp.json` | `$schema`: `https://agent-plugins.org/schemas/1.0.0/plugin.schema.json` (and `mcp.schema.json` in `mcp.json`). `additionalProperties: false` — **forbids** `homepage`, `interface`, `publisher`, `hooks`, `suggestedPrompts`, `category`. |
| **Claude (Code & Cowork)** | `.claude-plugin/marketplace.json` | `.claude-plugin/plugin.json` | `.mcp.json` | Bump `version` on every update so `/plugin update` invalidates cache. Keep catalog entry `version` synced via `pnpm run version:check`. |
| **OpenAI Codex (GPT)** | `.agents/plugins/marketplace.json` | `.codex-plugin/plugin.json` | `.mcp.json` | Set `"hooks": {}` if Claude `hooks/hooks.json` exists. Must satisfy `scripts/package-codex-zip.ts` upload rules below. |
| **Google Antigravity** | `.agents/plugins.json` | `.antigravity-plugin/plugin.json` | `mcp_config.json` | `$schema`: `https://antigravity.google/schemas/v1/plugin.json` (`additionalProperties: false`). Max 3 `suggestedPrompts`. Rejects leading `Antigravity`/`Gemini`/`Claude`/`Cursor` in `name`/`displayName`. Requires `.antigravity-plugin/README.md`. |
| **Cursor** | `.cursor-plugin/marketplace.json` | `.cursor-plugin/plugin.json` | `.mcp.json` | Closed schema (`additionalProperties: false`). Lowercase `category` from `schemas/enums/categories.json`. |
| **Kimi Code** | `.kimi-plugin/marketplace.json` (`version: "2"`) | `.kimi-plugin/plugin.json` | `.mcp.json` | Includes `interface.displayName`, `interface.shortDescription`, `interface.developerName`. |
| **OpenCode** | `package.json` + `index.js` | `.opencode/plugins/marketplace.js` | Runtime config | Auto-discovers `plugins/<id>/skills`; dual V1 (`OrganonPlugin`) + V2 default export verified by `tests/opencode-plugin.test.ts`. |

## 2. Shared Metadata Rules

- **Author:** `{ "name": "Angel Ramirez", "email": "angelramirez.c247@gmail.com" }`
- **Repository:** `"https://github.com/Angel-SSJ/organon"`
- **Homepage / `websiteURL` (provider overlays only, NEVER root `plugin.json`):** `"https://github.com/Angel-SSJ/organon/tree/main/plugins/<id>"`
- **License:** `"MIT"`
- **Version:** Independent SemVer per plugin (initial launch `"0.1.0"`), synchronized across all 6 manifests, `resource-manifest.json` (if present), `.claude-plugin/marketplace.json`, and `scripts/validate-package.py`.

## 3. OpenAI Codex ZIP Packaging Constraints (`scripts/package-codex-zip.ts`)

Run `pnpm run package:codex -- --plugin <id>` (or `pnpm run package:codex` for all plugins) to verify and generate skills-only archives under gitignored `dist/codex/`:

- **`interface.displayName`:** 1–30 characters.
- **`interface.shortDescription`:** 1–30 characters (keep synchronized with `.kimi-plugin/plugin.json` and validator constants such as Morpho's `EXPECTED_SHORT_DESCRIPTION`).
- **`interface.category`:** Must be an exact Title Case entry in `OPENAI_CANONICAL_CATEGORIES`:
  `Productivity`, `Creativity`, `Developer Tools`, `Business & Operations`, `Data & Analytics`, `Communication`, `Education & Research`, `Security`, `Finance`, `Healthcare`, `Travel`, `Entertainment`, `Other`.
- **Category mapping (`schemas/enums/categories.json` -> OpenAI Codex):**
  - `productivity` -> `Productivity`
  - `design` -> `Creativity`
  - `development` -> `Developer Tools`
  - `data` -> `Data & Analytics`
  - `security` -> `Security`
- **`keywords`:** At most 25 entries.
- **`interface.defaultPrompt`:** At most 3 entries, each `<= 128` characters.
- **`interface.logo` & `interface.composerIcon`:** Must be `"./"`-prefixed relative paths pointing to existing square SVGs (`>= 128x128` viewBox).
