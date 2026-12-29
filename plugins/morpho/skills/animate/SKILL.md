---
name: animate
description: Use when adding, implementing, or wiring UI motion for a single interactive control or isolated state transition in a new or existing project while honoring duration caps, mid-flight reversal, completion-event independence, and reduced-motion fallbacks.
---

# Animate

Add purposeful, interruptible, reduced-motion-safe animation to a single control or component in the project's existing stack, documenting motion decisions under `docs/morpho/motion/` and keeping `docs/morpho/registry.json` synchronized. Read [invocation.md](references/invocation.md), [motion-behavior.md](references/motion-behavior.md), [color-accessibility.md](references/color-accessibility.md), [platforms.md](references/platforms.md), [artifact-integrity.md](references/artifact-integrity.md), [vocabulary.md](references/vocabulary.md), and [rules.json](assets/rules.json).

## Invocation & System Check

- **Bare invocation:** ask **one** concise question for which control and interaction state to animate; modify zero files.
- **No formal design system (`systemState: "adopted"` or no `registry.json`):** run `python scripts/morpho.py adopt --workdir <dir> --observations <json>` first to create/update `docs/morpho/guidelines/adoption-baseline.md` and `docs/morpho/registry.json` (`systemState: "adopted"`). Never invent a complete `design-tokens.json` or ad-hoc root `README.md` registry.
- **Declared complete system (`motion-and-animation` active):** read `design-tokens.json` (`primitive.motion.*`, `semantic.motion.*`) and bind transitions strictly to declared CSS variables/tokens (`M07`), never magic numbers.

## Single-Control Motion Engineering Rules

1. **Compositor properties & anchoring (`vocabulary.md`):** animate `transform` (`translate`/`scale`), `opacity`, dynamic `transform-origin`, and `@starting-style` + `transition-behavior: allow-discrete`—never layout properties (`width`/`height`/`top`/`left`). Keep multi-surface orchestration in `choreograph` and direct-manipulation spring gestures in `apple-design`.
2. **Frequency & hard cap (`M01`, `D23`):** keep high-frequency actions (filter chips, toggles, list focus) crisp at `<= 150ms` or instant; keep all UI transitions `<= 500ms` (`D23`, `plugin-policy`). The numeric cap is a Morpho engineering policy, not a WCAG threshold; do not label a duration overage as a WCAG failure.
3. **Mid-flight reversal & cancellation (`M02`):** opening -> closing -> opening or DOM removal mid-flight must reverse or cancel smoothly from the current visual state (`getAnimations()` / monotonic transition token) with zero stuck overlays, `inert` traps, or orphan timers.
4. **Completion-event independence (`M03`):** update semantic state (`aria-expanded`, focus restoration, `hidden`/`inert` gating) immediately or pair transition promises with deterministic bounded timeouts (`duration + buffer <= 500ms`)—never rely solely on `animationend` or `transitionend`.
5. **Reduced motion & accessible cues (`D23`, `M04`, `D31`):** include `@media (prefers-reduced-motion: reduce)` (`0.01ms` transition/animation duration, `animation-iteration-count: 1`, `scroll-behavior: auto`) plus synchronous JS `matchMedia` settlement, preserving full task completion and non-motion visual cues (border/fill/icon/text). The all-stylesheet query and `0.01ms` fallback are `D23` `plugin-policy`; `M04` `WCAG` functional equivalence stays `unverified` until the reduced-motion path is actually exercised in a browser or native environment.

## Sync `docs/morpho/motion/` & `registry.json`

1. Write `docs/morpho/motion/<control>.md` recording bound tokens, reversal/cancellation logic, `M01`–`M08` / `D23` checks, and separate **verified** checks (`static`, or real `browser` runs if actually executed) from **unverified** checks (`browser`/`manual`/`native` not run, `M08`).
2. Update `docs/morpho/registry.json` (re-run `adopt` for adopted apps or update `artifacts["motion:<control>"]` + `consumers["consumer:<control>"]` via `morpho_runtime.registry` matching [registry.schema.json](assets/registry.schema.json)) and verify with `python scripts/morpho.py validate --workdir <dir> --scope all`.

## Runnable CLI Example

```bash
python scripts/morpho.py adopt --workdir . --observations observations.json
```

## Quick Reference

| Project State | Required Sync Path | Key Motion Rules |
| :--- | :--- | :--- |
| Adopted / plain app | `morpho.py adopt` -> edit source -> `docs/morpho/motion/<name>.md` -> refresh `adopt` + `validate` | `M01`–`M04`, `D23` (`<=500ms`, `0.01ms` reduced motion) |
| Declared complete system | Read `motion-and-animation` tokens -> edit source binding tokens -> `docs/morpho/motion/<name>.md` -> register artifact/consumer + `validate` | `M07` token reuse + `M01`–`M04`, `D23` |

## Common Mistakes

| Rationalization / Mistake | Binding Rule |
| :--- | :--- |
| "Skip `adopt`/`registry.json` and log conventions in `README.md` or ad-hoc `tokens.json`" | Always sync `docs/morpho/registry.json` (`systemState: "adopted"` or declared system) + `docs/morpho/motion/<name>.md`. |
| "Clear `.is-confirming` or hide panel only on `animationend`/`transitionend`" | Guard with deterministic bounded timeout / `getAnimations()` / reduced-motion sync (`M03`). |
| "Use `transition: none` or leave high-frequency chips >150ms" | Use explicit `0.01ms` / `animation-iteration-count: 1` (`M04`/`D23`) and `<= 150ms` for high-frequency controls (`M01`). |
