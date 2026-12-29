---
version: "1.0.0"
name: "Relay Billing"
namespace: "relay"
description: "Billing workspace design system showcasing accessible text field specs."
systemRevision: 1
systemState: "complete"
accessibilityProfile: "WCAG 2.2 AA + APCA"
palettePhilosophy: "Tonal Palette"
colorHarmony: "Triadic"
primaryColorStandard: "OKLCH"
seedColor: "#0369a1"
seedOklch: [0.5, 0.1193, 242.75]
themes: ["light", "dark"]
optionalLayers: {"elevationAndShadows": true, "motionAndAnimation": true}
---

# Relay Billing — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

Billing workspace design system showcasing accessible text field specs.

| Property | Value |
| :--- | :--- |
| System Name | Relay Billing |
| Token Namespace | `relay` |
| Version / Revision | `1.0.0` / Revision `1` (`complete`) |
| Accessibility Profile | `WCAG 2.2 AA + APCA` |
| Palette Philosophy | `Tonal Palette` |
| Color Harmony | `Triadic` |
| Primary Color Standard | `OKLCH` |
| Seed Color | `#0369a1` (`oklch(0.5000 0.1193 242.75)`) |
| Themes | `light, dark` |

## 2. Color Palette

### Semantic Tokens

| Token | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| `--relay-color-bg-canvas-default` | `#fbfcfc` | `#020305` | Default page canvas background |
| `--relay-color-bg-surface-default` | `#eceff1` | `#12171a` | Default elevated surface |
| `--relay-color-bg-surface-elevated` | `#dbdee2` | `#292f34` | Elevated interactive surface step |
| `--relay-color-text-primary-default` | `#020305` | `#fbfcfc` | Primary high-contrast text |
| `--relay-color-text-muted-default` | `#12171a` | `#eceff1` | Secondary/muted readable text |
| `--relay-color-text-on-action-default` | `#ffffff` | `#020305` | Foreground text on solid action fills |
| `--relay-color-action-primary-default` | `#004c77` | `#c3e3fd` | Primary interactive fill |
| `--relay-color-action-primary-hover` | `#00314f` | `#e0f1ff` | Primary interactive hover fill |
| `--relay-color-action-primary-active` | `#00182a` | `#90c4ee` | Primary interactive active fill |
| `--relay-color-action-success-default` | `#0f571a` | `#cae7ca` | Success interactive fill |
| `--relay-color-action-success-hover` | `#003909` | `#e3f4e3` | Success interactive hover fill |
| `--relay-color-action-success-active` | `#001d03` | `#9ecc9e` | Success interactive active fill |
| `--relay-color-action-danger-default` | `#84161b` | `#ffd1cd` | Destructive action fill |
| `--relay-color-action-danger-hover` | `#5c0009` | `#ffe9e6` | Destructive interactive hover fill |
| `--relay-color-action-danger-active` | `#320003` | `#f8a49d` | Destructive interactive active fill |
| `--relay-color-feedback-success-default` | `#0f571a` | `#cae7ca` | Success semantic feedback color |
| `--relay-color-feedback-warning-default` | `#624000` | `#f4dab7` | Warning semantic feedback color |
| `--relay-color-feedback-danger-default` | `#84161b` | `#ffd1cd` | Error/danger semantic feedback color |
| `--relay-color-feedback-info-default` | `#004981` | `#c6e1ff` | Informational semantic feedback color |
| `--relay-color-border-subtle-default` | `#989fa6` | `#41494f` | Subtle container border |
| `--relay-color-border-focus-default` | `#00314f` | `#90c4ee` | Keyboard focus ring color |
| `--relay-color-disabled-bg-default` | `#dbdee2` | `#12171a` | Solid disabled background (opacity 1) |
| `--relay-color-disabled-fg-default` | `#41494f` | `#989fa6` | Solid disabled foreground (opacity 1) |

### Primitive Scales

