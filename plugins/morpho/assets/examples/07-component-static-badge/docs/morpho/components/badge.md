# Badge (`component:badge`)

- **Spec:** [`badge.html`](./badge.html)
- **Design System:** Pulse Telemetry, System Revision `1`

## Nuance Views

Read-only status badge validating component-agnostic static spec presentation.

- **Properties (Static):** sizes (`sm`, `md`), variants (`neutral`, `brand`, `success`, `danger`).
- **Anatomy (Static):** numbered callout breakdown (`◇`, `⊞`, `T`) for component parts.
- **Layout & Spacing (Static):** resizing rules (`Fixed`, `Hug`, `Fill`), green padding bands, and orange item-spacing gaps.
- **Behaviors (Interactive & State Reference):** states (`default`) across themes (`light`, `dark`).

## Token Bindings

| CSS Custom Property | Semantic Alias | Usage |
| :--- | :--- | :--- |
| `--pulse-color-badge-border-focus-visible` | `{semantic.color.pulse-color-border-focus-default}` | Keyboard focus-visible ring color for badge |
| `--pulse-color-badge-bg-neutral-default` | `{semantic.color.pulse-color-bg-surface-default}` | badge neutral background for default state |
| `--pulse-color-badge-fg-neutral-default` | `{semantic.color.pulse-color-text-primary-default}` | badge neutral foreground for default state |
| `--pulse-color-badge-bg-brand-default` | `{semantic.color.pulse-color-bg-surface-default}` | badge brand background for default state |
| `--pulse-color-badge-fg-brand-default` | `{semantic.color.pulse-color-text-primary-default}` | badge brand foreground for default state |
| `--pulse-color-badge-bg-success-default` | `{semantic.color.pulse-color-bg-surface-default}` | badge success background for default state |
| `--pulse-color-badge-fg-success-default` | `{semantic.color.pulse-color-text-primary-default}` | badge success foreground for default state |
| `--pulse-color-badge-bg-danger-default` | `{semantic.color.pulse-color-action-danger-default}` | badge danger background for default state |
| `--pulse-color-badge-fg-danger-default` | `{semantic.color.pulse-color-text-on-action-default}` | badge danger foreground for default state |
| `--pulse-sizing-badge-height-sm` | `{semantic.sizing.pulse-sizing-control-height-sm}` | badge sm control height |
| `--pulse-sizing-badge-height-md` | `{semantic.sizing.pulse-sizing-control-height-md}` | badge md control height |
| `--pulse-shape-badge-radius-default` | `{semantic.shape.pulse-shape-control-radius-default}` | badge corner radius |
| `--pulse-spacing-badge-padding-default` | `{semantic.spacing.pulse-spacing-layout-gutter}` | badge default internal padding |
| `--pulse-typography-badge-label-default` | `{semantic.typography.pulse-typography-body-md}` | badge default label typography |
