# Release Notes

## v0.1.1 (2026-12-29)

### Highlights

- **Multi-Provider Directory Readiness (`organon` v0.1.1):** Aligned all six native provider manifests, Agent Plugins 1.0 (`plugin.json` + `mcp.json`), JSON schemas, validator, scaffolder, and root privacy policy (`PRIVACY.md`) for official directory publishing across Claude, OpenAI Codex/ChatGPT, Google Antigravity, Cursor, Kimi Code, and OpenCode.
- **Optical & Raster-Safe Icons:** Replaced `<style>` CSS variables in `assets/logo.svg` with inline static hex fills (`claude plugin validate --profile directory --strict` and Cursor CDN safe) and scaled dedicated optical `assets/composer-icon.svg` icons to `48x48` (`>= 48x48` OpenAI Codex minimum).
- **OpenCode Dual V1 + V2 Support:** Rewrote `.opencode/plugins/marketplace.js` and `index.js` with zero runtime dependencies (V1 `config` hook + V2 `2.0.4+` `ctx.skill.transform`), guarded `prepare` for safe remote `git+https://...` installs, and added unit tests.
- **OpenAI Codex Skills-Only Packager:** Added `pnpm run package:codex` (`scripts/package-codex-zip.ts`) generating verified skills-only ZIP archives (`dist/codex/*.zip`) ready for `platform.openai.com/plugins`.
- **Plugin Patch Releases:** Shipped `kosmos/v0.1.1`, `morpho/v0.2.1` (following the 10-skill kernel restructuring in `morpho/v0.2.0`), and `hephaestus/v0.1.1`.

## v0.1.0 (2026-12-28)

### Highlights

- **Organon Multi-Provider Marketplace (`organon` v0.1.0):** Clean initial release distributing harness-agnostic skill suites across Claude (Code & Cowork), OpenAI Codex (GPT), Google Antigravity, Cursor, Kimi Code, OpenCode (`OrganonPlugin`), and Agent Plugins 1.0 (`plugin.json` + `mcp.json`).
- **Kosmos (`kosmos/v0.1.0`, `productivity`, 10 skills):** Personal productivity and knowledge management suite integrating GTD, PARA, CODE, Inbox/Intake processing, MoSCoW prioritization, task writing, global file/folder naming, Notion workflow, two-phase Notion workspace initialization (`assets/notion-blueprint.json`), and read-only cross-layer integrity auditing (`I01`–`I46`) with hosted Notion MCP (`https://mcp.notion.com/mcp`).
- **Morpho (`morpho/v0.1.0`, `design`, 15 commands):** Technology-agnostic UI/UX, UX research and synthesis, UX microcopy, W3C DTCG 2025.10 design system engineering, perceptual OKLCH harmonies, WCAG 2.2 + APCA `0.0.98G-4g` dual-gate accessibility auditing, platform-gated HTML prototyping, reduced-motion-safe motion engineering, and interface boundary stress testing.
- **Hephaestus (`hephaestus/v0.1.0`, `development`, 16 skills):** Stack-agnostic software engineering lifecycle suite covering requirements discovery, living codebase context, architecture and ADR authoring, git worktree isolation, parallel-ready planning, traceable test matrices, disciplined execution, TDD, systematic debugging, independent code review, evidence-based verification, pull request delivery, codebase auditing, and skill authoring.
- **Dual-Track Versioning & Automated Verification:** Independent plugin releases (`<plugin>/vX.Y.Z` reading `plugins/<plugin>/CHANGELOG.md`) and marketplace root releases (`vX.Y.Z` reading `RELEASE-NOTES.md`), unified `pnpm run check:all` (`scripts/check-plugins.ts`), `lefthook` pre-commit/pre-push parity, and GitHub Actions CI (`Quality & Validation`, `Plugin Validators`, `Actionlint`, `Secret Scanning`, `Link Checker`).
