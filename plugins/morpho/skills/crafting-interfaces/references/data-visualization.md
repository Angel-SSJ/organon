# Data Visualization, Tables & Dashboard Composition

Platform-agnostic guidance for charts, data tables, and analytical dashboards distilled from *Refactoring UI* and aligned with Morpho's accessibility (`D16`–`D18`, `D31`) and typography (`D21`) standards.

## 1. Chart-Type Selection (Match Geometry to Question)

Choose the simplest representation that answers the analytical question truthfully:

| Analytical Question | Best Chart | Avoid |
| :--- | :--- | :--- |
| Compare discrete categories | **Horizontal or vertical bar chart** (zero-based axis!) | Pie charts with >3–4 slices; 3D perspective bars |
| Show trend over continuous time | **Line chart** (or subtle area chart for single cumulative total) | Unsorted bar charts with 30+ cramped dates |
| Show simple part-to-whole (2–4 parts) | **Stacked bar** or **simple donut/pie** with direct labels | Multi-ring donuts or exploded slices |
| Show correlation / distribution | **Scatter plot** or **histogram / box plot** | Dual-axis line charts with misleading scales |
| Show exact lookup values | **Structured table** with tabular numerals | Forcing exact tabular comparisons into a chart |

## 2. Chart Craft & Data Integrity

- **Honest scales:** Bar charts MUST start at zero; if truncating a line-chart Y-axis to highlight small variance, make the non-zero baseline unmistakable.
- **Direct labeling over distant legends:** Label lines and key data points directly next to the geometry when space permits so readers do not bounce between legend and plot.
- **De-emphasize chrome, emphasize data:** Keep gridlines faint or omit vertical gridlines, drop redundant chart borders/boxes, keep axis ticks sparse and legible, and annotate key anomalies or thresholds directly.
- **Accessible chart color (`D18`, `D31`):**
  - Limit categorical series to `<= 5–6` distinct hues (group long tails into `"Other"`).
  - Use a colorblind-safe categorical sequence and pair hue with **direct labels, line dash styles, or distinct point markers** so series remain distinguishable without color (`D31`).
  - Verify contrast (`>= 3:1` WCAG / APCA `ui` floor) for bars, lines, and plot strokes against both light and dark canvas surfaces.

## 3. Data Tables (Scannability & Alignment)

- **Alignment rules:** Start-align (left in LTR) text labels; **end-align (right in LTR) numbers and currencies**; always enable `tabular-nums` so decimal points and digits stack vertically.
- **De-emphasize headers, emphasize rows:** Style column headers slightly smaller, medium-weight or muted contrast-compliant neutral (`D16`), so data cells lead visually.
- **Row density & separation:** Prefer subtle `1px` horizontal hairlines and generous row padding (`>= 44px` interactive row targets where clickable, `D20`) over heavy vertical cell grids or loud zebra striping.
- **Overflow & narrow viewports:** Wrap wide tables in keyboard-focusable horizontal scroll containers (`tabindex="0"`) with sticky headers (`typography-layout.md`), or collapse non-essential secondary columns cleanly on compact mobile layouts without silently dropping critical actions.

## 4. Dashboard Composition

- **Invert the "metric strip" reflex:** Lead with the single question or decision the user came to make; place key metrics large and bold with muted context (`"$42,300"` prominent, `"vs. prior 30 days"` secondary), paired with directional symbols (`▲`/`▼`) alongside color (`D31`).
- **Consistent data source:** Derive totals, counts, chart segments, and table rows from one reconciled dataset; verify boundary periods (zero rows, single item, month-end cutoffs, negative balances).
- **Empty, loading & partial states:** Design clear skeleton frames matching final geometry and helpful empty states explaining why no data appears and how to populate or adjust filters.
