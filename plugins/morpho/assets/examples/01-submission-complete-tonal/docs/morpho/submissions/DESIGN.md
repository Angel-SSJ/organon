---
version: "1.0.0"
name: "Vela Bank"
namespace: "vela"
description: "Complete tonal design system for retail and commercial banking workflows."
systemRevision: 1
systemState: "complete"
accessibilityProfile: "WCAG 2.2 AA + APCA"
palettePhilosophy: "Tonal Palette"
colorHarmony: "Analogous"
primaryColorStandard: "OKLCH"
seedColor: "#1d4ed8"
seedOklch: [0.4882, 0.2172, 264.38]
themes: ["light", "dark"]
optionalLayers: {"elevationAndShadows": true, "motionAndAnimation": true}
---

# Vela Bank — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

Complete tonal design system for retail and commercial banking workflows.

| Property | Value |
| :--- | :--- |
| System Name | Vela Bank |
| Token Namespace | `vela` |
| Version / Revision | `1.0.0` / Revision `1` (`complete`) |
| Accessibility Profile | `WCAG 2.2 AA + APCA` |
| Palette Philosophy | `Tonal Palette` |
| Color Harmony | `Analogous` |
| Primary Color Standard | `OKLCH` |
| Seed Color | `#1d4ed8` (`oklch(0.4882 0.2172 264.38)`) |
| Themes | `light, dark` |

## 2. Color Palette

### Semantic Tokens

| Token | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| `--vela-color-bg-canvas-default` | `#fbfcfc` | `#030305` | Default page canvas background |
| `--vela-color-bg-surface-default` | `#edeef1` | `#14161b` | Default elevated surface |
| `--vela-color-bg-surface-elevated` | `#dcdee2` | `#2b2e34` | Elevated interactive surface step |
| `--vela-color-text-primary-default` | `#030305` | `#fbfcfc` | Primary high-contrast text |
| `--vela-color-text-muted-default` | `#14161b` | `#edeef1` | Secondary/muted readable text |
| `--vela-color-text-on-action-default` | `#ffffff` | `#030305` | Foreground text on solid action fills |
| `--vela-color-action-primary-default` | `#0931b5` | `#cedeff` | Primary interactive fill |
| `--vela-color-action-primary-hover` | `#011388` | `#e7efff` | Primary interactive hover fill |
| `--vela-color-action-primary-active` | `#000053` | `#9dbdff` | Primary interactive active fill |
| `--vela-color-action-success-default` | `#005813` | `#c0ecc0` | Success interactive fill |
| `--vela-color-action-success-hover` | `#003909` | `#ddf7dc` | Success interactive hover fill |
| `--vela-color-action-success-active` | `#001d03` | `#8bd28d` | Success interactive active fill |
| `--vela-color-action-danger-default` | `#8a0012` | `#ffd1cd` | Destructive action fill |
| `--vela-color-action-danger-hover` | `#5c0009` | `#ffe9e6` | Destructive interactive hover fill |
| `--vela-color-action-danger-active` | `#320003` | `#ffa098` | Destructive interactive active fill |
| `--vela-color-feedback-success-default` | `#005813` | `#c0ecc0` | Success semantic feedback color |
| `--vela-color-feedback-warning-default` | `#624000` | `#fcd8a7` | Warning semantic feedback color |
| `--vela-color-feedback-danger-default` | `#8a0012` | `#ffd1cd` | Error/danger semantic feedback color |
| `--vela-color-feedback-info-default` | `#004981` | `#c6e1ff` | Informational semantic feedback color |
| `--vela-color-border-subtle-default` | `#9a9ea7` | `#444850` | Subtle container border |
| `--vela-color-border-focus-default` | `#011388` | `#9dbdff` | Keyboard focus ring color |
| `--vela-color-disabled-bg-default` | `#dcdee2` | `#14161b` | Solid disabled background (opacity 1) |
| `--vela-color-disabled-fg-default` | `#444850` | `#9a9ea7` | Solid disabled foreground (opacity 1) |

### Primitive Scales

