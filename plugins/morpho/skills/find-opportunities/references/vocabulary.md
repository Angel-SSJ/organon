# UI Animation Vocabulary Reference

Shared canonical glossary for naming motion patterns, decomposing composite effects, verifying mechanics, and routing to the matching Morpho command. Read alongside [motion-behavior.md](motion-behavior.md).

## Pattern Glossary

| Term | Description & Typical Properties | Duration / Frequency Guidance | Reduced-Motion (`M04`) & Interruptibility (`M02`) | Primary Morpho Command |
| :--- | :--- | :--- | :--- | :--- |
| **Origin-Anchored Reveal** (`transform-origin` scale-fade) | Surface expands smoothly from the trigger control's adjacent edge or corner using compositor `transform: scale(0.92..0.96 -> 1)` + `opacity`, setting `transform-origin` dynamically to match placement/flips (`@starting-style` + `allow-discrete` when opening from `display: none`). Never animate `width`/`height`/`top`/`left`. | High/medium-frequency triggers: ~`120ms–200ms` open, ~`80ms–150ms` close (`<= 500ms` hard cap `D23`). | Strip scale; keep instant switch (`0.01ms`) or subtle opacity fade (`M04`); reverse smoothly mid-flight (`M02`). | `animate` |
| **Container Transform / Shared-Element Continuity** | Single entity morphs across views or hierarchy levels (card -> detail hero) while surrounding non-shared context yields cleanly (e.g., View Transitions / paired geometry). | Deliberate navigation: `250ms–450ms` decelerating enter (`<= 500ms` cap `D23`). | Replace travel/zoom with short in-place crossfade or instant view swap (`0.01ms`), preserving scroll & focus. | `choreograph` |
| **Layout Projection / FLIP Reorder** | Same-view siblings smoothly relocate within a shared container (*First–Last–Invert–Play* delta via `transform: translate(...)`) while preserving component role and structure. | Responsive spatial tracking: `180ms–320ms` (`<= 500ms` cap `D23`). | Snap DOM/grid order (`0.01ms`) + use non-motion badge/highlight/status cues. | `choreograph` |
| **Off-Canvas Slide + Scrim Dissolve + Sibling Nudge** | Composite transition coupling an entering drawer/sheet (`transform: translate`), a dimming backdrop (`opacity`), and a gentle workspace offset (`transform`), coordinated synchronously without blocking child controls. | Asymmetric: `180ms–280ms` ease-out enter, `140ms–220ms` brisk exit (`<= 500ms` cap `D23`). | Suppress spatial `translate`; keep state, `hidden`/`inert`, and focus working instantaneously (`M03`, `M04`). | `choreograph` (or `apple-design` for direct-manipulation sheet physics) |
| **Spring / Direct-Manipulation Continuity** | Gesture-driven, velocity-preserving motion (drag-to-dismiss, rubber-banding, interruptible detents) paired with explicit keyboard and single-pointer alternatives (`M06`). | Responsive to pointer velocity; non-gesture detents `<= 500ms`. | Reduce bounce/travel (`scale`/`translate` suppressed); snap detents & expose button controls (`M06`). | `apple-design` |
| **Micro-Feedback / State Cue** | Fast press compression, focus ring arrival, toggle thumb glide, or validation shake confirming immediate input. | High-frequency input: `<= 150ms` or instant (`M01`). | Replace spatial shake/slide with non-motion color/border/text/icon cues (`D31`, `M04`). | `animate` |

## Disambiguating Ambiguous Effects

1. **Same view vs. cross-view identity?** Within the same container with unchanged component structure -> **Layout / FLIP Reorder**. Expanding into a structurally richer detail role -> **Shared-Element / Container Transform**.
2. **One isolated element vs. multiple coupled layers?** Single trigger-to-popover/toggle -> **`animate`**. Drawer + scrim + main nudge or parent/child phased entrance -> **`choreograph`** (enforce `M05`: child controls interactive at `t = 0`, never blocked behind stagger delays).
3. **Scroll/swipe/drag physics + Apple tactile feel?** -> **`apple-design`** (requires explicit keyboard + single-pointer fallback `M06` and honest `native` `unverified` reporting `M08`).
4. **Action intent?** Implement (`animate`, `choreograph`, `apple-design`), read-only audit (`review-animations`, `find-opportunities`), refine existing (`improve-animations`), or strip safely while keeping `M03` completion-event independence (`remove-animations`).
