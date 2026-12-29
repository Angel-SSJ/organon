# Visualization Philosophy & Specimen Grammar

Agnostic visualization grammar shared by `design-system` (`submissions/DESIGN.html`, `DESIGN.md`, `components/<slug>.html`, `<slug>.md`) and `prototype` (`prototypes/<slug>.html`, `<slug>.md`).

## 1. Shell Continuity & Slop-Free Hygiene

- **Quiet neutral tonal shell:** Keep `--shell-canvas`, `--shell-surface`, `--shell-hairline`, closed `band-inner` edges, sticky `.topbar`, native font smoothing, and one global Light/Dark toggle.
- **Geometry over prose:** Let token families and component nuances read directly from rendered geometry and measurement overlays rather than explanatory filler.
- **Zero visual or data slop:**
  - Omit `.status-badge` pills, `.section-lead` prose banners, numbered HTML section headings, rounded decorative card chrome, and drop shadows on shell containers.
  - Never use middot (`·`) separators in subheaders, spec lines, labels, or Markdown tables; use clean commas, parentheses, or separate columns.
  - Omit subband captions that restate what the geometry already shows (keep concise counts such as `12 tokens` or `4 parts` when informative).
  - Never use raw `<select>` dropdown toolbars or horizontally scrolling `<table class="matrix-table">` layouts; use hairline segmented buttons (`.seg-btn` / `.sf-btn`) and zero-scroll hairline grids (`.st-grid`).
- **Strict token layering (`D25` compliance):**
  - Viewer chrome uses `--shell-*` exclusively.
  - Measurement overlays use `--measure-*` and `--spec-callout` defined in the shared viewer shell (`viewer.css`)—never redefine raw hex/rgba annotation colors inside `.authored-slot`.
  - Product controls and specimens bind strictly to `var(--<ns>-*)` tokens across light and dark themes.

## 2. Measurement Color Grammar & Node Glyphs

Measurement colors are overlay semantics, never product tokens:

| Role | Shell Variable | Visual Grammar |
| :--- | :--- | :--- |
| **Anatomy callouts** | `--spec-callout` (`#c2410c`) | Solid `20×20px` burnt-orange circles (`1`, `2`, `3`…) with white bold digits and `1px` leader lines pointing to exact component parts. |
| **Padding / inset** | `--measure-green` (`#07872a`) | Translucent green inset bands (`--measure-green-bg`), `1px` guides, and solid green numeric pills (`.m-pill--green`). |
| **Item spacing / gaps** | `--measure-orange` (`#df5600`) | Translucent orange gap bands (`--measure-orange-bg`), `1px` guides, and solid orange numeric pills (`.m-pill--orange`). |
| **Layout, sizing, shape, depth & motion** | `--measure-blue` (`#1677f2`) | `1px` bounding outlines, translucent bounds (`--measure-blue-bg`), direction glyphs (`⊞→`, `⊞↓`), resizing rules (**Fixed** `|——|`, **Hug** `→|←`, **Fill** `←——→`), corner/stroke pills, and motion timelines/curves. |

Right-hand specification panels identify each inspected layer with a consistent glyph:
- `◇` Component root or instance
- `⊞` Auto-layout container or bounding envelope
- `T` Text layer

## 3. Token-Family Presentation (`submissions/DESIGN.html` & `DESIGN.md`)

Render every layer dynamically from the tokens actually declared in `design-tokens.json` without assuming specific token names, counts, or curve parameters:

| Layer | Agnostic Visualization Method |
| :--- | :--- |
| **Specifications** | 3-column `.specification-grid` (2-col on mobile) with non-truncating values for declared system metadata. |
| **Color Palette** | Semantic swatch grid comparing light and dark roles and live hex values (`DESIGN.md` also documents primitive scales and contrast verification). |
| **Typography** | Hairline type rows with the `T` glyph, comma-separated specs, dashed top/bottom line-box guides, and computed line-box height readouts. |
| **Spacing, Layout & Z-Index** | Partitioned dynamically into: **Spacing Scale** (multi-box orange gap specimens), **Layout** (green inset + orange gutter + blue `←Fill→` column/stack frames when semantic layout tokens exist), and **Z-Index** (layered depth stacks highlighting each active stratum). |
| **Shape, Radius & Stroke** | Neutral stages showing real corner radii with blue pills and real stroke/focus-ring weights with blue pills. |
| **Elevation & Shadows** | Neutral stages contrasting a dashed flat reference frame against an offset elevated surface using its live shadow token (supporting single or multi-layer/inset shadows) plus parsed offset/blur/spread/alpha specs. |
| **Motion & Animation** | Calm at rest (no infinite loops). Dynamically renders: **Durations** (`rAF`-driven bar/dot timeline scaled to max duration, `1x`/`0.25x` speed toggle, `Replay all`, single-shot scroll preview honoring reduced motion), **Easing** (one SVG curve + control handles + live dot vs. linear reference dot per declared `cubicBezier`, handling overshoot safely), **Scale & Composite Transitions** (click-to-replay scale and interactive transition specimens), and clean structured fallbacks for any custom physics/delay tokens. |
| **Opacity & States** | Neutral stages matching each token's role: layered modal scrim frames for backdrop/overlay tokens (`0 < v < 1`), diagonal verification strips behind solid disabled (`v == 1`) and translucent interactive (`0 < v < 1`) controls, tagged with blue pills. |
| **Sizing** | Blue Fixed rulers (`|——|`) and blue numeric pills on blue-tinted bounds (never green), with dashed `target-min` envelopes around smaller controls when a minimum target token is declared. |
| **Components & Prototypes** | Hairline `.comp-link-grid` cells cross-linking registered components and prototypes from `registry.json`. |

