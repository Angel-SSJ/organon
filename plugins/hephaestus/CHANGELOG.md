# Changelog

## 0.1.1 (2026-12-29)

### Fixed

- **Icons & cross-provider rasterization:** Tightened `assets/logo.svg` framing with inline static hex fills (removing `<style>` CSS variables so `claude plugin validate --profile directory --strict` and Cursor's CDN rasterizer pass cleanly) and added a `48x48` optical `assets/composer-icon.svg` for OpenAI Codex (`>= 48x48`).
- **Claude Directory readiness:** Added `author.url`, `documentationUrl`, `supportUrl`, and `privacyPolicyUrl` in `.claude-plugin/plugin.json` and removed the unused empty `mcpServers` pointer.
- **OpenAI Codex, Cursor, Antigravity, Kimi & Agent Plugins 1.0:** Updated Codex category to canonical `"Developer Tools"`, removed unused `"hooks": {}` and empty `mcpServers`, and added `extensions["com.openai"].onboardingSkill` (`using-hephaestus`); added `author.url` in Antigravity; added `icon`, `interface.iconUrl`, and `sessionStart` (`using-hephaestus`) in Kimi; cleaned disallowed root keys from `plugin.json`.

## 0.1.0 (2026-12-28)

- Package skeleton, static package validator (`validate-package.py`), and deterministic artifact/gate checker (`hephaestus_check.py`).
- Checker gates: `links`, `gate design`, `gate plan` (including `ORCHESTRATION.md` backlogs, backlinks, and disjoint file ownership), `gate pr` (single `MATRIX.md` and full `ORCHESTRATION.md`), `gate worktree-remove` (GitHub `gh` and GitLab `glab` forge detection), and `freshness`.
- Complete 16-skill SDLC suite:
  - A (Foundation/Discovery/Context/Design): `using-hephaestus`, `discovering-requirements`, `surveying-codebase`, `designing-architecture`.
  - B (Worktrees/Planning/Test Matrices): `managing-worktrees`, `planning-work`, `designing-test-matrices`.
  - C (Execution/Restraint/TDD/Debugging): `executing-plans`, `coding-with-restraint`, `driving-tests-first`, `debugging-systematically`.
  - D (Review/Verification/Delivery/Audits): `reviewing-code`, `verifying-before-completion`, `delivering-pull-requests`, `auditing-codebase`.
  - Side entry (Skill Authoring): `writing-skills` (`SKL`).
