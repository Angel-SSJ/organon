---
version: "1.0.0"
name: "Northwind Ops"
namespace: "nw"
description: "Operational console design system showcasing interactive button specs."
systemRevision: 1
systemState: "complete"
accessibilityProfile: "WCAG 2.2 AA + APCA"
palettePhilosophy: "Carbon (IBM)"
colorHarmony: "Complementary"
primaryColorStandard: "OKLCH"
seedColor: "#1e3a8a"
seedOklch: [0.3791, 0.1378, 265.51]
themes: ["light", "dark"]
optionalLayers: {"elevationAndShadows": true, "motionAndAnimation": true}
---

# Northwind Ops — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

Operational console design system showcasing interactive button specs.

| Property | Value |
| :--- | :--- |
| System Name | Northwind Ops |
| Token Namespace | `nw` |
| Version / Revision | `1.0.0` / Revision `1` (`complete`) |
| Accessibility Profile | `WCAG 2.2 AA + APCA` |
| Palette Philosophy | `Carbon (IBM)` |
| Color Harmony | `Complementary` |
| Primary Color Standard | `OKLCH` |
| Seed Color | `#1e3a8a` (`oklch(0.3791 0.1378 265.51)`) |
| Themes | `light, dark` |

## 2. Color Palette

### Semantic Tokens

| Token | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| `--nw-color-bg-canvas-default` | `#ffffff` | `#08090d` | Default page canvas background |
| `--nw-color-bg-surface-default` | `#f0f2f4` | `#1a1d22` | Default elevated surface |
| `--nw-color-bg-surface-elevated` | `#d8dbe0` | `#30333a` | Elevated interactive surface step |
| `--nw-color-text-primary-default` | `#08090d` | `#ffffff` | Primary high-contrast text |
| `--nw-color-text-muted-default` | `#1a1d22` | `#f0f2f4` | Secondary/muted readable text |
| `--nw-color-text-on-action-default` | `#ffffff` | `#08090d` | Foreground text on solid action fills |
| `--nw-color-action-primary-default` | `#274492` | `#cadbff` | Primary interactive fill |
| `--nw-color-action-primary-hover` | `#142b70` | `#ecf2ff` | Primary interactive hover fill |
| `--nw-color-action-primary-active` | `#05154d` | `#a0bdfd` | Primary interactive active fill |
| `--nw-color-action-success-default` | `#005b14` | `#bfe7bf` | Success interactive fill |
| `--nw-color-action-success-hover` | `#003f0b` | `#e4f9e3` | Success interactive hover fill |
| `--nw-color-action-success-active` | `#002504` | `#96cf97` | Success interactive active fill |
| `--nw-color-action-danger-default` | `#88191d` | `#ffcdc8` | Destructive action fill |
| `--nw-color-action-danger-hover` | `#65000b` | `#ffedeb` | Destructive interactive hover fill |
| `--nw-color-action-danger-active` | `#3e0004` | `#fba39b` | Destructive interactive active fill |
| `--nw-color-feedback-success-default` | `#005b14` | `#bfe7bf` | Success semantic feedback color |
| `--nw-color-feedback-warning-default` | `#654200` | `#f6d5a9` | Warning semantic feedback color |
| `--nw-color-feedback-danger-default` | `#88191d` | `#ffcdc8` | Error/danger semantic feedback color |
| `--nw-color-feedback-info-default` | `#004c86` | `#c0deff` | Informational semantic feedback color |
| `--nw-color-border-subtle-default` | `#9a9ea7` | `#474a53` | Subtle container border |
| `--nw-color-border-focus-default` | `#142b70` | `#a0bdfd` | Keyboard focus ring color |
| `--nw-color-disabled-bg-default` | `#d8dbe0` | `#1a1d22` | Solid disabled background (opacity 1) |
| `--nw-color-disabled-fg-default` | `#474a53` | `#9a9ea7` | Solid disabled foreground (opacity 1) |

### Primitive Scales

