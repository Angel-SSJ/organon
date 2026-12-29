# UX Workflow & Transactional CLI

Start with the user task, audience, context, known constraints, and requested deliverable. Mark uncertain requirements as assumptions; ask one targeted question only when a missing answer changes the work. Map entry points, user goals, journey stages, conceptual models, decisions, permissions, navigation and labels, content and feedback, error/recovery, and completion. Include accessibility and relevant platform expectations in context; use UX laws as contextual hypotheses, never proof.

Record only relevant files under `docs/morpho/ux/<workId>/`: `brief.md`, `journeys.md`, `information-architecture.md`, `flows.md`, `content-and-feedback.md`, `research-plan.md`, `research-synthesis.md`, and `acceptance.md`. Link evidence to findings, design decisions, tasks, and testable acceptance conditions (`U01`–`U04`). Record the verification method and actual status; unknown evidence stays unknown. A conceptual brief, Lean discovery canvas, or journey does not require a visual design system (`U03`).

For an audit or read-only evaluation, hand off standalone heuristic/accessibility/ethical audits to `auditing-interfaces`, or persist findings via the shared audit report writer without mutating application or UX inputs (`U05`). For explicitly authorized UX improvements, preserve the existing stack, edit only the authorized scope, then synchronize changed UX artifacts and affected consumers via the kernel CLI:

```bash
python ../using-morpho/scripts/morpho.py ux --workdir <project> --request <contract.json> --documents <documents.json>
```

`documents.json` maps allowed filenames to Markdown text. Review blocked operations; never force an overwrite. Updating UX flows increments UX revision and marks dependent consumers stale without bumping visual `systemRevision` (`U06`).

A runnable HTML prototype requires `prototyping-flows`, a complete declared visual system (`P01`), and an explicitly selected `web`, `android`, or `ios` target (`P02`). Link the UX flow and acceptance criteria to that handoff; never claim browser inspection proves native behavior (`P06`).
