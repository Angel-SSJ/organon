---
name: using-morpho
description: Use when starting any UI, UX, design-system, microcopy, interaction, motion, prototyping, auditing, or UI stress-testing task—routing read-only to one grounded Morpho skill or short sequence without executing the workflow.
---

# Using Morpho

Foundation kernel and read-only router for Morpho (`v0.2.0`). Route any described UX/UI task to **one** Morpho skill or **one short sequence**, grounded in the actual sibling skill files under `../<skill>/SKILL.md`. This skill is strictly read-only: recommend, explain why, and name the next step. Never execute the recommended workflow, edit workspace source, write `docs/`, or dump the full skill catalogue.

Read [invocation.md](references/invocation.md) and [migration.md](references/migration.md). This directory also hosts Morpho's single canonical shared kernel (`references/`, `assets/`, `templates/`, and `scripts/morpho.py`) used by all sibling domain skills.

## Invocation

- **Specified request:** identify the user goal, requested deliverable, current workspace state (existing app vs. declared design system, platform, read-only vs. authorized repair), and scope. Inspect the workspace only as needed to answer the routing question.
- **Bare or ambiguous request:** ask **one** concise question that would change the route—for example the target deliverable, affected flow, or whether the user wants a read-only audit or an authorized change. Do not re-ask supplied facts. Touch zero files.

## Capability Grounding

Before naming a skill or describing its gates, open its actual `SKILL.md` (`../<skill>/SKILL.md`; `skills/<skill>/SKILL.md` from package root). Read only enough to confirm scope, modes, and gates. Never invent capabilities if a sibling skill file is missing or unreadable.

## Routing Map (9 Domain Skills Across 3 Phases)

Start with the deliverable, not the vocabulary. These are routing signals, not a catalogue to dump.

| Phase | Request signal | Route |
| :--- | :--- | :--- |
| **Phase A** | Problem framing, user journeys, IA, flows, Lean UX assumptions/hypotheses/experiments/Design Studio, usability study plans, interview guides, or synthesis of real UX evidence | `designing-experiences` |
| **Phase A** | Writing or reviewing UI microcopy, CTAs, error/empty/loading states, confirmation dialogs, tone alternatives, anti-slop copy linting, or localization notes | `writing-ux-copy` |
| **Phase B** | Creating, updating, or auditing W3C DTCG 2025.10 design systems, OKLCH palettes, 9 layers, token-bound 5-tab component showcases, or system validation | `building-design-systems` |
| **Phase B** | Visual hierarchy & layout refinement (Refactoring UI), typography craft, dark-mode elevation, tables/data visualization, platform visual idioms (Web/iOS/Android), app baseline adoption, or stack-neutral UI implementation | `crafting-interfaces` |
| **Phase B** | Microinteractions (Trigger/Rules/Feedback/Loops & Modes), control state matrices, refused vs. unknown-outcome semantics, Undo honesty, Norman affordances/signifiers/mappings/constraints, or tactile gestures with keyboard/pointer parity | `designing-interactions` |
| **Phase B** | Motion vocabulary lookup, purposeful motion vs. `0ms` opportunity scan, single-control animation, multi-element choreography/FLIP, velocity springs, read-only motion review, authorized motion repair, or safe motion removal | `engineering-motion` |
| **Phase C** | Runnable platform-gated (`web`, `android`, or `ios`) interactive HTML flow prototype backed by a complete declared design system | `prototyping-flows` |
| **Phase C** | Standalone read-only usability heuristic audit (Nielsen/Krug/Norman), WCAG 2.2 + APCA dual-gate accessibility audit, dark-pattern/ethical audit, visual/typographic craft audit, or cultural UX audit | `auditing-interfaces` |
| **Phase C** | Stress-testing interfaces with realistic worst-case synthetic inputs (long strings, null/1-char names, 0/1/many counts, RTL/CJK/emoji, 200% zoom, timeout/repeat-press) and ordinary-input regression retests | `stress-testing-interfaces` |

## Sequence Rules

1. **Prefer one skill.** Recommend a sequence only for a real prerequisite or handoff.
2. **Prototype gate (`P01`–`P02`):** `prototyping-flows` requires a complete declared design system and an explicit user-chosen `web`, `android`, or `ios` target. If the system is missing or partial, sequence `building-design-systems` -> `prototyping-flows`. If the platform is unchosen, ask for it; never guess.
3. **Conceptual UX independence (`U03`):** Put `designing-experiences` before visual systems or prototypes when the experience or hypothesis is not yet defined; never require a visual system for conceptual UX or Lean discovery work.
4. **Standalone audit independence (`D30`, `U05`):** Route standalone accessibility, heuristic, or dark-pattern audits directly to `auditing-interfaces` without requiring `building-design-systems` or `prototyping-flows` first.
5. **Keep sequences short:** Normally two skills, at most three when UX definition, system creation, and prototype delivery all genuinely apply.

## Output Format

Return concise prose with three parts:

- **Recommendation:** one skill or one short arrow sequence.
- **Why:** one or two sentences tied to the actual skill's scope, mode, or gate.
- **Next step:** the exact skill name or a ready-to-use prompt for the first step.

Add at most one clarifying question only when a missing fact changes the route.

## Common Mistakes

| Rationalization / Mistake | Binding Rule |
| :--- | :--- |
| "List all 10 skills so the user can choose" | Recommend one skill or short sequence; zero catalogue dumps. |
| "The request is clear, so start executing it now" | Routing is strictly read-only; stop after the recommendation and next step. |
| "Guess mobile or web from the repo or screenshot" | Prototype targets require an explicit user-selected platform (`P02`). |
| "Require a design system before auditing accessibility or framing UX" | `auditing-interfaces` and `designing-experiences` operate standalone (`U03`). |