| Token | HEX | OKLCH | Notes |
| :--- | :--- | :--- | :--- |
| `--relay-color-primary-0` | `#000000` | `oklch(0.0000 0.0000 242.75)` | Primary tonal-inspired palette step 0 |
| `--relay-color-primary-10` | `#000409` | `oklch(0.1000 0.0241 242.75)` | Primary tonal-inspired palette step 10 |
| `--relay-color-primary-20` | `#00182a` | `oklch(0.2000 0.0481 242.75)` | Primary tonal-inspired palette step 20 |
| `--relay-color-primary-30` | `#00314f` | `oklch(0.3000 0.0722 242.75)` | Primary tonal-inspired palette step 30 |
| `--relay-color-primary-40` | `#004c77` | `oklch(0.4000 0.0963 242.75)` | Primary tonal-inspired palette step 40 |
| `--relay-color-primary-50` | `#0369a1` | `oklch(0.5000 0.1193 242.75)` | Primary tonal-inspired palette step 50 |
| `--relay-color-primary-60` | `#3787bf` | `oklch(0.6000 0.1149 242.75)` | Primary tonal-inspired palette step 60 |
| `--relay-color-primary-70` | `#62a6d9` | `oklch(0.7000 0.1018 242.75)` | Primary tonal-inspired palette step 70 |
| `--relay-color-primary-80` | `#90c4ee` | `oklch(0.8000 0.0801 242.75)` | Primary tonal-inspired palette step 80 |
| `--relay-color-primary-90` | `#c3e3fd` | `oklch(0.9000 0.0494 242.75)` | Primary tonal-inspired palette step 90 |
| `--relay-color-primary-95` | `#e0f1ff` | `oklch(0.9500 0.0260 242.75)` | Primary tonal-inspired palette step 95 |
| `--relay-color-primary-99` | `#f9fcff` | `oklch(0.9900 0.0051 242.75)` | Primary tonal-inspired palette step 99 |
| `--relay-color-primary-100` | `#ffffff` | `oklch(1.0000 0.0000 242.75)` | Primary tonal-inspired palette step 100 |
| `--relay-color-secondary-0` | `#000000` | `oklch(0.0000 0.0000 2.75)` | Secondary tonal-inspired palette step 0 |
| `--relay-color-secondary-10` | `#0c0003` | `oklch(0.1000 0.0404 2.75)` | Secondary tonal-inspired palette step 10 |
| `--relay-color-secondary-20` | `#300013` | `oklch(0.2000 0.0801 2.75)` | Secondary tonal-inspired palette step 20 |
| `--relay-color-secondary-30` | `#540f29` | `oklch(0.3000 0.1018 2.75)` | Secondary tonal-inspired palette step 30 |
| `--relay-color-secondary-40` | `#772642` | `oklch(0.4000 0.1149 2.75)` | Secondary tonal-inspired palette step 40 |
| `--relay-color-secondary-50` | `#99425d` | `oklch(0.5000 0.1193 2.75)` | Secondary tonal-inspired palette step 50 |
| `--relay-color-secondary-60` | `#b8617a` | `oklch(0.6000 0.1149 2.75)` | Secondary tonal-inspired palette step 60 |
| `--relay-color-secondary-70` | `#d38398` | `oklch(0.7000 0.1018 2.75)` | Secondary tonal-inspired palette step 70 |
| `--relay-color-secondary-80` | `#eaa9b9` | `oklch(0.8000 0.0801 2.75)` | Secondary tonal-inspired palette step 80 |
| `--relay-color-secondary-90` | `#fcd1db` | `oklch(0.9000 0.0494 2.75)` | Secondary tonal-inspired palette step 90 |
| `--relay-color-secondary-95` | `#ffe8ed` | `oklch(0.9500 0.0264 2.75)` | Secondary tonal-inspired palette step 95 |
| `--relay-color-secondary-99` | `#fffafb` | `oklch(0.9900 0.0051 2.75)` | Secondary tonal-inspired palette step 99 |
| `--relay-color-secondary-100` | `#ffffff` | `oklch(1.0000 0.0000 2.75)` | Secondary tonal-inspired palette step 100 |
| `--relay-color-accent-0` | `#000000` | `oklch(0.0000 0.0000 122.75)` | Accent tonal-inspired palette step 0 |
| `--relay-color-accent-10` | `#020400` | `oklch(0.1000 0.0245 122.75)` | Accent tonal-inspired palette step 10 |
| `--relay-color-accent-20` | `#121900` | `oklch(0.2000 0.0489 122.75)` | Accent tonal-inspired palette step 20 |
| `--relay-color-accent-30` | `#273300` | `oklch(0.3000 0.0734 122.75)` | Accent tonal-inspired palette step 30 |
| `--relay-color-accent-40` | `#3e4f00` | `oklch(0.4000 0.0979 122.75)` | Accent tonal-inspired palette step 40 |
| `--relay-color-accent-50` | `#576d07` | `oklch(0.5000 0.1193 122.75)` | Accent tonal-inspired palette step 50 |
| `--relay-color-accent-60` | `#748b36` | `oklch(0.6000 0.1149 122.75)` | Accent tonal-inspired palette step 60 |
| `--relay-color-accent-70` | `#93a95f` | `oklch(0.7000 0.1018 122.75)` | Accent tonal-inspired palette step 70 |
| `--relay-color-accent-80` | `#b4c78d` | `oklch(0.8000 0.0801 122.75)` | Accent tonal-inspired palette step 80 |
| `--relay-color-accent-90` | `#d8e4c0` | `oklch(0.9000 0.0494 122.75)` | Accent tonal-inspired palette step 90 |
| `--relay-color-accent-95` | `#ebf2dc` | `oklch(0.9500 0.0297 122.75)` | Accent tonal-inspired palette step 95 |
| `--relay-color-accent-99` | `#fafdf6` | `oklch(0.9900 0.0089 122.75)` | Accent tonal-inspired palette step 99 |
| `--relay-color-accent-100` | `#ffffff` | `oklch(1.0000 0.0000 122.75)` | Accent tonal-inspired palette step 100 |
| `--relay-color-neutral-0` | `#000000` | `oklch(0.0000 0.0000 242.75)` | Neutral tonal-inspired palette step 0 |
| `--relay-color-neutral-10` | `#020305` | `oklch(0.1000 0.0059 242.75)` | Neutral tonal-inspired palette step 10 |
| `--relay-color-neutral-20` | `#12171a` | `oklch(0.2000 0.0096 242.75)` | Neutral tonal-inspired palette step 20 |
| `--relay-color-neutral-30` | `#292f34` | `oklch(0.3000 0.0122 242.75)` | Neutral tonal-inspired palette step 30 |
| `--relay-color-neutral-40` | `#41494f` | `oklch(0.4000 0.0138 242.75)` | Neutral tonal-inspired palette step 40 |
| `--relay-color-neutral-50` | `#5c646b` | `oklch(0.5000 0.0143 242.75)` | Neutral tonal-inspired palette step 50 |
| `--relay-color-neutral-60` | `#798188` | `oklch(0.6000 0.0138 242.75)` | Neutral tonal-inspired palette step 60 |
| `--relay-color-neutral-70` | `#989fa6` | `oklch(0.7000 0.0122 242.75)` | Neutral tonal-inspired palette step 70 |
| `--relay-color-neutral-80` | `#b9bfc3` | `oklch(0.8000 0.0096 242.75)` | Neutral tonal-inspired palette step 80 |
| `--relay-color-neutral-90` | `#dbdee2` | `oklch(0.9000 0.0059 242.75)` | Neutral tonal-inspired palette step 90 |
| `--relay-color-neutral-95` | `#eceff1` | `oklch(0.9500 0.0036 242.75)` | Neutral tonal-inspired palette step 95 |
| `--relay-color-neutral-99` | `#fbfcfc` | `oklch(0.9900 0.0011 242.75)` | Neutral tonal-inspired palette step 99 |
| `--relay-color-neutral-100` | `#ffffff` | `oklch(1.0000 0.0000 242.75)` | Neutral tonal-inspired palette step 100 |
| `--relay-color-success-0` | `#000000` | `oklch(0.0000 0.0000 145.00)` | Success tonal-inspired palette step 0 |
| `--relay-color-success-10` | `#000500` | `oklch(0.1000 0.0315 145.00)` | Success tonal-inspired palette step 10 |
| `--relay-color-success-20` | `#001d03` | `oklch(0.2000 0.0629 145.00)` | Success tonal-inspired palette step 20 |
| `--relay-color-success-30` | `#003909` | `oklch(0.3000 0.0944 145.00)` | Success tonal-inspired palette step 30 |
| `--relay-color-success-40` | `#0f571a` | `oklch(0.4000 0.1156 145.00)` | Success tonal-inspired palette step 40 |
| `--relay-color-success-50` | `#2f7434` | `oklch(0.5000 0.1200 145.00)` | Success tonal-inspired palette step 50 |
| `--relay-color-success-60` | `#509253` | `oklch(0.6000 0.1156 145.00)` | Success tonal-inspired palette step 60 |
| `--relay-color-success-70` | `#75af76` | `oklch(0.7000 0.1024 145.00)` | Success tonal-inspired palette step 70 |
| `--relay-color-success-80` | `#9ecc9e` | `oklch(0.8000 0.0806 145.00)` | Success tonal-inspired palette step 80 |
| `--relay-color-success-90` | `#cae7ca` | `oklch(0.9000 0.0497 145.00)` | Success tonal-inspired palette step 90 |
| `--relay-color-success-95` | `#e3f4e3` | `oklch(0.9500 0.0298 145.00)` | Success tonal-inspired palette step 95 |
| `--relay-color-success-99` | `#f8fdf8` | `oklch(0.9900 0.0090 145.00)` | Success tonal-inspired palette step 99 |
| `--relay-color-success-100` | `#ffffff` | `oklch(1.0000 0.0000 145.00)` | Success tonal-inspired palette step 100 |
| `--relay-color-warning-0` | `#000000` | `oklch(0.0000 0.0000 75.00)` | Warning tonal-inspired palette step 0 |
| `--relay-color-warning-10` | `#060300` | `oklch(0.1000 0.0211 75.00)` | Warning tonal-inspired palette step 10 |
| `--relay-color-warning-20` | `#211300` | `oklch(0.2000 0.0422 75.00)` | Warning tonal-inspired palette step 20 |
| `--relay-color-warning-30` | `#402800` | `oklch(0.3000 0.0633 75.00)` | Warning tonal-inspired palette step 30 |
| `--relay-color-warning-40` | `#624000` | `oklch(0.4000 0.0844 75.00)` | Warning tonal-inspired palette step 40 |
| `--relay-color-warning-50` | `#865900` | `oklch(0.5000 0.1055 75.00)` | Warning tonal-inspired palette step 50 |
| `--relay-color-warning-60` | `#ab7305` | `oklch(0.6000 0.1252 75.00)` | Warning tonal-inspired palette step 60 |
| `--relay-color-warning-70` | `#c79448` | `oklch(0.7000 0.1109 75.00)` | Warning tonal-inspired palette step 70 |
| `--relay-color-warning-80` | `#dfb67d` | `oklch(0.8000 0.0873 75.00)` | Warning tonal-inspired palette step 80 |
| `--relay-color-warning-90` | `#f4dab7` | `oklch(0.9000 0.0539 75.00)` | Warning tonal-inspired palette step 90 |
| `--relay-color-warning-95` | `#fcecd7` | `oklch(0.9500 0.0323 75.00)` | Warning tonal-inspired palette step 95 |
| `--relay-color-warning-99` | `#fffbf6` | `oklch(0.9900 0.0079 75.00)` | Warning tonal-inspired palette step 99 |
| `--relay-color-warning-100` | `#ffffff` | `oklch(1.0000 0.0000 75.00)` | Warning tonal-inspired palette step 100 |
| `--relay-color-danger-0` | `#000000` | `oklch(0.0000 0.0000 25.00)` | Danger tonal-inspired palette step 0 |
| `--relay-color-danger-10` | `#0d0000` | `oklch(0.1000 0.0406 25.00)` | Danger tonal-inspired palette step 10 |
| `--relay-color-danger-20` | `#320003` | `oklch(0.2000 0.0811 25.00)` | Danger tonal-inspired palette step 20 |
| `--relay-color-danger-30` | `#5c0009` | `oklch(0.3000 0.1216 25.00)` | Danger tonal-inspired palette step 30 |
| `--relay-color-danger-40` | `#84161b` | `oklch(0.4000 0.1445 25.00)` | Danger tonal-inspired palette step 40 |
| `--relay-color-danger-50` | `#a83634` | `oklch(0.5000 0.1500 25.00)` | Danger tonal-inspired palette step 50 |
| `--relay-color-danger-60` | `#c85853` | `oklch(0.6000 0.1445 25.00)` | Danger tonal-inspired palette step 60 |
| `--relay-color-danger-70` | `#e37d75` | `oklch(0.7000 0.1280 25.00)` | Danger tonal-inspired palette step 70 |
| `--relay-color-danger-80` | `#f8a49d` | `oklch(0.8000 0.1007 25.00)` | Danger tonal-inspired palette step 80 |
| `--relay-color-danger-90` | `#ffd1cd` | `oklch(0.9000 0.0519 25.00)` | Danger tonal-inspired palette step 90 |
| `--relay-color-danger-95` | `#ffe9e6` | `oklch(0.9500 0.0248 25.00)` | Danger tonal-inspired palette step 95 |
| `--relay-color-danger-99` | `#fffbfa` | `oklch(0.9900 0.0048 25.00)` | Danger tonal-inspired palette step 99 |
| `--relay-color-danger-100` | `#ffffff` | `oklch(1.0000 0.0000 25.00)` | Danger tonal-inspired palette step 100 |
| `--relay-color-info-0` | `#000000` | `oklch(0.0000 0.0000 250.00)` | Info tonal-inspired palette step 0 |
| `--relay-color-info-10` | `#00030b` | `oklch(0.1000 0.0283 250.00)` | Info tonal-inspired palette step 10 |
| `--relay-color-info-20` | `#00172e` | `oklch(0.2000 0.0566 250.00)` | Info tonal-inspired palette step 20 |
| `--relay-color-info-30` | `#002f56` | `oklch(0.3000 0.0849 250.00)` | Info tonal-inspired palette step 30 |
| `--relay-color-info-40` | `#004981` | `oklch(0.4000 0.1132 250.00)` | Info tonal-inspired palette step 40 |
| `--relay-color-info-50` | `#2266a4` | `oklch(0.5000 0.1200 250.00)` | Info tonal-inspired palette step 50 |
| `--relay-color-info-60` | `#4584c2` | `oklch(0.6000 0.1156 250.00)` | Info tonal-inspired palette step 60 |
| `--relay-color-info-70` | `#6ca3dc` | `oklch(0.7000 0.1024 250.00)` | Info tonal-inspired palette step 70 |
| `--relay-color-info-80` | `#96c2f0` | `oklch(0.8000 0.0806 250.00)` | Info tonal-inspired palette step 80 |
| `--relay-color-info-90` | `#c6e1ff` | `oklch(0.9000 0.0497 250.00)` | Info tonal-inspired palette step 90 |
| `--relay-color-info-95` | `#e2f0ff` | `oklch(0.9500 0.0248 250.00)` | Info tonal-inspired palette step 95 |
| `--relay-color-info-99` | `#f9fcff` | `oklch(0.9900 0.0049 250.00)` | Info tonal-inspired palette step 99 |
| `--relay-color-info-100` | `#ffffff` | `oklch(1.0000 0.0000 250.00)` | Info tonal-inspired palette step 100 |

