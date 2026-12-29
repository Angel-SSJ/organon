# Typography Craft: Reading Mechanics, Selection, Pairing & Scaling

Platform-agnostic typographic craft distilled from *On Web Typography* and adapted across Web, iOS, and Android. Shared by `building-design-systems`, `crafting-interfaces`, and `auditing-interfaces`. Pair with [typography-layout.md](typography-layout.md) (guardrails `D21`, measure, RTL/CJK/zoom) and [platforms.md](platforms.md) (web `@font-face` / WOFF2 vs. iOS Dynamic Type / Android `sp`).

## 1. Core Principle: The Clear Goblet & Two Contexts

Typography sets the emotional register before a word is read, yet great body typography stays invisible—like a clear goblet keeping focus on content rather than the glass.

| Context | Role | Priorities |
| :--- | :--- | :--- |
| **Type for a moment** | Display titles, hero headlines, logos, short callouts | Distinctiveness, voice, immediate impact |
| **Type to live with** | Body prose, documentation, UI controls, dense tables | Workhorse endurance, small-size legibility, comfort across weights |

Start with purpose, reading context, and content tone—never trends.

## 2. Reading Mechanics & Legibility vs. Readability

- **Saccades & fixations:** Eyes jump in short bursts (~7–9 characters) and pause to recognize letters in parallel (not word silhouettes). Line length (`45–75ch`), line height (`1.45–1.7` body), and clean spacing directly govern return-sweep accuracy and fatigue.
- **Legibility vs. Readability:** *Legibility* is a typeface property (whether characters are distinguishable); *readability* is a typography property (size, line height, measure, contrast). A highly legible typeface can still be set unreadably.

## 3. Structural Typeface Evaluation Checklist

Vet candidate typefaces at **actual product sizes** on target screens with **real domain content** (never *lorem ipsum*, which hides character frequency, numerals, and language quirks):

1. **Structural legibility:** Generous `x-height`, open counters and apertures (`a`, `e`, `c`, `s`), unambiguous character pairs (`I`/`l`/`1`, `O`/`0`, `rn` vs. `m`).
2. **Family completeness:** Minimum regular, bold, true italic (not synthetic oblique), and required numeral styles (`tabular-nums` for dashboards/finance) across all target scripts/languages.
3. **Even typographic color:** Balanced stroke weights and consistent kerning pairs (`AV`, `To`, `Ty`) without patchy dark/light blobs across text blocks.
4. **License & fallback parity:** Verify embedding/app-distribution license terms before adopting a commercial font (desktop licenses rarely cover web or mobile app embedding). Confirm the system fallback stack preserves required weights, italics, glyphs, and effective x-height (`size × x-height ratio`) so fallback rendering does not break layouts.

## 4. Pairing Strategies (Maximum 1–2 Families)

- **One family is often best:** A versatile workhorse family with weight, size, and tone variation eliminates pairing tension and keeps asset weight low.
- **Create unmistakable contrast when pairing two families:** Pair across distinct axes—structure (serif + sans), era (humanist + geometric), or role (sans prose + monospace code). Never pair two near-identical sans-serifs or two competing display faces.
- **Low-risk shortcuts:** Use a **superfamily** (e.g., IBM Plex Sans + Serif + Mono; Source Sans + Source Serif) or two faces by the same designer sharing underlying proportions.

## 5. Typographic Hierarchy, Scales & Heading Rhythm

- **Consistent modular scale:** Use a deliberate scale ratio (`~1.2` compact UI to `~1.33–1.5` editorial) rather than arbitrary ad-hoc sizes; do not skip semantic heading levels (`H1 -> H3`) or break document outline.
- **Pull 1–2 hierarchy levers between adjacent levels:** Combine size, weight, and contrast-verified color selectively rather than changing all three at once. Verify with the **Squint Test**.
- **Heading margin asymmetry:** Always give headings **more space above than below** (e.g., `1.5em` top, `0.5em` bottom) so every heading visually attaches to the section it introduces.
- **Avoid orphaned heading words:** Apply balanced wrapping (`text-wrap: balance` on web or intentional line breaks) on short multi-line headlines.
- **Never weaponize typographic hierarchy (`E02`):** Do not shrink fees, opt-outs, or legal constraints into unreadable or low-contrast fine print.

## 6. Responsive Scaling & Font Payload Discipline

- **Reading distance & mobile floor:** Mobile screens are held farther than designers assume; keep body copy `>= 16px` (`16pt`/`16sp`), preferring `17–18px` for long-form reading, with a tighter heading scale on narrow screens.
- **Fluid scaling:** Scale display and section headings smoothly across viewport widths (e.g., CSS `clamp(min, preferred, max)` on web) while honoring user zoom (`200%`), iOS Dynamic Type, and Android `sp` scaling.
- **Web font performance budget ([platforms.md](platforms.md)):** Prefer WOFF2 or a single variable font replacing 4–6 static weights; target `< 200KB` total initial font payload per page; use `font-display: swap` and preload only fonts actually used on that route/language.
- **Ethical subsetting:** Never strip diacritics, currency symbols, or non-English glyphs needed by target readers just to save kilobytes.
