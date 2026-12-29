---
name: animation-vocabulary
description: Use when identifying exact UI animation terminology, decomposing an ambiguous or composite motion effect, comparing motion mechanics, or selecting the right Morpho motion command without modifying source files.
---

# Animation Vocabulary

Identify, decompose, and route UI motion effects accurately—strictly read-only (modify zero workspace files). Read [invocation.md](references/invocation.md), [vocabulary.md](references/vocabulary.md), and [motion-behavior.md](references/motion-behavior.md).

## Workflow

1. **Clarify only if empty:** On a bare invocation with no effect description, ask **one** concise question for what the user wants animated or named, touching zero files.
2. **Name the exact pattern(s):** Map the request to canonical terms in [vocabulary.md](references/vocabulary.md) (e.g., *Origin-Anchored Reveal*, *Container Transform / Shared-Element Continuity*, *Layout Projection / FLIP Reorder*, *Off-Canvas Slide + Scrim Dissolve + Sibling Nudge*, *Spring / Direct-Manipulation Continuity*).
3. **Decompose composite effects:** Break multi-part animations into each moving surface, its compositor properties (`transform`, `opacity`, `transform-origin`, `@starting-style`), and its coordination dependency.
4. **Attach normative motion constraints:** Always specify:
   - Interaction frequency & `D23` hard cap (`<= 150ms` high-frequency, standard UI `<= 500ms`).
   - `M02` interruptibility & reversal from current in-flight state.
   - `M03` completion-event independence (`hidden`/`inert`/focus must not wait solely on `animationend`/`transitionend`).
   - `M04` `@media (prefers-reduced-motion: reduce)` (`0.01ms` / non-spatial fallback keeping task completion intact) and `M05` immediate usability (never gate child interaction behind stagger delays).
   - `M07` system token reuse when `motion-and-animation` tokens exist.
5. **Route to the right Morpho command(s):** Recommend the single best implementation, audit, discovery, improvement, or removal command without claiming work was run or editing files.

## Quick Reference

| Effect / Intent | Canonical Vocabulary | Recommended Command |
| :--- | :--- | :--- |
| Popover growing from trigger corner | Origin-Anchored Reveal (`transform-origin` + `scale`/`opacity`) | `animate` (implement) / `review-animations` (audit) |
| Card morphing into detail hero | Shared-Element / Container Transform | `choreograph` |
| Reordered cards sliding in grid | Layout Projection / FLIP Reorder | `choreograph` |
| Drawer + scrim + canvas push | Off-Canvas Slide + Scrim Dissolve + Sibling Nudge | `choreograph` |
| Gesture drag/spring physics | Direct-Manipulation Continuity (+ keyboard fallback) | `apple-design` |
| Discover / refine / strip motion | Opportunistic survey / targeted fix / safe stripping | `find-opportunities` / `improve-animations` / `remove-animations` |

## Common Mistakes

| Mistake | Binding Rule |
| :--- | :--- |
| Suggesting `width`/`height`/`top`/`left` transitions for popovers or FLIP | Recommend compositor `transform` + `opacity` + `transform-origin`. |
| Treating a drawer + scrim + push composite as an unnamed single transition | Decompose each layer and route multi-surface coordination to `choreograph`. |
| Modifying code or docs when answering a vocabulary lookup | Keep `animation-vocabulary` strictly read-only (`0` edits). |
