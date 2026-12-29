# Privacy Policy

**Organon** (`kosmos`, `morpho`, and `hephaestus`) is an open-source collection of AI agent skill suites and local stdlib validation utilities curated by Angel Ramirez.

## Data Collection & Telemetry

- Organon plugins consist of static Markdown instructions, JSON schemas, SVG assets, and local Python/Node utilities that run strictly inside your chosen AI client or local machine.
- Organon itself **does not** operate any backend service, collect telemetry, track usage, or transmit user data to Organon or its author.

## Third-Party Services & Remote MCP Servers

- **`hephaestus` and `morpho`** do not configure or connect to any remote MCP server.
- **`kosmos`** includes an optional configuration for Notion's official hosted MCP server (`https://mcp.notion.com/mcp`) so compatible clients can connect to your own Notion workspace when you explicitly authorize OAuth access. Any data exchanged with Notion is governed solely by [Notion's Privacy Policy](https://www.notion.so/Privacy-Policy-3468d120cf614d4c9014c09f6adc9091) and your client's OAuth session controls.

## Local Processing

- Local scripts bundled in `kosmos`, `morpho`, and `hephaestus` operate exclusively on local files inside your active workspace and never make outbound network requests.

## Contact

For privacy questions or security reports, open an issue at <https://github.com/Angel-SSJ/organon/issues> or email `angelramirez.c247@gmail.com`.
