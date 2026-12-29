---
version: "1.0.0"
name: "Ledger Field"
namespace: "ledger"
description: "Field operations system validating Android handset viewport and inspector rail."
systemRevision: 1
systemState: "complete"
accessibilityProfile: "WCAG 2.2 AA + APCA"
palettePhilosophy: "Tonal Palette"
colorHarmony: "Analogous"
primaryColorStandard: "OKLCH"
seedColor: "#0f766e"
seedOklch: [0.5109, 0.086, 186.41]
themes: ["light", "dark"]
optionalLayers: {"elevationAndShadows": true, "motionAndAnimation": true}
---

# Ledger Field — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

Field operations system validating Android handset viewport and inspector rail.

| Property | Value |
| :--- | :--- |
| System Name | Ledger Field |
| Token Namespace | `ledger` |
| Version / Revision | `1.0.0` / Revision `1` (`complete`) |
| Accessibility Profile | `WCAG 2.2 AA + APCA` |
| Palette Philosophy | `Tonal Palette` |
| Color Harmony | `Analogous` |
| Primary Color Standard | `OKLCH` |
| Seed Color | `#0f766e` (`oklch(0.5109 0.0860 186.41)`) |
| Themes | `light, dark` |

## 2. Color Palette

### Semantic Tokens

| Token | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| `--ledger-color-bg-canvas-default` | `#fbfcfc` | `#020403` | Default page canvas background |
| `--ledger-color-bg-surface-default` | `#edefef` | `#131716` | Default elevated surface |
| `--ledger-color-bg-surface-elevated` | `#dbdfde` | `#292f2e` | Elevated interactive surface step |
| `--ledger-color-text-primary-default` | `#020403` | `#fbfcfc` | Primary high-contrast text |
| `--ledger-color-text-muted-default` | `#131716` | `#edefef` | Secondary/muted readable text |
| `--ledger-color-text-on-action-default` | `#ffffff` | `#020403` | Foreground text on solid action fills |
| `--ledger-color-action-primary-default` | `#00544e` | `#c5e6e2` | Primary interactive fill |
| `--ledger-color-action-primary-hover` | `#003632` | `#dff3f1` | Primary interactive hover fill |
| `--ledger-color-action-primary-active` | `#001b18` | `#93cac3` | Primary interactive active fill |
| `--ledger-color-action-success-default` | `#0f571a` | `#cae7ca` | Success interactive fill |
| `--ledger-color-action-success-hover` | `#003909` | `#e3f4e3` | Success interactive hover fill |
| `--ledger-color-action-success-active` | `#001d03` | `#9ecc9e` | Success interactive active fill |
| `--ledger-color-action-danger-default` | `#84161b` | `#ffd1cd` | Destructive action fill |
| `--ledger-color-action-danger-hover` | `#5c0009` | `#ffe9e6` | Destructive interactive hover fill |
| `--ledger-color-action-danger-active` | `#320003` | `#f8a49d` | Destructive interactive active fill |
| `--ledger-color-feedback-success-default` | `#0f571a` | `#cae7ca` | Success semantic feedback color |
| `--ledger-color-feedback-warning-default` | `#624000` | `#f4dab7` | Warning semantic feedback color |
| `--ledger-color-feedback-danger-default` | `#84161b` | `#ffd1cd` | Error/danger semantic feedback color |
| `--ledger-color-feedback-info-default` | `#004981` | `#c6e1ff` | Informational semantic feedback color |
| `--ledger-color-border-subtle-default` | `#99a09f` | `#424948` | Subtle container border |
| `--ledger-color-border-focus-default` | `#003632` | `#93cac3` | Keyboard focus ring color |
| `--ledger-color-disabled-bg-default` | `#dbdfde` | `#131716` | Solid disabled background (opacity 1) |
| `--ledger-color-disabled-fg-default` | `#424948` | `#99a09f` | Solid disabled foreground (opacity 1) |

### Primitive Scales

