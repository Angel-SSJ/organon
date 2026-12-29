# Multi-Provider Architecture Guide

Organon stores each plugin once under `plugins/<id>/` with harness-agnostic `skills/<skill>/SKILL.md` files, a portable Agent Plugins 1.0 root manifest (`plugin.json` + `mcp.json`), and thin native manifests for all 6 supported AI providers.

## Provider Matrix

| Provider                   | Root Marketplace / Registry                      | Per-Plugin Manifest                | Key Rules & Guardrails                                                                                                                                                                                                                                                                                                                                                |
| :------------------------- | :----------------------------------------------- | :--------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **GPT / OpenAI Codex**     | `.agents/plugins/marketplace.json`               | `.codex-plugin/plugin.json`        | Use canonical OpenAI Title Case categories (`Productivity`, `Creativity`, `Developer Tools`). Icons (`logo`, `composerIcon`) must be square `>= 48x48`. Omit `hooks` when unused (hooks disqualify plugins from the public directory); if a plugin ships `hooks/hooks.json`, set `"hooks": {}`. Run `pnpm run package:codex` for skills-only ZIPs.                    |
| **Claude (Code & Cowork)** | `.claude-plugin/marketplace.json`                | `.claude-plugin/plugin.json`       | Code and Cowork share the same schema. SVG icons must use inline static hex colors without `<style>` blocks to pass `claude plugin validate --profile directory --strict`. Include `documentationUrl`, `supportUrl`, and `privacyPolicyUrl` for directory listing (`claude.ai/directory/manage`). Always bump `version` on updates.                                   |
| **Google Antigravity**     | `.agents/plugins.json`                           | `.antigravity-plugin/plugin.json`  | Uses official schema `https://antigravity.google/schemas/v1/plugin.json` (`additionalProperties: false`). Native `hooks.json` & `mcp_config.json` live at plugin root; max 3 `suggestedPrompts`; include `author.url` for clickable UI attribution; `rules/*.md` `globs` must be a comma-separated string; see [docs/README.antigravity.md](./README.antigravity.md). |
| **Cursor**                 | `.cursor-plugin/marketplace.json`                | `.cursor-plugin/plugin.json`       | Closed schema (`additionalProperties: false`). Keep `category` and `keywords` in `plugin.json` (not `marketplace.json`). Avoid CSS custom properties (`var(--...)`) in `assets/logo.svg` so Cursor's CDN rasterizer produces clean PNGs.                                                                                                                              |
| **Kimi Code**              | `.kimi-plugin/marketplace.json` (`version: "2"`) | `.kimi-plugin/plugin.json`         | `mcpServers` must be an inline JSON object (never a file path string), and `hooks` must be an array. `marketplace.json` `source` entries must be full GitHub subdirectory URLs (or ZIP URLs) so remote `/plugins marketplace <url>` resolves cleanly. Supports `icon`, `sessionStart`, `skillInstructions`, and `systemPromptPath` (<=32 KB).                         |
| **OpenCode**               | `package.json` (`main`) + `index.js`             | `.opencode/plugins/marketplace.js` | Dual V1 + V2 (`>= 2.0.4`) zero-dependency module: named `OrganonPlugin` function populates `config.skills.paths` in V1 (no other function exports allowed), while `export default { id, setup }` registers skills via `ctx.skill.transform` in V2. Root `index.js` re-exports `default` for V2 directory installs.                                                    |
| **Agent Plugins 1.0**      | `plugins/<id>/`                                  | `plugin.json` + `mcp.json`         | Strict closed root manifest (`https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`) allowing only `$schema`, `name`, `version`, `description`, `author`, `homepage`, `repository`, `license`, `keywords`, and `extensions` (`skills/` and `mcp.json` are discovered by convention). Remote HTTP MCP servers must use `"type": "streamable-http"`.              |

## Provider Deep Dives

- **Google Antigravity:** [docs/README.antigravity.md](./README.antigravity.md)

## Shared Skill Convention

Every skill follows the open Agent Skills specification:

- Directory: `plugins/<plugin-id>/skills/<skill-name>/SKILL.md`
- Required YAML frontmatter:
  - `name`: lowercase kebab-case (1–64 chars) matching `<skill-name>`
  - `description`: concise trigger description (1–1024 chars)
- Write instructions using abstract actions (for example, "read the file", "run tests") rather than hardcoding provider-specific tool names.
