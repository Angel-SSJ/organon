# UX workflow

Start with the user task, audience, context, known constraints and requested deliverable. Mark uncertain requirements as assumptions; ask a targeted question when the missing answer changes the work. Map entry points, user goals, journey stages, decisions, permissions, navigation and labels, content and feedback, error/recovery and completion. Include accessibility and relevant platform expectations in context; use UX laws as hypotheses, not proof.

Record only relevant `brief.md`, `journeys.md`, `information-architecture.md`, `flows.md`, `content-and-feedback.md`, `research-plan.md`, `research-synthesis.md`, and `acceptance.md`. Link evidence to findings, design decisions, tasks and testable acceptance conditions. Record the verification method and actual status. Unknown evidence stays unknown. A conceptual brief or journey does not require a visual design system.

For an audit or proposal, inspect the requested scope and report findings via the shared audit report writer; leave application and UX inputs unchanged. For explicitly authorized improvements, preserve the existing stack, edit only the authorized scope, then synchronize changed UX artifacts and affected consumers and record actual verification. Use `python scripts/morpho.py ux --workdir <project> --request <contract.json> --documents <documents.json>` for transactional UX documents and registry changes. `documents.json` maps allowed filenames to Markdown text. Review blocked operations; do not force an overwrite.

A runnable HTML prototype requires the existing prototype command, a complete declared visual system and an explicitly selected web, Android or iOS target. Link the UX flow and acceptance criteria to that handoff; do not claim browser inspection proves native behavior.