### Contrast Verification

| Role Pair | Mode | Pair (HEX) | WCAG 2.2 | APCA Lc | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary Text on Canvas | `light` | `#020305` on `#fbfcfc` | 20.07:1 | Lc 104.1 | Passed |
| Primary Text on Canvas | `dark` | `#fbfcfc` on `#020305` | 20.07:1 | Lc -105.7 | Passed |
| Muted Text on Canvas | `light` | `#12171a` on `#fbfcfc` | 17.57:1 | Lc 102.9 | Passed |
| Muted Text on Canvas | `dark` | `#eceff1` on `#020305` | 17.87:1 | Lc -97.1 | Passed |
| On-Action on Primary CTA | `light` | `#ffffff` on `#004c77` | 9.13:1 | Lc -94.9 | Passed |
| On-Action on Primary CTA | `dark` | `#020305` on `#c3e3fd` | 15.45:1 | Lc 87.1 | Passed |
| Focus Ring on Canvas | `light` | `#00314f` on `#fbfcfc` | 13.16:1 | Lc 97.7 | Passed |
| Focus Ring on Canvas | `dark` | `#90c4ee` on `#020305` | 11.12:1 | Lc -67.6 | Passed |

## 3. Typography

### Semantic Styles

| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `--relay-typography-body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `1.5` (`24px`) | `0px` | Default body typography role |

### Primitive Scale

| Token | Type | Value |
| :--- | :--- | :--- |
| `--relay-typography-family-sans` | `fontFamily` | `Inter, system-ui, sans-serif` |
| `--relay-typography-size-sm` | `dimension` | `14px` |
| `--relay-typography-size-md` | `dimension` | `16px` |
| `--relay-typography-size-lg` | `dimension` | `20px` |
| `--relay-typography-weight-regular` | `fontWeight` | `400` |
| `--relay-typography-weight-semibold` | `fontWeight` | `600` |
| `--relay-typography-lineheight-base` | `number` | `1.5` |

## 4. Spacing, Layout & Z-Index

### Semantic Layout

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--relay-spacing-layout-gutter` | `16px` | `--relay-spacing-4` | Standard layout gutter |

