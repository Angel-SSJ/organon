# Target Platforms, Idioms, Selection Gates & Verification Boundaries

Shared platform conventions, symmetric Web / iOS (Apple HIG) / Android (Material) idioms, font delivery specifics, explicit platform selection rules, and HTML-simulation vs. native verification boundaries (`P01`–`P06`, `M08`).

## 1. Explicit Target Environment Gate (`P01` / `P02`)

Valid target environments (`VALID_ENVIRONMENTS`) are strictly: `"web"`, `"android"`, or `"ios"`.

- **Explicit user choice required:** Both `P02` (`rules.json`: explicit user-selected target environment prerequisite) and `P01` (`prototype.py`: validates `environment` + non-inferred `environmentEvidence`) require the user to explicitly choose `"web"`, `"android"`, or `"ios"`.
- **Forbidden inferences:** Repository clues (`package.json`, `build.gradle`, `Info.plist`, `.xcodeproj`) and viewport widths NEVER qualify as `environmentEvidence`. Strings containing `"inferred"`, `"guessed"`, `"assumed"`, `"auto-detected"`, `"viewport"`, or `"repo clue"` are rejected by `validate_prototype_request()`.
- **Complete design system prerequisite (`P01`):** Prototypes additionally require `registry.systemState == "complete"` (all 7 mandatory layers `current`).

## 2. Distinct Artifact Per Target Environment (`P03`)

- Store each prototype at `docs/morpho/prototypes/<prototype-name>.html` alongside its companion contract `docs/morpho/prototypes/<prototype-name>.md`.
- Maintain distinct artifact files and `registry.json` entries for each target environment (for example `checkout-web.html`, `checkout-android.html`, `checkout-ios.html`), recording `environment` explicitly on every `ArtifactRecord`.

## 3. Symmetric Platform Conventions & Visual/Interaction Idioms

Morpho is platform-agnostic: preserve the project's declared stack (HTML/CSS/JS, SwiftUI/UIKit, Kotlin/Compose, Flutter, etc.) and apply the target platform's native idioms without forcing vendor lock-in.

| Platform | Units & Targets | Visual, Depth & Navigation Idioms | Typography & Font Delivery | Accessibility & Reduced-Sensory Parity |
| :--- | :--- | :--- | :--- | :--- |
| **Web** | `px`, `rem`, `ch`; target `>= 24×24px` (AA) / `44×44px` (AAA, `D20`) | Semantic HTML5 landmarks, persistent navigation with clear "you are here" orientation, browser back-button integrity, two-part elevation shadows (light) / surface lightness steps (dark), optional subtle translucency only with solid fallback | `clamp()` fluid scaling, `max-inline-size: 45ch–75ch`, WOFF2 subsetting (`< 200KB` font data budget per initial page), `font-display: swap`, critical `<link rel="preload">`, metric-matched system fallback stack, native subpixel smoothing (`D21`) | WAI-ARIA (`D27`), `:focus-visible` (`D19`), keyboard parity (`M06`), `@media (prefers-reduced-motion: reduce)` (`0.01ms`, `D23`), `@media (prefers-reduced-transparency: reduce)` (`backdrop-filter: none`, solid contrast surface), `forced-colors` |
| **iOS (Apple HIG)** | `pt` (layout & text); target `>= 44×44pt` minimum | Clear typographic hierarchy, bottom tab bars / split navigation, safe-area insets (status bar, Dynamic Island, home indicator), layered depth & spring detents/sheets, swipe actions, translucent materials where appropriate | Native SF Pro / New York system stacks or bundled custom fonts supporting **Dynamic Type** scaling without clipping; respect bold-text accessibility setting | VoiceOver labels/traits/rotors & custom accessibility actions, explicit single-pointer/button parity for swipes and sheets (`M06`), `@Environment(\.accessibilityReduceMotion)` and `accessibilityReduceTransparency` solid fallbacks |
| **Android (Material)** | `dp` (layout/targets), `sp` (text); target `>= 48×48dp` recommended (`>= 24`/`44` gate) | Edge-to-edge system bar & IME insets, predictive back navigation affordance, Material tonal surface elevation (lightness tinting in dark mode), modal bottom sheets & navigation rails/bars | Roboto / system sans or bundled variable fonts scaling cleanly with OS `sp` font-scale settings (`1.0x`–`2.0x+`) without fixed container clipping | TalkBack content descriptions, semantics traversal order, explicit button/keyboard parity for gestures (`M06`), respect OS animator-duration scale (`0x` / `snap()`), high-contrast text support |

## 4. Mobile HTML Preview Simulation Scenarios

When generating browser-rendered HTML previews (`docs/morpho/prototypes/<name>.html`) for `"android"` or `"ios"`, model realistic mobile constraints while keeping browser interactivity honest:

- Verify touch-target sizing (`>= 44px`/`48px`), narrow portrait and landscape reflow, and safe-area / system-bar spacing.
- Provide explicit UI controls and keyboard/single-pointer alternatives for back navigation and swipe/sheet gestures (`M06`).
- Implement real declared scenarios and state transitions (`P04`) rather than generic placeholder buttons.

## 5. HTML Simulation vs. Native Verification (`P06`, `M08`, `platform-guidance`)

- **Never misrepresent HTML previews as native verification:** A browser preview of an `"android"` or `"ios"` flow only verifies static and browser-level HTML simulation checks.
- **Required `CheckRecord` status:** Record native device rendering, OS gesture interactions, Dynamic Type / OS `sp` font-scale behavior, and TalkBack/VoiceOver screen-reader checks as `method: "native"`, `status: "unverified"` until executed on real native hardware or an OS simulator.
