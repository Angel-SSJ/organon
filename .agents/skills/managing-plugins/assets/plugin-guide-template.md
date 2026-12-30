# <DisplayName>

<One-paragraph technical summary of the plugin suite, version `0.1.0`, and runtime guarantees.>

## Metadata

- **ID:** `<id>`
- **Display Name:** `<DisplayName>`
- **Version:** `0.1.0`
- **Category:** `<lowercase-category>` (Codex: `<OpenAI Canonical Category>`)
- **Providers:** Claude (Code & Cowork), OpenAI Codex (GPT), Google Antigravity, Cursor, Kimi Code, OpenCode, Agent Plugins 1.0

## Package Layout

```text
plugins/<id>/
├── plugin.json                     # Agent Plugins 1.0 portable manifest (no homepage)
├── mcp.json                        # Agent Plugins 1.0 MCP config ($schema required)
├── .mcp.json                       # Claude / Cursor / Codex / Kimi MCP config
├── mcp_config.json                 # Antigravity MCP config
├── .antigravity-plugin/
│   ├── plugin.json
│   └── README.md
├── .claude-plugin/plugin.json
├── .codex-plugin/plugin.json
├── .cursor-plugin/plugin.json
├── .kimi-plugin/plugin.json
├── assets/
│   ├── logo.svg
│   └── banner.svg
├── scripts/
│   └── validate-package.py
└── skills/
    └── <skill-name>/SKILL.md
```

## Validation

```bash
python scripts/validate-package.py
python scripts/validate-package.py --self-test
```
