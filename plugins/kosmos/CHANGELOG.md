# Changelog

## 0.1.1 (2026-12-29)

### Fixed

- **Icons & cross-provider rasterization:** Tightened `assets/logo.svg` framing with inline static hex fills (removing `<style>` CSS variables so `claude plugin validate --profile directory --strict` and Cursor's CDN rasterizer pass cleanly) and added a `48x48` optical `assets/composer-icon.svg` for OpenAI Codex (`>= 48x48`).
- **Claude Directory readiness:** Added `author.url`, `documentationUrl`, `supportUrl`, and `privacyPolicyUrl` in `.claude-plugin/plugin.json` (clearing `ICON_INVALID` and `PRIVACY_URL_MISSING`).
- **OpenAI Codex, Cursor, Antigravity, Kimi & Agent Plugins 1.0:** Updated Codex category to canonical `"Productivity"` and removed unused `"hooks": {}`; added `author.url` and tightened `suggestedPrompts` in Antigravity; converted Kimi `mcpServers` to an inline JSON object with `icon` and `interface.iconUrl`; removed disallowed root fields from `plugin.json` and updated `mcp.json` transport to `"streamable-http"`.

## 0.1.0 (2026-12-28)

### Added

- Complete ten-skill personal productivity and knowledge management suite (`code-knowledge-workflow`, `file-naming`, `gtd-workflow`, `inbox-workflow`, `moscow-prioritization`, `notion-initialization`, `notion-workflow`, `para-workflow`, `system-integrity-audit`, `task-writing`) with autonomous synchronized local contracts and JSON-backed vocabularies (`p1`–`p4`, lowercase tags).
- Strict two-phase Notion workspace initialization (`Phase A` seven-database structure gate before `Phase B` user-supplied data) backed by a portable symbolic blueprint (`assets/notion-blueprint.json`) with zero leaked workspace IDs and all 11 required formula expressions verified.
- Read-only cross-layer integrity auditing (`I01`–`I46`) across Notion databases and the kebab-case Google Drive hierarchy (`01-projects`, `02-areas`, `03-resources`, `04-archives/01-projects/`, `05-intake`).
- Official hosted Notion remote MCP endpoint (`https://mcp.notion.com/mcp`) across `mcp.json`, `.mcp.json`, and `mcp_config.json`.
- Multi-provider manifests for Claude, OpenAI Codex, Google Antigravity, Cursor, Kimi Code, OpenCode, and Agent Plugins 1.0 (`plugin.json` + `mcp.json`), standalone stdlib validator (`scripts/validate-package.py --self-test`), behavioral test suite (`tests/`), and Organon documentation (`README.md`, `GUIDE.md`, `assets/banner.svg`).
