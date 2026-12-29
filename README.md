![Organon banner](./assets/banner.svg)

# Organon

**Organon** (_Ὄργανον_ — an instrument for thinking and creating) is a cognitive and technical AI plugin suite curated by Angel Ramirez. It packages self-contained, harness-agnostic skill suites once under `plugins/<id>/` and publishes thin native manifests so the same instruments (`kosmos@organon`, `morpho@organon`, `hephaestus@organon`) install cleanly across **Claude (Code & Cowork)**, **OpenAI Codex (GPT)**, **Google Antigravity**, **Cursor**, **Kimi Code**, **OpenCode**, and **Agent Plugins 1.0** runtimes.

## Table of Contents

- [Available Plugins](#available-plugins)
- [How It Works](#how-it-works)
  - [Repository Architecture](#repository-architecture)
  - [Multi-Provider Compatibility](#multi-provider-compatibility)
  - [Self-Contained Plugin Design](#self-contained-plugin-design)
  - [Versioning and Releases](#versioning-and-releases)
- [Getting Started by Provider](#getting-started-by-provider)
  - [Claude (Code and Cowork)](#claude-code-and-cowork)
  - [OpenAI Codex (GPT)](#openai-codex-gpt)
  - [Google Antigravity](#google-antigravity)
  - [Cursor](#cursor)
  - [Kimi Code](#kimi-code)
  - [OpenCode](#opencode)
  - [Agent Plugins 1.0 (Portable)](#agent-plugins-10-portable)
- [Workflows](#workflows)
  - [End-to-End Product Delivery](#end-to-end-product-delivery)
  - [Personal Knowledge and Execution System](#personal-knowledge-and-execution-system)
  - [Design System and UI Hardening](#design-system-and-ui-hardening)
  - [Disciplined Software Engineering Lifecycle](#disciplined-software-engineering-lifecycle)
- [Repository Verification and Authoring](#repository-verification-and-authoring)
- [License](#license)

---

## Available Plugins

| Plugin                                                          | Version | Category       | Skills | Overview                                                                                                                                                                                                                                                                                                   |
| :-------------------------------------------------------------- | :------ | :------------- | :----- | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **[Kosmos](./plugins/kosmos/README.md)** (`kosmos`)             | `0.1.0` | `productivity` | 10     | Personal productivity and knowledge management suite integrating GTD, PARA, CODE, Inbox/Intake processing, MoSCoW prioritization, task writing, file/folder naming, Notion workflow, two-phase Notion initialization, and read-only cross-layer integrity auditing.                                        |
| **[Morpho](./plugins/morpho/README.md)** (`morpho`)             | `0.2.0` | `design`       | 10     | Technology-agnostic UI/UX suite covering Lean UX discovery, microcopy, W3C DTCG 2025.10 design systems, OKLCH harmonies, visual/typography craft, microinteractions, motion engineering, platform-gated prototyping, WCAG 2.2 + APCA & dark-pattern auditing, and UI stress testing.                       |
| **[Hephaestus](./plugins/hephaestus/README.md)** (`hephaestus`) | `0.1.0` | `development`  | 16     | Stack-agnostic software engineering lifecycle suite covering requirements discovery, living codebase context, architecture design, worktree isolation, parallel-ready planning, traceable test matrices, TDD, systematic debugging, code review, verification, pull requests, audits, and skill authoring. |

See [docs/CATALOG.md](./docs/CATALOG.md) for the condensed install reference.

---

## How It Works

### Repository Architecture

Organon follows a single-source-of-truth layout. Each plugin lives once under `plugins/<id>/` with harness-agnostic `skills/<skill>/SKILL.md` files (Agent Skills open specification) alongside lightweight provider manifests:

```text
organon/
├── .agents/
│   ├── plugins.json                 # Google Antigravity workspace discovery
│   └── plugins/marketplace.json     # OpenAI Codex marketplace catalog
├── .claude-plugin/marketplace.json  # Claude Code and Cowork marketplace catalog
├── .cursor-plugin/marketplace.json  # Cursor marketplace catalog
├── .kimi-plugin/marketplace.json    # Kimi Code marketplace catalog (v2)
├── .opencode/plugins/marketplace.js # OpenCode automatic skill directory discovery
├── index.js                         # OpenCode V2 root entrypoint (OrganonPlugin)
├── assets/
│   ├── logo.svg                     # Organon Celestial Astrolabe logo
│   └── banner.svg                   # Organon organic-figure banner
├── docs/                            # Authoring, provider, catalog, and release guides
├── schemas/                         # JSON Schemas for manifests, marketplaces, and enums
├── scripts/                         # Multi-format validator, version manager, and scaffolder
└── plugins/
    ├── kosmos/                      # Productivity and knowledge management (10 skills)
    ├── morpho/                      # Design systems, UI/UX, and motion (10 skills)
    └── hephaestus/                  # Software engineering lifecycle (16 skills)
```

### Multi-Provider Compatibility

Every plugin ships the same portable skill core with thin native manifests so no instruction files are duplicated per platform:

| Provider                   | Root Registry                      | Per-Plugin Manifest                               | MCP Config        |
| :------------------------- | :--------------------------------- | :------------------------------------------------ | :---------------- |
| **Claude (Code & Cowork)** | `.claude-plugin/marketplace.json`  | `.claude-plugin/plugin.json`                      | `.mcp.json`       |
| **OpenAI Codex (GPT)**     | `.agents/plugins/marketplace.json` | `.codex-plugin/plugin.json`                       | `.mcp.json`       |
| **Google Antigravity**     | `.agents/plugins.json`             | `.antigravity-plugin/plugin.json`                 | `mcp_config.json` |
| **Cursor**                 | `.cursor-plugin/marketplace.json`  | `.cursor-plugin/plugin.json`                      | `.mcp.json`       |
| **Kimi Code**              | `.kimi-plugin/marketplace.json`    | `.kimi-plugin/plugin.json`                        | `.mcp.json`       |
| **OpenCode**               | `package.json` + `index.js`        | Discovered via `.opencode/plugins/marketplace.js` | Runtime config    |
| **Agent Plugins 1.0**      | `plugins/<id>/`                    | `plugin.json`                                     | `mcp.json`        |

For provider-specific guardrails and schema details, read [docs/PROVIDERS.md](./docs/PROVIDERS.md) and [docs/README.antigravity.md](./docs/README.antigravity.md).

### Self-Contained Plugin Design

Each plugin in Organon is independently verifiable and portable:

- Skills bundle their own local references, schemas, templates, and deterministic stdlib scripts, avoiding fragile cross-plugin dependencies.
- Every plugin includes a standalone `scripts/validate-package.py` (with `--self-test` negative checks) executed automatically in CI alongside the repository-level `pnpm run check` suite.
- Instructions use abstract tool actions rather than hardcoding provider-specific tool names.

### Versioning and Releases

Organon uses independent semantic versioning per plugin plus a root marketplace version:

- **Plugin releases** use scoped tags (`kosmos/v0.1.0`, `morpho/v0.1.0`, `hephaestus/v0.1.0`) and publish GitHub Releases automatically from `plugins/<id>/CHANGELOG.md`.
- **Marketplace releases** use root tags (`v0.1.0`) and publish GitHub Releases from [RELEASE-NOTES.md](./RELEASE-NOTES.md).

See [docs/RELEASING.md](./docs/RELEASING.md) for the release and branching protocol.

---

## Getting Started by Provider

### Claude (Code and Cowork)

Add Organon as a plugin marketplace, then install individual plugins:

```bash
claude plugin marketplace add Angel-SSJ/organon
claude plugin install kosmos@organon
claude plugin install morpho@organon
claude plugin install hephaestus@organon
```

To pull updates after a plugin version bump:

```bash
claude plugin update kosmos@organon
```

### OpenAI Codex (GPT)

Register Organon in Codex and install the plugins you need:

```bash
codex plugin marketplace add Angel-SSJ/organon --ref main --sparse .agents/plugins --sparse plugins
codex plugin add kosmos@organon
codex plugin add morpho@organon
codex plugin add hephaestus@organon
```

To generate clean skills-only ZIP archives for uploading to the [OpenAI Plugin Directory](https://platform.openai.com/plugins), run `pnpm run package:codex` (outputs to `dist/codex/`).

### Google Antigravity

Install any plugin directly from its GitHub subfolder without cloning:

```bash
agy plugin install https://github.com/Angel-SSJ/organon/tree/main/plugins/kosmos
agy plugin install https://github.com/Angel-SSJ/organon/tree/main/plugins/morpho
agy plugin install https://github.com/Angel-SSJ/organon/tree/main/plugins/hephaestus
```

Or clone locally and install or validate from disk:

```bash
git clone https://github.com/Angel-SSJ/organon.git
agy plugin validate ./organon/plugins/kosmos
agy plugin install ./organon/plugins/kosmos
```

When opening the cloned repository directly as a workspace, `.agents/plugins.json` automatically discovers all plugins under `plugins/`. See [docs/README.antigravity.md](./docs/README.antigravity.md) for global `~/.gemini/config/plugins.json` registration.

### Cursor

1. Open **Cursor Settings -> Plugins**.
2. Add the marketplace repository URL:

   ```text
   https://github.com/Angel-SSJ/organon
   ```

3. Enable `kosmos`, `morpho`, or `hephaestus` from the marketplace list.

### Kimi Code

Register the Kimi v2 marketplace manifest directly inside Kimi Code:

```text
/plugins marketplace https://raw.githubusercontent.com/Angel-SSJ/organon/main/.kimi-plugin/marketplace.json
```

Or install any plugin directly from its GitHub subdirectory:

```text
/plugins install https://github.com/Angel-SSJ/organon/tree/main/plugins/hephaestus
```

### OpenCode

Add Organon to your `opencode.json` configuration (supports OpenCode V2 `>= 2.0.4` via `ctx.skill.transform` and OpenCode V1 via the `config` hook):

- **OpenCode V2 (`plugins` array):**

  ```json
  {
    "plugins": [
      "organon@git+https://github.com/Angel-SSJ/organon.git"
    ]
  }
  ```

- **OpenCode V1 (`plugin` array):**

  ```json
  {
    "plugin": [
      "organon@git+https://github.com/Angel-SSJ/organon.git"
    ]
  }
  ```

`OrganonPlugin` automatically discovers every `plugins/<id>/skills` directory in the repository.

### Agent Plugins 1.0 & Universal CLI (`npx skills`)

Every plugin directory (`plugins/kosmos/`, `plugins/morpho/`, `plugins/hephaestus/`) contains a standards-compliant root `plugin.json` (`https://agent-plugins.org/schemas/1.0.0/plugin.schema.json`) and `mcp.json` (`https://agent-plugins.org/schemas/1.0.0/mcp.schema.json`) that can be loaded directly by any Agent Plugins 1.0 compatible client.

You can also install Organon skills across 40+ AI coding agents with zero local clone via the open [Agent Skills CLI](https://skills.sh):

```bash
npx skills add Angel-SSJ/organon
```

---

## Workflows

### End-to-End Product Delivery

Combine all three suites across the lifecycle of a product initiative:

1. **Scope and organize (`kosmos`):** Capture raw goals and research in Inbox, clarify deliverables into a PARA Project with GTD next actions, prioritize scope with MoSCoW, and structure supporting files in Google Drive and Notion.
2. **Design and validate the interface (`morpho`):** Map user journeys and Lean UX hypotheses (`designing-experiences`), generate W3C DTCG 2025.10 tokens and WCAG 2.2 + APCA validated palettes (`building-design-systems`), draft microcopy (`writing-ux-copy`), build platform-gated HTML prototypes (`prototyping-flows`), and harden edge cases (`stress-testing-interfaces`).
3. **Engineer and ship (`hephaestus`):** Survey existing code (`surveying-codebase`), formalize requirements and ADRs (`discovering-requirements`, `designing-architecture`), isolate work in a git worktree (`managing-worktrees`), build test matrices and plans (`planning-work`, `designing-test-matrices`), execute with TDD (`driving-tests-first`), verify evidence (`verifying-before-completion`), and deliver the PR (`delivering-pull-requests`).

### Personal Knowledge and Execution System

Use **Kosmos** on its own to bootstrap a seven-database Notion workspace (`notion-initialization`), clarify weekly open loops (`gtd-workflow`, `inbox-workflow`), distill notes into reusable work packets (`code-knowledge-workflow`), standardize Drive file naming (`file-naming`), and run read-only cross-layer integrity checks (`system-integrity-audit`).

### Design System and UI Hardening

Use **Morpho** on its own to establish or audit a design system (`building-design-systems`), audit an existing web or mobile UI for usability, contrast, and dark patterns without editing files (`auditing-interfaces`), engineer purposeful reduced-motion-safe interactions (`designing-interactions`, `engineering-motion`), or stress-test realistic boundary conditions (`stress-testing-interfaces`).

### Disciplined Software Engineering Lifecycle

Use **Hephaestus** on its own to run structured Patch, Feature, or Spike tracks in any repository—maintaining living context files (`ARCHITECTURE.md`, `GUARDRAILS.md`, `CONVENTIONS.md`, etc.), enforcing deterministic artifact gates, isolating every change in worktrees, and keeping code surgical and verified before completion.

---

## Repository Verification and Authoring

Prerequisites: Node.js `>= 24.0.0`, pnpm `>= 10.0.0`, and Python `>= 3.10`.

```bash
pnpm install
pnpm run check
python plugins/kosmos/scripts/validate-package.py --self-test
python plugins/morpho/scripts/validate-package.py --self-test
python plugins/hephaestus/scripts/validate-package.py
python plugins/hephaestus/scripts/validate-package.py --self-test
python -m unittest discover -s plugins/hephaestus/tests/checker -v
```

To scaffold a new multi-provider plugin, follow [docs/PLUGIN_AUTHORING.md](./docs/PLUGIN_AUTHORING.md).

---

## License

MIT License. Copyright (c) 2026 Angel Ramirez. See [LICENSE](./LICENSE).
