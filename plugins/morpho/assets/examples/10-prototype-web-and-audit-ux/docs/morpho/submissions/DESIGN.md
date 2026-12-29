---
version: "1.0.0"
name: "Harbor Cloud"
namespace: "harbor"
description: "Web SaaS system combining responsive web prototype, read-only audit, and UX flow contract."
systemRevision: 1
systemState: "complete"
accessibilityProfile: "WCAG 2.2 AA + APCA"
palettePhilosophy: "Carbon (IBM)"
colorHarmony: "Triadic"
primaryColorStandard: "OKLCH"
seedColor: "#1d4ed8"
seedOklch: [0.4882, 0.2172, 264.38]
themes: ["light", "dark"]
optionalLayers: {"elevationAndShadows": true, "motionAndAnimation": true}
---

# Harbor Cloud — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

Web SaaS system combining responsive web prototype, read-only audit, and UX flow contract.

| Property | Value |
| :--- | :--- |
| System Name | Harbor Cloud |
| Token Namespace | `harbor` |
| Version / Revision | `1.0.0` / Revision `1` (`complete`) |
| Accessibility Profile | `WCAG 2.2 AA + APCA` |
| Palette Philosophy | `Carbon (IBM)` |
| Color Harmony | `Triadic` |
| Primary Color Standard | `OKLCH` |
| Seed Color | `#1d4ed8` (`oklch(0.4882 0.2172 264.38)`) |
| Themes | `light, dark` |

## 2. Color Palette

### Semantic Tokens

| Token | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| `--harbor-color-bg-canvas-default` | `#ffffff` | `#07090d` | Default page canvas background |
| `--harbor-color-bg-surface-default` | `#f0f2f4` | `#1a1d22` | Default elevated surface |
| `--harbor-color-bg-surface-elevated` | `#d8dbe0` | `#2f333a` | Elevated interactive surface step |
| `--harbor-color-text-primary-default` | `#07090d` | `#ffffff` | Primary high-contrast text |
| `--harbor-color-text-muted-default` | `#1a1d22` | `#f0f2f4` | Secondary/muted readable text |
| `--harbor-color-text-on-action-default` | `#ffffff` | `#07090d` | Foreground text on solid action fills |
| `--harbor-color-action-primary-default` | `#0b34ba` | `#c9dbff` | Primary interactive fill |
| `--harbor-color-action-primary-hover` | `#011793` | `#ebf2ff` | Primary interactive hover fill |
| `--harbor-color-action-primary-active` | `#010065` | `#9dbdff` | Primary interactive active fill |
| `--harbor-color-action-success-default` | `#005b14` | `#b6ebb7` | Success interactive fill |
| `--harbor-color-action-success-hover` | `#003f0b` | `#dffbdf` | Success interactive hover fill |
| `--harbor-color-action-success-active` | `#002504` | `#87d38a` | Success interactive active fill |
| `--harbor-color-action-danger-default` | `#8f0014` | `#ffcdc8` | Destructive action fill |
| `--harbor-color-action-danger-hover` | `#65000b` | `#ffedeb` | Destructive interactive hover fill |
| `--harbor-color-action-danger-active` | `#3e0004` | `#ffa098` | Destructive interactive active fill |
| `--harbor-color-feedback-success-default` | `#005b14` | `#b6ebb7` | Success semantic feedback color |
| `--harbor-color-feedback-warning-default` | `#654200` | `#fed398` | Warning semantic feedback color |
| `--harbor-color-feedback-danger-default` | `#8f0014` | `#ffcdc8` | Error/danger semantic feedback color |
| `--harbor-color-feedback-info-default` | `#004c86` | `#c0deff` | Informational semantic feedback color |
| `--harbor-color-border-subtle-default` | `#9a9ea7` | `#464a53` | Subtle container border |
| `--harbor-color-border-focus-default` | `#011793` | `#9dbdff` | Keyboard focus ring color |
| `--harbor-color-disabled-bg-default` | `#d8dbe0` | `#1a1d22` | Solid disabled background (opacity 1) |
| `--harbor-color-disabled-fg-default` | `#464a53` | `#9a9ea7` | Solid disabled foreground (opacity 1) |

### Primitive Scales

