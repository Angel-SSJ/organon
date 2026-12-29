# Morpho Plugin (`morpho`)

Technology-agnostic plugin suite (`v0.1.0`) for UI/UX definition, research synthesis, UX copywriting, W3C DTCG 2025.10 design systems, OKLCH palette/harmony math, WCAG 2.2 + APCA `0.0.98G-4g` dual-gate auditing, platform-gated HTML prototypes, interactive motion engineering, and realistic UI stress testing.

## Metadata

- **Name:** `morpho`
- **Display Name:** `Morpho`
- **Version:** `0.1.0`
- **Category:** `design`
- **License:** `MIT`
- **Providers:** Agent Plugins 1.0 (`plugin.json`, `mcp.json`), Antigravity, Claude, Codex, Cursor, Kimi Code

## Fifteen Commands

| Command                | Mode                                                 | Core Scope                                                                                                                       |
| :--------------------- | :--------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------- |
| `design-system`        | Mutating / Read-only `audit`                         | Full or selected-layer system creation, cascade updates, read-only audits, and component maintenance                             |
| `prototype`            | Mutating / Read-only `audit`                         | Platform-gated (`web` / `android` / `ios`) interactive HTML prototypes and component showcase matrices                           |
| `design-engineering`   | Mutating / Read-only `audit`                         | Stack-neutral UI implementation, existing-app adoption, and standalone accessibility auditing                                    |
| `ux-design`            | Conceptual / Study Plan / Synthesis / Audit / Update | User journeys, information architecture, flows, content/feedback, study planning, interview guides, and evidence-based synthesis |
| `ux-copy`              | Read-only Proposal / Authorized Edit                 | Interface microcopy, CTAs, error messages, empty states, confirmation dialogs, voice/tone alternatives, and localization notes   |
| `animation-vocabulary` | Read-only                                            | Motion terminology definitions, distinctions, and command handoff                                                                |
| `using-morpho`         | Read-only                                            | Router across all fifteen actual commands without auto-executing unrelated work                                                  |
| `animate`              | Mutating                                             | Single interruptible, token-bound, reduced-motion-safe motion interaction                                                        |
| `choreograph`          | Mutating                                             | Coordinated multi-element sequences with dependency graphs and `t=0` usability                                                   |
| `apple-design`         | Mutating                                             | Fluid direct manipulation, reduced motion/transparency, and native verification honesty                                          |
| `review-animations`    | Read-only                                            | Evidence-rich verdict (`approved`, `changes-required`, `blocked-by-missing-evidence`)                                            |
| `find-opportunities`   | Read-only                                            | Prioritized motion opportunities plus explicit rejections where instant transitions belong                                       |
| `improve-animations`   | Audit / Plan / Scoped Repair                         | Baseline preservation, actionable project plans, authorized repairs, and per-finding retests                                     |
| `remove-animations`    | Audit / Scoped Removal                               | Subtractive removal preserving semantic state, completion-event independence, focus, and consumers                               |
| `break-ui`             | Reproduce / Audit / Repair / Retest                  | Realistic worst-case boundary testing, domain-rule preservation, fixes, and ordinary-input regression                            |

## Artifact Layout & Runtime CLI

Generated design, UX, motion, component, prototype, and audit outputs live under `docs/morpho/`. Each autonomous skill bundles its declared references, schemas, templates, and deterministic Python runtime (`python scripts/morpho.py <subcommand> --workdir <dir>`).

## Package Validation

```bash
python scripts/validate-package.py
python scripts/validate-package.py --self-test
```
