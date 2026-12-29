# Button (`component:button`)

- **Spec:** [`button.html`](./button.html)
- **Design System:** Northwind Ops, System Revision `1`

## Nuance Views

Primary, secondary, and destructive action buttons with 5-tab static and behavioral inspection.

- **Properties (Static):** sizes (`lg`, `md`, `sm`), variants (`primary`, `secondary`, `danger`).
- **Anatomy (Static):** numbered callout breakdown (`◇`, `⊞`, `T`) for component parts.
- **Layout & Spacing (Static):** resizing rules (`Fixed`, `Hug`, `Fill`), green padding bands, and orange item-spacing gaps.
- **Behaviors (Interactive & State Reference):** states (`default`, `hover`, `active`, `focus-visible`, `disabled`) across themes (`light`, `dark`).

## Token Bindings

| CSS Custom Property | Semantic Alias | Usage |
| :--- | :--- | :--- |
| `--nw-color-button-border-focus-visible` | `{semantic.color.nw-color-border-focus-default}` | Keyboard focus-visible ring color for button |
| `--nw-color-button-bg-primary-default` | `{semantic.color.nw-color-action-primary-default}` | button primary background for default state |
| `--nw-color-button-fg-primary-default` | `{semantic.color.nw-color-text-on-action-default}` | button primary foreground for default state |
| `--nw-color-button-bg-primary-hover` | `{semantic.color.nw-color-action-primary-hover}` | button primary background for hover state |
| `--nw-color-button-fg-primary-hover` | `{semantic.color.nw-color-text-on-action-default}` | button primary foreground for hover state |
| `--nw-color-button-bg-primary-active` | `{semantic.color.nw-color-action-primary-active}` | button primary background for active state |
| `--nw-color-button-fg-primary-active` | `{semantic.color.nw-color-text-on-action-default}` | button primary foreground for active state |
| `--nw-color-button-bg-primary-disabled` | `{semantic.color.nw-color-disabled-bg-default}` | button primary background for disabled state |
| `--nw-color-button-fg-primary-disabled` | `{semantic.color.nw-color-disabled-fg-default}` | button primary foreground for disabled state |
| `--nw-color-button-bg-secondary-default` | `{semantic.color.nw-color-bg-surface-default}` | button secondary background for default state |
| `--nw-color-button-fg-secondary-default` | `{semantic.color.nw-color-text-primary-default}` | button secondary foreground for default state |
| `--nw-color-button-bg-secondary-hover` | `{semantic.color.nw-color-bg-surface-default}` | button secondary background for hover state |
| `--nw-color-button-fg-secondary-hover` | `{semantic.color.nw-color-text-primary-default}` | button secondary foreground for hover state |
| `--nw-color-button-bg-secondary-active` | `{semantic.color.nw-color-bg-surface-default}` | button secondary background for active state |
| `--nw-color-button-fg-secondary-active` | `{semantic.color.nw-color-text-primary-default}` | button secondary foreground for active state |
| `--nw-color-button-bg-secondary-disabled` | `{semantic.color.nw-color-disabled-bg-default}` | button secondary background for disabled state |
| `--nw-color-button-fg-secondary-disabled` | `{semantic.color.nw-color-disabled-fg-default}` | button secondary foreground for disabled state |
| `--nw-color-button-bg-danger-default` | `{semantic.color.nw-color-action-danger-default}` | button danger background for default state |
| `--nw-color-button-fg-danger-default` | `{semantic.color.nw-color-text-on-action-default}` | button danger foreground for default state |
| `--nw-color-button-bg-danger-hover` | `{semantic.color.nw-color-action-danger-hover}` | button danger background for hover state |
| `--nw-color-button-fg-danger-hover` | `{semantic.color.nw-color-text-on-action-default}` | button danger foreground for hover state |
| `--nw-color-button-bg-danger-active` | `{semantic.color.nw-color-action-danger-active}` | button danger background for active state |
| `--nw-color-button-fg-danger-active` | `{semantic.color.nw-color-text-on-action-default}` | button danger foreground for active state |
| `--nw-color-button-bg-danger-disabled` | `{semantic.color.nw-color-disabled-bg-default}` | button danger background for disabled state |
| `--nw-color-button-fg-danger-disabled` | `{semantic.color.nw-color-disabled-fg-default}` | button danger foreground for disabled state |
| `--nw-sizing-button-height-lg` | `{semantic.sizing.nw-sizing-control-height-lg}` | button lg control height |
| `--nw-sizing-button-height-md` | `{semantic.sizing.nw-sizing-control-height-md}` | button md control height |
| `--nw-sizing-button-height-sm` | `{semantic.sizing.nw-sizing-control-height-sm}` | button sm control height |
| `--nw-shape-button-radius-default` | `{semantic.shape.nw-shape-control-radius-default}` | button corner radius |
| `--nw-spacing-button-padding-default` | `{semantic.spacing.nw-spacing-layout-gutter}` | button default internal padding |
| `--nw-typography-button-label-default` | `{semantic.typography.nw-typography-body-md}` | button default label typography |
