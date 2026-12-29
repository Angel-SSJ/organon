# Typography, Measure, Layout Resilience & Cultural Conventions

Shared typographic guardrails, responsive layout resilience, and global cultural/localization standards across Morpho skills. Pair with [typography-craft.md](typography-craft.md) for typeface selection, pairing, and reading mechanics.

## 1. Semantic Typography Hierarchy

Define typography across a consistent semantic scale mapped in Tier 2 (`semantic.typography.*`) using W3C DTCG `$type: "typography"` composite tokens (`fontFamily`, `fontSize`, `fontWeight`, `letterSpacing`, `lineHeight`):

- **Role separation:** Distinguish `display`, `heading`/`title`, `body`, `content`, `label`, `caption`, and `mono`/`code` roles by size, weight, and line height rather than ad-hoc overrides.
- **Minimum readable sizes ([apca-lookup-table.json](../assets/apca-lookup-table.json)):** Body and content text floors start at `14px` for `WCAG 2.2 AA + APCA` and `16px` for `WCAG 2.2 AAA` (prefer `16px–18px` for sustained reading). Never set interactive UI labels or long-form copy below readable APCA Table A cells.
- **Tabular numerals:** Apply `font-variant-numeric: tabular-nums` (or native monospace/tabular figure equivalent) on tables, metrics, timers, counters, and financial columns so digits align vertically without jitter.

## 2. Font Rendering & Measure Constraints (`D21`)

- **Native font smoothing (`D21`, `plugin-policy`):** Preserve native subpixel rendering (`-webkit-font-smoothing: auto`). NEVER declare `-webkit-font-smoothing: antialiased` or `-moz-osx-font-smoothing: grayscale`.
- **Readable body measure (`D21`, `plugin-policy`):** Constrain prose and body text blocks to `<= 80ch` (ideal `45ch–75ch`, recommended `60ch–72ch`, e.g., `max-inline-size: min(72ch, 100%)`). Body line length exceeding `80ch` is a `D21` defect. Note that `ch` measures the width of `0`, not average character count—verify against real representative text.
- **Line height:** Use unitless numeric line-height ratios (`1.45–1.7` for body copy, `1.1–1.25` for display/headings, `1.3–1.4` for compact UI controls) stored as `$type: "number"`.

## 3. Font Metrics & Fallbacks

- Always declare ordered `fontFamily` fallback stacks ending in a generic family (`["Inter", "system-ui", "sans-serif"]`, or `ui-monospace, Consolas, monospace`).
- Keep fallback metrics compatible with the primary font (matching effective size × x-height, or compensating via `@font-face` metric descriptors on web) so font swaps do not cause layout shift (CLS) or unexpected wrapping.

## 4. Logical Layout & Content-Driven Responsiveness

- **Logical properties:** Use CSS logical properties (`inline-size`, `block-size`, `margin-inline`, `padding-block`, `border-inline-start`, `inset-inline-start`) or platform RTL-aware layout primitives (`leading`/`trailing` on iOS, `start`/`end` on Android) so layouts adapt cleanly across horizontal and RTL writing modes.
- **Content-driven breakpoints:** Break layouts when content, tables, or navigation wrap or clip—not around arbitrary device widths. Use Grid (`auto-fit` / `minmax()`), Flexbox wrapping, and container queries (`@container`) where component layout depends on slot width.
- **Overflow containment:** Wrap wide analytical matrices or data tables in focusable scroll containers (`<div class="table-wrapper" tabindex="0">`) with `max-inline-size: 100%` and sticky headers, preventing page-level horizontal scroll.

## 5. Zoom, Text-Spacing & Reflow Resilience

- **200% Zoom & Reflow (WCAG 1.4.4 / 1.4.10):** Never lock text containers to fixed `height` or `block-size`; use `min-block-size` (or intrinsic native sizing) so wrapped multi-line labels expand safely under 200% zoom, iOS Dynamic Type, or Android `sp` scaling without clipping or overlapping adjacent controls.
- **Text Spacing (WCAG 1.4.12):** Layouts must remain legible and unclipped when users override `line-height: 1.5`, paragraph spacing `2em`, `letter-spacing: 0.12em`, and `word-spacing: 0.16em`.
- **Avoid destructive truncation:** Avoid `white-space: nowrap; overflow: hidden; text-overflow: ellipsis` on interactive buttons, form labels, and status messages where wrapping preserves meaning.

## 6. Localization, RTL, CJK, Emoji & Cultural Form Conventions

- **Expansion headroom:** Allow at least `30%–50%` text expansion for translated UI strings (e.g., German, Finnish, French, Spanish) inside buttons, tabs, and badges.
- **RTL readiness:** Logical alignment (`text-align: start`) and BiDi isolation (`unicode-bidi: isolate` / `<bdi>`) ensure safe directional mirroring under `dir="rtl"`. Mirror progression/directional icons (arrows, chevrons, back buttons); keep universal symbols, clocks, and media playback direction unmirrored unless culturally localized.
- **CJK & diacritics:** Avoid line heights `< 1.4` or negative vertical margins that clip tall diacritics, CJK ideographs, or stacked combining marks.
- **Emoji & grapheme clusters:** Measure limits and truncate by grapheme cluster, never splitting multi-codepoint ZWJ emoji or skin-tone modifiers.
- **Cultural form & locale conventions:**
  - **Names:** Do not require rigid `First + Last` two-word ASCII names; support single-character legal names (`'Q'`, `'李'`), mononyms, multiple surnames, spaces, hyphens, apostrophes, and Unicode characters.
  - **Addresses & postal codes:** Vary field order, optionality (not all countries have states or postal codes), and alphanumeric postal formats per country.
  - **Dates, times & numbers:** Label date order explicitly (`YYYY-MM-DD` or localized month names rather than ambiguous `04/05/2026`), respect 12h/24h preferences, and format decimal/thousand separators and currency symbols per locale.
  - **Color & iconography:** Verify cultural color associations (e.g., red signifies prosperity in East Asian finance, where green/red up/down stock conventions invert) and always pair color with text/symbol cues (`D31`).