### Primitive Spacing Scale

| Token | Value |
| :--- | :--- |
| `--relay-spacing-1` | `4px` |
| `--relay-spacing-2` | `8px` |
| `--relay-spacing-3` | `12px` |
| `--relay-spacing-4` | `16px` |
| `--relay-spacing-5` | `24px` |
| `--relay-spacing-6` | `32px` |
| `--relay-spacing-8` | `48px` |

### Z-Index Layers

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--relay-spacing-zindex-base` | `0` | Base z-index |
| `--relay-spacing-zindex-modal` | `1000` | Modal z-index |

## 5. Shape, Radius & Stroke

### Semantic Shape

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--relay-shape-control-radius-default` | `8px` | `--relay-shape-radius-md` | Default control corner radius |

### Primitive Radius Scale

| Token | Value |
| :--- | :--- |
| `--relay-shape-radius-sm` | `4px` |
| `--relay-shape-radius-md` | `8px` |
| `--relay-shape-radius-full` | `9999px` |

### Primitive Stroke Widths

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--relay-shape-stroke-thin` | `1px` | Thin stroke width |
| `--relay-shape-stroke-focus` | `2px` | Focus ring width |

## 6. Elevation & Shadows

### Semantic Elevation

| Token | CSS `box-shadow` | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--relay-elevation-surface-raised` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | `--relay-elevation-shadow-sm` | Raised surface elevation |

