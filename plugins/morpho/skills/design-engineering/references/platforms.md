# Target Platforms, Selection Gates & Native Verification Boundaries

Shared platform conventions, explicit platform selection rules, and HTML-simulation vs. native verification boundaries (`P01`–`P06`, `M08`).

## 1. Explicit Target Environment Gate (`P01` / `P02`)

Valid target environments (`VALID_ENVIRONMENTS`) are strictly: `"web"`, `"android"`, or `"ios"`.

- **Explicit user choice required:** Both `P02` (`rules.json`: explicit user-selected target environment prerequisite) and `P01` (`prototype.py`: validates `environment` + non-inferred `environmentEvidence`) require the user to explicitly choose `"web"`, `"android"`, or `"ios"`.
- **Forbidden inferences:** Repository clues (`package.json`, `build.gradle`, `Info.plist`, `.xcodeproj`) and viewport widths NEVER qualify as `environmentEvidence`. Strings containing `"inferred"`, `"guessed"`, `"assumed"`, `"auto-detected"`, `"viewport"`, or `"repo clue"` are rejected by `validate_prototype_request()`.
- **Complete design system prerequisite (`P01` / `P02`):** Prototypes additionally require `registry.systemState == "complete"` (all 7 mandatory layers `current`).

## 2. Distinct Artifact Per Target Environment (`P03`)

- Store each prototype at `docs/morpho/prototypes/<prototype-name>.html` alongside its companion contract `docs/morpho/prototypes/<prototype-name>.md`.
- Maintain distinct artifact files and `registry.json` entries for each target environment (for example `checkout-web.html`, `checkout-android.html`, `checkout-ios.html`), recording `environment` explicitly on every `ArtifactRecord`.

## 3. Platform Units & Conventions

| Platform | Primary Units | Target Minimum | Key Platform Conventions |
| :--- | :--- | :--- | :--- |
| **Web** | `px`, `rem`, `ch` | `24x24px` (AA) / `44x44px` (AAA) | Semantic HTML5 + WAI-ARIA (`D27`), `:focus-visible` (`D19`), keyboard parity (`M06`), `prefers-reduced-motion` (`D23`), `forced-colors` |
| **Android** | `dp` (layout/targets), `sp` (text) | `48x48dp` recommended (`>= 24`/`44` gate) | Edge-to-edge system bar & IME insets, predictive back navigation affordance, Material-aligned elevation/state clarity, TalkBack content descriptions & traversal |
| **iOS** | `pt` (layout/text) | `44x44pt` minimum | Safe-area insets (status bar, Dynamic Island, home indicator), Dynamic Type text scaling, back-swipe / sheet dismissal parity, VoiceOver labels/traits/rotors |

## 4. Mobile HTML Preview Simulation Scenarios

When generating browser-rendered HTML previews (`docs/morpho/prototypes/<name>.html`) for `"android"` or `"ios"`, model realistic mobile constraints while keeping browser interactivity honest:

- Verify touch-target sizing (`>= 44px`/`48px`), narrow portrait and landscape reflow, and safe-area / system-bar spacing.
- Provide explicit UI controls and keyboard/single-pointer alternatives for back navigation and swipe/sheet gestures (`M06`).
- Implement real declared scenarios and state transitions (`P04`) rather than generic placeholder buttons.

## 5. HTML Simulation vs. Native Verification (`P06`, `M08`, `platform-guidance`)

- **Never misrepresent HTML previews as native verification:** A browser preview of an `"android"` or `"ios"` flow only verifies static and browser-level HTML simulation checks.
- **Required `CheckRecord` status:** Record native device rendering, OS gesture interactions, Dynamic Type / OS font-scale behavior, and TalkBack/VoiceOver screen-reader checks as `method: "native"`, `status: "unverified"` until executed on real native hardware or an OS simulator.