| Token | HEX | OKLCH | Notes |
| :--- | :--- | :--- | :--- |
| `--nw-color-primary-10` | `#ecf2ff` | `oklch(0.9600 0.0188 265.51)` | Primary Carbon-inspired scale step 10 |
| `--nw-color-primary-20` | `#cadbff` | `oklch(0.8900 0.0531 265.51)` | Primary Carbon-inspired scale step 20 |
| `--nw-color-primary-30` | `#a0bdfd` | `oklch(0.8000 0.0976 265.51)` | Primary Carbon-inspired scale step 30 |
| `--nw-color-primary-40` | `#7a9ce9` | `oklch(0.7000 0.1201 265.51)` | Primary Carbon-inspired scale step 40 |
| `--nw-color-primary-50` | `#597cd0` | `oklch(0.6000 0.1334 265.51)` | Primary Carbon-inspired scale step 50 |
| `--nw-color-primary-60` | `#3d5eb1` | `oklch(0.5000 0.1378 265.51)` | Primary Carbon-inspired scale step 60 |
| `--nw-color-primary-70` | `#274492` | `oklch(0.4100 0.1342 265.51)` | Primary Carbon-inspired scale step 70 |
| `--nw-color-primary-80` | `#142b70` | `oklch(0.3200 0.1234 265.51)` | Primary Carbon-inspired scale step 80 |
| `--nw-color-primary-90` | `#05154d` | `oklch(0.2300 0.1053 265.51)` | Primary Carbon-inspired scale step 90 |
| `--nw-color-primary-100` | `#010329` | `oklch(0.1400 0.0791 265.51)` | Primary Carbon-inspired scale step 100 |
| `--nw-color-secondary-10` | `#fbf1db` | `oklch(0.9600 0.0304 85.51)` | Secondary Carbon-inspired scale step 10 |
| `--nw-color-secondary-20` | `#ecd9b0` | `oklch(0.8900 0.0579 85.51)` | Secondary Carbon-inspired scale step 20 |
| `--nw-color-secondary-30` | `#d6ba7f` | `oklch(0.8000 0.0829 85.51)` | Secondary Carbon-inspired scale step 30 |
| `--nw-color-secondary-40` | `#bb9a4f` | `oklch(0.7000 0.1020 85.51)` | Secondary Carbon-inspired scale step 40 |
| `--nw-color-secondary-50` | `#9f7a1d` | `oklch(0.6000 0.1133 85.51)` | Secondary Carbon-inspired scale step 50 |
| `--nw-color-secondary-60` | `#7d5e00` | `oklch(0.5000 0.1024 85.51)` | Secondary Carbon-inspired scale step 60 |
| `--nw-color-secondary-70` | `#5f4600` | `oklch(0.4100 0.0840 85.51)` | Secondary Carbon-inspired scale step 70 |
| `--nw-color-secondary-80` | `#423000` | `oklch(0.3200 0.0655 85.51)` | Secondary Carbon-inspired scale step 80 |
| `--nw-color-secondary-90` | `#271b00` | `oklch(0.2300 0.0471 85.51)` | Secondary Carbon-inspired scale step 90 |
| `--nw-color-secondary-100` | `#0e0800` | `oklch(0.1400 0.0287 85.51)` | Secondary Carbon-inspired scale step 100 |
| `--nw-color-accent-10` | `#fef1d5` | `oklch(0.9600 0.0393 85.51)` | Accent Carbon-inspired scale step 10 |
| `--nw-color-accent-20` | `#f1d8a2` | `oklch(0.8900 0.0750 85.51)` | Accent Carbon-inspired scale step 20 |
| `--nw-color-accent-30` | `#ddb969` | `oklch(0.8000 0.1073 85.51)` | Accent Carbon-inspired scale step 30 |
| `--nw-color-accent-40` | `#c39726` | `oklch(0.7000 0.1321 85.51)` | Accent Carbon-inspired scale step 40 |
| `--nw-color-accent-50` | `#a17900` | `oklch(0.6000 0.1229 85.51)` | Accent Carbon-inspired scale step 50 |
| `--nw-color-accent-60` | `#7d5e00` | `oklch(0.5000 0.1024 85.51)` | Accent Carbon-inspired scale step 60 |
| `--nw-color-accent-70` | `#5f4600` | `oklch(0.4100 0.0840 85.51)` | Accent Carbon-inspired scale step 70 |
| `--nw-color-accent-80` | `#423000` | `oklch(0.3200 0.0655 85.51)` | Accent Carbon-inspired scale step 80 |
| `--nw-color-accent-90` | `#271b00` | `oklch(0.2300 0.0471 85.51)` | Accent Carbon-inspired scale step 90 |
| `--nw-color-accent-100` | `#0e0800` | `oklch(0.1400 0.0287 85.51)` | Accent Carbon-inspired scale step 100 |
| `--nw-color-neutral-10` | `#f0f2f4` | `oklch(0.9600 0.0039 265.51)` | Neutral Carbon-inspired scale step 10 |
| `--nw-color-neutral-20` | `#d8dbe0` | `oklch(0.8900 0.0074 265.51)` | Neutral Carbon-inspired scale step 20 |
| `--nw-color-neutral-30` | `#babec5` | `oklch(0.8000 0.0106 265.51)` | Neutral Carbon-inspired scale step 30 |
| `--nw-color-neutral-40` | `#9a9ea7` | `oklch(0.7000 0.0131 265.51)` | Neutral Carbon-inspired scale step 40 |
| `--nw-color-neutral-50` | `#7c8089` | `oklch(0.6000 0.0145 265.51)` | Neutral Carbon-inspired scale step 50 |
| `--nw-color-neutral-60` | `#5f636c` | `oklch(0.5000 0.0150 265.51)` | Neutral Carbon-inspired scale step 60 |
| `--nw-color-neutral-70` | `#474a53` | `oklch(0.4100 0.0146 265.51)` | Neutral Carbon-inspired scale step 70 |
| `--nw-color-neutral-80` | `#30333a` | `oklch(0.3200 0.0134 265.51)` | Neutral Carbon-inspired scale step 80 |
| `--nw-color-neutral-90` | `#1a1d22` | `oklch(0.2300 0.0115 265.51)` | Neutral Carbon-inspired scale step 90 |
| `--nw-color-neutral-100` | `#08090d` | `oklch(0.1400 0.0086 265.51)` | Neutral Carbon-inspired scale step 100 |
| `--nw-color-neutral-white` | `#ffffff` | `oklch(1.0000 0.0000 0.00)` | Carbon-inspired pure white |
| `--nw-color-neutral-black` | `#000000` | `oklch(0.0000 0.0000 0.00)` | Carbon-inspired pure black |
| `--nw-color-success-10` | `#e4f9e3` | `oklch(0.9600 0.0357 145.00)` | Success Carbon-inspired scale step 10 |
| `--nw-color-success-20` | `#bfe7bf` | `oklch(0.8900 0.0682 145.00)` | Success Carbon-inspired scale step 20 |
| `--nw-color-success-30` | `#96cf97` | `oklch(0.8000 0.0976 145.00)` | Success Carbon-inspired scale step 30 |
| `--nw-color-success-40` | `#6cb26f` | `oklch(0.7000 0.1201 145.00)` | Success Carbon-inspired scale step 40 |
| `--nw-color-success-50` | `#45944b` | `oklch(0.6000 0.1334 145.00)` | Success Carbon-inspired scale step 50 |
| `--nw-color-success-60` | `#20772b` | `oklch(0.5000 0.1378 145.00)` | Success Carbon-inspired scale step 60 |
| `--nw-color-success-70` | `#005b14` | `oklch(0.4100 0.1290 145.00)` | Success Carbon-inspired scale step 70 |
| `--nw-color-success-80` | `#003f0b` | `oklch(0.3200 0.1006 145.00)` | Success Carbon-inspired scale step 80 |
| `--nw-color-success-90` | `#002504` | `oklch(0.2300 0.0723 145.00)` | Success Carbon-inspired scale step 90 |
| `--nw-color-success-100` | `#000d01` | `oklch(0.1400 0.0440 145.00)` | Success Carbon-inspired scale step 100 |
| `--nw-color-warning-10` | `#ffefdb` | `oklch(0.9600 0.0322 75.00)` | Warning Carbon-inspired scale step 10 |
| `--nw-color-warning-20` | `#f6d5a9` | `oklch(0.8900 0.0682 75.00)` | Warning Carbon-inspired scale step 20 |
| `--nw-color-warning-30` | `#e3b575` | `oklch(0.8000 0.0976 75.00)` | Warning Carbon-inspired scale step 30 |
| `--nw-color-warning-40` | `#ca933e` | `oklch(0.7000 0.1201 75.00)` | Warning Carbon-inspired scale step 40 |
| `--nw-color-warning-50` | `#ac7300` | `oklch(0.6000 0.1266 75.00)` | Warning Carbon-inspired scale step 50 |
| `--nw-color-warning-60` | `#865900` | `oklch(0.5000 0.1055 75.00)` | Warning Carbon-inspired scale step 60 |
| `--nw-color-warning-70` | `#654200` | `oklch(0.4100 0.0865 75.00)` | Warning Carbon-inspired scale step 70 |
| `--nw-color-warning-80` | `#472d00` | `oklch(0.3200 0.0675 75.00)` | Warning Carbon-inspired scale step 80 |
| `--nw-color-warning-90` | `#2a1900` | `oklch(0.2300 0.0485 75.00)` | Warning Carbon-inspired scale step 90 |
| `--nw-color-warning-100` | `#100700` | `oklch(0.1400 0.0295 75.00)` | Warning Carbon-inspired scale step 100 |
| `--nw-color-danger-10` | `#ffedeb` | `oklch(0.9600 0.0197 25.00)` | Danger Carbon-inspired scale step 10 |
| `--nw-color-danger-20` | `#ffcdc8` | `oklch(0.8900 0.0576 25.00)` | Danger Carbon-inspired scale step 20 |
| `--nw-color-danger-30` | `#fba39b` | `oklch(0.8000 0.1062 25.00)` | Danger Carbon-inspired scale step 30 |
| `--nw-color-danger-40` | `#e47c75` | `oklch(0.7000 0.1307 25.00)` | Danger Carbon-inspired scale step 40 |
| `--nw-color-danger-50` | `#c85752` | `oklch(0.6000 0.1452 25.00)` | Danger Carbon-inspired scale step 50 |
| `--nw-color-danger-60` | `#a83634` | `oklch(0.5000 0.1500 25.00)` | Danger Carbon-inspired scale step 60 |
| `--nw-color-danger-70` | `#88191d` | `oklch(0.4100 0.1461 25.00)` | Danger Carbon-inspired scale step 70 |
| `--nw-color-danger-80` | `#65000b` | `oklch(0.3200 0.1297 25.00)` | Danger Carbon-inspired scale step 80 |
| `--nw-color-danger-90` | `#3e0004` | `oklch(0.2300 0.0932 25.00)` | Danger Carbon-inspired scale step 90 |
| `--nw-color-danger-100` | `#1b0001` | `oklch(0.1400 0.0568 25.00)` | Danger Carbon-inspired scale step 100 |
| `--nw-color-info-10` | `#e8f3ff` | `oklch(0.9600 0.0197 250.00)` | Info Carbon-inspired scale step 10 |
| `--nw-color-info-20` | `#c0deff` | `oklch(0.8900 0.0557 250.00)` | Info Carbon-inspired scale step 20 |
| `--nw-color-info-30` | `#8dc3fb` | `oklch(0.8000 0.0976 250.00)` | Info Carbon-inspired scale step 30 |
| `--nw-color-info-40` | `#61a3e6` | `oklch(0.7000 0.1201 250.00)` | Info Carbon-inspired scale step 40 |
| `--nw-color-info-50` | `#3884cc` | `oklch(0.6000 0.1334 250.00)` | Info Carbon-inspired scale step 50 |
| `--nw-color-info-60` | `#0965ae` | `oklch(0.5000 0.1378 250.00)` | Info Carbon-inspired scale step 60 |
| `--nw-color-info-70` | `#004c86` | `oklch(0.4100 0.1161 250.00)` | Info Carbon-inspired scale step 70 |
| `--nw-color-info-80` | `#00345f` | `oklch(0.3200 0.0906 250.00)` | Info Carbon-inspired scale step 80 |
| `--nw-color-info-90` | `#001e3a` | `oklch(0.2300 0.0651 250.00)` | Info Carbon-inspired scale step 90 |
| `--nw-color-info-100` | `#000919` | `oklch(0.1400 0.0396 250.00)` | Info Carbon-inspired scale step 100 |

