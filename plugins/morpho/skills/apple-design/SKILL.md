---
name: apple-design
description: Use when applying Apple-inspired fluid interaction or interface principles—such as clear hierarchy, purposeful navigation, typographic refinement, layered depth, direct-manipulation gestures, spring sheets, swipe actions, or translucent surfaces—within a project's declared web, iOS, Android, or other current stack, with reversible motion, keyboard/pointer parity, reduced-motion/transparency fallbacks, and honest native verification.
---

# Apple Design

Apply Apple-inspired interaction and interface principles—hierarchy, navigation clarity, typographic restraint, layered depth, tactile direct manipulation, and spring-based motion—to the project's existing stack. Examples include HTML/CSS/JS for web, SwiftUI for iOS, Kotlin/Compose for Android, or another declared web/mobile technology; these are examples, not an exhaustive framework requirement. Keep accessible parity and synchronized `docs/morpho/`. Read [invocation.md](references/invocation.md), [ux-principles.md](references/ux-principles.md), [motion-behavior.md](references/motion-behavior.md), [color-accessibility.md](references/color-accessibility.md), [platforms.md](references/platforms.md), [artifact-integrity.md](references/artifact-integrity.md), and [rules.json](assets/rules.json).

## Invocation & Platform Contract

- **Bare invocation:** ask **one** concise question for which Apple-inspired surface, principle, or flow to refine; touch zero files.
- **Preserve target stack (`P06`):** work in the project's declared stack and edit those files in place—for example HTML/CSS/JS (`web`), SwiftUI (`ios`), or Kotlin/Compose (`android`). Never migrate a native target to another framework; other declared web/mobile technologies are equally valid.
- **Scope to the requested principle:** a hierarchy, navigation, typography, or visual-refinement request uses those Apple-inspired principles only. Do not force sheet, swipe, dock, or gesture mechanics onto static interface work, and do not require direct-manipulation controls that the requested scope does not contain.
- **No formal design system (`systemState: "adopted"` or missing `registry.json`):** run `python scripts/morpho.py adopt --workdir <dir> --observations <json>` first so `docs/morpho/guidelines/adoption-baseline.md` and `docs/morpho/registry.json` exist. Never invent `design-tokens.json`, root `registry.json`, or ad-hoc `conventions.md` / `motion-tokens.json`. If a declared system is active, bind motion to `design-tokens.json` (`M07`).

## Tactile Gesture & Accessibility Rules

1. **Interruptible spring & mid-flight reversal (`M02`, `M03`, `D23`):** keep drags (`translate3d` / scrim `opacity`) catchable and velocity-reversible mid-dismiss; cap non-gesture transitions at `<= 500ms` (`D23`); restore focus before setting `inert`/`hidden` and never depend solely on `animationend`/`transitionend` (`M03`).
2. **Keyboard & single-pointer alternatives (`M06`, `D20`):** never leave drag/swipe as the only path (WCAG SC 2.5.1, 2.1.1). Provide explicit single-pointer buttons (`>= 44x44px` web / `44pt` iOS / `48dp` Android), `Escape` / `Arrow` / `Tab` support, and accessibility rotor/custom semantics actions on native targets.
3. **Reduced motion & reduced transparency (`D23`, `M04`, `D16`):**
   - Web: `@media (prefers-reduced-motion: reduce)` (`0.01ms`, `animation-iteration-count: 1`, `scroll-behavior: auto`) + `matchMedia` sync snap; translucent surfaces MUST add `@media (prefers-reduced-transparency: reduce)` (`backdrop-filter: none`, solid high-contrast fallback).
   - Native: use `@Environment(\.accessibilityReduceMotion)` (SwiftUI) or OS animator-duration scale / `snap()` (Android Compose).

## Sync `docs/morpho/motion/` & `registry.json`

1. Write `docs/morpho/motion/<component>.md` documenting detents, velocity reversal, keyboard/single-pointer alternatives (`M06`), reduced-motion/transparency fallbacks, and an explicit **verified** (`static` / real `browser` checks) vs. **unverified** table (`M08`: mark `native` iOS/Android checks and VoiceOver/TalkBack `unverified` unless executed on a real simulator/device).
2. Synchronize `docs/morpho/registry.json` matching [registry.schema.json](assets/registry.schema.json) with accurate `"environment"` (`"web"|"ios"|"android"`) and run `python scripts/morpho.py validate --workdir <dir> --scope all`.

## Runnable CLI Example

```bash
python scripts/morpho.py adopt --workdir . --observations observations.json
```

## Quick Reference

| Focus Area | Mandatory Implementation & Record |
| :--- | :--- |
| Sheet / detent physics | Reversible velocity spring, catchable mid-closing (`M02`), non-gesture `<= 500ms` (`D23`) |
| Gesture parity (`M06`) | Explicit `>= 44px`/`48dp`/`44pt` buttons + `Escape`/arrows/custom accessibility actions |
| Blur / glass dock | `@media (prefers-reduced-transparency: reduce)` solid high-contrast surface (`D16`) |
| Native iOS / Android | Keep `.swift` / `.kt`; record `environment: "ios"|"android"`; mark device/AT `unverified` (`M08`) |

## Common Mistakes

| Rationalization / Mistake | Binding Rule |
| :--- | :--- |
| "Write `conventions.md`, root `registry.json`, or `motion-tokens.json` instead of `adopt`" | Always sync `docs/morpho/registry.json` (`D24`) + `adoption-baseline.md` and run `validate --scope all`. |
| "Swipe/drag handle is enough on touch-like mobile UIs" | Drag/swipe-only violates WCAG SC 2.5.1/2.1.1 (`M06`); add single-pointer buttons + keyboard/AT actions. |
| "Claim SwiftUI/Kotlin gesture & VoiceOver work from static review or HTML simulation" | Keep unexecuted `native`/simulator/screen-reader checks strictly `unverified` (`M08`, `P06`). |
