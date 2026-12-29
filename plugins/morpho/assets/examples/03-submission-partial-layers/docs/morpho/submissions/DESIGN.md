---
version: "0.2.0"
name: "Lumen Health"
namespace: "lumen"
description: "Partial foundation baseline establishing typography, spacing, and sizing before color rollout."
systemRevision: 1
systemState: "partial"
accessibilityProfile: "WCAG 2.2 AA + APCA"
palettePhilosophy: "Carbon (IBM)"
colorHarmony: "Split-Complementary"
primaryColorStandard: "OKLCH"
seedColor: "#047857"
seedOklch: [0.5081, 0.1049, 165.61]
themes: ["light", "dark"]
optionalLayers: {"elevationAndShadows": false, "motionAndAnimation": false}
---

# Lumen Health — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

Partial foundation baseline establishing typography, spacing, and sizing before color rollout.

| Property | Value |
| :--- | :--- |
| System Name | Lumen Health |
| Token Namespace | `lumen` |
| Version / Revision | `0.2.0` / Revision `1` (`partial`) |
| Accessibility Profile | `WCAG 2.2 AA + APCA` |
| Palette Philosophy | `Carbon (IBM)` |
| Color Harmony | `Split-Complementary` |
| Primary Color Standard | `OKLCH` |
| Seed Color | `#047857` (`oklch(0.5081 0.1049 165.61)`) |
| Themes | `light, dark` |

## 2. Color Palette

- **Status:** Missing (Not Yet Created)

## 3. Typography

### Semantic Styles

| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `--lumen-typography-body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `1.5` (`24px`) | `0px` | Default body typography role |

### Primitive Scale

| Token | Type | Value |
| :--- | :--- | :--- |
| `--lumen-typography-family-sans` | `fontFamily` | `Inter, system-ui, sans-serif` |
| `--lumen-typography-size-sm` | `dimension` | `14px` |
| `--lumen-typography-size-md` | `dimension` | `16px` |
| `--lumen-typography-size-lg` | `dimension` | `20px` |
| `--lumen-typography-weight-regular` | `fontWeight` | `400` |
| `--lumen-typography-weight-semibold` | `fontWeight` | `600` |
| `--lumen-typography-lineheight-base` | `number` | `1.5` |

## 4. Spacing, Layout & Z-Index

### Semantic Layout

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--lumen-spacing-layout-gutter` | `16px` | `--lumen-spacing-4` | Standard layout gutter |

### Primitive Spacing Scale

| Token | Value |
| :--- | :--- |
| `--lumen-spacing-1` | `4px` |
| `--lumen-spacing-2` | `8px` |
| `--lumen-spacing-3` | `12px` |
| `--lumen-spacing-4` | `16px` |
| `--lumen-spacing-5` | `24px` |
| `--lumen-spacing-6` | `32px` |
| `--lumen-spacing-8` | `48px` |

### Z-Index Layers

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--lumen-spacing-zindex-base` | `0` | Base z-index |
| `--lumen-spacing-zindex-modal` | `1000` | Modal z-index |

## 5. Shape, Radius & Stroke

- **Status:** Missing (Not Yet Created)

## 6. Elevation & Shadows

- **Status:** Missing (Not Yet Created)

## 7. Motion & Animation

- **Status:** Missing (Not Yet Created)

## 8. Opacity & Interaction State

- **Status:** Missing (Not Yet Created)

## 9. Sizing

### Semantic Control Heights

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--lumen-sizing-control-height-sm` | `32px` | `--lumen-sizing-control-sm` | Small interactive control height |
| `--lumen-sizing-control-height-md` | `40px` | `--lumen-sizing-control-md` | Medium interactive control height |
| `--lumen-sizing-control-height-lg` | `48px` | `--lumen-sizing-control-lg` | Large interactive control height |

### Primitive Sizing

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--lumen-sizing-target-min` | `24px` | WCAG 2.2 minimum interactive target size |
| `--lumen-sizing-control-sm` | `32px` | Small control height |
| `--lumen-sizing-control-md` | `40px` | Medium control height |
| `--lumen-sizing-control-lg` | `48px` | Large control height |

## 10. Components

| Component | Spec (Markdown) | Interactive Viewer (HTML) |
| :--- | :--- | :--- |
| *(none yet)* | — | — |