### Primitive Shadows

| Token | CSS `box-shadow` | Specs | Usage |
| :--- | :--- | :--- | :--- |
| `--relay-elevation-shadow-sm` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | y: 2px, blur: 6px, alpha: 12% | Subtle elevation shadow |

## 7. Motion & Animation

### Semantic Transitions

| Token | Duration | Easing | Delay | Usage |
| :--- | :--- | :--- | :--- | :--- |
| `--relay-motion-transition-interactive` | `150ms` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | `0ms` | Standard interactive transition |

### Primitive Durations

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--relay-motion-duration-fast` | `150ms` | Fast micro-interaction duration |

### Primitive Easing & Scale

| Token | Type | Value | Usage |
| :--- | :--- | :--- | :--- |
| `--relay-motion-easing-standard` | `cubicBezier` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | Standard easing curve |

## 8. Opacity & Interaction State

### Semantic Opacity

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--relay-opacity-overlay-default` | `0.5` | `--relay-opacity-backdrop-50` | Default overlay backdrop opacity |

### Primitive Opacity

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--relay-opacity-backdrop-50` | `0.5` | Modal backdrop opacity |
| `--relay-opacity-solid-100` | `1.0` | Full opacity for solid disabled controls |

> Disabled controls render at `opacity: 1.0` using dedicated solid disabled color tokens.

## 9. Sizing

### Semantic Control Heights

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--relay-sizing-control-height-sm` | `32px` | `--relay-sizing-control-sm` | Small interactive control height |
| `--relay-sizing-control-height-md` | `40px` | `--relay-sizing-control-md` | Medium interactive control height |
| `--relay-sizing-control-height-lg` | `48px` | `--relay-sizing-control-lg` | Large interactive control height |

### Primitive Sizing

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--relay-sizing-target-min` | `24px` | WCAG 2.2 minimum interactive target size |
| `--relay-sizing-control-sm` | `32px` | Small control height |
| `--relay-sizing-control-md` | `40px` | Medium control height |
| `--relay-sizing-control-lg` | `48px` | Large control height |

## 10. Components

| Component | Spec (Markdown) | Interactive Viewer (HTML) |
| :--- | :--- | :--- |
| `text-field` | [`text-field.md`](../components/text-field.md) | [`text-field.html`](../components/text-field.html) |