| Token | HEX | OKLCH | Notes |
| :--- | :--- | :--- | :--- |
| `--harbor-color-primary-10` | `#ebf2ff` | `oklch(0.9600 0.0188 264.38)` | Primary Carbon-inspired scale step 10 |
| `--harbor-color-primary-20` | `#c9dbff` | `oklch(0.8900 0.0532 264.38)` | Primary Carbon-inspired scale step 20 |
| `--harbor-color-primary-30` | `#9dbdff` | `oklch(0.8000 0.1002 264.38)` | Primary Carbon-inspired scale step 30 |
| `--harbor-color-primary-40` | `#6d9aff` | `oklch(0.7000 0.1564 264.38)` | Primary Carbon-inspired scale step 40 |
| `--harbor-color-primary-50` | `#3e74fb` | `oklch(0.6000 0.2102 264.38)` | Primary Carbon-inspired scale step 50 |
| `--harbor-color-primary-60` | `#2052dc` | `oklch(0.5000 0.2172 264.38)` | Primary Carbon-inspired scale step 60 |
| `--harbor-color-primary-70` | `#0b34ba` | `oklch(0.4100 0.2116 264.38)` | Primary Carbon-inspired scale step 70 |
| `--harbor-color-primary-80` | `#011793` | `oklch(0.3200 0.1946 264.38)` | Primary Carbon-inspired scale step 80 |
| `--harbor-color-primary-90` | `#010065` | `oklch(0.2300 0.1589 264.38)` | Primary Carbon-inspired scale step 90 |
| `--harbor-color-primary-100` | `#000030` | `oklch(0.1400 0.0967 264.38)` | Primary Carbon-inspired scale step 100 |
| `--harbor-color-secondary-10` | `#ffedeb` | `oklch(0.9600 0.0197 24.38)` | Secondary Carbon-inspired scale step 10 |
| `--harbor-color-secondary-20` | `#ffcdc8` | `oklch(0.8900 0.0576 24.38)` | Secondary Carbon-inspired scale step 20 |
| `--harbor-color-secondary-30` | `#ffa099` | `oklch(0.8000 0.1143 24.38)` | Secondary Carbon-inspired scale step 30 |
| `--harbor-color-secondary-40` | `#fe6461` | `oklch(0.7000 0.1892 24.38)` | Secondary Carbon-inspired scale step 40 |
| `--harbor-color-secondary-50` | `#e2333b` | `oklch(0.6000 0.2102 24.38)` | Secondary Carbon-inspired scale step 50 |
| `--harbor-color-secondary-60` | `#bb0020` | `oklch(0.5000 0.2024 24.38)` | Secondary Carbon-inspired scale step 60 |
| `--harbor-color-secondary-70` | `#8f0016` | `oklch(0.4100 0.1660 24.38)` | Secondary Carbon-inspired scale step 70 |
| `--harbor-color-secondary-80` | `#65000c` | `oklch(0.3200 0.1295 24.38)` | Secondary Carbon-inspired scale step 80 |
| `--harbor-color-secondary-90` | `#3e0005` | `oklch(0.2300 0.0931 24.38)` | Secondary Carbon-inspired scale step 90 |
| `--harbor-color-secondary-100` | `#1b0001` | `oklch(0.1400 0.0567 24.38)` | Secondary Carbon-inspired scale step 100 |
| `--harbor-color-accent-10` | `#dcfcdb` | `oklch(0.9600 0.0563 144.38)` | Accent Carbon-inspired scale step 10 |
| `--harbor-color-accent-20` | `#afeeae` | `oklch(0.8900 0.1075 144.38)` | Accent Carbon-inspired scale step 20 |
| `--harbor-color-accent-30` | `#7ad77c` | `oklch(0.8000 0.1538 144.38)` | Accent Carbon-inspired scale step 30 |
| `--harbor-color-accent-40` | `#3fbb49` | `oklch(0.7000 0.1892 144.38)` | Accent Carbon-inspired scale step 40 |
| `--harbor-color-accent-50` | `#009b23` | `oklch(0.6000 0.1923 144.38)` | Accent Carbon-inspired scale step 50 |
| `--harbor-color-accent-60` | `#007919` | `oklch(0.5000 0.1602 144.38)` | Accent Carbon-inspired scale step 60 |
| `--harbor-color-accent-70` | `#005b10` | `oklch(0.4100 0.1314 144.38)` | Accent Carbon-inspired scale step 70 |
| `--harbor-color-accent-80` | `#003f08` | `oklch(0.3200 0.1025 144.38)` | Accent Carbon-inspired scale step 80 |
| `--harbor-color-accent-90` | `#002503` | `oklch(0.2300 0.0737 144.38)` | Accent Carbon-inspired scale step 90 |
| `--harbor-color-accent-100` | `#000d01` | `oklch(0.1400 0.0449 144.38)` | Accent Carbon-inspired scale step 100 |
| `--harbor-color-neutral-10` | `#f0f2f4` | `oklch(0.9600 0.0039 264.38)` | Neutral Carbon-inspired scale step 10 |
| `--harbor-color-neutral-20` | `#d8dbe0` | `oklch(0.8900 0.0074 264.38)` | Neutral Carbon-inspired scale step 20 |
| `--harbor-color-neutral-30` | `#babec5` | `oklch(0.8000 0.0106 264.38)` | Neutral Carbon-inspired scale step 30 |
| `--harbor-color-neutral-40` | `#9a9ea7` | `oklch(0.7000 0.0131 264.38)` | Neutral Carbon-inspired scale step 40 |
| `--harbor-color-neutral-50` | `#7c8089` | `oklch(0.6000 0.0145 264.38)` | Neutral Carbon-inspired scale step 50 |
| `--harbor-color-neutral-60` | `#5f636c` | `oklch(0.5000 0.0150 264.38)` | Neutral Carbon-inspired scale step 60 |
| `--harbor-color-neutral-70` | `#464a53` | `oklch(0.4100 0.0146 264.38)` | Neutral Carbon-inspired scale step 70 |
| `--harbor-color-neutral-80` | `#2f333a` | `oklch(0.3200 0.0134 264.38)` | Neutral Carbon-inspired scale step 80 |
| `--harbor-color-neutral-90` | `#1a1d22` | `oklch(0.2300 0.0115 264.38)` | Neutral Carbon-inspired scale step 90 |
| `--harbor-color-neutral-100` | `#07090d` | `oklch(0.1400 0.0086 264.38)` | Neutral Carbon-inspired scale step 100 |
| `--harbor-color-neutral-white` | `#ffffff` | `oklch(1.0000 0.0000 0.00)` | Carbon-inspired pure white |
| `--harbor-color-neutral-black` | `#000000` | `oklch(0.0000 0.0000 0.00)` | Carbon-inspired pure black |
| `--harbor-color-success-10` | `#dffbdf` | `oklch(0.9600 0.0467 145.00)` | Success Carbon-inspired scale step 10 |
| `--harbor-color-success-20` | `#b6ebb7` | `oklch(0.8900 0.0891 145.00)` | Success Carbon-inspired scale step 20 |
| `--harbor-color-success-30` | `#87d38a` | `oklch(0.8000 0.1274 145.00)` | Success Carbon-inspired scale step 30 |
| `--harbor-color-success-40` | `#56b75d` | `oklch(0.7000 0.1568 145.00)` | Success Carbon-inspired scale step 40 |
| `--harbor-color-success-50` | `#219a34` | `oklch(0.6000 0.1742 145.00)` | Success Carbon-inspired scale step 50 |
| `--harbor-color-success-60` | `#00791e` | `oklch(0.5000 0.1573 145.00)` | Success Carbon-inspired scale step 60 |
| `--harbor-color-success-70` | `#005b14` | `oklch(0.4100 0.1290 145.00)` | Success Carbon-inspired scale step 70 |
| `--harbor-color-success-80` | `#003f0b` | `oklch(0.3200 0.1006 145.00)` | Success Carbon-inspired scale step 80 |
| `--harbor-color-success-90` | `#002504` | `oklch(0.2300 0.0723 145.00)` | Success Carbon-inspired scale step 90 |
| `--harbor-color-success-100` | `#000d01` | `oklch(0.1400 0.0440 145.00)` | Success Carbon-inspired scale step 100 |
| `--harbor-color-warning-10` | `#ffefdb` | `oklch(0.9600 0.0322 75.00)` | Warning Carbon-inspired scale step 10 |
| `--harbor-color-warning-20` | `#fed398` | `oklch(0.8900 0.0891 75.00)` | Warning Carbon-inspired scale step 20 |
| `--harbor-color-warning-30` | `#edb157` | `oklch(0.8000 0.1274 75.00)` | Warning Carbon-inspired scale step 30 |
| `--harbor-color-warning-40` | `#d38f00` | `oklch(0.7000 0.1477 75.00)` | Warning Carbon-inspired scale step 40 |
| `--harbor-color-warning-50` | `#ac7300` | `oklch(0.6000 0.1266 75.00)` | Warning Carbon-inspired scale step 50 |
| `--harbor-color-warning-60` | `#865900` | `oklch(0.5000 0.1055 75.00)` | Warning Carbon-inspired scale step 60 |
| `--harbor-color-warning-70` | `#654200` | `oklch(0.4100 0.0865 75.00)` | Warning Carbon-inspired scale step 70 |
| `--harbor-color-warning-80` | `#472d00` | `oklch(0.3200 0.0675 75.00)` | Warning Carbon-inspired scale step 80 |
| `--harbor-color-warning-90` | `#2a1900` | `oklch(0.2300 0.0485 75.00)` | Warning Carbon-inspired scale step 90 |
| `--harbor-color-warning-100` | `#100700` | `oklch(0.1400 0.0295 75.00)` | Warning Carbon-inspired scale step 100 |
| `--harbor-color-danger-10` | `#ffedeb` | `oklch(0.9600 0.0197 25.00)` | Danger Carbon-inspired scale step 10 |
| `--harbor-color-danger-20` | `#ffcdc8` | `oklch(0.8900 0.0576 25.00)` | Danger Carbon-inspired scale step 20 |
| `--harbor-color-danger-30` | `#ffa098` | `oklch(0.8000 0.1143 25.00)` | Danger Carbon-inspired scale step 30 |
| `--harbor-color-danger-40` | `#fc6762` | `oklch(0.7000 0.1830 25.00)` | Danger Carbon-inspired scale step 40 |
| `--harbor-color-danger-50` | `#e0393c` | `oklch(0.6000 0.2033 25.00)` | Danger Carbon-inspired scale step 50 |
| `--harbor-color-danger-60` | `#bc001d` | `oklch(0.5000 0.2027 25.00)` | Danger Carbon-inspired scale step 60 |
| `--harbor-color-danger-70` | `#8f0014` | `oklch(0.4100 0.1662 25.00)` | Danger Carbon-inspired scale step 70 |
| `--harbor-color-danger-80` | `#65000b` | `oklch(0.3200 0.1297 25.00)` | Danger Carbon-inspired scale step 80 |
| `--harbor-color-danger-90` | `#3e0004` | `oklch(0.2300 0.0932 25.00)` | Danger Carbon-inspired scale step 90 |
| `--harbor-color-danger-100` | `#1b0001` | `oklch(0.1400 0.0568 25.00)` | Danger Carbon-inspired scale step 100 |
| `--harbor-color-info-10` | `#e8f3ff` | `oklch(0.9600 0.0197 250.00)` | Info Carbon-inspired scale step 10 |
| `--harbor-color-info-20` | `#c0deff` | `oklch(0.8900 0.0557 250.00)` | Info Carbon-inspired scale step 20 |
| `--harbor-color-info-30` | `#89c3ff` | `oklch(0.8000 0.1049 250.00)` | Info Carbon-inspired scale step 30 |
| `--harbor-color-info-40` | `#45a3fb` | `oklch(0.7000 0.1568 250.00)` | Info Carbon-inspired scale step 40 |
| `--harbor-color-info-50` | `#0083e0` | `oklch(0.6000 0.1698 250.00)` | Info Carbon-inspired scale step 50 |
| `--harbor-color-info-60` | `#0065b0` | `oklch(0.5000 0.1415 250.00)` | Info Carbon-inspired scale step 60 |
| `--harbor-color-info-70` | `#004c86` | `oklch(0.4100 0.1161 250.00)` | Info Carbon-inspired scale step 70 |
| `--harbor-color-info-80` | `#00345f` | `oklch(0.3200 0.0906 250.00)` | Info Carbon-inspired scale step 80 |
| `--harbor-color-info-90` | `#001e3a` | `oklch(0.2300 0.0651 250.00)` | Info Carbon-inspired scale step 90 |
| `--harbor-color-info-100` | `#000919` | `oklch(0.1400 0.0396 250.00)` | Info Carbon-inspired scale step 100 |