| Token | HEX | OKLCH | Notes |
| :--- | :--- | :--- | :--- |
| `--vela-color-primary-0` | `#000000` | `oklch(0.0000 0.0000 264.38)` | Primary tonal-inspired palette step 0 |
| `--vela-color-primary-10` | `#00001b` | `oklch(0.1000 0.0691 264.38)` | Primary tonal-inspired palette step 10 |
| `--vela-color-primary-20` | `#000053` | `oklch(0.2000 0.1381 264.38)` | Primary tonal-inspired palette step 20 |
| `--vela-color-primary-30` | `#011388` | `oklch(0.3000 0.1853 264.38)` | Primary tonal-inspired palette step 30 |
| `--vela-color-primary-40` | `#0931b5` | `oklch(0.4000 0.2092 264.38)` | Primary tonal-inspired palette step 40 |
| `--vela-color-primary-50` | `#2052dc` | `oklch(0.5000 0.2172 264.38)` | Primary tonal-inspired palette step 50 |
| `--vela-color-primary-60` | `#3e74fb` | `oklch(0.6000 0.2092 264.38)` | Primary tonal-inspired palette step 60 |
| `--vela-color-primary-70` | `#6d9aff` | `oklch(0.7000 0.1564 264.38)` | Primary tonal-inspired palette step 70 |
| `--vela-color-primary-80` | `#9dbdff` | `oklch(0.8000 0.1002 264.38)` | Primary tonal-inspired palette step 80 |
| `--vela-color-primary-90` | `#cedeff` | `oklch(0.9000 0.0482 264.38)` | Primary tonal-inspired palette step 90 |
| `--vela-color-primary-95` | `#e7efff` | `oklch(0.9500 0.0236 264.38)` | Primary tonal-inspired palette step 95 |
| `--vela-color-primary-99` | `#fafcff` | `oklch(0.9900 0.0047 264.38)` | Primary tonal-inspired palette step 99 |
| `--vela-color-primary-100` | `#ffffff` | `oklch(1.0000 0.0000 264.38)` | Primary tonal-inspired palette step 100 |
| `--vela-color-secondary-0` | `#000000` | `oklch(0.0000 0.0000 294.38)` | Secondary tonal-inspired palette step 0 |
| `--vela-color-secondary-10` | `#050013` | `oklch(0.1000 0.0551 294.38)` | Secondary tonal-inspired palette step 10 |
| `--vela-color-secondary-20` | `#1c0041` | `oklch(0.2000 0.1102 294.38)` | Secondary tonal-inspired palette step 20 |
| `--vela-color-secondary-30` | `#380075` | `oklch(0.3000 0.1653 294.38)` | Secondary tonal-inspired palette step 30 |
| `--vela-color-secondary-40` | `#5510a9` | `oklch(0.4000 0.2092 294.38)` | Secondary tonal-inspired palette step 40 |
| `--vela-color-secondary-50` | `#7037cf` | `oklch(0.5000 0.2172 294.38)` | Secondary tonal-inspired palette step 50 |
| `--vela-color-secondary-60` | `#8c5cee` | `oklch(0.6000 0.2092 294.38)` | Secondary tonal-inspired palette step 60 |
| `--vela-color-secondary-70` | `#a784ff` | `oklch(0.7000 0.1756 294.38)` | Secondary tonal-inspired palette step 70 |
| `--vela-color-secondary-80` | `#c2afff` | `oklch(0.8000 0.1123 294.38)` | Secondary tonal-inspired palette step 80 |
| `--vela-color-secondary-90` | `#e0d8ff` | `oklch(0.9000 0.0538 294.38)` | Secondary tonal-inspired palette step 90 |
| `--vela-color-secondary-95` | `#efebff` | `oklch(0.9500 0.0264 294.38)` | Secondary tonal-inspired palette step 95 |
| `--vela-color-secondary-99` | `#fcfbff` | `oklch(0.9900 0.0052 294.38)` | Secondary tonal-inspired palette step 99 |
| `--vela-color-secondary-100` | `#ffffff` | `oklch(1.0000 0.0000 294.38)` | Secondary tonal-inspired palette step 100 |
| `--vela-color-accent-0` | `#000000` | `oklch(0.0000 0.0000 234.38)` | Accent tonal-inspired palette step 0 |
| `--vela-color-accent-10` | `#000408` | `oklch(0.1000 0.0211 234.38)` | Accent tonal-inspired palette step 10 |
| `--vela-color-accent-20` | `#001926` | `oklch(0.2000 0.0421 234.38)` | Accent tonal-inspired palette step 20 |
| `--vela-color-accent-30` | `#003248` | `oklch(0.3000 0.0631 234.38)` | Accent tonal-inspired palette step 30 |
| `--vela-color-accent-40` | `#004e6e` | `oklch(0.4000 0.0841 234.38)` | Accent tonal-inspired palette step 40 |
| `--vela-color-accent-50` | `#006c96` | `oklch(0.5000 0.1052 234.38)` | Accent tonal-inspired palette step 50 |
| `--vela-color-accent-60` | `#008bc0` | `oklch(0.6000 0.1262 234.38)` | Accent tonal-inspired palette step 60 |
| `--vela-color-accent-70` | `#00abeb` | `oklch(0.7000 0.1472 234.38)` | Accent tonal-inspired palette step 70 |
| `--vela-color-accent-80` | `#67caff` | `oklch(0.8000 0.1194 234.38)` | Accent tonal-inspired palette step 80 |
| `--vela-color-accent-90` | `#bae5ff` | `oklch(0.9000 0.0575 234.38)` | Accent tonal-inspired palette step 90 |
| `--vela-color-accent-95` | `#ddf2ff` | `oklch(0.9500 0.0282 234.38)` | Accent tonal-inspired palette step 95 |
| `--vela-color-accent-99` | `#f8fcff` | `oklch(0.9900 0.0056 234.38)` | Accent tonal-inspired palette step 99 |
| `--vela-color-accent-100` | `#ffffff` | `oklch(1.0000 0.0000 234.38)` | Accent tonal-inspired palette step 100 |
| `--vela-color-neutral-0` | `#000000` | `oklch(0.0000 0.0000 264.38)` | Neutral tonal-inspired palette step 0 |
| `--vela-color-neutral-10` | `#030305` | `oklch(0.1000 0.0062 264.38)` | Neutral tonal-inspired palette step 10 |
| `--vela-color-neutral-20` | `#14161b` | `oklch(0.2000 0.0101 264.38)` | Neutral tonal-inspired palette step 20 |
| `--vela-color-neutral-30` | `#2b2e34` | `oklch(0.3000 0.0128 264.38)` | Neutral tonal-inspired palette step 30 |
| `--vela-color-neutral-40` | `#444850` | `oklch(0.4000 0.0144 264.38)` | Neutral tonal-inspired palette step 40 |
| `--vela-color-neutral-50` | `#5f636c` | `oklch(0.5000 0.0150 264.38)` | Neutral tonal-inspired palette step 50 |
| `--vela-color-neutral-60` | `#7c8089` | `oklch(0.6000 0.0144 264.38)` | Neutral tonal-inspired palette step 60 |
| `--vela-color-neutral-70` | `#9a9ea7` | `oklch(0.7000 0.0128 264.38)` | Neutral tonal-inspired palette step 70 |
| `--vela-color-neutral-80` | `#babec4` | `oklch(0.8000 0.0101 264.38)` | Neutral tonal-inspired palette step 80 |
| `--vela-color-neutral-90` | `#dcdee2` | `oklch(0.9000 0.0062 264.38)` | Neutral tonal-inspired palette step 90 |
| `--vela-color-neutral-95` | `#edeef1` | `oklch(0.9500 0.0037 264.38)` | Neutral tonal-inspired palette step 95 |
| `--vela-color-neutral-99` | `#fbfcfc` | `oklch(0.9900 0.0011 264.38)` | Neutral tonal-inspired palette step 99 |
| `--vela-color-neutral-100` | `#ffffff` | `oklch(1.0000 0.0000 264.38)` | Neutral tonal-inspired palette step 100 |
| `--vela-color-success-0` | `#000000` | `oklch(0.0000 0.0000 145.00)` | Success tonal-inspired palette step 0 |
| `--vela-color-success-10` | `#000500` | `oklch(0.1000 0.0315 145.00)` | Success tonal-inspired palette step 10 |
| `--vela-color-success-20` | `#001d03` | `oklch(0.2000 0.0629 145.00)` | Success tonal-inspired palette step 20 |
| `--vela-color-success-30` | `#003909` | `oklch(0.3000 0.0944 145.00)` | Success tonal-inspired palette step 30 |
| `--vela-color-success-40` | `#005813` | `oklch(0.4000 0.1258 145.00)` | Success tonal-inspired palette step 40 |
| `--vela-color-success-50` | `#00791e` | `oklch(0.5000 0.1573 145.00)` | Success tonal-inspired palette step 50 |
| `--vela-color-success-60` | `#229934` | `oklch(0.6000 0.1734 145.00)` | Success tonal-inspired palette step 60 |
| `--vela-color-success-70` | `#58b75f` | `oklch(0.7000 0.1535 145.00)` | Success tonal-inspired palette step 70 |
| `--vela-color-success-80` | `#8bd28d` | `oklch(0.8000 0.1208 145.00)` | Success tonal-inspired palette step 80 |
| `--vela-color-success-90` | `#c0ecc0` | `oklch(0.9000 0.0746 145.00)` | Success tonal-inspired palette step 90 |
| `--vela-color-success-95` | `#ddf7dc` | `oklch(0.9500 0.0448 145.00)` | Success tonal-inspired palette step 95 |
| `--vela-color-success-99` | `#f6fef6` | `oklch(0.9900 0.0134 145.00)` | Success tonal-inspired palette step 99 |
| `--vela-color-success-100` | `#ffffff` | `oklch(1.0000 0.0000 145.00)` | Success tonal-inspired palette step 100 |
| `--vela-color-warning-0` | `#000000` | `oklch(0.0000 0.0000 75.00)` | Warning tonal-inspired palette step 0 |
| `--vela-color-warning-10` | `#060300` | `oklch(0.1000 0.0211 75.00)` | Warning tonal-inspired palette step 10 |
| `--vela-color-warning-20` | `#211300` | `oklch(0.2000 0.0422 75.00)` | Warning tonal-inspired palette step 20 |
| `--vela-color-warning-30` | `#402800` | `oklch(0.3000 0.0633 75.00)` | Warning tonal-inspired palette step 30 |
| `--vela-color-warning-40` | `#624000` | `oklch(0.4000 0.0844 75.00)` | Warning tonal-inspired palette step 40 |
| `--vela-color-warning-50` | `#865900` | `oklch(0.5000 0.1055 75.00)` | Warning tonal-inspired palette step 50 |
| `--vela-color-warning-60` | `#ac7300` | `oklch(0.6000 0.1266 75.00)` | Warning tonal-inspired palette step 60 |
| `--vela-color-warning-70` | `#d38f00` | `oklch(0.7000 0.1477 75.00)` | Warning tonal-inspired palette step 70 |
| `--vela-color-warning-80` | `#ebb25e` | `oklch(0.8000 0.1208 75.00)` | Warning tonal-inspired palette step 80 |
| `--vela-color-warning-90` | `#fcd8a7` | `oklch(0.9000 0.0746 75.00)` | Warning tonal-inspired palette step 90 |
| `--vela-color-warning-95` | `#ffebd1` | `oklch(0.9500 0.0405 75.00)` | Warning tonal-inspired palette step 95 |
| `--vela-color-warning-99` | `#fffbf6` | `oklch(0.9900 0.0079 75.00)` | Warning tonal-inspired palette step 99 |
| `--vela-color-warning-100` | `#ffffff` | `oklch(1.0000 0.0000 75.00)` | Warning tonal-inspired palette step 100 |
| `--vela-color-danger-0` | `#000000` | `oklch(0.0000 0.0000 25.00)` | Danger tonal-inspired palette step 0 |
| `--vela-color-danger-10` | `#0d0000` | `oklch(0.1000 0.0406 25.00)` | Danger tonal-inspired palette step 10 |
| `--vela-color-danger-20` | `#320003` | `oklch(0.2000 0.0811 25.00)` | Danger tonal-inspired palette step 20 |
| `--vela-color-danger-30` | `#5c0009` | `oklch(0.3000 0.1216 25.00)` | Danger tonal-inspired palette step 30 |
| `--vela-color-danger-40` | `#8a0012` | `oklch(0.4000 0.1622 25.00)` | Danger tonal-inspired palette step 40 |
| `--vela-color-danger-50` | `#bc001d` | `oklch(0.5000 0.2027 25.00)` | Danger tonal-inspired palette step 50 |
| `--vela-color-danger-60` | `#df3a3c` | `oklch(0.6000 0.2022 25.00)` | Danger tonal-inspired palette step 60 |
| `--vela-color-danger-70` | `#fa6963` | `oklch(0.7000 0.1791 25.00)` | Danger tonal-inspired palette step 70 |
| `--vela-color-danger-80` | `#ffa098` | `oklch(0.8000 0.1143 25.00)` | Danger tonal-inspired palette step 80 |
| `--vela-color-danger-90` | `#ffd1cd` | `oklch(0.9000 0.0519 25.00)` | Danger tonal-inspired palette step 90 |
| `--vela-color-danger-95` | `#ffe9e6` | `oklch(0.9500 0.0248 25.00)` | Danger tonal-inspired palette step 95 |
| `--vela-color-danger-99` | `#fffbfa` | `oklch(0.9900 0.0048 25.00)` | Danger tonal-inspired palette step 99 |
| `--vela-color-danger-100` | `#ffffff` | `oklch(1.0000 0.0000 25.00)` | Danger tonal-inspired palette step 100 |
| `--vela-color-info-0` | `#000000` | `oklch(0.0000 0.0000 250.00)` | Info tonal-inspired palette step 0 |
| `--vela-color-info-10` | `#00030b` | `oklch(0.1000 0.0283 250.00)` | Info tonal-inspired palette step 10 |
| `--vela-color-info-20` | `#00172e` | `oklch(0.2000 0.0566 250.00)` | Info tonal-inspired palette step 20 |
| `--vela-color-info-30` | `#002f56` | `oklch(0.3000 0.0849 250.00)` | Info tonal-inspired palette step 30 |
| `--vela-color-info-40` | `#004981` | `oklch(0.4000 0.1132 250.00)` | Info tonal-inspired palette step 40 |
| `--vela-color-info-50` | `#0065b0` | `oklch(0.5000 0.1415 250.00)` | Info tonal-inspired palette step 50 |
| `--vela-color-info-60` | `#0083e0` | `oklch(0.6000 0.1698 250.00)` | Info tonal-inspired palette step 60 |
| `--vela-color-info-70` | `#48a3f9` | `oklch(0.7000 0.1535 250.00)` | Info tonal-inspired palette step 70 |
| `--vela-color-info-80` | `#89c3ff` | `oklch(0.8000 0.1049 250.00)` | Info tonal-inspired palette step 80 |
| `--vela-color-info-90` | `#c6e1ff` | `oklch(0.9000 0.0505 250.00)` | Info tonal-inspired palette step 90 |
| `--vela-color-info-95` | `#e2f0ff` | `oklch(0.9500 0.0248 250.00)` | Info tonal-inspired palette step 95 |
| `--vela-color-info-99` | `#f9fcff` | `oklch(0.9900 0.0049 250.00)` | Info tonal-inspired palette step 99 |
| `--vela-color-info-100` | `#ffffff` | `oklch(1.0000 0.0000 250.00)` | Info tonal-inspired palette step 100 |