### Contrast Verification

| Role Pair | Mode | Pair (HEX) | WCAG 2.2 | APCA Lc | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary Text on Canvas | `light` | `#08090d` on `#ffffff` | 19.90:1 | Lc 105.9 | Passed |
| Primary Text on Canvas | `dark` | `#ffffff` on `#08090d` | 19.90:1 | Lc -107.8 | Passed |
| Muted Text on Canvas | `light` | `#1a1d22` on `#ffffff` | 16.90:1 | Lc 103.8 | Passed |
| Muted Text on Canvas | `dark` | `#f0f2f4` on `#08090d` | 17.73:1 | Lc -99.0 | Passed |
| On-Action on Primary CTA | `light` | `#ffffff` on `#274492` | 9.02:1 | Lc -94.8 | Passed |
| On-Action on Primary CTA | `dark` | `#08090d` on `#cadbff` | 14.30:1 | Lc 84.5 | Passed |
| Focus Ring on Canvas | `light` | `#142b70` on `#ffffff` | 13.05:1 | Lc 98.8 | Passed |
| Focus Ring on Canvas | `dark` | `#a0bdfd` on `#08090d` | 10.61:1 | Lc -66.9 | Passed |

## 3. Typography

### Semantic Styles

| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `--nw-typography-body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `1.5` (`24px`) | `0px` | Default body typography role |

### Primitive Scale

| Token | Type | Value |
| :--- | :--- | :--- |
| `--nw-typography-family-sans` | `fontFamily` | `Inter, system-ui, sans-serif` |
| `--nw-typography-size-sm` | `dimension` | `14px` |
| `--nw-typography-size-md` | `dimension` | `16px` |
| `--nw-typography-size-lg` | `dimension` | `20px` |
| `--nw-typography-weight-regular` | `fontWeight` | `400` |
| `--nw-typography-weight-semibold` | `fontWeight` | `600` |
| `--nw-typography-lineheight-base` | `number` | `1.5` |

## 4. Spacing, Layout & Z-Index

### Semantic Layout

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--nw-spacing-layout-gutter` | `16px` | `--nw-spacing-4` | Standard layout gutter |