| Token | HEX | OKLCH | Notes |
| :--- | :--- | :--- | :--- |
| `--ledger-color-primary-0` | `#000000` | `oklch(0.0000 0.0000 186.41)` | Primary tonal-inspired palette step 0 |
| `--ledger-color-primary-10` | `#000504` | `oklch(0.1000 0.0175 186.41)` | Primary tonal-inspired palette step 10 |
| `--ledger-color-primary-20` | `#001b18` | `oklch(0.2000 0.0350 186.41)` | Primary tonal-inspired palette step 20 |
| `--ledger-color-primary-30` | `#003632` | `oklch(0.3000 0.0525 186.41)` | Primary tonal-inspired palette step 30 |
| `--ledger-color-primary-40` | `#00544e` | `oklch(0.4000 0.0700 186.41)` | Primary tonal-inspired palette step 40 |
| `--ledger-color-primary-50` | `#07736b` | `oklch(0.5000 0.0860 186.41)` | Primary tonal-inspired palette step 50 |
| `--ledger-color-primary-60` | `#3b9088` | `oklch(0.6000 0.0828 186.41)` | Primary tonal-inspired palette step 60 |
| `--ledger-color-primary-70` | `#66aea5` | `oklch(0.7000 0.0734 186.41)` | Primary tonal-inspired palette step 70 |
| `--ledger-color-primary-80` | `#93cac3` | `oklch(0.8000 0.0577 186.41)` | Primary tonal-inspired palette step 80 |
| `--ledger-color-primary-90` | `#c5e6e2` | `oklch(0.9000 0.0356 186.41)` | Primary tonal-inspired palette step 90 |
| `--ledger-color-primary-95` | `#dff3f1` | `oklch(0.9500 0.0214 186.41)` | Primary tonal-inspired palette step 95 |
| `--ledger-color-primary-99` | `#f7fdfc` | `oklch(0.9900 0.0064 186.41)` | Primary tonal-inspired palette step 99 |
| `--ledger-color-primary-100` | `#ffffff` | `oklch(1.0000 0.0000 186.41)` | Primary tonal-inspired palette step 100 |
| `--ledger-color-secondary-0` | `#000000` | `oklch(0.0000 0.0000 216.41)` | Secondary tonal-inspired palette step 0 |
| `--ledger-color-secondary-10` | `#000406` | `oklch(0.1000 0.0178 216.41)` | Secondary tonal-inspired palette step 10 |
| `--ledger-color-secondary-20` | `#001a20` | `oklch(0.2000 0.0356 216.41)` | Secondary tonal-inspired palette step 20 |
| `--ledger-color-secondary-30` | `#00343f` | `oklch(0.3000 0.0534 216.41)` | Secondary tonal-inspired palette step 30 |
| `--ledger-color-secondary-40` | `#005160` | `oklch(0.4000 0.0712 216.41)` | Secondary tonal-inspired palette step 40 |
| `--ledger-color-secondary-50` | `#0d6f83` | `oklch(0.5000 0.0860 216.41)` | Secondary tonal-inspired palette step 50 |
| `--ledger-color-secondary-60` | `#3c8ca0` | `oklch(0.6000 0.0828 216.41)` | Secondary tonal-inspired palette step 60 |
| `--ledger-color-secondary-70` | `#66aabc` | `oklch(0.7000 0.0734 216.41)` | Secondary tonal-inspired palette step 70 |
| `--ledger-color-secondary-80` | `#93c8d6` | `oklch(0.8000 0.0577 216.41)` | Secondary tonal-inspired palette step 80 |
| `--ledger-color-secondary-90` | `#c5e4ed` | `oklch(0.9000 0.0356 216.41)` | Secondary tonal-inspired palette step 90 |
| `--ledger-color-secondary-95` | `#dff2f8` | `oklch(0.9500 0.0214 216.41)` | Secondary tonal-inspired palette step 95 |
| `--ledger-color-secondary-99` | `#f7fdff` | `oklch(0.9900 0.0064 216.41)` | Secondary tonal-inspired palette step 99 |
| `--ledger-color-secondary-100` | `#ffffff` | `oklch(1.0000 0.0000 216.41)` | Secondary tonal-inspired palette step 100 |
| `--ledger-color-accent-0` | `#000000` | `oklch(0.0000 0.0000 156.41)` | Accent tonal-inspired palette step 0 |
| `--ledger-color-accent-10` | `#000502` | `oklch(0.1000 0.0241 156.41)` | Accent tonal-inspired palette step 10 |
| `--ledger-color-accent-20` | `#001c0d` | `oklch(0.2000 0.0481 156.41)` | Accent tonal-inspired palette step 20 |
| `--ledger-color-accent-30` | `#00381e` | `oklch(0.3000 0.0722 156.41)` | Accent tonal-inspired palette step 30 |
| `--ledger-color-accent-40` | `#175535` | `oklch(0.4000 0.0828 156.41)` | Accent tonal-inspired palette step 40 |
| `--ledger-color-accent-50` | `#34724f` | `oklch(0.5000 0.0860 156.41)` | Accent tonal-inspired palette step 50 |
| `--ledger-color-accent-60` | `#548f6c` | `oklch(0.6000 0.0828 156.41)` | Accent tonal-inspired palette step 60 |
| `--ledger-color-accent-70` | `#78ad8c` | `oklch(0.7000 0.0734 156.41)` | Accent tonal-inspired palette step 70 |
| `--ledger-color-accent-80` | `#a0c9af` | `oklch(0.8000 0.0577 156.41)` | Accent tonal-inspired palette step 80 |
| `--ledger-color-accent-90` | `#cce6d4` | `oklch(0.9000 0.0356 156.41)` | Accent tonal-inspired palette step 90 |
| `--ledger-color-accent-95` | `#e4f3e9` | `oklch(0.9500 0.0214 156.41)` | Accent tonal-inspired palette step 95 |
| `--ledger-color-accent-99` | `#f8fdfa` | `oklch(0.9900 0.0064 156.41)` | Accent tonal-inspired palette step 99 |
| `--ledger-color-accent-100` | `#ffffff` | `oklch(1.0000 0.0000 156.41)` | Accent tonal-inspired palette step 100 |
| `--ledger-color-neutral-0` | `#000000` | `oklch(0.0000 0.0000 186.41)` | Neutral tonal-inspired palette step 0 |
| `--ledger-color-neutral-10` | `#020403` | `oklch(0.1000 0.0043 186.41)` | Neutral tonal-inspired palette step 10 |
| `--ledger-color-neutral-20` | `#131716` | `oklch(0.2000 0.0069 186.41)` | Neutral tonal-inspired palette step 20 |
| `--ledger-color-neutral-30` | `#292f2e` | `oklch(0.3000 0.0088 186.41)` | Neutral tonal-inspired palette step 30 |
| `--ledger-color-neutral-40` | `#424948` | `oklch(0.4000 0.0099 186.41)` | Neutral tonal-inspired palette step 40 |
| `--ledger-color-neutral-50` | `#5d6564` | `oklch(0.5000 0.0103 186.41)` | Neutral tonal-inspired palette step 50 |
| `--ledger-color-neutral-60` | `#7a8281` | `oklch(0.6000 0.0099 186.41)` | Neutral tonal-inspired palette step 60 |
| `--ledger-color-neutral-70` | `#99a09f` | `oklch(0.7000 0.0088 186.41)` | Neutral tonal-inspired palette step 70 |
| `--ledger-color-neutral-80` | `#b9bfbe` | `oklch(0.8000 0.0069 186.41)` | Neutral tonal-inspired palette step 80 |
| `--ledger-color-neutral-90` | `#dbdfde` | `oklch(0.9000 0.0043 186.41)` | Neutral tonal-inspired palette step 90 |
| `--ledger-color-neutral-95` | `#edefef` | `oklch(0.9500 0.0026 186.41)` | Neutral tonal-inspired palette step 95 |
| `--ledger-color-neutral-99` | `#fbfcfc` | `oklch(0.9900 0.0008 186.41)` | Neutral tonal-inspired palette step 99 |
| `--ledger-color-neutral-100` | `#ffffff` | `oklch(1.0000 0.0000 186.41)` | Neutral tonal-inspired palette step 100 |
| `--ledger-color-success-0` | `#000000` | `oklch(0.0000 0.0000 145.00)` | Success tonal-inspired palette step 0 |
| `--ledger-color-success-10` | `#000500` | `oklch(0.1000 0.0315 145.00)` | Success tonal-inspired palette step 10 |
| `--ledger-color-success-20` | `#001d03` | `oklch(0.2000 0.0629 145.00)` | Success tonal-inspired palette step 20 |
| `--ledger-color-success-30` | `#003909` | `oklch(0.3000 0.0944 145.00)` | Success tonal-inspired palette step 30 |
| `--ledger-color-success-40` | `#0f571a` | `oklch(0.4000 0.1156 145.00)` | Success tonal-inspired palette step 40 |
| `--ledger-color-success-50` | `#2f7434` | `oklch(0.5000 0.1200 145.00)` | Success tonal-inspired palette step 50 |
| `--ledger-color-success-60` | `#509253` | `oklch(0.6000 0.1156 145.00)` | Success tonal-inspired palette step 60 |
| `--ledger-color-success-70` | `#75af76` | `oklch(0.7000 0.1024 145.00)` | Success tonal-inspired palette step 70 |
| `--ledger-color-success-80` | `#9ecc9e` | `oklch(0.8000 0.0806 145.00)` | Success tonal-inspired palette step 80 |
| `--ledger-color-success-90` | `#cae7ca` | `oklch(0.9000 0.0497 145.00)` | Success tonal-inspired palette step 90 |
| `--ledger-color-success-95` | `#e3f4e3` | `oklch(0.9500 0.0298 145.00)` | Success tonal-inspired palette step 95 |
| `--ledger-color-success-99` | `#f8fdf8` | `oklch(0.9900 0.0090 145.00)` | Success tonal-inspired palette step 99 |
| `--ledger-color-success-100` | `#ffffff` | `oklch(1.0000 0.0000 145.00)` | Success tonal-inspired palette step 100 |
| `--ledger-color-warning-0` | `#000000` | `oklch(0.0000 0.0000 75.00)` | Warning tonal-inspired palette step 0 |
| `--ledger-color-warning-10` | `#060300` | `oklch(0.1000 0.0211 75.00)` | Warning tonal-inspired palette step 10 |
| `--ledger-color-warning-20` | `#211300` | `oklch(0.2000 0.0422 75.00)` | Warning tonal-inspired palette step 20 |
| `--ledger-color-warning-30` | `#402800` | `oklch(0.3000 0.0633 75.00)` | Warning tonal-inspired palette step 30 |
| `--ledger-color-warning-40` | `#624000` | `oklch(0.4000 0.0844 75.00)` | Warning tonal-inspired palette step 40 |
| `--ledger-color-warning-50` | `#865900` | `oklch(0.5000 0.1055 75.00)` | Warning tonal-inspired palette step 50 |
| `--ledger-color-warning-60` | `#ab7305` | `oklch(0.6000 0.1252 75.00)` | Warning tonal-inspired palette step 60 |
| `--ledger-color-warning-70` | `#c79448` | `oklch(0.7000 0.1109 75.00)` | Warning tonal-inspired palette step 70 |
| `--ledger-color-warning-80` | `#dfb67d` | `oklch(0.8000 0.0873 75.00)` | Warning tonal-inspired palette step 80 |
| `--ledger-color-warning-90` | `#f4dab7` | `oklch(0.9000 0.0539 75.00)` | Warning tonal-inspired palette step 90 |
| `--ledger-color-warning-95` | `#fcecd7` | `oklch(0.9500 0.0323 75.00)` | Warning tonal-inspired palette step 95 |
| `--ledger-color-warning-99` | `#fffbf6` | `oklch(0.9900 0.0079 75.00)` | Warning tonal-inspired palette step 99 |
| `--ledger-color-warning-100` | `#ffffff` | `oklch(1.0000 0.0000 75.00)` | Warning tonal-inspired palette step 100 |
| `--ledger-color-danger-0` | `#000000` | `oklch(0.0000 0.0000 25.00)` | Danger tonal-inspired palette step 0 |
| `--ledger-color-danger-10` | `#0d0000` | `oklch(0.1000 0.0406 25.00)` | Danger tonal-inspired palette step 10 |
| `--ledger-color-danger-20` | `#320003` | `oklch(0.2000 0.0811 25.00)` | Danger tonal-inspired palette step 20 |
| `--ledger-color-danger-30` | `#5c0009` | `oklch(0.3000 0.1216 25.00)` | Danger tonal-inspired palette step 30 |
| `--ledger-color-danger-40` | `#84161b` | `oklch(0.4000 0.1445 25.00)` | Danger tonal-inspired palette step 40 |
| `--ledger-color-danger-50` | `#a83634` | `oklch(0.5000 0.1500 25.00)` | Danger tonal-inspired palette step 50 |
| `--ledger-color-danger-60` | `#c85853` | `oklch(0.6000 0.1445 25.00)` | Danger tonal-inspired palette step 60 |
| `--ledger-color-danger-70` | `#e37d75` | `oklch(0.7000 0.1280 25.00)` | Danger tonal-inspired palette step 70 |
| `--ledger-color-danger-80` | `#f8a49d` | `oklch(0.8000 0.1007 25.00)` | Danger tonal-inspired palette step 80 |
| `--ledger-color-danger-90` | `#ffd1cd` | `oklch(0.9000 0.0519 25.00)` | Danger tonal-inspired palette step 90 |
| `--ledger-color-danger-95` | `#ffe9e6` | `oklch(0.9500 0.0248 25.00)` | Danger tonal-inspired palette step 95 |
| `--ledger-color-danger-99` | `#fffbfa` | `oklch(0.9900 0.0048 25.00)` | Danger tonal-inspired palette step 99 |
| `--ledger-color-danger-100` | `#ffffff` | `oklch(1.0000 0.0000 25.00)` | Danger tonal-inspired palette step 100 |
| `--ledger-color-info-0` | `#000000` | `oklch(0.0000 0.0000 250.00)` | Info tonal-inspired palette step 0 |
| `--ledger-color-info-10` | `#00030b` | `oklch(0.1000 0.0283 250.00)` | Info tonal-inspired palette step 10 |
| `--ledger-color-info-20` | `#00172e` | `oklch(0.2000 0.0566 250.00)` | Info tonal-inspired palette step 20 |
| `--ledger-color-info-30` | `#002f56` | `oklch(0.3000 0.0849 250.00)` | Info tonal-inspired palette step 30 |
| `--ledger-color-info-40` | `#004981` | `oklch(0.4000 0.1132 250.00)` | Info tonal-inspired palette step 40 |
| `--ledger-color-info-50` | `#2266a4` | `oklch(0.5000 0.1200 250.00)` | Info tonal-inspired palette step 50 |
| `--ledger-color-info-60` | `#4584c2` | `oklch(0.6000 0.1156 250.00)` | Info tonal-inspired palette step 60 |
| `--ledger-color-info-70` | `#6ca3dc` | `oklch(0.7000 0.1024 250.00)` | Info tonal-inspired palette step 70 |
| `--ledger-color-info-80` | `#96c2f0` | `oklch(0.8000 0.0806 250.00)` | Info tonal-inspired palette step 80 |
| `--ledger-color-info-90` | `#c6e1ff` | `oklch(0.9000 0.0497 250.00)` | Info tonal-inspired palette step 90 |
| `--ledger-color-info-95` | `#e2f0ff` | `oklch(0.9500 0.0248 250.00)` | Info tonal-inspired palette step 95 |
| `--ledger-color-info-99` | `#f9fcff` | `oklch(0.9900 0.0049 250.00)` | Info tonal-inspired palette step 99 |
| `--ledger-color-info-100` | `#ffffff` | `oklch(1.0000 0.0000 250.00)` | Info tonal-inspired palette step 100 |