### Contrast Verification

| Role Pair | Mode | Pair (HEX) | WCAG 2.2 | APCA Lc | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary Text on Canvas | `light` | `#030305` on `#fbfcfc` | 20.05:1 | Lc 104.1 | Passed |
| Primary Text on Canvas | `dark` | `#fbfcfc` on `#030305` | 20.05:1 | Lc -105.7 | Passed |
| Muted Text on Canvas | `light` | `#14161b` on `#fbfcfc` | 17.61:1 | Lc 102.9 | Passed |
| Muted Text on Canvas | `dark` | `#edeef1` on `#030305` | 17.76:1 | Lc -96.8 | Passed |
| On-Action on Primary CTA | `light` | `#ffffff` on `#0931b5` | 9.91:1 | Lc -96.0 | Passed |
| On-Action on Primary CTA | `dark` | `#030305` on `#cedeff` | 15.23:1 | Lc 86.3 | Passed |
| Focus Ring on Canvas | `light` | `#011388` on `#fbfcfc` | 14.09:1 | Lc 97.9 | Passed |
| Focus Ring on Canvas | `dark` | `#9dbdff` on `#030305` | 10.95:1 | Lc -66.9 | Passed |

## 3. Typography

### Semantic Styles

| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `--vela-typography-body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `1.5` (`24px`) | `0px` | Default body typography role |

### Primitive Scale

| Token | Type | Value |
| :--- | :--- | :--- |
| `--vela-typography-family-sans` | `fontFamily` | `Inter, system-ui, sans-serif` |
| `--vela-typography-size-sm` | `dimension` | `14px` |
| `--vela-typography-size-md` | `dimension` | `16px` |
| `--vela-typography-size-lg` | `dimension` | `20px` |
| `--vela-typography-weight-regular` | `fontWeight` | `400` |
| `--vela-typography-weight-semibold` | `fontWeight` | `600` |
| `--vela-typography-lineheight-base` | `number` | `1.5` |

## 4. Spacing, Layout & Z-Index

### Semantic Layout

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--vela-spacing-layout-gutter` | `16px` | `--vela-spacing-4` | Standard layout gutter |