### Contrast Verification

| Role Pair | Mode | Pair (HEX) | WCAG 2.2 | APCA Lc | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary Text on Canvas | `light` | `#07090d` on `#ffffff` | 19.93:1 | Lc 105.9 | Passed |
| Primary Text on Canvas | `dark` | `#ffffff` on `#07090d` | 19.93:1 | Lc -107.8 | Passed |
| Muted Text on Canvas | `light` | `#1a1d22` on `#ffffff` | 16.90:1 | Lc 103.8 | Passed |
| Muted Text on Canvas | `dark` | `#f0f2f4` on `#07090d` | 17.75:1 | Lc -99.1 | Passed |
| On-Action on Primary CTA | `light` | `#ffffff` on `#0b34ba` | 9.48:1 | Lc -95.1 | Passed |
| On-Action on Primary CTA | `dark` | `#07090d` on `#c9dbff` | 14.29:1 | Lc 84.4 | Passed |
| Focus Ring on Canvas | `light` | `#011793` on `#ffffff` | 13.59:1 | Lc 98.5 | Passed |
| Focus Ring on Canvas | `dark` | `#9dbdff` on `#07090d` | 10.59:1 | Lc -66.8 | Passed |

## 3. Typography

### Semantic Styles

| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `--harbor-typography-body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `1.5` (`24px`) | `0px` | Default body typography role |

### Primitive Scale

| Token | Type | Value |
| :--- | :--- | :--- |
| `--harbor-typography-family-sans` | `fontFamily` | `Inter, system-ui, sans-serif` |
| `--harbor-typography-size-sm` | `dimension` | `14px` |
| `--harbor-typography-size-md` | `dimension` | `16px` |
| `--harbor-typography-size-lg` | `dimension` | `20px` |
| `--harbor-typography-weight-regular` | `fontWeight` | `400` |
| `--harbor-typography-weight-semibold` | `fontWeight` | `600` |
| `--harbor-typography-lineheight-base` | `number` | `1.5` |

## 4. Spacing, Layout & Z-Index

### Semantic Layout

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--harbor-spacing-layout-gutter` | `16px` | `--harbor-spacing-4` | Standard layout gutter |

