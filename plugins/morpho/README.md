![Morpho banner](./assets/banner.svg)

# Morpho

**Morpho** (`morpho`, v0.1.0) is a technology-agnostic fifteen-command plugin suite for UI/UX design, UX research and synthesis, UX microcopy, W3C DTCG 2025.10 design systems, perceptual OKLCH color harmonies, WCAG 2.2 + APCA dual-gate accessibility auditing, platform-gated HTML prototyping, motion engineering, and realistic interface boundary stress testing.

## Table of Contents

- [How It Works](#how-it-works)
  - [Deterministic Runtime and Artifact Layout](#deterministic-runtime-and-artifact-layout)
  - [Bundled Commands](#bundled-commands)
  - [Standards and Guardrails](#standards-and-guardrails)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation by Provider](#installation-by-provider)
  - [Package Verification](#package-verification)
- [Workflows](#workflows)
  - [End-to-End Design System Creation](#end-to-end-design-system-creation)
  - [UX Discovery, Copy, and Platform-Gated Prototyping](#ux-discovery-copy-and-platform-gated-prototyping)
  - [Standalone Accessibility and System Audits](#standalone-accessibility-and-system-audits)
  - [Motion Engineering and Refactoring](#motion-engineering-and-refactoring)
  - [Boundary Stress Testing](#boundary-stress-testing)
- [Additional Documentation](#additional-documentation)
- [License](#license)

---

## How It Works

### Deterministic Runtime and Artifact Layout

Morpho organizes generated design, UX, component, prototype, motion, and audit deliverables under `docs/morpho/` in the target workspace. Each autonomous skill bundles its own references, JSON schemas, templates, and deterministic Python runtime (`python scripts/morpho.py <subcommand> --workdir <dir>`), using staged preimage transaction journals and rollback recovery so partial failures never corrupt design artifacts.

### Bundled Commands

| Command                | Mode                                   | Core Scope                                                                                                                              |
| :--------------------- | :------------------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------- |
| `using-morpho`         | Read-only                              | Routes requests to the right command or short multi-command sequence without auto-running unrelated work.                               |
| `design-system`        | Mutating / Read-only `audit`           | Full or selected-layer W3C DTCG 2025.10 creation, cascade updates, token-pure component maintenance, and read-only audits.              |
| `prototype`            | Mutating / Read-only `audit`           | Explicit platform-gated (`web`, `android`, `ios`) interactive HTML prototypes and component showcase matrices.                          |
| `design-engineering`   | Mutating / Read-only `audit`           | Stack-neutral UI/UX implementation, existing-app adoption, and standalone accessibility auditing.                                       |
| `ux-design`            | Conceptual / Study / Synthesis / Audit | User journeys, information architecture, flows, feedback states, usability study plans, interview guides, and evidence-based synthesis. |
| `ux-copy`              | Read-only Proposal / Authorized Edit   | Interface microcopy, CTAs, error messages, empty states, confirmation dialogs, voice/tone options, and localization notes.              |
| `animation-vocabulary` | Read-only                              | Motion terminology definitions, distinctions, and next-command routing.                                                                 |
| `animate`              | Mutating                               | Single purposeful, interruptible, token-bound, reduced-motion-safe interaction.                                                         |
| `choreograph`          | Mutating                               | Coordinated multi-element motion sequences with dependency graphs and immediate (`t=0`) usability.                                      |
| `apple-design`         | Mutating                               | Direct-manipulation gestures, spring physics, reduced transparency/motion, and native accessibility parity.                             |
| `review-animations`    | Read-only                              | Evidence-based motion review returning `approved`, `changes-required`, or `blocked-by-missing-evidence`.                                |
| `find-opportunities`   | Read-only                              | High-leverage motion scan plus explicit exclusions where instant transitions belong.                                                    |
| `improve-animations`   | Audit / Plan / Scoped Repair           | Baseline preservation, actionable repair plans, authorized fixes, and per-finding retests.                                              |
| `remove-animations`    | Audit / Scoped Removal                 | Subtractive animation removal preserving semantic feedback, cleanup, focus management, and shared tokens.                               |
| `break-ui`             | Reproduce / Audit / Repair / Retest    | Worst-case realistic UI stress testing, reproduction, targeted fixes, and ordinary-input regression retests.                            |

### Standards and Guardrails

- **W3C DTCG `2025.10`:** Conformance verified against the bundled schema (`format.schema.json`), three-tier token hierarchy (`Primitive -> Semantic -> Component`), and acyclic alias DAG validation.
- **Perceptual Color Math:** `OKLCH <-> sRGB` binary-search gamut mapping supporting Material Tonal (13-step), IBM Carbon (10-step), and Radix (12-step Light/Dark) palette systems.
- **Dual-Gate Accessibility:** Evaluates WCAG 2.2 AA/AAA unrounded contrast ratios alongside APCA-W3 `0.0.98G-4g` polarity contrast (`Lc`), focus appearance (`SC 2.4.11`-`2.4.13`), target sizing (`SC 2.5.5`/`2.5.8`), and reduced motion (`SC 2.3.3`).
- **Strict Evidence Integrity:** Read-only audits never modify source files and separate confirmed defects from intentional non-defects.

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

1. Run `design-system` to gather foundation parameters, generate perceptual OKLCH light/dark scales, and write `design-tokens.json`, `DESIGN.md`, `DESIGN.html`, and `registry.json` under `docs/morpho/`.
2. Evolve specific layers safely with `design-system` updates, backed by pre-persistence WCAG/APCA regression checks and automatic transactional rollback.
3. Add token-bound components with Light/Dark and interactive state showcases via `design-system` or `prototype`.

### UX Discovery, Copy, and Platform-Gated Prototyping

1. Frame user journeys, information architecture, edge/error states, and usability studies with `ux-design`.
2. Draft or audit buttons, empty states, dialogs, and error messages with `ux-copy`.
3. Build interactive HTML prototypes locked to an explicit target platform (`web`, `android`, or `ios`) with `prototype`.

### Standalone Accessibility and System Audits

1. Run `design-engineering` on an existing application to obtain a read-only WCAG 2.2 + APCA audit without altering code.
2. Run `design-system` in `audit` mode to generate versioned layer-by-layer structural reports (`00-comprehensive-summary` through numbered layer findings) under `docs/morpho/audits/`.

### Motion Engineering and Refactoring

1. Scan an interface with `find-opportunities` to separate places where motion clarifies spatial relationships from actions that must stay instant.
2. Implement focused interactions with `animate`, `choreograph`, or `apple-design`, then validate with `review-animations`.
3. Repair or strip overly aggressive animations cleanly using `improve-animations` or `remove-animations`.

### Boundary Stress Testing

Use `break-ui` to test interfaces against realistic worst-case inputs—extreme text lengths, narrow viewports, missing data, keyboard-only navigation, slow states, and localization expansion—reproducing defects, applying targeted fixes, and verifying ordinary inputs remain intact.

---

## Additional Documentation

- Technical package specification: [GUIDE.md](./GUIDE.md)
- Migration from legacy `design-system`: [MIGRATION.md](./MIGRATION.md)
- Release history: [CHANGELOG.md](./CHANGELOG.md)
- Technical sources and standards: [SOURCES.md](./SOURCES.md)
- Third-party notices: [THIRD-PARTY-NOTICES.md](./THIRD-PARTY-NOTICES.md)
- Reference examples: [assets/examples/](./assets/examples/)

## License

MIT License. Copyright (c) 2026 Angel Ramirez. See [LICENSE](./LICENSE).
