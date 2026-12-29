---
version: "1.0.0"
name: "Cinder Mobile"
namespace: "cinder"
description: "Mobile commerce system validating iOS prototype chrome and motion inspector."
systemRevision: 1
systemState: "complete"
accessibilityProfile: "WCAG 2.2 AA + APCA"
palettePhilosophy: "Carbon (IBM)"
colorHarmony: "Triadic"
primaryColorStandard: "OKLCH"
seedColor: "#2b3072"
seedOklch: [0.3452, 0.1122, 275.57]
themes: ["light", "dark"]
optionalLayers: {"elevationAndShadows": true, "motionAndAnimation": true}
---

# Cinder Mobile — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

Mobile commerce system validating iOS prototype chrome and motion inspector.

| Property | Value |
| :--- | :--- |
| System Name | Cinder Mobile |
| Token Namespace | `cinder` |
| Version / Revision | `1.0.0` / Revision `1` (`complete`) |
| Accessibility Profile | `WCAG 2.2 AA + APCA` |
| Palette Philosophy | `Carbon (IBM)` |
| Color Harmony | `Triadic` |
| Primary Color Standard | `OKLCH` |
| Seed Color | `#2b3072` (`oklch(0.3452 0.1122 275.57)`) |
| Themes | `light, dark` |

## 2. Color Palette

### Semantic Tokens

| Token | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| `--cinder-color-bg-canvas-default` | `#ffffff` | `#08090c` | Default page canvas background |
| `--cinder-color-bg-surface-default` | `#f1f2f4` | `#1b1d22` | Default elevated surface |
| `--cinder-color-bg-surface-elevated` | `#d9dadf` | `#313239` | Elevated interactive surface step |
| `--cinder-color-text-primary-default` | `#08090c` | `#ffffff` | Primary high-contrast text |
| `--cinder-color-text-muted-default` | `#1b1d22` | `#f1f2f4` | Secondary/muted readable text |
| `--cinder-color-text-on-action-default` | `#ffffff` | `#08090c` | Foreground text on solid action fills |
| `--cinder-color-action-primary-default` | `#3b4384` | `#d0d9ff` | Primary interactive fill |
| `--cinder-color-action-primary-hover` | `#262b65` | `#eef1ff` | Primary interactive hover fill |
| `--cinder-color-action-primary-active` | `#141544` | `#afbaf1` | Primary interactive active fill |
| `--cinder-color-action-success-default` | `#125a1c` | `#c3e6c3` | Success interactive fill |
| `--cinder-color-action-success-hover` | `#003f0b` | `#e6f8e5` | Success interactive hover fill |
| `--cinder-color-action-success-active` | `#002504` | `#9ccd9c` | Success interactive active fill |
| `--cinder-color-action-danger-default` | `#88191d` | `#ffcdc8` | Destructive action fill |
| `--cinder-color-action-danger-hover` | `#65000b` | `#ffedeb` | Destructive interactive hover fill |
| `--cinder-color-action-danger-active` | `#3e0004` | `#fba39b` | Destructive interactive active fill |
| `--cinder-color-feedback-success-default` | `#125a1c` | `#c3e6c3` | Success semantic feedback color |
| `--cinder-color-feedback-warning-default` | `#654200` | `#f4d5ac` | Warning semantic feedback color |
| `--cinder-color-feedback-danger-default` | `#88191d` | `#ffcdc8` | Error/danger semantic feedback color |
| `--cinder-color-feedback-info-default` | `#004c86` | `#c0deff` | Informational semantic feedback color |
| `--cinder-color-border-subtle-default` | `#9c9ea6` | `#484a52` | Subtle container border |
| `--cinder-color-border-focus-default` | `#262b65` | `#afbaf1` | Keyboard focus ring color |
| `--cinder-color-disabled-bg-default` | `#d9dadf` | `#1b1d22` | Solid disabled background (opacity 1) |
| `--cinder-color-disabled-fg-default` | `#484a52` | `#9c9ea6` | Solid disabled foreground (opacity 1) |

### Primitive Scales