### Primitive Spacing Scale

| Token | Value |
| :--- | :--- |
| `--harbor-spacing-1` | `4px` |
| `--harbor-spacing-2` | `8px` |
| `--harbor-spacing-3` | `12px` |
| `--harbor-spacing-4` | `16px` |
| `--harbor-spacing-5` | `24px` |
| `--harbor-spacing-6` | `32px` |
| `--harbor-spacing-8` | `48px` |

### Z-Index Layers

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--harbor-spacing-zindex-base` | `0` | Base z-index |
| `--harbor-spacing-zindex-modal` | `1000` | Modal z-index |

## 5. Shape, Radius & Stroke

### Semantic Shape

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--harbor-shape-control-radius-default` | `8px` | `--harbor-shape-radius-md` | Default control corner radius |

### Primitive Radius Scale

| Token | Value |
| :--- | :--- |
| `--harbor-shape-radius-sm` | `4px` |
| `--harbor-shape-radius-md` | `8px` |
| `--harbor-shape-radius-full` | `9999px` |

### Primitive Stroke Widths

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--harbor-shape-stroke-thin` | `1px` | Thin stroke width |
| `--harbor-shape-stroke-focus` | `2px` | Focus ring width |

## 6. Elevation & Shadows

### Semantic Elevation

| Token | CSS `box-shadow` | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--harbor-elevation-surface-raised` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | `--harbor-elevation-shadow-sm` | Raised surface elevation |

