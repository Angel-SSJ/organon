![<DisplayName> banner](./assets/banner.svg)

# <DisplayName>

**<DisplayName>** (`<id>`, v0.1.0) is a self-contained <N>-skill plugin suite for <domain summary>.

## Table of Contents

- [How It Works](#how-it-works)
  - [Architecture and Guardrails](#architecture-and-guardrails)
  - [Bundled Skills](#bundled-skills)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation by Provider](#installation-by-provider)
  - [Package Verification](#package-verification)
- [Workflows](#workflows)
  - [Primary Workflow](#primary-workflow)
- [Additional Documentation](#additional-documentation)
- [License](#license)

---

## How It Works

### Architecture and Guardrails

<Describe how the plugin operates, where runtime artifacts live, and which safety/integrity gates it enforces.>

### Bundled Skills

| Skill | Responsibility |
| :--- | :--- |
| `<skill-name>` | <Single-sentence operational scope> |

---

## Getting Started

### Prerequisites

- <Runtime prerequisites, e.g., Python >= 3.10 stdlib only, Git, optional MCP servers.>

### Installation by Provider

- **Claude (Code and Cowork):**

  ```bash
  claude plugin marketplace add Angel-SSJ/organon
  claude plugin install <id>@organon
  ```

- **OpenAI Codex (GPT):**

  ```bash
  codex plugin marketplace add Angel-SSJ/organon
  codex plugin install <id>@organon
  ```

- **Google Antigravity:**

  ```bash
  agy plugin install https://github.com/Angel-SSJ/organon/tree/main/plugins/<id>
  ```

- **Cursor:** Add `https://github.com/Angel-SSJ/organon` in **Cursor Settings -> Plugins**, then enable `<id>`.
- **Kimi Code:** Run `/plugins marketplace https://raw.githubusercontent.com/Angel-SSJ/organon/main/.kimi-plugin/marketplace.json` and install `<id>`.
- **OpenCode:** Add `"organon@git+https://github.com/Angel-SSJ/organon.git"` to `opencode.json` (`plugins` in V2, `plugin` in V1).
- **Agent Plugins 1.0:** Load `plugins/<id>/` (`plugin.json` + `mcp.json`) directly in any Agent Plugins 1.0 client.

### Package Verification

Run the standalone package validator from `plugins/<id>/`:

```bash
python scripts/validate-package.py
python scripts/validate-package.py --self-test
```

---

## Workflows

### Primary Workflow

1. <Step 1 with exact skill name.>
2. <Step 2 with exact expected output.>
3. <Step 3 with verification gate.>

---

## Additional Documentation

- Technical package specification: [GUIDE.md](./GUIDE.md)
- Release history: [CHANGELOG.md](./CHANGELOG.md)
- Technical sources and standards: [SOURCES.md](./SOURCES.md)

## License

MIT License. Copyright (c) 2026 Angel Ramirez. See repository [LICENSE](../../LICENSE).
