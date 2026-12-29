# Motion, Choreography & Reduced-Motion Behavior

Normative rules governing UI motion tokens, interactive transitions, choreography, gesture alternatives, and verification boundaries (`D23`, `M01`–`M08`).

## 1. Purpose & Interaction Frequency (`M01`, authority `heuristic`)

- Motion MUST serve a clear purpose—orientation, spatial continuity, state feedback, or attention guidance—never decorative distraction.
- Match duration and amplitude to interaction frequency: high-frequency actions (list selection, typing, inline toggles, keyboard navigation) should feel crisp or instant (`<= 150ms`) and MUST NOT delay task completion.

## 2. Duration Cap & Reduced-Motion Support (`D23`, `M04`)

- **Duration cap (`D23`, `plugin-policy`):** Standard UI transitions MUST NOT exceed `500ms`. The `500ms` numeric ceiling is a Morpho engineering policy; WCAG 2.2 SC 2.3.3 is a separate reduced-motion requirement assessed under `M04`, not the source of the cap.
- **Reduced-motion safeguard (`D23`, plugin-policy; `M04`, WCAG SC 2.3.3 where applicable):** Every stylesheet with transitions or animations MUST include `@media (prefers-reduced-motion: reduce)` (`0.01ms` duration, `animation-iteration-count: 1`, `scroll-behavior: auto`) while preserving state visibility, focus position, and full task completion. The all-stylesheet policy and `0.01ms` fallback are Morpho requirements, not WCAG thresholds.
- **Evidence and authority:** A missing media query alone establishes a `D23` plugin-policy finding, not a failed `M04` WCAG functional-equivalence check. Record `M04` as browser `unverified` until exercised, and attribute a WCAG failure only when the applicable criterion and observed failure are supported by evidence. Do not infer loss of focus, visibility, or task completion from CSS absence alone.

## 3. Interruptibility & Rapid Reversal Safety (`M02`, authority `heuristic`)

- Interactive transitions (drawers, accordions, tabs, popovers, hover/press feedback) MUST remain interruptible mid-flight.
- Reversing a trigger rapidly (e.g., open -> close -> open before settlement) MUST transition cleanly from the current visual state without stuck overlays, orphan backdrops, or broken layout geometry.

## 4. Completion-Event Independence (`M03`, authority `plugin-policy`)

- Visibility, focus restoration, `hidden`/`inert`/`aria-expanded` attributes, and DOM removal MUST NOT depend solely on `animationend` or `transitionend` firing.
- Under `prefers-reduced-motion: reduce`, backgrounded tabs, zero-duration overrides, or interrupted transitions, completion events may never fire. Update semantic state immediately or guard cleanup with deterministic timeouts / `getAnimations()` settlement.

## 5. Choreography & Immediate Usability (`M05`, authority `heuristic`)

- Coordinated multi-element transitions MUST declare an explicit dependency relationship (shared parent, sequential phase, or focal anchor) rather than arbitrary staggered delays.
- Interactive controls inside entering views MUST remain immediately actionable—never block pointer or keyboard input behind decorative stagger delays.

## 6. Direct-Manipulation Alternatives (`M06`, authority `WCAG`)

- Every swipe, drag, pinch, or long-press gesture MUST expose accessible keyboard (`Enter`, `Space`, arrow keys, explicit action buttons) and single-pointer alternatives (WCAG SC 2.5.1, SC 2.1.1).

## 7. Motion Token Reuse & Scope Containment (`M07`, authority `plugin-policy`)

- When `motion-and-animation` (`primitive.motion.*`, `semantic.motion.*`) is active in `design-tokens.json`, bind transitions to declared system motion tokens (`duration`, `cubicBezier`, `transition`).
- When removing or simplifying animations (`remove-animations`), scope edits strictly to the target motion behavior so unrelated registered consumers (`registry.consumers`) and semantic tokens remain valid.

## 8. Native Verification Boundary (`M08`, authority `platform-guidance`)

- Browser-rendered HTML simulations cannot verify native iOS/Android spring physics, OS reduced-motion overrides, or VoiceOver/TalkBack focus announcements. Record `method: "native"` checks as `status: "unverified"` unless actually tested on a native device or simulator.

## 9. Editorial Web Motion Budget & Anti-Slop Bans (Context-Aware)

- **Universal anti-slop motion bans (all platforms and web contexts):** Never apply generic scroll-triggered fade-ins to every card/row, parallax on readable text, 3D hover tilt on cards, scroll-jacking/smooth-scroll hijacking, or auto-advancing carousels/timed tabs. Any continuous ambient motion exceeding `5s` MUST provide a pause/stop control (WCAG SC 2.2.2).
- **Interactive apps (mobile iOS/Android, desktop, SaaS tools):** Skip theatrical hero entrances and scroll-driven moments; prioritize immediate task responsiveness (`M01`) and native platform conventions (`platforms.md`).
- **Editorial & landing web pages only (inferred from marketing/company/launch page context):** Limit page-level motion to three deliberate layers—content MUST remain readable at rest without JS and under `prefers-reduced-motion: reduce`:
  1. **One-time hero entrance on load:** `transform`/`opacity` settle once on initial visit, never replayed on scroll, never hiding content permanently.
  2. **1–2 purposeful moments:** Bounded inside their own `position: sticky` sections (photo- or type-led for non-tech businesses; shader/canvas/scene allowed only for tech/software/gaming).
  3. **Quiet hover & press layer:** Gated to `(hover: hover) and (pointer: fine)` with full keyboard focus parity (e.g., linked card lift `2px`, linked image zoom `1.02–1.03` clipped inside `overflow: hidden`, button press `scale(0.985)`, never resizing neighbors).