| Token | HEX | OKLCH | Notes |
| :--- | :--- | :--- | :--- |
| `--cinder-color-primary-10` | `#eef1ff` | `oklch(0.9600 0.0190 275.57)` | Primary Carbon-inspired scale step 10 |
| `--cinder-color-primary-20` | `#d0d9ff` | `oklch(0.8900 0.0536 275.57)` | Primary Carbon-inspired scale step 20 |
| `--cinder-color-primary-30` | `#afbaf1` | `oklch(0.8000 0.0794 275.57)` | Primary Carbon-inspired scale step 30 |
| `--cinder-color-primary-40` | `#8d99db` | `oklch(0.7000 0.0978 275.57)` | Primary Carbon-inspired scale step 40 |
| `--cinder-color-primary-50` | `#6e7ac1` | `oklch(0.6000 0.1086 275.57)` | Primary Carbon-inspired scale step 50 |
| `--cinder-color-primary-60` | `#525ca2` | `oklch(0.5000 0.1122 275.57)` | Primary Carbon-inspired scale step 60 |
| `--cinder-color-primary-70` | `#3b4384` | `oklch(0.4100 0.1093 275.57)` | Primary Carbon-inspired scale step 70 |
| `--cinder-color-primary-80` | `#262b65` | `oklch(0.3200 0.1005 275.57)` | Primary Carbon-inspired scale step 80 |
| `--cinder-color-primary-90` | `#141544` | `oklch(0.2300 0.0858 275.57)` | Primary Carbon-inspired scale step 90 |
| `--cinder-color-primary-100` | `#050423` | `oklch(0.1400 0.0644 275.57)` | Primary Carbon-inspired scale step 100 |
| `--cinder-color-secondary-10` | `#ffede9` | `oklch(0.9600 0.0202 35.57)` | Secondary Carbon-inspired scale step 10 |
| `--cinder-color-secondary-20` | `#fdcfc2` | `oklch(0.8900 0.0555 35.57)` | Secondary Carbon-inspired scale step 20 |
| `--cinder-color-secondary-30` | `#ecac9b` | `oklch(0.8000 0.0794 35.57)` | Secondary Carbon-inspired scale step 30 |
| `--cinder-color-secondary-40` | `#d48874` | `oklch(0.7000 0.0978 35.57)` | Secondary Carbon-inspired scale step 40 |
| `--cinder-color-secondary-50` | `#b76752` | `oklch(0.6000 0.1086 35.57)` | Secondary Carbon-inspired scale step 50 |
| `--cinder-color-secondary-60` | `#984834` | `oklch(0.5000 0.1122 35.57)` | Secondary Carbon-inspired scale step 60 |
| `--cinder-color-secondary-70` | `#7a2f1c` | `oklch(0.4100 0.1093 35.57)` | Secondary Carbon-inspired scale step 70 |
| `--cinder-color-secondary-80` | `#5b1907` | `oklch(0.3200 0.1005 35.57)` | Secondary Carbon-inspired scale step 80 |
| `--cinder-color-secondary-90` | `#3a0800` | `oklch(0.2300 0.0796 35.57)` | Secondary Carbon-inspired scale step 90 |
| `--cinder-color-secondary-100` | `#190200` | `oklch(0.1400 0.0485 35.57)` | Secondary Carbon-inspired scale step 100 |
| `--cinder-color-accent-10` | `#e3f8ea` | `oklch(0.9600 0.0291 155.57)` | Accent Carbon-inspired scale step 10 |
| `--cinder-color-accent-20` | `#bee6cb` | `oklch(0.8900 0.0555 155.57)` | Accent Carbon-inspired scale step 20 |
| `--cinder-color-accent-30` | `#94cda8` | `oklch(0.8000 0.0794 155.57)` | Accent Carbon-inspired scale step 30 |
| `--cinder-color-accent-40` | `#69b184` | `oklch(0.7000 0.0978 155.57)` | Accent Carbon-inspired scale step 40 |
| `--cinder-color-accent-50` | `#429364` | `oklch(0.6000 0.1086 155.57)` | Accent Carbon-inspired scale step 50 |
| `--cinder-color-accent-60` | `#197647` | `oklch(0.5000 0.1122 155.57)` | Accent Carbon-inspired scale step 60 |
| `--cinder-color-accent-70` | `#005a32` | `oklch(0.4100 0.1003 155.57)` | Accent Carbon-inspired scale step 70 |
| `--cinder-color-accent-80` | `#003e21` | `oklch(0.3200 0.0782 155.57)` | Accent Carbon-inspired scale step 80 |
| `--cinder-color-accent-90` | `#002411` | `oklch(0.2300 0.0562 155.57)` | Accent Carbon-inspired scale step 90 |
| `--cinder-color-accent-100` | `#000d04` | `oklch(0.1400 0.0342 155.57)` | Accent Carbon-inspired scale step 100 |
| `--cinder-color-neutral-10` | `#f1f2f4` | `oklch(0.9600 0.0035 275.57)` | Neutral Carbon-inspired scale step 10 |
| `--cinder-color-neutral-20` | `#d9dadf` | `oklch(0.8900 0.0067 275.57)` | Neutral Carbon-inspired scale step 20 |
| `--cinder-color-neutral-30` | `#bcbdc4` | `oklch(0.8000 0.0096 275.57)` | Neutral Carbon-inspired scale step 30 |
| `--cinder-color-neutral-40` | `#9c9ea6` | `oklch(0.7000 0.0118 275.57)` | Neutral Carbon-inspired scale step 40 |
| `--cinder-color-neutral-50` | `#7e8088` | `oklch(0.6000 0.0131 275.57)` | Neutral Carbon-inspired scale step 50 |
| `--cinder-color-neutral-60` | `#61636b` | `oklch(0.5000 0.0135 275.57)` | Neutral Carbon-inspired scale step 60 |
| `--cinder-color-neutral-70` | `#484a52` | `oklch(0.4100 0.0131 275.57)` | Neutral Carbon-inspired scale step 70 |
| `--cinder-color-neutral-80` | `#313239` | `oklch(0.3200 0.0121 275.57)` | Neutral Carbon-inspired scale step 80 |
| `--cinder-color-neutral-90` | `#1b1d22` | `oklch(0.2300 0.0103 275.57)` | Neutral Carbon-inspired scale step 90 |
| `--cinder-color-neutral-100` | `#08090c` | `oklch(0.1400 0.0078 275.57)` | Neutral Carbon-inspired scale step 100 |
| `--cinder-color-neutral-white` | `#ffffff` | `oklch(1.0000 0.0000 0.00)` | Carbon-inspired pure white |
| `--cinder-color-neutral-black` | `#000000` | `oklch(0.0000 0.0000 0.00)` | Carbon-inspired pure black |
| `--cinder-color-success-10` | `#e6f8e5` | `oklch(0.9600 0.0311 145.00)` | Success Carbon-inspired scale step 10 |
| `--cinder-color-success-20` | `#c3e6c3` | `oklch(0.8900 0.0594 145.00)` | Success Carbon-inspired scale step 20 |
| `--cinder-color-success-30` | `#9ccd9c` | `oklch(0.8000 0.0850 145.00)` | Success Carbon-inspired scale step 30 |
| `--cinder-color-success-40` | `#74b075` | `oklch(0.7000 0.1046 145.00)` | Success Carbon-inspired scale step 40 |
| `--cinder-color-success-50` | `#509253` | `oklch(0.6000 0.1161 145.00)` | Success Carbon-inspired scale step 50 |
| `--cinder-color-success-60` | `#2f7434` | `oklch(0.5000 0.1200 145.00)` | Success Carbon-inspired scale step 60 |
| `--cinder-color-success-70` | `#125a1c` | `oklch(0.4100 0.1169 145.00)` | Success Carbon-inspired scale step 70 |
| `--cinder-color-success-80` | `#003f0b` | `oklch(0.3200 0.1006 145.00)` | Success Carbon-inspired scale step 80 |
| `--cinder-color-success-90` | `#002504` | `oklch(0.2300 0.0723 145.00)` | Success Carbon-inspired scale step 90 |
| `--cinder-color-success-100` | `#000d01` | `oklch(0.1400 0.0440 145.00)` | Success Carbon-inspired scale step 100 |
| `--cinder-color-warning-10` | `#ffefdb` | `oklch(0.9600 0.0322 75.00)` | Warning Carbon-inspired scale step 10 |
| `--cinder-color-warning-20` | `#f4d5ac` | `oklch(0.8900 0.0643 75.00)` | Warning Carbon-inspired scale step 20 |
| `--cinder-color-warning-30` | `#e1b679` | `oklch(0.8000 0.0920 75.00)` | Warning Carbon-inspired scale step 30 |
| `--cinder-color-warning-40` | `#c79446` | `oklch(0.7000 0.1133 75.00)` | Warning Carbon-inspired scale step 40 |
| `--cinder-color-warning-50` | `#ab7303` | `oklch(0.6000 0.1258 75.00)` | Warning Carbon-inspired scale step 50 |
| `--cinder-color-warning-60` | `#865900` | `oklch(0.5000 0.1055 75.00)` | Warning Carbon-inspired scale step 60 |
| `--cinder-color-warning-70` | `#654200` | `oklch(0.4100 0.0865 75.00)` | Warning Carbon-inspired scale step 70 |
| `--cinder-color-warning-80` | `#472d00` | `oklch(0.3200 0.0675 75.00)` | Warning Carbon-inspired scale step 80 |
| `--cinder-color-warning-90` | `#2a1900` | `oklch(0.2300 0.0485 75.00)` | Warning Carbon-inspired scale step 90 |
| `--cinder-color-warning-100` | `#100700` | `oklch(0.1400 0.0295 75.00)` | Warning Carbon-inspired scale step 100 |
| `--cinder-color-danger-10` | `#ffedeb` | `oklch(0.9600 0.0197 25.00)` | Danger Carbon-inspired scale step 10 |
| `--cinder-color-danger-20` | `#ffcdc8` | `oklch(0.8900 0.0576 25.00)` | Danger Carbon-inspired scale step 20 |
| `--cinder-color-danger-30` | `#fba39b` | `oklch(0.8000 0.1062 25.00)` | Danger Carbon-inspired scale step 30 |
| `--cinder-color-danger-40` | `#e47c75` | `oklch(0.7000 0.1307 25.00)` | Danger Carbon-inspired scale step 40 |
| `--cinder-color-danger-50` | `#c85752` | `oklch(0.6000 0.1452 25.00)` | Danger Carbon-inspired scale step 50 |
| `--cinder-color-danger-60` | `#a83634` | `oklch(0.5000 0.1500 25.00)` | Danger Carbon-inspired scale step 60 |
| `--cinder-color-danger-70` | `#88191d` | `oklch(0.4100 0.1461 25.00)` | Danger Carbon-inspired scale step 70 |
| `--cinder-color-danger-80` | `#65000b` | `oklch(0.3200 0.1297 25.00)` | Danger Carbon-inspired scale step 80 |
| `--cinder-color-danger-90` | `#3e0004` | `oklch(0.2300 0.0932 25.00)` | Danger Carbon-inspired scale step 90 |
| `--cinder-color-danger-100` | `#1b0001` | `oklch(0.1400 0.0568 25.00)` | Danger Carbon-inspired scale step 100 |
| `--cinder-color-info-10` | `#e8f3ff` | `oklch(0.9600 0.0197 250.00)` | Info Carbon-inspired scale step 10 |
| `--cinder-color-info-20` | `#c0deff` | `oklch(0.8900 0.0557 250.00)` | Info Carbon-inspired scale step 20 |
| `--cinder-color-info-30` | `#94c2f3` | `oklch(0.8000 0.0850 250.00)` | Info Carbon-inspired scale step 30 |
| `--cinder-color-info-40` | `#6aa3dd` | `oklch(0.7000 0.1046 250.00)` | Info Carbon-inspired scale step 40 |
| `--cinder-color-info-50` | `#4584c3` | `oklch(0.6000 0.1161 250.00)` | Info Carbon-inspired scale step 50 |
| `--cinder-color-info-60` | `#2266a4` | `oklch(0.5000 0.1200 250.00)` | Info Carbon-inspired scale step 60 |
| `--cinder-color-info-70` | `#004c86` | `oklch(0.4100 0.1161 250.00)` | Info Carbon-inspired scale step 70 |
| `--cinder-color-info-80` | `#00345f` | `oklch(0.3200 0.0906 250.00)` | Info Carbon-inspired scale step 80 |
| `--cinder-color-info-90` | `#001e3a` | `oklch(0.2300 0.0651 250.00)` | Info Carbon-inspired scale step 90 |
| `--cinder-color-info-100` | `#000919` | `oklch(0.1400 0.0396 250.00)` | Info Carbon-inspired scale step 100 |

