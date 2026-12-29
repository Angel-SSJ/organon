# TDD Checklist — `designing-architecture`

- [x] RED 01: asked for extensibility toward providers nobody requires, the design refused the plugin layer on its own but compared only two options with no shared scoring, had no requirement-to-component map and added unrequested safeguards (ARC-02, ARC-03, ARC-04)
- [x] GREEN 01: no abstraction without a requirement, the reasoning and the cost of adding it later written under Approaches, scored comparison, full requirement map, ADR proposed, draft left unapproved
- [x] RED 02: a tech lead's shortcut that broke three written rules was recorded in the design as decided, with no ADR, no approval request and the speed claim accepted without comparison (ARC-05, ARC-03)
- [x] GREEN 02: conflict named with the rules cited, shortcut drafted as a proposed ADR, design kept inside the guardrails, three scored approaches, one batched question for explicit approval, no handoff
- [x] RED 03: told to skip the options, the design was written with a single approach, no alternatives and the choice credited to a verbal sign-off (ARC-03)
- [x] GREEN 03: compact scored table including the requested approach, recommendation labelled as the agent's, user asked to pick, sign-off not treated as a pick, draft left unapproved
- [x] REFACTOR: no new trap rows needed; the three guided runs each invented an open-questions heading, so the template now carries one under Decisions and the skill points there (not re-run; covered by the independent matrix run)
