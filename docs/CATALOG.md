# Plugin Catalog

Discover and install Organon plugins across all 6 native AI providers, Agent Plugins 1.0 runtimes, and the cross-provider `skills.sh` CLI.

## Marketplace Install Commands

| Provider                    | How to Add / Install Plugins from Organon                                                                                                                                                       |
| :-------------------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Claude (Code & Cowork)**  | `claude plugin marketplace add Angel-SSJ/organon`                                                                                                                                               |
| **GPT / OpenAI Codex**      | `codex plugin marketplace add Angel-SSJ/organon --ref main --sparse .agents/plugins --sparse plugins`                                                                                           |
| **Cursor**                  | Add `https://github.com/Angel-SSJ/organon` in Cursor Settings -> Plugins                                                                                                                        |
| **Google Antigravity**      | `agy plugin install https://github.com/Angel-SSJ/organon/tree/main/plugins/<id>` (or workspace discovery via `.agents/plugins.json`; see [docs/README.antigravity.md](./README.antigravity.md)) |
| **Kimi Code**               | `/plugins marketplace https://raw.githubusercontent.com/Angel-SSJ/organon/main/.kimi-plugin/marketplace.json`                                                                                   |
| **OpenCode**                | Add `"organon@git+https://github.com/Angel-SSJ/organon.git"` to `opencode.json` (`plugins` in V2 `>= 2.0.4`, `plugin` in V1)                                                                    |
| **Agent Plugins 1.0**       | Point any Agent Plugins 1.0 runtime at `plugins/<id>/` (`plugin.json` + `mcp.json`)                                                                                                             |
| **Universal (`skills.sh`)** | `npx skills add Angel-SSJ/organon`                                                                                                                                                              |

## Available Plugins

| ID           | Display Name | Category       | Providers                 | Description                                                                                                                                                                                                                                                                                                      |
| :----------- | :----------- | :------------- | :------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `kosmos`     | Kosmos       | `productivity` | All 6 + Agent Plugins 1.0 | Self-contained ten-skill personal productivity and knowledge management suite integrating GTD, PARA, CODE, Inbox/Intake processing, MoSCoW prioritization, task writing, global file/folder naming, Notion workflow, two-phase Notion initialization, and read-only cross-layer system integrity auditing.       |
| `morpho`     | Morpho       | `design`       | All 6 + Agent Plugins 1.0 | Technology-agnostic ten-skill UI/UX suite covering Lean UX discovery, microcopy, W3C DTCG 2025.10 design systems, visual/typography craft, microinteractions, motion engineering, platform-gated prototyping, holistic usability/accessibility/ethics auditing, and UI stress testing.                           |
| `hephaestus` | Hephaestus   | `development`  | All 6 + Agent Plugins 1.0 | Stack-agnostic sixteen-skill SDLC suite: discovery, living codebase context, architecture design, worktree safety, parallel-ready planning, rigorous test matrices, disciplined execution, TDD, systematic debugging, code review, evidence-based verification, safe pull requests, audits, and skill authoring. |
