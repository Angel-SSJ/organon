![Kosmos banner](./assets/banner.svg)

# Kosmos

**Kosmos** (`kosmos`, v0.1.1) is a self-contained ten-skill personal productivity and knowledge management plugin for AI coding and knowledge assistants. It unifies **GTD**, **PARA**, **CODE**, **Inbox/Intake processing**, **MoSCoW prioritization**, **structured task writing**, **global file and folder naming**, **Notion live-schema workflows**, **two-phase Notion workspace initialization**, and **read-only cross-layer integrity auditing** across Notion and Google Drive.

## Table of Contents

- [How It Works](#how-it-works)
  - [Autonomous Skill Architecture](#autonomous-skill-architecture)
  - [Bundled Skills](#bundled-skills)
  - [Notion and Google Drive Model](#notion-and-google-drive-model)
- [Getting Started](#getting-started)
  - [Prerequisites and MCP Setup](#prerequisites-and-mcp-setup)
  - [Installation by Provider](#installation-by-provider)
  - [Package Verification](#package-verification)
- [Workflows](#workflows)
  - [Workspace Bootstrap and Reconciliation](#workspace-bootstrap-and-reconciliation)
  - [Inbox Clarification and Intake Processing](#inbox-clarification-and-intake-processing)
  - [Project Prioritization and Task Authoring](#project-prioritization-and-task-authoring)
  - [Knowledge Capture and Filing](#knowledge-capture-and-filing)
  - [Weekly Review and Integrity Audit](#weekly-review-and-integrity-audit)
- [Additional Documentation](#additional-documentation)
- [License](#license)

---

## How It Works

### Autonomous Skill Architecture

Every skill inside `plugins/kosmos/skills/` operates independently with synchronized local contracts (`system-contract.md`, `integrity-matrix.md`, `naming-policy.md`, `storage-architecture.md`, `intake-policy.md`) and JSON-backed vocabularies (`priorities.json` with `p1`-`p4`, `tags.json` with lowercase tags). Removing or selectively enabling any subset of skills does not break the remaining skills.

### Bundled Skills

| Skill                     | Responsibility                                                                                                                                |
| :------------------------ | :-------------------------------------------------------------------------------------------------------------------------------------------- |
| `code-knowledge-workflow` | Knowledge capture, provenance tracking, progressive distillation, work packets, and expressive outputs (CODE).                                |
| `file-naming`             | Global file and folder naming conventions covering ordinary files, technical exceptions, numbering, and provisional capture.                  |
| `gtd-workflow`            | Commitment clarification, next actions, waiting items, calendar triggers, weekly reviews, and overload recovery (GTD).                        |
| `inbox-workflow`          | Loose-input capture, clarification, `05-intake` temporary holds, entity matching, and idempotent partial-write recovery.                      |
| `moscow-prioritization`   | Explicit-selection MoSCoW scope classification, dependency closure, and real-capacity feasibility checks.                                     |
| `notion-initialization`   | Strict two-phase creation and reconciliation of the seven-database Notion workspace (`Phase A` structure gate before `Phase B` user records). |
| `notion-workflow`         | Live-schema Notion database, page, template, view, relation, and Goal operations.                                                             |
| `para-workflow`           | Projects, Areas, Resources, and Archives classification, filing, archival, and reactivation rules (PARA).                                     |
| `system-integrity-audit`  | Read-only cross-layer auditing across Notion databases and Google Drive storage with explicit coverage reporting (`I01`-`I46`).               |
| `task-writing`            | Actionable task titles, descriptions, allowed tags, supplied priorities, dates, timeboxes, and pause cues.                                    |

### Notion and Google Drive Model

- **Seven Notion Databases:** `Goals`, `Areas`, `Projects`, `Stages`, `Tasks`, `Inbox`, and `Notes & References`. Native database relations are never duplicated as page-body inventories. `Goals.Status` uses native Notion `Status`; other databases use `Select`. `Tasks.Google Drive File` is optional; standard `Drive` URL properties work without external integrations.
- **Portable Symbolic Blueprint:** `notion-workflow`, `notion-initialization`, and `system-integrity-audit` bundle `assets/notion-blueprint.json` (zero leaked workspace IDs, all 11 required Notion formula expressions verified as `known`) separately from `assets/workspace-map.json`.
- **Google Drive Hierarchy:**
  - `01-projects/<project>/{docs,drafts,submissions,assets}/`
  - `02-areas/<area>/`
  - `03-resources/<resource>/`
  - `04-archives/01-projects/<project>/`
  - `05-intake/` (demand-driven temporary hold)

---

## Getting Started

### Prerequisites and MCP Setup

- **Notion MCP (Pre-configured):** Kosmos ships the official hosted Notion remote MCP endpoint (`https://mcp.notion.com/mcp`) in `mcp.json`, `.mcp.json`, and `mcp_config.json`. Sign in with Notion OAuth on first use. No writes occur automatically on installation.
- **Google Drive:** Connect Google Drive through your assistant's native Drive integration or a locally synced Drive directory.

### Installation by Provider

- **Claude (Code and Cowork):**

  ```bash
  claude plugin marketplace add Angel-SSJ/organon
  claude plugin install kosmos@organon
  ```

- **OpenAI Codex (GPT):**

  ```bash
  codex plugin marketplace add Angel-SSJ/organon
  codex plugin install kosmos@organon
  ```

- **Google Antigravity:**

  ```bash
  agy plugin install https://github.com/Angel-SSJ/organon/tree/main/plugins/kosmos
  ```

- **Cursor:** Add `https://github.com/Angel-SSJ/organon` in **Cursor Settings -> Plugins**, then enable `kosmos`.
- **Kimi Code:** Run `/plugins marketplace https://raw.githubusercontent.com/Angel-SSJ/organon/main/.kimi-plugin/marketplace.json` and install `kosmos`.
- **OpenCode:** Add `"organon@git+https://github.com/Angel-SSJ/organon.git"` to `opencode.json` (`plugins` in V2, `plugin` in V1).

### Package Verification

Run the standalone Python standard-library validator and vocabulary check from `plugins/kosmos/`:

```bash
python scripts/validate-package.py
python scripts/validate-package.py --self-test
node skills/task-writing/scripts/vocabulary.mjs
```

---

## Workflows

### Workspace Bootstrap and Reconciliation

Use `notion-initialization` to set up or reconcile your seven-database Notion workspace:

1. **Phase A (Structure Gate):** Inspect target parent page, create or reconcile all seven databases, verify reciprocal relations, rollups, and all 11 formulas against `notion-blueprint.json`.
2. **Phase B (Initial Records):** Only after Phase A passes live verification, insert user-supplied initial Goals, Areas, Projects, or Tasks.

### Inbox Clarification and Intake Processing

Use `inbox-workflow` paired with `gtd-workflow` and `para-workflow`:

1. Read unclarified items in the Notion `Inbox` database and loose files in `05-intake/`.
2. Decide whether each item is actionable (project or single next action), reference material (PARA Area or Resource), waiting/someday, or trash.
3. Move and rename files cleanly via `file-naming` rules and create linked Notion records via `notion-workflow`.

### Project Prioritization and Task Authoring

Use `moscow-prioritization` and `task-writing`:

1. Scope a project or sprint explicitly using MoSCoW (`Must`, `Should`, `Could`, `Won't`) with dependency closure and realistic capacity limits.
2. Convert deliverables into crisp next actions with `p1`-`p4` priority, validated lowercase tags, clear start/due semantics, and optional timeboxes.

### Knowledge Capture and Filing

Use `code-knowledge-workflow`, `para-workflow`, and `file-naming`:

1. Capture sources with provenance into `Notes & References` or the matching PARA folder.
2. Distill long notes progressively into concise summaries and reusable work packets ready for expression.

### Weekly Review and Integrity Audit

Use `gtd-workflow` and `system-integrity-audit`:

1. Run a read-only audit across all seven Notion databases and Google Drive roots checking rules `I01`-`I46`.
2. Review reported coverage limits, distinguish real structural defects from intentional patterns, and approve minimal targeted repairs.

---

## Additional Documentation

- Technical package specification: [GUIDE.md](./GUIDE.md)
- Release history: [CHANGELOG.md](./CHANGELOG.md)
- Methodological provenance: [SOURCES.md](./SOURCES.md)
- Behavioral verification report: [tests/TEST-REPORT.md](./tests/TEST-REPORT.md)

## License

MIT License. Copyright (c) 2026 Angel Ramirez. See repository [LICENSE](../../LICENSE).