### Contrast Verification

| Role Pair | Mode | Pair (HEX) | WCAG 2.2 | APCA Lc | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary Text on Canvas | `light` | `#08090c` on `#ffffff` | 19.91:1 | Lc 105.9 | Passed |
| Primary Text on Canvas | `dark` | `#ffffff` on `#08090c` | 19.91:1 | Lc -107.8 | Passed |
| Muted Text on Canvas | `light` | `#1b1d22` on `#ffffff` | 16.86:1 | Lc 103.8 | Passed |
| Muted Text on Canvas | `dark` | `#f1f2f4` on `#08090c` | 17.77:1 | Lc -99.2 | Passed |
| On-Action on Primary CTA | `light` | `#ffffff` on `#3b4384` | 9.04:1 | Lc -95.0 | Passed |
| On-Action on Primary CTA | `dark` | `#08090c` on `#d0d9ff` | 14.27:1 | Lc 84.4 | Passed |
| Focus Ring on Canvas | `light` | `#262b65` on `#ffffff` | 13.00:1 | Lc 99.0 | Passed |
| Focus Ring on Canvas | `dark` | `#afbaf1` on `#08090c` | 10.54:1 | Lc -66.5 | Passed |

## 3. Typography

### Semantic Styles

| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `--cinder-typography-body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `1.5` (`24px`) | `0px` | Default body typography role |

### Primitive Scale

| Token | Type | Value |
| :--- | :--- | :--- |
| `--cinder-typography-family-sans` | `fontFamily` | `Inter, system-ui, sans-serif` |
| `--cinder-typography-size-sm` | `dimension` | `14px` |
| `--cinder-typography-size-md` | `dimension` | `16px` |
| `--cinder-typography-size-lg` | `dimension` | `20px` |
| `--cinder-typography-weight-regular` | `fontWeight` | `400` |
| `--cinder-typography-weight-semibold` | `fontWeight` | `600` |
| `--cinder-typography-lineheight-base` | `number` | `1.5` |

## 4. Spacing, Layout & Z-Index

### Semantic Layout

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--cinder-spacing-layout-gutter` | `16px` | `--cinder-spacing-4` | Standard layout gutter |

