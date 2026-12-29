---
name: designing-experiences
description: Use when defining or improving an end-to-end user experience, mapping journeys, information architecture, and flows, framing Lean UX assumptions, hypotheses, experiments, or Design Studio sessions, or preparing and synthesizing usability research.
---

# Designing Experiences

Define the user task, context, assumptions, and scope, then produce the requested experience deliverable with traceable evidence and testable acceptance conditions. Conceptual UX and Lean discovery work operate independently of any visual design system (`U03`).

Read [ux-workflows.md](references/ux-workflows.md), [lean-discovery.md](references/lean-discovery.md), [ux-research.md](references/ux-research.md), [ux.schema.json](assets/ux.schema.json), and kernel references [ux-principles.md](../using-morpho/references/ux-principles.md), [cognitive-interaction-model.md](../using-morpho/references/cognitive-interaction-model.md), [ethical-ux.md](../using-morpho/references/ethical-ux.md), [ux-copy.md](../using-morpho/references/ux-copy.md), [copy-craft.md](../using-morpho/references/copy-craft.md), [artifact-integrity.md](../using-morpho/references/artifact-integrity.md), [reports.md](../using-morpho/references/reports.md), and [platforms.md](../using-morpho/references/platforms.md).

## Workflow

1. **Classify the request & ground facts:** Determine whether the task is conceptual UX definition, Lean UX discovery/experiment design, a usability study plan, synthesis of supplied research, or an authorized flow update. Establish goal, audience, context, and constraints; recount user-supplied figures on a common base (`invocation.md`); mark unknowns explicitly without inventing facts (`U01`–`U02`).
2. **Frame assumptions, hypotheses & experiments (Lean UX):** When settling design debates, validating new ideas, or planning sprint discovery, use [lean-discovery.md](references/lean-discovery.md) to map Business vs. User assumptions (Risk × Uncertainty), draft falsifiable hypothesis statements with pre-committed validation/invalidation criteria, select the lowest-fidelity experiment (paper/clickable/smoke/concierge/Wizard of Oz/A-B), or structure a Design Studio workshop. Keep accessibility, privacy, and honest test disclosure non-negotiable (`E03`).
3. **Architect the experience & conceptual model:** Map user journeys, information architecture, navigation, permissions, and flows. Apply Norman's **Conceptual Models**, **Two Gulfs**, and **Seven Stages of Action** ([cognitive-interaction-model.md](../using-morpho/references/cognitive-interaction-model.md)) to ensure the System Image aligns with user expectations. Specify content, feedback, errors, and recovery in `content-and-feedback.md` via [ux-copy.md](../using-morpho/references/ux-copy.md) (handing isolated microcopy work to `writing-ux-copy`, control-level microinteractions to `designing-interactions`, and standalone usability/a11y/dark-pattern audits to `auditing-interfaces`). Apply UX laws as contextual hypotheses, never rigid quotas.
4. **Plan or synthesize research with strict evidence integrity (`U01`–`U04`):**
   - **Research planning (`research-plan.md`):** Use the method matrix, 5-block interview guide, and analysis frameworks in [ux-research.md](references/ux-research.md); confirm participants did the task themselves and mark study outcomes `unknown` until real sessions run.
   - **Research synthesis (`research-synthesis.md`):** Synthesize supplied transcripts, surveys, usability notes, support tickets, NPS, or reviews with exact prevalence counts (`X of Y`), verbatim quotes with `sourceRecords` IDs, `Insights -> Opportunities`, segments, recommendations, and explicit limitations (`unknown` / `not supplied` for missing metadata). Never fabricate participants, quotes, or rates (`U02`). An expert walkthrough is never a human study.
5. **Persist transactional UX deliverables:** Author only relevant files under `docs/morpho/ux/<workId>/` (`brief.md`, `journeys.md`, `information-architecture.md`, `flows.md`, `content-and-feedback.md`, `research-plan.md`, `research-synthesis.md`, `acceptance.md`) alongside a schema-valid contract ([ux.schema.json](assets/ux.schema.json)) linking source records, claims, tasks, flows, acceptance criteria, and dependencies (`U04`). Persist via `python ../using-morpho/scripts/morpho.py ux --workdir <dir> --request <contract.json> --documents <documents.json>`.
6. **Clean handoffs:** Hand off runnable HTML prototypes to `prototyping-flows` only once a complete visual system (`P01`) and explicit `web`, `android`, or `ios` target (`P02`) exist. Flow updates bump UX revision and mark dependent consumers stale without bumping visual `systemRevision` (`U06`).

## Quick Reference

| Situation | Required Action |
| :--- | :--- |
| New concept / Lean discovery with no visual system | Produce scoped UX / hypothesis artifacts; record assumptions (`U03`). |
| Unvalidated design debate | Map Risk × Uncertainty assumptions, pre-commit hypothesis criteria, pick lowest-fidelity experiment (`lean-discovery.md`). |
| No human sessions run yet | Author `research-plan.md`; keep study results `unknown` (`U02`). |
| Supplied research data | Cite exact `sourceRecords` IDs; separate `observed`/`supplied` from `inferred`/`hypothesis` (`U01`). |
| Flow update | Persist via `morpho.py ux`; mark consumers stale without bumping visual `systemRevision` (`U06`). |
| Standalone usability/a11y/ethics audit | Route to `auditing-interfaces` (`D30`, `U05`). |

REQUIRED BACKGROUND: `using-morpho`
