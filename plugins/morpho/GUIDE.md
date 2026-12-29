# Morpho Plugin (`morpho`)

Technology-agnostic ten-skill plugin suite (`v0.2.1`) for Lean UX discovery, UX research synthesis, microcopy, W3C DTCG 2025.10 design systems, OKLCH palette/harmony math, Refactoring UI & typography craft, microinteractions & cognitive interaction design, unified motion engineering, platform-gated HTML prototyping, holistic read-only auditing (usability heuristics, WCAG 2.2 + APCA `0.0.98G-4g`, dark patterns, cultural UX), and realistic UI boundary stress testing.

## Metadata

- **Name:** `morpho`
- **Display Name:** `Morpho`
- **Version:** `0.2.1`
- **Category:** `design`
- **License:** `MIT`
- **Providers:** Agent Plugins 1.0 (`plugin.json`, `mcp.json`), Antigravity, Claude, Codex, Cursor, Kimi Code

## Ten Skills Across Four Phases

| Phase      | Skill                       | Mode                                                                           | Core Scope                                                                                                                                                                                                 |
| :--------- | :-------------------------- | :----------------------------------------------------------------------------- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Foundation | `using-morpho`              | Read-only                                                                      | Router + shared kernel hosting common references, rules (`D01`–`D32`, `M01`–`M08`, `P01`–`P06`, `U01`–`U06`, `B01`–`B04`, `I01`–`I06`, `E01`–`E03`), schemas, templates, and single Python runtime         |
| Phase A    | `designing-experiences`     | Conceptual / Lean Discovery / Study Plan / Synthesis / Update                  | Journeys, IA, flows, Lean UX assumption mapping, hypotheses, experiment ladder, Design Studio, Norman Conceptual Models, study plans, and evidence-based synthesis                                         |
| Phase A    | `writing-ux-copy`           | Read-only Proposal / Authorized Edit                                           | Microcopy, CTAs, error/empty/loading states, action-labeled confirmations, Krug brevity, anti-slop `lint-copy`, voice/tone alternatives, and localization notes                                            |
| Phase B    | `building-design-systems`   | Mutating / Read-only `audit`                                                   | Full or selected-layer W3C DTCG 2025.10 creation, cascade updates, DTCG audits, and sole canonical ownership of 5-tab component showcases                                                                  |
| Phase B    | `crafting-interfaces`       | Mutating / Adoption                                                            | Refactoring UI visual hierarchy, typography craft, dark-mode elevation, tables/data visualization, symmetric Web/iOS/Android visual idioms, app adoption, and stack-neutral UI implementation              |
| Phase B    | `designing-interactions`    | Spec / Implement / Refine                                                      | Saffer 4-part microinteractions, 11-state control matrices, refused vs. unknown-outcome honesty, Undo matching, Norman affordances/signifiers/mappings/constraints, and tactile gestures with `M06` parity |
| Phase B    | `engineering-motion`        | `vocabulary` / `opportunities` / `implement` / `review` / `improve` / `remove` | Unified motion engineering: canonical vocabulary, `0ms` restraint scans, single/FLIP/choreography/spring motion, read-only review, baseline-preserving repair, and safe removal                            |
| Phase C    | `prototyping-flows`         | Mutating / Read-only `audit`                                                   | Explicit platform-gated (`web` / `android` / `ios`) interactive HTML flow prototypes in the 3-tab shell (`P01`–`P06`)                                                                                      |
| Phase C    | `auditing-interfaces`       | Strictly Read-only                                                             | Standalone auditing across Nielsen/Krug/Norman heuristics (0–4 severity), WCAG 2.2 + APCA dual-gate accessibility, dark patterns/ethics, visual/typography craft, and cultural UX                          |
| Phase C    | `stress-testing-interfaces` | Reproduce / Audit / Repair / Retest                                            | Synthetic worst-case boundary stress testing, domain-rule preservation (`B02`), targeted fixes, and ordinary-input regression retests (`B01`–`B04`)                                                        |

## Kernel Architecture, Artifact Layout & Runtime CLI

Generated workspace outputs live under `docs/morpho/` (`submissions/`, `components/`, `prototypes/`, `ux/`, `motion/`, `guidelines/`, `audits/`, `registry.json`). All sibling skills declare `REQUIRED BACKGROUND: using-morpho` and invoke the single canonical Python runtime at `skills/using-morpho/scripts/morpho.py` (`python ../using-morpho/scripts/morpho.py <subcommand> --workdir <dir>`), eliminating runtime and reference duplication across skills.

## Package Validation

```bash
python scripts/validate-package.py
python scripts/validate-package.py --self-test
```