### Primitive Spacing Scale

| Token | Value |
| :--- | :--- |
| `--nw-spacing-1` | `4px` |
| `--nw-spacing-2` | `8px` |
| `--nw-spacing-3` | `12px` |
| `--nw-spacing-4` | `16px` |
| `--nw-spacing-5` | `24px` |
| `--nw-spacing-6` | `32px` |
| `--nw-spacing-8` | `48px` |

### Z-Index Layers

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--nw-spacing-zindex-base` | `0` | Base z-index |
| `--nw-spacing-zindex-modal` | `1000` | Modal z-index |

## 5. Shape, Radius & Stroke

### Semantic Shape

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--nw-shape-control-radius-default` | `8px` | `--nw-shape-radius-md` | Default control corner radius |

### Primitive Radius Scale

| Token | Value |
| :--- | :--- |
| `--nw-shape-radius-sm` | `4px` |
| `--nw-shape-radius-md` | `8px` |
| `--nw-shape-radius-full` | `9999px` |

### Primitive Stroke Widths

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--nw-shape-stroke-thin` | `1px` | Thin stroke width |
| `--nw-shape-stroke-focus` | `2px` | Focus ring width |

## 6. Elevation & Shadows

### Semantic Elevation

| Token | CSS `box-shadow` | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--nw-elevation-surface-raised` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | `--nw-elevation-shadow-sm` | Raised surface elevation |

