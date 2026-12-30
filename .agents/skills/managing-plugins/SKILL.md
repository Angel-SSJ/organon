---
name: managing-plugins
description: Use when creating, auditing, updating, or deleting/deprecating an Organon plugin, syncing multi-provider manifests or Codex ZIP metadata, wiring validators and linter exclusions, or maintaining per-plugin documentation templates.
---

## Overview

Manage the full Create, Read/Audit, Update, and Delete/Deprecate lifecycle of Organon plugins across all 6 native providers, Agent Plugins 1.0, Codex ZIP packaging, validators, and documentation templates.

## Gates

- **CRUD-01** Worktree isolation: perform every tracked plugin edit (Create, Update, Delete/Deprecate) inside a linked git worktree on `plugin/<id>` or `feat/<slug>`—never directly on `main`.
- **CRUD-02** Multi-provider and Codex parity (`references/provider-matrix.md`): keep all 6 manifests (`plugin.json` without `homepage`, `.antigravity-plugin`, `.claude-plugin`, `.codex-plugin`, `.cursor-plugin`, `.kimi-plugin`), MCP configs (`mcp.json` with `$schema`, `.mcp.json`, `mcp_config.json`), and Codex ZIP limits (`OPENAI_CANONICAL_CATEGORIES` Title Case, `<= 30` char `displayName`/`shortDescription`, `./`-prefixed square SVGs, `<= 25` keywords, `<= 3` `defaultPrompt` `<= 128` chars) valid and synchronized.
- **CRUD-03** Format-before-hash and full verification (`references/testing-and-validators.md`): before computing or verifying SHA-256 digests (`resource-manifest.json`), normalize CRLF to LF and run `pnpm run format` FIRST, then regenerate SHA-256 hashes, then run `pnpm run check:all` and `pnpm run package:codex -- --plugin <id>`. Run both `python plugins/<id>/scripts/validate-package.py` and `--self-test`.
- **CRUD-04** Documentation integrity (`references/documentation-contract.md`): author zero-emoji English `README.md`, `GUIDE.md`, `.antigravity-plugin/README.md`, `CHANGELOG.md`, and `SOURCES.md` from `assets/*-template.md`; forbid all external skill collection references.
- **CRUD-05** Delete/Deprecate completeness (`references/crud-checklists.md`): remove `plugins/<id>/`, all 4 root catalogs, `docs/CATALOG.md`, `README.md`, `PRIVACY.md`, `assets/banner.svg` pill, hardcoded test assertions (`tests/opencode-plugin.test.ts`, `tests/package-codex-zip.test.ts`), `biome.json`/`tsconfig.json` exclusions, and local/remote `plugin/<id>` branch; NEVER delete historical `<plugin>/v*` git tags or GitHub Releases (preserve as archive).
- **CRUD-06** SVG asset delegation: for creating or redesigning `assets/logo.svg` or `assets/banner.svg`, delegate to `organic-figures-svg` and format resulting SVGs with Biome.

## Recipe

1. Open or confirm a linked git worktree (`CRUD-01`).
2. Load `references/crud-checklists.md` and select the operation: **Create** (`pnpm run plugin:new`), **Read/Audit** (`pnpm run check:all`), **Update**, or **Delete/Deprecate** (`CRUD-05`).
3. Apply provider and Codex ZIP rules (`references/provider-matrix.md`, `CRUD-02`) and sync docs from `assets/*-template.md` (`references/documentation-contract.md`, `CRUD-04`).
4. Delegate any logo/banner SVG work (`CRUD-06`).
5. Normalize LF, run `pnpm run format`, regenerate `resource-manifest.json` SHA-256 hashes if present, then run `pnpm run check:all` and `pnpm run package:codex -- --plugin <id>` (`CRUD-03`).

## Output contract

Deliver verified plugin files, synchronized root catalogs/docs/tests, passing `pnpm run check:all` and `pnpm run package:codex` output, and zero tracked `__pycache__`/`.pyc` artifacts.

## Pressure traps

| Excuse | Binding response |
|---|---|
| "1-line tweak; skip rehash and `package:codex`" | Normalize LF, run `pnpm run format`, rehash, then `pnpm run check:all` and `package:codex` (`CRUD-03`). |
| "Delete `kosmos/v*` tags to keep GitHub clean" | Forbidden (`CRUD-05`); preserve historical `<plugin>/v*` tags and GitHub Releases as archive. |
| "Just `rm -rf plugins/<id>` on `main`" | Worktree first (`CRUD-01`) and complete all 7 Delete touchpoints (`CRUD-05`). |
| "Lowercase category in `.codex-plugin/plugin.json`" | Codex requires Title Case `OPENAI_CANONICAL_CATEGORIES` (`CRUD-02`). |

## Red flags

- Editing directly on `main` or computing SHA-256 hashes before `pnpm run format`.
- Omitting `PRIVACY.md`, `tests/*.test.ts`, or `biome.json`/`tsconfig.json` during plugin deletion.
- Writing emojis, external skill repo mentions, or bare `./scripts/` paths.

## Handoff

REQUIRED SUB-SKILL: `organic-figures-svg` (for SVG logos and banners)
REQUIRED SUB-SKILL: `managing-worktrees` (before tracked edits)
Next: `deploying-organon` (for branching, dual-track releases, and live CI verification)
