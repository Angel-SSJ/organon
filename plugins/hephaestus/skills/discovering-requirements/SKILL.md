---
name: discovering-requirements
description: Use when starting a new feature, product, or behavior change, when a request is vague or its success criteria are unstated, or before any design work begins.
---

## Overview

Establish what is wanted, why, and what success means before anyone decides how.

## Gates

- **DSC-01** Run only on the feature track with an existing worktree; otherwise return to `using-hephaestus`.
- **DSC-02** Load GLOSSARY, CURRENT-STATUS and ARCHITECTURE first; if missing, proceed and say so (the survey runs before design).
- **DSC-03** No technology, vendor, algorithm or solution choices in DISCOVERY. An unconfirmed technology goes under Open questions; once confirmed as a constraint, under Constraints.
- **DSC-04** Every REQ has its own Given/When/Then acceptance line; every NFR a Measure with number, unit and conditions.
- **DSC-05** Ask one question at a time, via the harness's choice dialog when it exists; never a batch.
- **DSC-06** If the request spans independent subsystems, propose a decomposition and run discovery for the first sub-project only.
- **DSC-07** No handoff without explicit approval (`status: approved`, `approved: <date>`) or a waiver recorded per KRN-10.

## Recipe

1. Check DSC-01, then load context (DSC-02).
2. Scope check: if several independent capabilities are bundled, propose sub-projects with an order and a reason, and agree the first (DSC-06).
3. First message: play the request back in your words, guess why ("I think…"), say who picks the approach later (you in design, or the user), then ask one why-first question.
4. Converse: success, goals, non-goals, anti-goals, stakeholders, constraints, current state. Offer options with a recommendation once the why is known. Sketch screens and flows in text; never describe them in prose.
5. Play back each answer in a sentence; mark your fill-ins as the agent's call.
6. Fill the template: agent-made assumptions under Assumptions, unanswered questions under Open questions.
7. Ask for approval (DSC-07).

## Output contract

Write `docs/hephaestus/specs/YYYY-MM-DD-<slug>/DISCOVERY.md` from `assets/discovery-template.md`, keeping its headings, the empty `links:` block and the `REQ-NN`/`NFR-NN` block syntax.

## Pressure traps

| Excuse | Binding response |
|---|---|
| The CTO chose the technology | Ask if it is a constraint; until yes, it stays an open question, never "fixed". |
| No back-and-forth, no questionnaire, little time | One short question at a time, why first. |
| Requester unreachable; decide and move on | Ask the one key question, list the rest under Open questions, mark filled values as the agent's call, leave the draft unapproved. |
| Provisional targets are fine | An invented number is an assumption listed in Open questions, not a target. |
| One document, everything critical | Specify only the first sub-project; the rest go under Decomposition. Feature flags are not a scope cut. |
| Naming the approach helps (cache, queue, protocol) | It belongs to design; remove it. |

## Red flags

- A requirement names a product, protocol or technique.
- An unconfirmed technology under Constraints.
- Success words without a measure.
- Several questions in one message.
- First message without playback, or a guess stated as fact.
- Requirements for several independent capabilities.
- Approval the user never gave.

## Handoff

On approval, continue with `designing-architecture`.
REQUIRED BACKGROUND: `using-hephaestus`