### Primitive Shadows

| Token | CSS `box-shadow` | Specs | Usage |
| :--- | :--- | :--- | :--- |
| `--nw-elevation-shadow-sm` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | y: 2px, blur: 6px, alpha: 12% | Subtle elevation shadow |

## 7. Motion & Animation

### Semantic Transitions

| Token | Duration | Easing | Delay | Usage |
| :--- | :--- | :--- | :--- | :--- |
| `--nw-motion-transition-interactive` | `150ms` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | `0ms` | Standard interactive transition |

### Primitive Durations

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--nw-motion-duration-fast` | `150ms` | Fast micro-interaction duration |

### Primitive Easing & Scale

| Token | Type | Value | Usage |
| :--- | :--- | :--- | :--- |
| `--nw-motion-easing-standard` | `cubicBezier` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | Standard easing curve |

## 8. Opacity & Interaction State

### Semantic Opacity

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--nw-opacity-overlay-default` | `0.5` | `--nw-opacity-backdrop-50` | Default overlay backdrop opacity |

### Primitive Opacity

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--nw-opacity-backdrop-50` | `0.5` | Modal backdrop opacity |
| `--nw-opacity-solid-100` | `1.0` | Full opacity for solid disabled controls |

> Disabled controls render at `opacity: 1.0` using dedicated solid disabled color tokens.

## 9. Sizing

### Semantic Control Heights

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--nw-sizing-control-height-sm` | `32px` | `--nw-sizing-control-sm` | Small interactive control height |
| `--nw-sizing-control-height-md` | `40px` | `--nw-sizing-control-md` | Medium interactive control height |
| `--nw-sizing-control-height-lg` | `48px` | `--nw-sizing-control-lg` | Large interactive control height |

### Primitive Sizing

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--nw-sizing-target-min` | `24px` | WCAG 2.2 minimum interactive target size |
| `--nw-sizing-control-sm` | `32px` | Small control height |
| `--nw-sizing-control-md` | `40px` | Medium control height |
| `--nw-sizing-control-lg` | `48px` | Large control height |

## 10. Components

| Component | Spec (Markdown) | Interactive Viewer (HTML) |
| :--- | :--- | :--- |
| `button` | [`button.md`](../components/button.md) | [`button.html`](../components/button.html) |