### Primitive Shadows

| Token | CSS `box-shadow` | Specs | Usage |
| :--- | :--- | :--- | :--- |
| `--harbor-elevation-shadow-sm` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | y: 2px, blur: 6px, alpha: 12% | Subtle elevation shadow |

## 7. Motion & Animation

### Semantic Transitions

| Token | Duration | Easing | Delay | Usage |
| :--- | :--- | :--- | :--- | :--- |
| `--harbor-motion-transition-interactive` | `150ms` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | `0ms` | Standard interactive transition |

### Primitive Durations

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--harbor-motion-duration-fast` | `150ms` | Fast micro-interaction duration |

### Primitive Easing & Scale

| Token | Type | Value | Usage |
| :--- | :--- | :--- | :--- |
| `--harbor-motion-easing-standard` | `cubicBezier` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | Standard easing curve |

## 8. Opacity & Interaction State

### Semantic Opacity

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--harbor-opacity-overlay-default` | `0.5` | `--harbor-opacity-backdrop-50` | Default overlay backdrop opacity |

### Primitive Opacity

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--harbor-opacity-backdrop-50` | `0.5` | Modal backdrop opacity |
| `--harbor-opacity-solid-100` | `1.0` | Full opacity for solid disabled controls |

> Disabled controls render at `opacity: 1.0` using dedicated solid disabled color tokens.

## 9. Sizing

### Semantic Control Heights

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--harbor-sizing-control-height-sm` | `32px` | `--harbor-sizing-control-sm` | Small interactive control height |
| `--harbor-sizing-control-height-md` | `40px` | `--harbor-sizing-control-md` | Medium interactive control height |
| `--harbor-sizing-control-height-lg` | `48px` | `--harbor-sizing-control-lg` | Large interactive control height |

### Primitive Sizing

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--harbor-sizing-target-min` | `24px` | WCAG 2.2 minimum interactive target size |
| `--harbor-sizing-control-sm` | `32px` | Small control height |
| `--harbor-sizing-control-md` | `40px` | Medium control height |
| `--harbor-sizing-control-lg` | `48px` | Large control height |

## 10. Components

| Component | Spec (Markdown) | Interactive Viewer (HTML) |
| :--- | :--- | :--- |
| `button` | [`button.md`](../components/button.md) | [`button.html`](../components/button.html) |