### Contrast Verification

| Role Pair | Mode | Pair (HEX) | WCAG 2.2 | APCA Lc | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary Text on Canvas | `light` | `#020403` on `#fbfcfc` | 20.01:1 | Lc 104.1 | Passed |
| Primary Text on Canvas | `dark` | `#fbfcfc` on `#020403` | 20.01:1 | Lc -105.7 | Passed |
| Muted Text on Canvas | `light` | `#131716` on `#fbfcfc` | 17.59:1 | Lc 102.9 | Passed |
| Muted Text on Canvas | `dark` | `#edefef` on `#020403` | 17.82:1 | Lc -97.1 | Passed |
| On-Action on Primary CTA | `light` | `#ffffff` on `#00544e` | 8.83:1 | Lc -94.2 | Passed |
| On-Action on Primary CTA | `dark` | `#020403` on `#c5e6e2` | 15.46:1 | Lc 87.4 | Passed |
| Focus Ring on Canvas | `light` | `#003632` on `#fbfcfc` | 12.98:1 | Lc 97.5 | Passed |
| Focus Ring on Canvas | `dark` | `#93cac3` on `#020403` | 11.24:1 | Lc -68.4 | Passed |

## 3. Typography

### Semantic Styles

| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `--ledger-typography-body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `1.5` (`24px`) | `0px` | Default body typography role |

### Primitive Scale

| Token | Type | Value |
| :--- | :--- | :--- |
| `--ledger-typography-family-sans` | `fontFamily` | `Inter, system-ui, sans-serif` |
| `--ledger-typography-size-sm` | `dimension` | `14px` |
| `--ledger-typography-size-md` | `dimension` | `16px` |
| `--ledger-typography-size-lg` | `dimension` | `20px` |
| `--ledger-typography-weight-regular` | `fontWeight` | `400` |
| `--ledger-typography-weight-semibold` | `fontWeight` | `600` |
| `--ledger-typography-lineheight-base` | `number` | `1.5` |

## 4. Spacing, Layout & Z-Index

### Semantic Layout

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--ledger-spacing-layout-gutter` | `16px` | `--ledger-spacing-4` | Standard layout gutter |

