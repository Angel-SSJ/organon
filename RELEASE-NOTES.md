# Release Notes

## v0.1.0 (2026-12-28)

### Highlights

- Initialized `organon` repository health checks, formatting, linting, and multi-format validation across `.md`, `.json`, `.js`, `.ts`, `.toml`, `.yml`/`.yaml`, `.html`, and `.svg`.
- Configured native marketplace manifests for all 6 AI providers (GPT/Codex, Claude Code & Cowork, Google Antigravity, Cursor, Kimi Code, OpenCode) plus Agent Plugins 1.0 portable manifests.
- Added dual-track independent version synchronization (`.version-bump.json` + `scripts/bump-version.ts`), unified plugin validation (`scripts/check-plugins.ts`), and automated GitHub Releases for both plugin (`<plugin>/vX.Y.Z`) and marketplace (`vX.Y.Z`) tags.
- Added plugin scaffolding (`scripts/new-plugin.ts`), native `node:test` suites, GitHub Actions CI (`ci.yml`), and solo-friendly `main` branch ruleset template.
