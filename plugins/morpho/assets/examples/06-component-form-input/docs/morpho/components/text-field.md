# Text Field (`component:text-field`)

- **Spec:** [`text-field.html`](./text-field.html)
- **Design System:** Relay Billing, System Revision `1`

## Nuance Views

Text, email, and password fields with blur validation and visibility toggle.

- **Properties (Static):** sizes (`lg`, `md`), variants (`default`).
- **Anatomy (Static):** numbered callout breakdown (`◇`, `⊞`, `T`) for component parts.
- **Layout & Spacing (Static):** resizing rules (`Fixed`, `Hug`, `Fill`), green padding bands, and orange item-spacing gaps.
- **Behaviors (Interactive & State Reference):** states (`default`, `focus-visible`, `filled`, `error`, `disabled`) across themes (`light`, `dark`).

## Token Bindings

| CSS Custom Property | Semantic Alias | Usage |
| :--- | :--- | :--- |
| `--relay-color-text-field-border-focus-visible` | `{semantic.color.relay-color-border-focus-default}` | Keyboard focus-visible ring color for text-field |
| `--relay-color-text-field-bg-default-default` | `{semantic.color.relay-color-bg-surface-default}` | text-field default background for default state |
| `--relay-color-text-field-fg-default-default` | `{semantic.color.relay-color-text-primary-default}` | text-field default foreground for default state |
| `--relay-color-text-field-bg-default-filled` | `{semantic.color.relay-color-bg-surface-default}` | text-field default background for filled state |
| `--relay-color-text-field-fg-default-filled` | `{semantic.color.relay-color-text-primary-default}` | text-field default foreground for filled state |
| `--relay-color-text-field-bg-default-error` | `{semantic.color.relay-color-bg-surface-default}` | text-field default background for error state |
| `--relay-color-text-field-fg-default-error` | `{semantic.color.relay-color-text-primary-default}` | text-field default foreground for error state |
| `--relay-color-text-field-bg-default-disabled` | `{semantic.color.relay-color-disabled-bg-default}` | text-field default background for disabled state |
| `--relay-color-text-field-fg-default-disabled` | `{semantic.color.relay-color-disabled-fg-default}` | text-field default foreground for disabled state |
| `--relay-sizing-text-field-height-lg` | `{semantic.sizing.relay-sizing-control-height-lg}` | text-field lg control height |
| `--relay-sizing-text-field-height-md` | `{semantic.sizing.relay-sizing-control-height-md}` | text-field md control height |
| `--relay-shape-text-field-radius-default` | `{semantic.shape.relay-shape-control-radius-default}` | text-field corner radius |
| `--relay-spacing-text-field-padding-default` | `{semantic.spacing.relay-spacing-layout-gutter}` | text-field default internal padding |
| `--relay-typography-text-field-label-default` | `{semantic.typography.relay-typography-body-md}` | text-field default label typography |
