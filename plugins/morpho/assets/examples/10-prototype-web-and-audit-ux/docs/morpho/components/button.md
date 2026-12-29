# Button (`component:button`)

- **Spec:** [`button.html`](./button.html)
- **Design System:** Harbor Cloud, System Revision `1`

## Nuance Views

Workspace action button.

- **Properties (Static):** sizes (`lg`, `md`, `sm`), variants (`primary`, `secondary`, `danger`).
- **Anatomy (Static):** numbered callout breakdown (`◇`, `⊞`, `T`) for component parts.
- **Layout & Spacing (Static):** resizing rules (`Fixed`, `Hug`, `Fill`), green padding bands, and orange item-spacing gaps.
- **Behaviors (Interactive & State Reference):** states (`default`, `hover`, `active`, `focus-visible`, `disabled`) across themes (`light`, `dark`).

## Token Bindings

| CSS Custom Property | Semantic Alias | Usage |
| :--- | :--- | :--- |
| `--harbor-color-button-border-focus-visible` | `{semantic.color.harbor-color-border-focus-default}` | Keyboard focus-visible ring color for button |
| `--harbor-color-button-bg-primary-default` | `{semantic.color.harbor-color-action-primary-default}` | button primary background for default state |
| `--harbor-color-button-fg-primary-default` | `{semantic.color.harbor-color-text-on-action-default}` | button primary foreground for default state |
| `--harbor-color-button-bg-primary-hover` | `{semantic.color.harbor-color-action-primary-hover}` | button primary background for hover state |
| `--harbor-color-button-fg-primary-hover` | `{semantic.color.harbor-color-text-on-action-default}` | button primary foreground for hover state |
| `--harbor-color-button-bg-primary-active` | `{semantic.color.harbor-color-action-primary-active}` | button primary background for active state |
| `--harbor-color-button-fg-primary-active` | `{semantic.color.harbor-color-text-on-action-default}` | button primary foreground for active state |
| `--harbor-color-button-bg-primary-disabled` | `{semantic.color.harbor-color-disabled-bg-default}` | button primary background for disabled state |
| `--harbor-color-button-fg-primary-disabled` | `{semantic.color.harbor-color-disabled-fg-default}` | button primary foreground for disabled state |
| `--harbor-color-button-bg-secondary-default` | `{semantic.color.harbor-color-bg-surface-default}` | button secondary background for default state |
| `--harbor-color-button-fg-secondary-default` | `{semantic.color.harbor-color-text-primary-default}` | button secondary foreground for default state |
| `--harbor-color-button-bg-secondary-hover` | `{semantic.color.harbor-color-bg-surface-default}` | button secondary background for hover state |
| `--harbor-color-button-fg-secondary-hover` | `{semantic.color.harbor-color-text-primary-default}` | button secondary foreground for hover state |
| `--harbor-color-button-bg-secondary-active` | `{semantic.color.harbor-color-bg-surface-default}` | button secondary background for active state |
| `--harbor-color-button-fg-secondary-active` | `{semantic.color.harbor-color-text-primary-default}` | button secondary foreground for active state |
| `--harbor-color-button-bg-secondary-disabled` | `{semantic.color.harbor-color-disabled-bg-default}` | button secondary background for disabled state |
| `--harbor-color-button-fg-secondary-disabled` | `{semantic.color.harbor-color-disabled-fg-default}` | button secondary foreground for disabled state |
| `--harbor-color-button-bg-danger-default` | `{semantic.color.harbor-color-action-danger-default}` | button danger background for default state |
| `--harbor-color-button-fg-danger-default` | `{semantic.color.harbor-color-text-on-action-default}` | button danger foreground for default state |
| `--harbor-color-button-bg-danger-hover` | `{semantic.color.harbor-color-action-danger-hover}` | button danger background for hover state |
| `--harbor-color-button-fg-danger-hover` | `{semantic.color.harbor-color-text-on-action-default}` | button danger foreground for hover state |
| `--harbor-color-button-bg-danger-active` | `{semantic.color.harbor-color-action-danger-active}` | button danger background for active state |
| `--harbor-color-button-fg-danger-active` | `{semantic.color.harbor-color-text-on-action-default}` | button danger foreground for active state |
| `--harbor-color-button-bg-danger-disabled` | `{semantic.color.harbor-color-disabled-bg-default}` | button danger background for disabled state |
| `--harbor-color-button-fg-danger-disabled` | `{semantic.color.harbor-color-disabled-fg-default}` | button danger foreground for disabled state |
| `--harbor-sizing-button-height-lg` | `{semantic.sizing.harbor-sizing-control-height-lg}` | button lg control height |
| `--harbor-sizing-button-height-md` | `{semantic.sizing.harbor-sizing-control-height-md}` | button md control height |
| `--harbor-sizing-button-height-sm` | `{semantic.sizing.harbor-sizing-control-height-sm}` | button sm control height |
| `--harbor-shape-button-radius-default` | `{semantic.shape.harbor-shape-control-radius-default}` | button corner radius |
| `--harbor-spacing-button-padding-default` | `{semantic.spacing.harbor-spacing-layout-gutter}` | button default internal padding |
| `--harbor-typography-button-label-default` | `{semantic.typography.harbor-typography-body-md}` | button default label typography |
