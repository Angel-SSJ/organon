---
name: ux-design
description: Use when defining or improving an end-to-end user experience, mapping journeys and flows, auditing usability, or preparing or synthesizing usability research.
---

# UX Design

Define the user task, context and scope, then produce the requested experience deliverable with traceable evidence and testable acceptance conditions. A conceptual UX artifact can be produced before a visual system exists. Read [ux-workflows.md](references/ux-workflows.md), [ux-research.md](references/ux-research.md), [ux-copy.md](references/ux-copy.md), [copy-craft.md](references/copy-craft.md), [visual-craft.md](references/visual-craft.md), [ux-principles.md](references/ux-principles.md), [artifact-integrity.md](references/artifact-integrity.md), and [reports.md](references/reports.md). Read [platforms.md](references/platforms.md) for platform-specific work.

## Workflow

1. Determine whether the request is conceptual, a report-only audit or research plan, a proposed design, an authorized scoped improvement, a synthesis of supplied research, or a runnable prototype. Establish the user goal, audience, context and constraints; identify assumptions and unresolved questions without inventing facts.
2. Map the relevant journey, information architecture, labels, navigation, decisions and permissions. Specify content, microcopy, feedback, errors and recovery in `content-and-feedback.md` using [ux-copy.md](references/ux-copy.md) where they matter (or hand off isolated microcopy requests to `ux-copy`). Use UX laws in context as hypotheses rather than proof. Keep the existing stack and authorized source scope.
3. For a report-only audit, proposal or research preparation, write the requested report or UX document and leave application inputs unchanged. Record findings with the shared versioned report writer when conducting an audit. Authorized source improvements preserve baseline findings and follow the existing artifact and transaction rules.
4. Separate observed and supplied claims from assumptions and proposals; support observations with actual source records. For research planning, use the method matrix, 5-block interview guide, and analysis frameworks in [ux-research.md](references/ux-research.md) inside `research-plan.md`. For synthesis of supplied transcripts, surveys, usability notes, tickets, NPS, or reviews, follow the structured synthesis format in [ux-research.md](references/ux-research.md) (prevalence, verbatim quotes, `Insights -> Opportunities`, segments, recommendations, open questions, and methodology notes) inside `research-synthesis.md`, marking any unsupplied metadata `unknown` or `not supplied`. Tie evidence to findings, decisions, tasks and acceptance criteria, and mark each actual check with its method and status. No participants, sessions, outcomes or rates may be invented. An expert walkthrough or synthetic test is not a human study.
5. Author only relevant files under `docs/morpho/ux/<workId>/`: `brief.md`, `journeys.md`, `information-architecture.md`, `flows.md`, `content-and-feedback.md`, `research-plan.md`, `research-synthesis.md`, `acceptance.md`. Create a machine-readable contract with source records, claims, tasks, flows, acceptance criteria and dependencies. Use the UX CLI described in the workflow reference for recoverable writes and registry propagation.
6. If actual HTML prototyping is requested, hand off to `prototype` only after a complete visual system and an explicit web, Android or iOS target are available. An abstract journey does not trigger that gate. Do not label a browser check as native verification.

| Situation | Result |
| --- | --- |
| New concept with no visual system | Produce the scoped conceptual work and record assumptions. |
| No research sessions have occurred | Prepare the plan and mark study results unknown. |
| Supplied observations | Cite actual sources; distinguish findings, hypotheses and proposed changes. |
| Flow changes | Update its UX revision and revalidate affected consumers; do not bump the visual system revision. |
| Report-only audit | Preserve application and UX inputs and report the evidence and limitations. |
