---
name: designing-interactions
description: Use when designing, specifying, implementing, or refining interactive controls, microinteractions (Trigger, Rules, Feedback, Loops and Modes), control state matrices, Undo and error-tolerance flows, Norman affordances/signifiers/mappings/constraints, or tactile direct-manipulation gestures with keyboard and single-pointer parity.
---

# Designing Interactions

Design and implement predictable, error-tolerant, edge-case-proof controls, microinteractions, and direct-manipulation interactions across Web, iOS, and Android stacks while keeping `docs/morpho/` synchronized.

Read [microinteractions.md](references/microinteractions.md) and kernel references [cognitive-interaction-model.md](../using-morpho/references/cognitive-interaction-model.md), [ux-principles.md](../using-morpho/references/ux-principles.md), [ethical-ux.md](../using-morpho/references/ethical-ux.md), [color-accessibility.md](../using-morpho/references/color-accessibility.md), [motion-behavior.md](../using-morpho/references/motion-behavior.md), [platforms.md](../using-morpho/references/platforms.md), [artifact-integrity.md](../using-morpho/references/artifact-integrity.md), [invocation.md](../using-morpho/references/invocation.md), and [rules.json](../using-morpho/assets/rules.json).

## Invocation & Scope

- **Bare invocation:** Ask **one** concise question for which control, microinteraction, or interaction problem to design or refine; touch zero files.
- **Stack preservation (`P06`):** Implement or specify in the project's existing stack (HTML/CSS/JS, SwiftUI, Kotlin/Compose, etc.). When `docs/morpho/registry.json` is absent on an existing app and edits are requested, run `python ../using-morpho/scripts/morpho.py adopt --workdir <dir> --observations <json>` first; never invent a complete `design-tokens.json`.
- **Clean boundaries:** Hand timing curves, compositor animation, FLIP choreography, and motion auditing/removal to `engineering-motion`; hand visual layout/hierarchy/theming to `crafting-interfaces`; hand standalone read-only audits to `auditing-interfaces`.

## Workflow

1. **Replay the real timeline & locate the Gulf:** Trace press -> immediate acknowledgment -> request -> response -> settled state for both normal and worst-case paths. Use Norman's **Two Gulfs** and **Seven Stages of Action** ([cognitive-interaction-model.md](../using-morpho/references/cognitive-interaction-model.md)) to isolate whether confusion is in Execution (missing/false affordance, unclear signifier, poor mapping, wrong constraint) or Evaluation (missing/delayed/dishonest feedback, hidden mode).
2. **Design the Four-Part Microinteraction ([microinteractions.md](references/microinteractions.md)):**
   - **Trigger (`I01`):** Make existence, action, and every state (`default`, `hover`, `focus-visible`, `active`, `disabled` [solid `D22`], `loading`) distinct; pair any hidden gesture with a visible fallback.
   - **Rules & State Matrix (`I02`, `I03`):** Define rest, press, waiting, slow wait (`>400ms`/`>1s`/`>10s`), repeat press, opposite press midway, confirmed done, **refused (4xx)** vs. **no answer / unknown outcome (timeout/offline/5xx)** with idempotent retry, partial reversal, and leave/return recovery. Never display errors while typing; validate on blur/submit and keep Submit actionable with inline guidance.
   - **Feedback (`D31`, `E03`):** Respond within `<= 100ms`, prefer in-place control feedback over toast spam, pair visual cues with non-color/non-sound channels, and keep progress honest.
   - **Loops & Modes (`I05`):** Apply progressive reduction in long loops; eliminate unnecessary modes or make active mode + exit unmistakable.
3. **Engineer Error Tolerance & Honest Undo (`I04`, `I06`):**
   - Remove false affordances and misleading signifiers **before** adding true cues (`I06`).
   - Distinguish **Slips** (separate destructive controls, Undo, mode visibility) from **Mistakes** (align System Image, explicit consequences, natural constraints).
   - Match **Undo** strictly to what is genuinely reversible (`I04`); state clearly what stands if partial side effects already fired.
4. **Tactile Direct Manipulation & Accessibility Parity (`M06`, `D19`, `D20`, `P06`):**
   - For swipe actions, drag-to-dismiss sheets, detents, or long-press interactions across Web, iOS, or Android, ALWAYS provide explicit single-pointer action buttons (`>= 44×44px` web / `44pt` iOS / `48dp` Android), full keyboard support (`Escape`, `Arrow`, `Tab`, `Enter`/`Space`), and native accessibility custom actions / rotors (`M06`).
   - Pair translucent sheets/docks with `prefers-reduced-transparency` / OS solid high-contrast fallbacks (`platforms.md`) and coordinate spring/motion mechanics with `engineering-motion` (`D23`, `M02`–`M04`).
5. **Verify, sync & report honestly:** Run rules by hand across first load, empty input, valid unusual input, stray double-press, late response, failed persistence, and leave/return. Sync `docs/morpho/registry.json` (`morpho.py adopt` or consumer hash refresh) and run `python ../using-morpho/scripts/morpho.py validate --workdir <dir> --scope all`. Keep unexecuted `browser`, `manual`, and `native` (VoiceOver/TalkBack/simulator) checks explicitly `unverified` (`M08`, `P06`).

## Common Mistakes

| Rationalization / Mistake | Binding Rule |
| :--- | :--- |
| "Show `'Not saved'` on a network timeout" | Timeout/5xx leaves outcome **unknown**; never assert it failed—retry safely with idempotency (`I02`). |
| "Validate email red-error on the first keystroke" | Show no validation errors while typing; validate on blur/submit (`I03`). |
| "Swipe/drag handle is enough on mobile UIs" | Drag/swipe-only violates WCAG SC 2.5.1/2.1.1 (`M06`); expose explicit buttons + keyboard/AT actions. |
| "Add a helper tooltip next to a misleading label" | Remove or fix the false signal first (`I06`). |
| "Add `'Are you sure?'` to every routine action" | Prefer Undo for reversible actions; reserve confirmations for rare irreversible consequences (`I04`). |

REQUIRED BACKGROUND: `using-morpho`
