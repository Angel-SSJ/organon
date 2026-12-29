# Perceptual Color, Dual-Gate Accessibility & Coverage Boundaries

Normative color generation, WCAG 2.2 + APCA `0.0.98G-4g` dual-gate thresholds, and accessibility verification rules.

## 1. Mandatory Foundation Gates (`D01`–`D04`)

Creation (`design-system create`) MUST NOT proceed until the user explicitly supplies all four foundation gates plus `seedColor` (hex). Never invent silent defaults—even under launch-deadline pressure:

| Gate | Config Key (`legacyKey`) | Allowed Values | Rule |
| :--- | :--- | :--- | :--- |
| Accessibility Profile | `accessibilityProfile` (`accessibilityLevel`) | `"WCAG 2.2 AA + APCA"`, `"WCAG 2.2 AAA"` | `D01` |
| Palette Philosophy | `palettePhilosophy` (`colorPalettePhilosophy`) | `"Tonal Palette"`, `"Carbon (IBM)"`, `"Radix Colors"` | `D02` |
| Color Harmony | `colorHarmony` (`colorHarmonyScheme`) | `"Monochromatic"`, `"Analogous"`, `"Complementary"`, `"Split-Complementary"`, `"Triadic"`, `"Tetradic"` | `D03` |
| Primary Color Standard | `primaryColorStandard` (`colorStandard`) | `"OKLCH"`, `"HEX"`, `"RGB"` | `D04` |

## 2. Perceptual OKLCH Math, Gamut Mapping & Fallbacks (`D08`, `D15`)

- **Gamut mapping:** `OKLCH` `(L, C, H)` values are converted to linear sRGB and mapped into the sRGB gamut via 32-iteration binary-search chroma reduction at fixed `L` and `H`.
- **Automatic fallbacks (`D08`):** Every `oklch` color token MUST include `"hex": "#rrggbb"` in `$value` and populate `$extensions["com.design-system.color"]` (`primaryStandard`, `css`, `oklch`, `srgbHex`, `srgbRgb`, `srgbComponents`).
- **Six Harmony Schemes (`D15`):**
  - `Monochromatic`: primary `H`, reduced-chroma secondary/accent.
  - `Analogous`: `H`, `H + 30°`, `H + 330°`.
  - `Complementary`: `H`, `H + 180°`.
  - `Split-Complementary`: `H`, `H + 150°`, `H + 210°`.
  - `Triadic`: `H`, `H + 120°`, `H + 240°`.
  - `Tetradic`: `H`, `H + 60°`, `H + 180°`, `H + 240°`.
  - Functional semantic seeds derive chroma-harmonized hues: `neutral` (brand H, low chroma), `success` (145°), `warning` (75°), `danger` (25°), `info` (250°).
- **Three Palette Philosophies (`D15` — Approximation Disclosure):**
  The generated scales are **perceptual OKLCH-inspired approximations** preserving the step sets and role mappings below—they are **NOT** official branded Material Design, IBM Carbon, or Radix color generation algorithms:
  - `Tonal Palette`: 13 steps (`0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95, 99, 100`).
  - `Carbon (IBM)`: 10 steps (`10..100`) plus `neutral.white` and `neutral.black`.
  - `Radix Colors`: 12 light steps (`1..12`) plus 12 dark steps (`dark-1..dark-12`).

## 3. Dual-Gate Contrast (`WCAG 2.2` + `APCA 0.0.98G-4g`, `D16`–`D18`)

Evaluate **every semantic text, UI, and focus pair across BOTH Light and Dark modes** using **raw unrounded** WCAG 2.2 contrast ratios and **raw unrounded** signed APCA `Lc` (`assets/apca-lookup-table.json` constants). Never round up failing numbers (e.g., `4.49:1` fails `4.5:1`; `#757575` on `#000000` is `4.56:1` WCAG pass yet `Lc -29.18` APCA fail -> blocked).

