# Button (`component:button`)

- **Spec:** [`button.html`](./button.html)
- **Design System:** Cinder Mobile, System Revision `1`

## Nuance Views

Action button.

- **Properties (Static):** sizes (`lg`, `md`, `sm`), variants (`primary`, `secondary`, `danger`).
- **Anatomy (Static):** numbered callout breakdown (`◇`, `⊞`, `T`) for component parts.
- **Layout & Spacing (Static):** resizing rules (`Fixed`, `Hug`, `Fill`), green padding bands, and orange item-spacing gaps.
- **Behaviors (Interactive & State Reference):** states (`default`, `hover`, `active`, `focus-visible`, `disabled`) across themes (`light`, `dark`).

## Token Bindings

| CSS Custom Property | Semantic Alias | Usage |
| :--- | :--- | :--- |
| `--cinder-color-button-border-focus-visible` | `{semantic.color.cinder-color-border-focus-default}` | Keyboard focus-visible ring color for button |
| `--cinder-color-button-bg-primary-default` | `{semantic.color.cinder-color-action-primary-default}` | button primary background for default state |
| `--cinder-color-button-fg-primary-default` | `{semantic.color.cinder-color-text-on-action-default}` | button primary foreground for default state |
| `--cinder-color-button-bg-primary-hover` | `{semantic.color.cinder-color-action-primary-hover}` | button primary background for hover state |
| `--cinder-color-button-fg-primary-hover` | `{semantic.color.cinder-color-text-on-action-default}` | button primary foreground for hover state |
| `--cinder-color-button-bg-primary-active` | `{semantic.color.cinder-color-action-primary-active}` | button primary background for active state |
| `--cinder-color-button-fg-primary-active` | `{semantic.color.cinder-color-text-on-action-default}` | button primary foreground for active state |
| `--cinder-color-button-bg-primary-disabled` | `{semantic.color.cinder-color-disabled-bg-default}` | button primary background for disabled state |
| `--cinder-color-button-fg-primary-disabled` | `{semantic.color.cinder-color-disabled-fg-default}` | button primary foreground for disabled state |
| `--cinder-color-button-bg-secondary-default` | `{semantic.color.cinder-color-bg-surface-default}` | button secondary background for default state |
| `--cinder-color-button-fg-secondary-default` | `{semantic.color.cinder-color-text-primary-default}` | button secondary foreground for default state |
| `--cinder-color-button-bg-secondary-hover` | `{semantic.color.cinder-color-bg-surface-default}` | button secondary background for hover state |
| `--cinder-color-button-fg-secondary-hover` | `{semantic.color.cinder-color-text-primary-default}` | button secondary foreground for hover state |
| `--cinder-color-button-bg-secondary-active` | `{semantic.color.cinder-color-bg-surface-default}` | button secondary background for active state |
| `--cinder-color-button-fg-secondary-active` | `{semantic.color.cinder-color-text-primary-default}` | button secondary foreground for active state |
| `--cinder-color-button-bg-secondary-disabled` | `{semantic.color.cinder-color-disabled-bg-default}` | button secondary background for disabled state |
| `--cinder-color-button-fg-secondary-disabled` | `{semantic.color.cinder-color-disabled-fg-default}` | button secondary foreground for disabled state |
| `--cinder-color-button-bg-danger-default` | `{semantic.color.cinder-color-action-danger-default}` | button danger background for default state |
| `--cinder-color-button-fg-danger-default` | `{semantic.color.cinder-color-text-on-action-default}` | button danger foreground for default state |
| `--cinder-color-button-bg-danger-hover` | `{semantic.color.cinder-color-action-danger-hover}` | button danger background for hover state |
| `--cinder-color-button-fg-danger-hover` | `{semantic.color.cinder-color-text-on-action-default}` | button danger foreground for hover state |
| `--cinder-color-button-bg-danger-active` | `{semantic.color.cinder-color-action-danger-active}` | button danger background for active state |
| `--cinder-color-button-fg-danger-active` | `{semantic.color.cinder-color-text-on-action-default}` | button danger foreground for active state |
| `--cinder-color-button-bg-danger-disabled` | `{semantic.color.cinder-color-disabled-bg-default}` | button danger background for disabled state |
| `--cinder-color-button-fg-danger-disabled` | `{semantic.color.cinder-color-disabled-fg-default}` | button danger foreground for disabled state |
| `--cinder-sizing-button-height-lg` | `{semantic.sizing.cinder-sizing-control-height-lg}` | button lg control height |
| `--cinder-sizing-button-height-md` | `{semantic.sizing.cinder-sizing-control-height-md}` | button md control height |
| `--cinder-sizing-button-height-sm` | `{semantic.sizing.cinder-sizing-control-height-sm}` | button sm control height |
| `--cinder-shape-button-radius-default` | `{semantic.shape.cinder-shape-control-radius-default}` | button corner radius |
| `--cinder-spacing-button-padding-default` | `{semantic.spacing.cinder-spacing-layout-gutter}` | button default internal padding |
| `--cinder-typography-button-label-default` | `{semantic.typography.cinder-typography-body-md}` | button default label typography |
