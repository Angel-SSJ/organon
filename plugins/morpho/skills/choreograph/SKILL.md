---
name: choreograph
description: Use when orchestrating coordinated multi-element UI transitions—parent/child entrances, view swaps, FLIP sibling repositioning, or loading crossfades—while guaranteeing immediate t=0 usability, <=500ms bounds, and mid-flight interruption safety.
---

# Choreograph

Coordinate multi-element motion across coupled UI surfaces in the project's existing stack, documenting an explicit choreography dependency graph under `docs/morpho/motion/` and keeping `docs/morpho/registry.json` synchronized. Read [invocation.md](references/invocation.md), [motion-behavior.md](references/motion-behavior.md), [color-accessibility.md](references/color-accessibility.md), [platforms.md](references/platforms.md), [artifact-integrity.md](references/artifact-integrity.md), [vocabulary.md](references/vocabulary.md), and [rules.json](assets/rules.json).

## Invocation & System Check

- **Bare invocation:** ask **one** concise question for which multi-element flow or view transition to choreograph; modify zero files.
- **No formal design system (`systemState: "adopted"` or absent `registry.json`):** run `python scripts/morpho.py adopt --workdir <dir> --observations <json>` first so `docs/morpho/guidelines/adoption-baseline.md` and `docs/morpho/registry.json` exist. Never fabricate `design-tokens.json` or write ad-hoc `conventions.md` / custom `registry.json` schemas.
- **Declared complete system (`motion-and-animation` active):** read `design-tokens.json` (`primitive.motion.*`, `semantic.motion.*`) and derive every track duration and easing strictly from declared system tokens (`M07`).

## Choreography & Interruption Rules

1. **Explicit dependency graph & compositor/FLIP mechanics (`M05`, `vocabulary.md`):** declare focal-anchor, phased parent-child, view-swap, or *First–Last–Invert–Play* (`transform: translate3d`) relationships—never layout properties (`top`/`left`/`width`/`height`/`margin`). Keep single-control motion in `animate` and gesture/spring physics in `apple-design`.
2. **Immediate `t=0` usability (`M05`):** entering panels and child controls MUST remain clickable, focusable, and keyboard-responsive at `t=0` (`pointer-events: auto`, immediate focus readiness). Never gate inputs or clicks behind decorative stagger delays.
3. **Frequency & hard `<= 500ms` window (`M01`, `D23`):** keep frequent keyboard workflows (folder switching, filter lists) at `<= 150ms` or instant with zero stagger; keep the entire coordinated sequence plus bounded settlement fallback strictly `<= 500ms`.
4. **Mid-flight reversal, DOM cleanup & completion independence (`M02`, `M03`):** guard active tracks with a monotonic `transitionEpoch`/`AbortController`, snapshot live rects/computed frames before cancelling (`getAnimations()`), move focus cleanly before applying `hidden`/`inert` to outgoing views (zero stuck dual panels or orphan timers), and settle via `Promise.allSettled` + bounded timeout (`<= 500ms`), never `transitionend`/`animationend` alone.
5. **Reduced motion & non-motion cues (`D23`, `M04`, `D31`):** include `@media (prefers-reduced-motion: reduce)` (`0.01ms` durations, `animation-iteration-count: 1`, `scroll-behavior: auto`) plus synchronous JS `matchMedia` settlement preserving contrast, focus, and non-motion state cues.

## Sync `docs/morpho/motion/` & `registry.json`

1. Write `docs/morpho/motion/<flow>.md` with the dependency graph, per-layer timing/cancellation behavior, and explicit **verified** (`static`, or real `browser` checks actually run) vs. **unverified** (`browser`/`manual`/`native` not run, `M08`) checks.
2. Synchronize `docs/morpho/registry.json` matching [registry.schema.json](assets/registry.schema.json) (including valid `environment` `"web"|"android"|"ios"` and SHA-256 digests) and run `python scripts/morpho.py validate --workdir <dir> --scope all`.

## Runnable CLI Example

```bash
python scripts/morpho.py adopt --workdir . --observations observations.json
```

## Quick Reference

| Pattern | Coordination Strategy | Mandatory Invariants |
| :--- | :--- | :--- |
| Parent/child modal or palette | Shared scrim/panel trigger + bounded child reveal | `t=0` focus/click ready (`M05`), total `<= 500ms` (`D23`) |
| Outgoing <-> incoming view swap | Stacked grid overlap + directional translate/opacity | Synchronous focus handoff, zero stuck dual panels (`M02`/`M03`) |
| Sibling FLIP remove / reorder | Live rect snapshot + `translate3d` deltas + isolated exit | Cancelable per-element timers (`M02`/`M03`), no layout props |
| High-frequency list switch | Instant/crisp swap (`<= 150ms`, zero stagger) | `M01` responsiveness, `D31`/`M04` non-motion cues |

## Common Mistakes

| Rationalization / Mistake | Binding Rule |
| :--- | :--- |
| "Disable `pointer-events` until child stagger finishes" | Controls MUST be interactive and keyboard-accessible at `t=0` (`M05`). |
| "Log conventions in `docs/morpho/conventions.md` or custom `registry.json` fields" | Always sync `docs/morpho/registry.json` (`D24` schema with valid `environment`) and `validate --scope all`. |
| "Set reduced motion to `0ms` or `transition: none` or exceed `500ms` total fallback" | Enforce `0.01ms` reduced-motion CSS (`D23`) and total span/watchdog `<= 500ms`. |