| Role | Level 1 (`WCAG 2.2 AA + APCA`) | Level 2 (`WCAG 2.2 AAA`) | Rule & Authority |
| :--- | :--- | :--- | :--- |
| `body` | `CR >= 4.5:1` AND `\|Lc\| >= 75` (pref `90`), `>= 14px` | `CR >= 7.0:1` AND `\|Lc\| >= 90`, `>= 16px` | `D16` (`WCAG` + `APCA`) |
| `content` | `CR >= 4.5:1` AND `\|Lc\| >= 60` (pref `75`), `>= 14px` | `CR >= 7.0:1` AND `\|Lc\| >= 75` (pref `90`), `>= 16px` | `D16` (`WCAG` + `APCA`) |
| `large` | `CR >= 3.0:1` AND `\|Lc\| >= 45`, `>= 24px`, glare `\|Lc\| <= 90` (`>36px` bold) | `CR >= 4.5:1` AND `\|Lc\| >= 60`, `>= 24px`, glare `\|Lc\| <= 90` (`>36px` bold) | `D17` (`APCA` + `WCAG`) |
| `ui` / `focus` | `CR >= 3.0:1` AND `\|Lc\| >= 30` (`focus` `>= 2px` perimeter) | `CR >= 3.0:1` AND `\|Lc\| >= 45` (`focus` `>= 2px` perimeter) | `D18` (`WCAG` + `APCA`) |
| `spot` | `\|Lc\| >= 30` (`wcag_min: 1.0`, non-WCAG policy) | `\|Lc\| >= 30` | `plugin-policy` |
| `divider` | `\|Lc\| >= 15` (non-WCAG policy) | `\|Lc\| >= 15` | `plugin-policy` |

### Table A Lookup Eligibility & Glare Cap

- **Table A eligibility (`table_a_min_lc`):** Text roles (`body`, `content`, `large`) must ALSO pass the Table A minimum `|Lc|` for `(font_px, font_weight)`, selecting the largest table size `<= font_px` and largest supported weight `<= clamped font_weight`. Cells equal to `null` or `"spot"` (for non-spot text roles) are **ineligible** and fail.
- **Glare cap (`D17`):** Large bold display text (`font_px > 36` and `font_weight >= 700`) must satisfy `|Lc| <= 90`.
- **Alpha-backdrop requirement:** If `bg_alpha < 1.0` and no opaque `backdrop_hex` is supplied, contrast MUST be reported as `status: "unverified"` (`reason: "transparent_background_without_backdrop"`). Never guess contrast over unknown transparency. When `backdrop_hex` is provided, composite in sRGB via Porter-Duff source-over (`fg * a + bg * (1 - a)`).

## 4. Interactive States, Targets, Focus & Color-Vision Safety

- **Solid disabled controls (`D22`, `plugin-policy`):** Disabled controls MUST render at `opacity: 1` using dedicated solid disabled tokens (`disabled-bg-default`, `disabled-fg-default`), NEVER CSS `opacity < 1`.
- **Focus appearance (`D19`, `WCAG`):** Every interactive control requires a visible `:focus-visible` indicator; never strip `outline` without an accessible replacement. Level 2 enforces WCAG SC 2.4.13 (`>= 2px` perimeter, `>= 3.0:1` contrast).
- **Hit target sizing (`D20`, `WCAG`):** Minimum interactive target bounds are `24x24px` (Level 1 / SC 2.5.8) or `44x44px` (Level 2 / SC 2.5.5).
- **Non-color cues & CVD safety (`D31`, `WCAG`):** Never rely on color alone for status or errors (pair with text labels and icons such as `✓` or `⚠`, SC 1.4.1). Avoid protanopia-unsafe pure red on black or red-blue chromatic shimmer.

## 5. Verification Coverage Boundaries

Record each check with its actual `CheckRecord.method`:

- `static`: DTCG schema, alias graph, raw token contrast pairs, CSS rules (`D21`, `D22`, `D23`).
- `browser`: Computed `:focus-visible` appearance (`D19`), rendered hit-target bounding boxes (`D20`), runtime motion reversal/cleanup (`M02`, `M03`, `M06`).
- `manual`: Non-color status cues & CVD safety (`D31`), choreography usability (`M05`), assistive-technology reading order.
- `native`: Device/simulator OS gesture, VoiceOver/TalkBack, and Dynamic Type checks (`P06`, `M08`).

Never report a `static` check as `browser`, `manual`, or `native` verification.
