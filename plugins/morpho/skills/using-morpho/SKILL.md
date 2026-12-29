---
name: using-morpho
description: Use when a user needs help choosing the right Morpho command or short sequence for a UI, UX, accessibility, or motion task—routing read-only to one grounded recommendation with a reason and next step without executing the workflow.
---

# Using Morpho

Route a described task to **one** Morpho command or **one short sequence**, grounded in the actual installed skills. This skill is strictly read-only: recommend, explain why, and name the next step. Never run the recommended workflow, edit source, write `docs/`, or dump the full command catalogue.

Read [invocation.md](references/invocation.md) and [migration.md](references/migration.md).

## Invocation

- **Specified request:** identify the goal, requested deliverable, current project state (existing system or app, platform, read-only versus repair), and scope. Inspect the project only as needed to answer the routing question.
- **Bare or ambiguous request:** ask **one** concise question that would change the route—for example the deliverable, the affected flow, or whether the user wants a report or a repair. Do not ask again for facts already supplied. Touch zero files.

## Capability Grounding

Before naming a command or describing what it can do, open that command's actual `SKILL.md` from its sibling skill directory. Relative to this file, use `../<command>/SKILL.md`; in the packaged plugin the same file is `skills/<command>/SKILL.md` below the package root. Read only enough to confirm scope, gates, and output mode. Do not create, copy, or rename command entrypoints. If an actual skill file is unavailable or unreadable, say so and do not invent its capability.

## Routing Map

Start with the deliverable, not the vocabulary. These are signals, not a menu to reproduce.

| Request signal | Route |
| :--- | :--- |
| User journeys, information architecture, flow/content/state design, user research plans, interview guides, or synthesis of real UX evidence (transcripts, surveys, usability notes, tickets, NPS) | `ux-design` |
| Writing or reviewing UI microcopy, CTAs, error messages, empty states, confirmation dialogs, tooltips, onboarding copy, voice/tone, or localization notes | `ux-copy` |
| General UI/UX implementation, adopting existing conventions, or a standalone accessibility audit of an existing app | `design-engineering` |
| Create, update, or audit tokens, a design system, or its component layer | `design-system` |
| Runnable HTML prototype, component showcase, or flow for an explicit web/Android/iOS target | `prototype` (subject to the system and target gates below) |
| One control or isolated state transition needs motion | `animate` |
| Several elements or states must move together with dependency, timing, and cancellation | `choreograph` |
| Apple-inspired hierarchy, navigation, typography, depth, gesture, sheet, swipe, or translucent-surface refinement | `apple-design` |
| Name or explain a motion effect without editing code | `animation-vocabulary` |
| Read-only review of existing motion or a diff | `review-animations` |
| Find where motion would help and where it should stay absent | `find-opportunities` |
| Audit motion and plan or implement requested improvements | `improve-animations` |
| Remove unnecessary motion and its unused implementation | `remove-animations` |
| Stress-test realistic extreme inputs or states and repair in-scope defects | `break-ui` |

## Sequence Rules

1. Prefer one command. Use a sequence only for a real prerequisite or handoff.
2. **Prototype gate:** `prototype` requires a complete declared design system and an explicit user-chosen web/Android/iOS target. If the system is missing or partial, recommend `design-system` first, then `prototype`. If the platform is not chosen, ask for it; never guess.
3. If the experience is not yet defined, put `ux-design` before system or prototype work. Do not require a visual system for conceptual UX deliverables.
4. Keep sequences short: normally two commands, at most three when UX definition, a system prerequisite, and prototype delivery all genuinely apply.
5. Preserve role boundaries: `ux-design` owns integral UX, research planning, and evidence synthesis; `ux-copy` owns focused interface microcopy writing and review; `design-engineering` keeps general UI/UX execution and standalone accessibility auditing.

## Output Format

Return concise prose with these parts:

- **Recommendation:** one command or one arrow sequence.
- **Why:** one or two sentences tied to the actual skill's scope or gate.
- **Next step:** the exact command or a ready-to-use prompt for the first step.

Add at most one clarifying question only when a missing fact changes the route.

## Common Mistakes

| Rationalization / Mistake | Binding Rule |
| :--- | :--- |
| "List every command so the user can decide" | Recommend one command or short sequence; no catalogue dump. |
| "The request sounds clear, so start the workflow" | Routing is read-only; stop after the recommendation and next step. |
| "This skill probably supports that" | Open the actual recommended skill file before describing its capability. |
| "Guess mobile or desktop from the viewport" | Prototype targets require an explicit user-selected platform. |
| "Create a system for a conceptual journey" | Conceptual UX does not require a visual system; prototype generation does. |