### Primitive Spacing Scale

| Token | Value |
| :--- | :--- |
| `--vela-spacing-1` | `4px` |
| `--vela-spacing-2` | `8px` |
| `--vela-spacing-3` | `12px` |
| `--vela-spacing-4` | `16px` |
| `--vela-spacing-5` | `24px` |
| `--vela-spacing-6` | `32px` |
| `--vela-spacing-8` | `48px` |

### Z-Index Layers

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--vela-spacing-zindex-base` | `0` | Base z-index |
| `--vela-spacing-zindex-modal` | `1000` | Modal z-index |

## 5. Shape, Radius & Stroke

### Semantic Shape

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--vela-shape-control-radius-default` | `8px` | `--vela-shape-radius-md` | Default control corner radius |

### Primitive Radius Scale

| Token | Value |
| :--- | :--- |
| `--vela-shape-radius-sm` | `4px` |
| `--vela-shape-radius-md` | `8px` |
| `--vela-shape-radius-full` | `9999px` |

### Primitive Stroke Widths

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--vela-shape-stroke-thin` | `1px` | Thin stroke width |
| `--vela-shape-stroke-focus` | `2px` | Focus ring width |

## 6. Elevation & Shadows

### Semantic Elevation

| Token | CSS `box-shadow` | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--vela-elevation-surface-raised` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | `--vela-elevation-shadow-sm` | Raised surface elevation |