Inactive optional layers render cleanly as quiet text (`Omitted (Optional Layer)`); unselected partial-system layers render cleanly as `Missing (Not Yet Created)` without status-badge pills.

## 4. Component Showcases (`components/<slug>.html` & `<slug>.md`)

Component files document only the component itself (never app flows). Place the five tabs (`Properties`, `Anatomy`, `Layout`, `Spacing`, `Behaviors`) directly in the sticky `.topbar` (`role="tablist"`). Keep the hero to the component title alone.

Tabs 1–4 MUST remain strictly **static** (`pointer-events: none` on specimens) inside 2-column `.spec-row` bands (`spec-stage` | `spec-detail`). Keep every tab agnostic to the component's actual API and structure:

1. **Properties (Static):** Render only the configurable API axes the component actually exposes (e.g., variant, size, type, orientation, slot, density). Pair each static specimen with option name and delta attributes (`◇`, `⊞`, `T`) citing `var(--<ns>-*)` tokens.
2. **Anatomy (Static):** Canonical specimen with numbered burnt-orange callouts (`1..N`) and leader lines paired with matching numbered node definitions.
3. **Layout (Static):** Only the resizing, direction, alignment, and hit-target nodes relevant to this component using blue resizing rulers (`Fixed`, `Hug`, `Fill`).
4. **Spacing (Static):** Only the green padding bands/pills and orange item-spacing bands/pills that exist on this component.
5. **Behaviors (Interactive & State Reference):** Live component micro-interactions and motion demos when interactive (or explicit static/contrast parity when non-interactive), plus a zero-scroll hairline `.st-grid` State Reference covering every declared `size × variant × state` across light and dark themes (with `.sf-btn` filter controls when stacking multiple sizes/axes). Wrap the state grid inside unique `<!-- morpho:matrix:<slug>:start -->` / `<!-- morpho:matrix:<slug>:end -->` markers for atomic `--matrix-edit` updates.

Keep companion `<slug>.md` concise: spec link, system revision, 5-tab summary bullets, and a `Role | Token(s)` table.

## 5. Interactive Prototypes (`prototypes/<slug>.html` & `<slug>.md`)

Prototypes share the exact neutral shell, sticky `.topbar` tabs (`Interactive`, `States`, `Specs`), title-only hero, and `1px` hairline layout while focusing on live platform flows:

- **Segmented controls (`.proto-controls`):** Compact hairline `.seg-btn` groups for viewport width, motion speed (`1x` / `0.25x` / `Reduced` when motion layer is `current`), and flow outcomes/scenarios—never raw `<select>` elements.
- **Platform-appropriate viewport frame (`.proto-workspace`):** Adapt the artboard frame to the explicitly selected target platform (`P01`):
  - `ios`: Concentric handset bezel (`390pt` / `320pt` / `667pt`), Dynamic Island, inline SVG status bar, home indicator.
  - `android`: Material handset frame (`412dp` / `360dp` / `800dp`), camera punch-hole, status bar, gesture pill.
  - `web`: Clean hairline browser/responsive viewport frame (`1280px` / `768px` / `390px`) with subtle neutral chrome bar.
- **Compact hairline inspector rail (`.inspector-rail`):** Pair the artboard with a `310px` right-hand rail showing `Active State`, live `Motion Inspector` (when motion layer is `current`), and a chronological `Transitions` list with `Reset`.
- **`States` & `Specs` tabs:** Flat hairline `.spec-list-row` items with `Inspect` jump triggers (`States`) and a 2-column `.contract-grid` (`Specs`) recording Artifact ID, linked Components, and explicit `static` / `browser` / `native` verification boundaries (`P06`).
- **Companion `<slug>.md`:** Concise flow & transition list, simulator controls, and a structured `Check | Method | Status` verification table separating `static`, `browser`, and `native`.