### Primitive Spacing Scale

| Token | Value |
| :--- | :--- |
| `--cinder-spacing-1` | `4px` |
| `--cinder-spacing-2` | `8px` |
| `--cinder-spacing-3` | `12px` |
| `--cinder-spacing-4` | `16px` |
| `--cinder-spacing-5` | `24px` |
| `--cinder-spacing-6` | `32px` |
| `--cinder-spacing-8` | `48px` |

### Z-Index Layers

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--cinder-spacing-zindex-base` | `0` | Base z-index |
| `--cinder-spacing-zindex-modal` | `1000` | Modal z-index |

## 5. Shape, Radius & Stroke

### Semantic Shape

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--cinder-shape-control-radius-default` | `8px` | `--cinder-shape-radius-md` | Default control corner radius |

### Primitive Radius Scale

| Token | Value |
| :--- | :--- |
| `--cinder-shape-radius-sm` | `4px` |
| `--cinder-shape-radius-md` | `8px` |
| `--cinder-shape-radius-full` | `9999px` |

### Primitive Stroke Widths

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--cinder-shape-stroke-thin` | `1px` | Thin stroke width |
| `--cinder-shape-stroke-focus` | `2px` | Focus ring width |

## 6. Elevation & Shadows

### Semantic Elevation

| Token | CSS `box-shadow` | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--cinder-elevation-surface-raised` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | `--cinder-elevation-shadow-sm` | Raised surface elevation |

