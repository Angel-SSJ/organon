# Changelog

## 0.2.1 (2026-12-29)

### Fixed

- **Icons & cross-provider rasterization:** Tightened `assets/logo.svg` framing with inline static hex fills (removing `<style>` CSS variables so `claude plugin validate --profile directory --strict` and Cursor's CDN rasterizer pass cleanly) and added a `48x48` optical `assets/composer-icon.svg` for OpenAI Codex (`>= 48x48`).
- **Claude Directory readiness:** Added `author.url`, `documentationUrl`, `supportUrl`, and `privacyPolicyUrl` in `.claude-plugin/plugin.json` and removed the unused empty `mcpServers` pointer.
- **OpenAI Codex, Cursor, Antigravity, Kimi & Agent Plugins 1.0:** Updated Codex category to canonical `"Creativity"`, removed unused `"hooks": {}` and empty `mcpServers`, and added `extensions["com.openai"].onboardingSkill` (`using-morpho`); added `author.url` and tightened `suggestedPrompts` in Antigravity; synced Cursor `keywords`; added `icon`, `interface.iconUrl`, and `sessionStart` (`using-morpho`) in Kimi; cleaned disallowed root keys from `plugin.json` and updated `scripts/validate-package.py`.

## 0.2.0 (2026-12-29)

### Changed

- **Restructured from 15 skills to 10 Hephaestus-style domain skills** across four phases (`using-morpho`, `designing-experiences`, `writing-ux-copy`, `building-design-systems`, `crafting-interfaces`, `designing-interactions`, `engineering-motion`, `prototyping-flows`, `auditing-interfaces`, `stress-testing-interfaces`), consolidating seven fragmented motion skills into `engineering-motion` (6 explicit modes) and retiring vendor-named `apple-design` in favor of symmetric Web / iOS (Apple HIG) / Android (Material) idioms.
- **Centralized shared kernel in `skills/using-morpho/`:** Consolidated all shared references (`> 2` skills), shared JSON schemas/assets, HTML viewer templates, and the single deterministic Python runtime (`scripts/morpho.py` + `morpho_runtime/`), reducing `skills/` from ~398 duplicated files to 64 canonical files with zero runtime duplication.
- **Updated `scripts/validate-package.py`:** Validates the 10-skill inventory, enforces local-or-kernel (`../using-morpho/{references,assets,templates,scripts}/...`) link hygiene while blocking sibling cross-links, and updates all negative self-test cases.

### Added

- **New domain skills:** `designing-interactions` (Saffer 4-part microinteractions, 11-state control matrices, refused vs. unknown-outcome honesty, Norman affordances/signifiers/mappings/constraints, tactile gesture parity) and `auditing-interfaces` (standalone strictly read-only usability heuristics, WCAG 2.2 + APCA dual-gate accessibility, dark-pattern/ethical auditing, visual/typography craft, and cultural UX).
- **Integrated craft & discovery references:** `cognitive-interaction-model.md`, `ethical-ux.md`, `typography-craft.md` (kernel); `lean-discovery.md` (`designing-experiences`); `data-visualization.md` (`crafting-interfaces`); `microinteractions.md` (`designing-interactions`); `usability-heuristics.md` (`auditing-interfaces`); `boundary-stress-matrix.md` (`stress-testing-interfaces`).
- **Additive rules (`ruleRevision: "1.1.0"`):** `I01`–`I06` (interaction/microinteraction state and error-tolerance rules) and `E01`–`E03` (ethical UX Asymmetry, Deception, and honest defaults/disclosure rules) in `skills/using-morpho/assets/rules.json`.

## 0.1.0 (2026-12-28)

### Added

- Complete fifteen-command technology-agnostic design, UI/UX, copy, prototyping, motion engineering, and boundary stress-testing suite (`using-morpho`, `design-system`, `prototype`, `design-engineering`, `ux-design`, `ux-copy`, `animation-vocabulary`, `animate`, `choreograph`, `apple-design`, `review-animations`, `find-opportunities`, `improve-animations`, `remove-animations`, `break-ui`).
- Deterministic Python stdlib runtime (`scripts/morpho.py`) with W3C DTCG 2025.10 schema validation, perceptual `OKLCH <-> sRGB` gamut mapping (Tonal, Carbon, Radix harmonies), dual-gate WCAG 2.2 AA/AAA + APCA `0.0.98G-4g` accessibility checks, staged preimage transaction journals with rollback recovery, and offline copy linting (`lint-copy`).
- Structured UX research planning, evidence-based synthesis (`U01`–`U04`), microcopy craft, platform-gated (`web`, `android`, `ios`) HTML prototyping, reduced-motion-safe animation engineering (`M01`–`M08`), and realistic boundary stress testing.
- Multi-provider manifests for Claude, OpenAI Codex, Google Antigravity, Cursor, Kimi Code, OpenCode, and Agent Plugins 1.0 (`plugin.json` + `mcp.json`), SHA-256 `resource-manifest.json`, standalone validator (`scripts/validate-package.py --self-test`), ten reference examples (`assets/examples/`), and Organon documentation (`README.md`, `GUIDE.md`, `assets/banner.svg`).