### Primitive Spacing Scale

| Token | Value |
| :--- | :--- |
| `--ledger-spacing-1` | `4px` |
| `--ledger-spacing-2` | `8px` |
| `--ledger-spacing-3` | `12px` |
| `--ledger-spacing-4` | `16px` |
| `--ledger-spacing-5` | `24px` |
| `--ledger-spacing-6` | `32px` |
| `--ledger-spacing-8` | `48px` |

### Z-Index Layers

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--ledger-spacing-zindex-base` | `0` | Base z-index |
| `--ledger-spacing-zindex-modal` | `1000` | Modal z-index |

## 5. Shape, Radius & Stroke

### Semantic Shape

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--ledger-shape-control-radius-default` | `8px` | `--ledger-shape-radius-md` | Default control corner radius |

### Primitive Radius Scale

| Token | Value |
| :--- | :--- |
| `--ledger-shape-radius-sm` | `4px` |
| `--ledger-shape-radius-md` | `8px` |
| `--ledger-shape-radius-full` | `9999px` |

### Primitive Stroke Widths

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--ledger-shape-stroke-thin` | `1px` | Thin stroke width |
| `--ledger-shape-stroke-focus` | `2px` | Focus ring width |

## 6. Elevation & Shadows

### Semantic Elevation

| Token | CSS `box-shadow` | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--ledger-elevation-surface-raised` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | `--ledger-elevation-shadow-sm` | Raised surface elevation |