### Primitive Shadows

| Token | CSS `box-shadow` | Specs | Usage |
| :--- | :--- | :--- | :--- |
| `--vela-elevation-shadow-sm` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | y: 2px, blur: 6px, alpha: 12% | Subtle elevation shadow |

## 7. Motion & Animation

### Semantic Transitions

| Token | Duration | Easing | Delay | Usage |
| :--- | :--- | :--- | :--- | :--- |
| `--vela-motion-transition-interactive` | `150ms` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | `0ms` | Standard interactive transition |

### Primitive Durations

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--vela-motion-duration-fast` | `150ms` | Fast micro-interaction duration |

### Primitive Easing & Scale

| Token | Type | Value | Usage |
| :--- | :--- | :--- | :--- |
| `--vela-motion-easing-standard` | `cubicBezier` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | Standard easing curve |

## 8. Opacity & Interaction State

### Semantic Opacity

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--vela-opacity-overlay-default` | `0.5` | `--vela-opacity-backdrop-50` | Default overlay backdrop opacity |

### Primitive Opacity

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--vela-opacity-backdrop-50` | `0.5` | Modal backdrop opacity |
| `--vela-opacity-solid-100` | `1.0` | Full opacity for solid disabled controls |

> Disabled controls render at `opacity: 1.0` using dedicated solid disabled color tokens.

## 9. Sizing

### Semantic Control Heights

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--vela-sizing-control-height-sm` | `32px` | `--vela-sizing-control-sm` | Small interactive control height |
| `--vela-sizing-control-height-md` | `40px` | `--vela-sizing-control-md` | Medium interactive control height |
| `--vela-sizing-control-height-lg` | `48px` | `--vela-sizing-control-lg` | Large interactive control height |

### Primitive Sizing

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--vela-sizing-target-min` | `24px` | WCAG 2.2 minimum interactive target size |
| `--vela-sizing-control-sm` | `32px` | Small control height |
| `--vela-sizing-control-md` | `40px` | Medium control height |
| `--vela-sizing-control-lg` | `48px` | Large control height |

## 10. Components

| Component | Spec (Markdown) | Interactive Viewer (HTML) |
| :--- | :--- | :--- |
| *(none yet)* | — | — |