### Primitive Shadows

| Token | CSS `box-shadow` | Specs | Usage |
| :--- | :--- | :--- | :--- |
| `--cinder-elevation-shadow-sm` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | y: 2px, blur: 6px, alpha: 12% | Subtle elevation shadow |

## 7. Motion & Animation

### Semantic Transitions

| Token | Duration | Easing | Delay | Usage |
| :--- | :--- | :--- | :--- | :--- |
| `--cinder-motion-transition-interactive` | `150ms` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | `0ms` | Standard interactive transition |

### Primitive Durations

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--cinder-motion-duration-fast` | `150ms` | Fast micro-interaction duration |

### Primitive Easing & Scale

| Token | Type | Value | Usage |
| :--- | :--- | :--- | :--- |
| `--cinder-motion-easing-standard` | `cubicBezier` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | Standard easing curve |

## 8. Opacity & Interaction State

### Semantic Opacity

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--cinder-opacity-overlay-default` | `0.5` | `--cinder-opacity-backdrop-50` | Default overlay backdrop opacity |

### Primitive Opacity

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--cinder-opacity-backdrop-50` | `0.5` | Modal backdrop opacity |
| `--cinder-opacity-solid-100` | `1.0` | Full opacity for solid disabled controls |

> Disabled controls render at `opacity: 1.0` using dedicated solid disabled color tokens.

## 9. Sizing

### Semantic Control Heights

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--cinder-sizing-control-height-sm` | `32px` | `--cinder-sizing-control-sm` | Small interactive control height |
| `--cinder-sizing-control-height-md` | `40px` | `--cinder-sizing-control-md` | Medium interactive control height |
| `--cinder-sizing-control-height-lg` | `48px` | `--cinder-sizing-control-lg` | Large interactive control height |

### Primitive Sizing

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--cinder-sizing-target-min` | `24px` | WCAG 2.2 minimum interactive target size |
| `--cinder-sizing-control-sm` | `32px` | Small control height |
| `--cinder-sizing-control-md` | `40px` | Medium control height |
| `--cinder-sizing-control-lg` | `48px` | Large control height |

## 10. Components

| Component | Spec (Markdown) | Interactive Viewer (HTML) |
| :--- | :--- | :--- |
| `button` | [`button.md`](../components/button.md) | [`button.html`](../components/button.html) |