### Primitive Shadows

| Token | CSS `box-shadow` | Specs | Usage |
| :--- | :--- | :--- | :--- |
| `--ledger-elevation-shadow-sm` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | y: 2px, blur: 6px, alpha: 12% | Subtle elevation shadow |

## 7. Motion & Animation

### Semantic Transitions

| Token | Duration | Easing | Delay | Usage |
| :--- | :--- | :--- | :--- | :--- |
| `--ledger-motion-transition-interactive` | `150ms` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | `0ms` | Standard interactive transition |

### Primitive Durations

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--ledger-motion-duration-fast` | `150ms` | Fast micro-interaction duration |

### Primitive Easing & Scale

| Token | Type | Value | Usage |
| :--- | :--- | :--- | :--- |
| `--ledger-motion-easing-standard` | `cubicBezier` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | Standard easing curve |

## 8. Opacity & Interaction State

### Semantic Opacity

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--ledger-opacity-overlay-default` | `0.5` | `--ledger-opacity-backdrop-50` | Default overlay backdrop opacity |

### Primitive Opacity

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--ledger-opacity-backdrop-50` | `0.5` | Modal backdrop opacity |
| `--ledger-opacity-solid-100` | `1.0` | Full opacity for solid disabled controls |

> Disabled controls render at `opacity: 1.0` using dedicated solid disabled color tokens.

## 9. Sizing

### Semantic Control Heights

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--ledger-sizing-control-height-sm` | `32px` | `--ledger-sizing-control-sm` | Small interactive control height |
| `--ledger-sizing-control-height-md` | `40px` | `--ledger-sizing-control-md` | Medium interactive control height |
| `--ledger-sizing-control-height-lg` | `48px` | `--ledger-sizing-control-lg` | Large interactive control height |

### Primitive Sizing

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--ledger-sizing-target-min` | `24px` | WCAG 2.2 minimum interactive target size |
| `--ledger-sizing-control-sm` | `32px` | Small control height |
| `--ledger-sizing-control-md` | `40px` | Medium control height |
| `--ledger-sizing-control-lg` | `48px` | Large control height |

## 10. Components

| Component | Spec (Markdown) | Interactive Viewer (HTML) |
| :--- | :--- | :--- |
| *(none yet)* | — | — |
