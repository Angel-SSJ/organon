![Morpho banner](./assets/banner.svg)

# Morpho

**Morpho** (`morpho`, v0.2.0) is a technology-agnostic ten-skill plugin suite for Lean UX discovery, UX research and synthesis, microcopy, W3C DTCG 2025.10 design systems, perceptual OKLCH color harmonies, visual and typographic craft, microinteractions and cognitive interaction design, unified motion engineering, platform-gated HTML prototyping, holistic usability/WCAG 2.2 + APCA/dark-pattern auditing, and realistic interface boundary stress testing.

## Table of Contents

- [How It Works](#how-it-works)
  - [Centralized Kernel and Artifact Layout](#centralized-kernel-and-artifact-layout)
  - [Bundled Skills](#bundled-skills)
  - [Standards and Guardrails](#standards-and-guardrails)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation by Provider](#installation-by-provider)
  - [Package Verification](#package-verification)
- [Workflows](#workflows)
  - [End-to-End Design System Creation](#end-to-end-design-system-creation)
  - [Lean Discovery, Microcopy, and Platform-Gated Prototyping](#lean-discovery-microcopy-and-platform-gated-prototyping)
  - [Visual Craft, Microinteractions, and Motion Engineering](#visual-craft-microinteractions-and-motion-engineering)
  - [Standalone Holistic Audits and Boundary Stress Testing](#standalone-holistic-audits-and-boundary-stress-testing)
- [Additional Documentation](#additional-documentation)
- [License](#license)

---

## How It Works

### Centralized Kernel and Artifact Layout

Morpho organizes generated design, UX, component, prototype, motion, and audit deliverables under `docs/morpho/` in the target workspace. All shared references, JSON schemas, templates, and the single deterministic Python runtime (`python skills/using-morpho/scripts/morpho.py <subcommand> --workdir <dir>`) live inside the `using-morpho` foundation kernel with zero duplicated runtime copies, using staged preimage transaction journals and rollback recovery so partial failures never corrupt artifacts.

### Bundled Skills

| Phase      | Skill                       | Mode                                                                                | Core Scope                                                                                                                                                                                                                                  |
| :--------- | :-------------------------- | :---------------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| Foundation | `using-morpho`              | Read-only                                                                           | Shared kernel and router directing tasks to the right skill or short sequence without auto-running unrelated work.                                                                                                                          |
| Phase A    | `designing-experiences`     | Conceptual / Lean Discovery / Study / Synthesis / Update                            | User journeys, IA, flows, Lean UX assumption mapping, testable hypotheses, experiment ladder, Design Studio, usability study plans, and evidence-based synthesis.                                                                           |
| Phase A    | `writing-ux-copy`           | Read-only Proposal / Authorized Edit                                                | Interface microcopy, CTAs, error/empty/loading states, action-labeled confirmations, Krug brevity, anti-slop `lint-copy`, voice/tone alternatives, and localization notes.                                                                  |
| Phase B    | `building-design-systems`   | Mutating / Read-only `audit`                                                        | Full or selected-layer W3C DTCG 2025.10 creation, OKLCH harmonies, cascade updates, DTCG structural audits, and token-bound 5-tab component showcases.                                                                                      |
| Phase B    | `crafting-interfaces`       | Mutating / Adoption                                                                 | Refactoring UI visual hierarchy, typography craft, dark-mode elevation, tables/data visualization, symmetric Web/iOS/Android idioms, existing-app adoption, and stack-neutral UI implementation.                                            |
| Phase B    | `designing-interactions`    | Spec / Implement / Refine                                                           | Saffer 4-part microinteractions (Trigger/Rules/Feedback/Loops & Modes), control state matrices, refused vs. unknown-outcome honesty, Norman affordances/signifiers/mappings/constraints, and tactile gestures with keyboard/pointer parity. |
| Phase B    | `engineering-motion`        | 6 Modes (`vocabulary`, `opportunities`, `implement`, `review`, `improve`, `remove`) | Unified motion engineering covering naming, `0ms` restraint scans, single-control/FLIP/choreography/spring implementation, read-only review, baseline-preserving repair, and safe removal (`D23`, `M01`–`M08`).                             |
| Phase C    | `prototyping-flows`         | Mutating / Read-only `audit`                                                        | Explicit platform-gated (`web`, `android`, `ios`) interactive HTML flow prototypes in the 3-tab shell backed by a complete declared design system (`P01`–`P06`).                                                                            |
| Phase C    | `auditing-interfaces`       | Strictly Read-only                                                                  | Standalone auditing (no system prerequisite) across Nielsen/Krug/Norman heuristics (0–4 severity), WCAG 2.2 + APCA dual-gate accessibility, dark patterns/ethics, visual/typography craft, and cultural UX.                                 |
| Phase C    | `stress-testing-interfaces` | Reproduce / Audit / Repair / Retest                                                 | Worst-case synthetic UI boundary testing (long text, null/1-char names, 0/1/many counts, Postel vs. domain rules, RTL/CJK/emoji, 200% zoom, timeout/repeat-press), targeted fixes, and ordinary-input regression retests (`B01`–`B04`).     |

### Standards and Guardrails

- **W3C DTCG `2025.10`:** Conformance verified against the bundled schema (`format.schema.json`), three-tier token hierarchy (`Primitive -> Semantic -> Component`), and acyclic alias DAG validation.
- **Perceptual Color Math:** `OKLCH <-> sRGB` binary-search gamut mapping supporting Material Tonal (13-step), IBM Carbon (10-step), and Radix (12-step Light/Dark) palette approximations.
- **Dual-Gate Accessibility:** Evaluates WCAG 2.2 AA/AAA unrounded contrast ratios alongside APCA-W3 `0.0.98G-4g` polarity contrast (`Lc`), focus appearance (`SC 2.4.11`–`2.4.13`), target sizing (`SC 2.5.5`/`2.5.8`), non-color status cues (`SC 1.4.1`), and reduced motion (`SC 2.3.3`).
- **Cognitive, Interaction & Ethical Discipline:** Integrates Don Norman's Two Gulfs and Slips-vs-Mistakes model, Dan Saffer's 4-part microinteraction state completeness (`I01`–`I06`), Nielsen/Krug usability heuristics, and dark-pattern Asymmetry/Deception tests (`E01`–`E03`).
- **Strict Evidence Integrity:** Read-only audits never modify source files, separate confirmed defects from valid tradeoffs/non-defects, and never conflate static reads or browser previews with native device verification (`P06`, `M08`).

---

## Getting Started

### Prerequisites

- Python `>= 3.10` (standard library only; zero third-party packages required for the runtime CLI or package validator).
- No external MCP servers are required (`mcp.json`, `.mcp.json`, and `mcp_config.json` ship empty `mcpServers: {}`).

### Installation by Provider

- **Claude (Code and Cowork):**

  ```bash
  claude plugin marketplace add Angel-SSJ/organon
  claude plugin install morpho@organon
  ```

- **OpenAI Codex (GPT):**

  ```bash
  codex plugin marketplace add Angel-SSJ/organon
  codex plugin install morpho@organon
  ```

- **Google Antigravity:**

  ```bash
  agy plugin install https://github.com/Angel-SSJ/organon/tree/main/plugins/morpho
  ```

- **Cursor:** Add `https://github.com/Angel-SSJ/organon` in **Cursor Settings -> Plugins**, then enable `morpho`.
- **Kimi Code:** Run `/plugins marketplace https://raw.githubusercontent.com/Angel-SSJ/organon/main/.kimi-plugin/marketplace.json` and install `morpho`.
- **OpenCode:** Add `"organon@git+https://github.com/Angel-SSJ/organon.git"` to `opencode.json` (`plugins` in V2, `plugin` in V1).

### Package Verification

Run the standalone validator (including SHA-256 `resource-manifest.json` verification and negative self-tests) from `plugins/morpho/`:

```bash
python scripts/validate-package.py
python scripts/validate-package.py --self-test
```

---

## Workflows

### End-to-End Design System Creation

1. Run `building-design-systems` to gather foundation gates (`D01`–`D04`), generate perceptual OKLCH light/dark scales, and write `design-tokens.json`, `DESIGN.md`, `DESIGN.html`, and `registry.json` under `docs/morpho/`.
2. Evolve specific layers safely with `building-design-systems` updates backed by pre-persistence WCAG/APCA regression checks and automatic transactional rollback.
3. Build and maintain token-bound 5-tab component showcases (`Properties`, `Anatomy`, `Layout`, `Spacing`, `Behaviors`) directly in `building-design-systems`.

### Lean Discovery, Microcopy, and Platform-Gated Prototyping

1. Frame assumptions, testable hypotheses, experiments, journeys, IA, and usability studies with `designing-experiences`.
2. Draft, review, or lint buttons, error messages, empty states, and confirmations with `writing-ux-copy`.
3. Build interactive HTML flow prototypes locked to an explicit target platform (`web`, `android`, or `ios`) with `prototyping-flows`.

### Visual Craft, Microinteractions, and Motion Engineering

1. Refine visual hierarchy, typography, dark-mode elevation, tables/charts, or adopt an existing app baseline with `crafting-interfaces`.
2. Engineer control state matrices, Undo honesty, affordances/signifiers, and tactile gesture parity with `designing-interactions`.
3. Scan motion opportunities, implement single-control/FLIP/spring transitions, review, improve, or safely strip animations with `engineering-motion`.

### Standalone Holistic Audits and Boundary Stress Testing

1. Run `auditing-interfaces` on any existing app for a strictly read-only usability heuristic, WCAG 2.2 + APCA accessibility, dark-pattern, visual/typography, or cultural UX audit under `docs/morpho/audits/<YYYY-MM-DD>[-vN]/`.
2. Use `stress-testing-interfaces` to test interfaces against extreme synthetic inputs—overflowing text, null/1-char fields, RTL/CJK/emoji, 200% zoom, timeout/repeat-press states, and narrow touch targets—verifying both boundary fixes and ordinary-input baselines.

---

## Additional Documentation

- Technical package specification: [GUIDE.md](./GUIDE.md)
- Migration from `v0.1.0` and legacy `design-system`: [MIGRATION.md](./MIGRATION.md)
- Release history: [CHANGELOG.md](./CHANGELOG.md)
- Technical sources and standards: [SOURCES.md](./SOURCES.md)
- Third-party notices: [THIRD-PARTY-NOTICES.md](./THIRD-PARTY-NOTICES.md)
- Reference examples: [assets/examples/](./assets/examples/)

## License

MIT License. Copyright (c) 2026 Angel Ramirez. See [LICENSE](./LICENSE).
