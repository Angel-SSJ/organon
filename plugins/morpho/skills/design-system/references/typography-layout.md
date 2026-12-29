# Typography, Measure & Layout Resilience

Shared typographic, spacing, responsive layout, and internationalization standards.

## 1. Semantic Typography Hierarchy

Define typography across a consistent semantic scale mapped in Tier 2 (`semantic.typography.*`) using W3C DTCG `$type: "typography"` composite tokens (`fontFamily`, `fontSize`, `fontWeight`, `letterSpacing`, `lineHeight`):

- **Role separation:** Distinguish `display`, `heading`/`title`, `body`, `content`, `label`, `caption`, and `mono`/`code` roles by size, weight, and line height rather than ad-hoc overrides.
- **Minimum readable sizes (`apca-lookup-table.json`):** Body and content text floors start at `14px` for `WCAG 2.2 AA + APCA` and `16px` for `WCAG 2.2 AAA`. Never set interactive UI labels or long-form copy below readable APCA Table A cells.
- **Tabular numerals:** Apply `font-variant-numeric: tabular-nums` on tables, metrics, timers, counters, and financial columns so digits align vertically without jitter.

## 2. Font Rendering & Measure Constraints (`D21`)

- **Native font smoothing (`D21`, `plugin-policy`):** Preserve native subpixel rendering (`-webkit-font-smoothing: auto`). NEVER declare `-webkit-font-smoothing: antialiased` or `-moz-osx-font-smoothing: grayscale`.
- **Readable body measure (`D21`, `plugin-policy`):** Constrain prose and body text blocks to `<= 80ch` (recommended `60ch–72ch`, for example `max-inline-size: min(72ch, 100%)`). Body line length exceeding `80ch` is a `D21` defect.
- **Line height:** Use unitless numeric line-height ratios (`1.45–1.65` for body copy, `1.1–1.25` for display/headings) stored as `$type: "number"`.

## 3. Font Metrics & Fallbacks

- Always declare ordered `fontFamily` fallback stacks ending in a generic family (`["Inter", "system-ui", "sans-serif"]`, or `ui-monospace, Consolas, monospace`).
- Keep fallback metrics compatible with the primary font (or compensate via `@font-face` metric descriptors when custom fonts load) so webfont swaps do not cause layout shift (CLS) or unexpected wrapping.

## 4. Logical Layout & Content-Driven Responsiveness

- **Logical properties:** Use CSS logical properties (`inline-size`, `block-size`, `margin-inline`, `padding-block`, `border-inline-start`, `inset-inline-start`) so layouts adapt cleanly across horizontal and vertical/RTL writing modes.
- **Content-driven breakpoints:** Break layouts when content, tables, or navigation wrap or clip—not around arbitrary device widths. Use CSS Grid (`auto-fit` / `minmax()`), Flexbox wrapping, and container queries (`@container`) where component layout depends on slot width.
- **Overflow containment:** Wrap wide analytical matrices or data tables in focusable scroll containers (`<div class="table-wrapper" tabindex="0">`) with `max-inline-size: 100%` and sticky headers (`templates/viewer.css`), preventing page-level horizontal scroll.

## 5. Zoom, Text-Spacing & Reflow Resilience

- **200% Zoom & Reflow (WCAG 1.4.4 / 1.4.10):** Never lock text containers to fixed `height` or `block-size`; use `min-block-size` so wrapped multi-line labels expand safely without clipping or overlapping adjacent controls.
- **Text Spacing (WCAG 1.4.12):** Layouts must remain legible and unclipped when users override `line-height: 1.5`, paragraph spacing `2em`, `letter-spacing: 0.12em`, and `word-spacing: 0.16em`.
- **Avoid destructive truncation:** Avoid `white-space: nowrap; overflow: hidden; text-overflow: ellipsis` on interactive buttons, form labels, and status messages where wrapping preserves meaning.

## 6. Localization, RTL, CJK & Emoji Safety

- **Expansion headroom:** Allow at least `30%–50%` text expansion for translated UI strings (e.g., German, French, Spanish) inside buttons, tabs, and badges.
- **RTL readiness:** Logical properties (`text-align: start`, `margin-inline-start`) ensure directional mirroring under `dir="rtl"`. Only keep physically directional icons (arrows, chevrons representing progression) mirrored appropriately; keep universal symbols and clocks unmirrored.
- **CJK & diacritics:** Avoid overly tight line heights (`< 1.4`) or negative vertical margins that clip tall diacritics, CJK ideographs, or stacked combining marks.
- **Emoji & grapheme clusters:** Account for multi-codepoint emoji sequences (ZWJ families, skin-tone modifiers) when measuring character limits or truncating strings so clusters are never split mid-grapheme.
