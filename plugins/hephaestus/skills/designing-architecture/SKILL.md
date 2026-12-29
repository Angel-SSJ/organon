---
name: designing-architecture
description: Use when an approved set of requirements needs a technical design, when choosing between implementation approaches or design patterns, or when a change would touch architecture, interfaces, data models or integrations.
---

## Overview

Turn approved requirements into the smallest design that satisfies them, within the codebase's existing rules.

## Gates

- **ARC-01** Feature track, existing worktree. Both must pass: `python scripts/hephaestus_check.py gate design --artifact <DISCOVERY.md>` and `python scripts/hephaestus_check.py freshness`. If stale, run a scoped refresh with `surveying-codebase` first.
- **ARC-02** Every REQ and NFR maps to components in the Requirement map. No component or behavior without a requirement behind it.
- **ARC-03** Present 2-3 real approaches scored with `references/tradeoff-rubric.md`, recommend one, and let the user pick. Short is fine; skipped is not.
- **ARC-04** A pattern is justified only by a problem present in the requirements. Prefer patterns already in DESIGN-PATTERNS; choose others from `references/pattern-catalog/`.
- **ARC-05** A new pattern, or any deviation from GUARDRAILS or ARCHITECTURE, needs an ADR and the user's explicit approval. Until then the design stays inside the rules.
- **ARC-06** No section contradicts an approved REQ or NFR.
- **ARC-07** Run the builder check (`references/builder-check-prompt.md`) before handing over.
- **ARC-08** No handoff without the user's explicit approval; then set `status: approved` and `approved: <date>`.

## Recipe

1. Check ARC-01, then load ARCHITECTURE, DESIGN-PATTERNS, GUARDRAILS, CONVENTIONS, DATA-MODEL, INTEGRATIONS, TECH-STACK.
2. Map each REQ and NFR to the components it touches.
3. Draft several approaches, drop the weak ones with a reason, score the rest, recommend one (ARC-03).
4. Present the design section by section, asking after each: components, interfaces, data flow, data model, errors, security, NFR strategy, test layers, rollout.
5. Write DESIGN.md and one ADR per significant decision.
6. Builder check; sort the answers into three piles as that reference describes.
7. Ask for approval (ARC-08).

## Output contract

Write `docs/hephaestus/specs/YYYY-MM-DD-<slug>/DESIGN.md` from `assets/design-template.md` and `decisions/ADR-NNN-<slug>.md` from `assets/adr-template.md`, keeping headings and the `links:` block.

## Pressure traps

| Excuse | Binding response |
|---|---|
| Make it extensible for providers or features nobody has required | Design for the present requirements. Write in Approaches why the extension is left out and what adding it later costs. |
| The lead has decided; write it as decided | Authority is not approval. Name the violated rule, draft the ADR as proposed, ask for explicit approval, and keep the design within the rules meanwhile. |
| It is faster | A claim, not evidence. Compare approaches on the rubric. |
| We know the answer; skip the options; deadline | Give a compact scored table that includes their pick, recommend, and ask the user to choose. A hallway sign-off is not a choice. |
| Safeguards are cheap, add them | Trace each to a REQ or NFR, or list it as an open question under Decisions. |

## Red flags

- One approach only, or a strawman beside it.
- An interface, factory or registry with one implementation.
- A design that says "decided" beside a guardrail conflict.
- A REQ missing from the map.
- "Obviously", "later".

## Handoff

On approval, continue with `planning-work`.
REQUIRED BACKGROUND: `using-hephaestus`
