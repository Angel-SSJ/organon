---
version: "1.0.0"
name: "Pulse Telemetry"
namespace: "pulse"
description: "Observability design system showcasing a non-interactive status badge."
systemRevision: 1
systemState: "complete"
accessibilityProfile: "WCAG 2.2 AA + APCA"
palettePhilosophy: "Radix Colors"
colorHarmony: "Tetradic"
primaryColorStandard: "OKLCH"
seedColor: "#4338ca"
seedOklch: [0.4568, 0.2146, 277.02]
themes: ["light", "dark"]
optionalLayers: {"elevationAndShadows": true, "motionAndAnimation": true}
---

# Pulse Telemetry — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

Observability design system showcasing a non-interactive status badge.

| Property | Value |
| :--- | :--- |
| System Name | Pulse Telemetry |
| Token Namespace | `pulse` |
| Version / Revision | `1.0.0` / Revision `1` (`complete`) |
| Accessibility Profile | `WCAG 2.2 AA + APCA` |
| Palette Philosophy | `Radix Colors` |
| Color Harmony | `Tetradic` |
| Primary Color Standard | `OKLCH` |
| Seed Color | `#4338ca` (`oklch(0.4568 0.2146 277.02)`) |
| Themes | `light, dark` |

## 2. Color Palette

### Semantic Tokens

| Token | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| `--pulse-color-bg-canvas-default` | `#fbfcfd` | `#09090a` | Default page canvas background |
| `--pulse-color-bg-surface-default` | `#f5f5f6` | `#0f0f11` | Default elevated surface |
| `--pulse-color-bg-surface-elevated` | `#eaebee` | `#18181a` | Elevated interactive surface step |
| `--pulse-color-text-primary-default` | `#191a1f` | `#edeef2` | Primary high-contrast text |
| `--pulse-color-text-muted-default` | `#191a1f` | `#edeef2` | Secondary/muted readable text |
| `--pulse-color-text-on-action-default` | `#fbfcfd` | `#09090a` | Foreground text on solid action fills |
| `--pulse-color-action-primary-default` | `#3b38aa` | `#b5bfff` | Primary interactive fill |
| `--pulse-color-action-primary-hover` | `#13094f` | `#eaedff` | Primary interactive hover fill |
| `--pulse-color-action-primary-active` | `#4843cd` | `#808aff` | Primary interactive active fill |
| `--pulse-color-action-success-default` | `#005e15` | `#87dc8a` | Success interactive fill |
| `--pulse-color-action-success-hover` | `#002204` | `#d5fad5` | Success interactive hover fill |
| `--pulse-color-action-success-active` | `#00721b` | `#45b34f` | Success interactive active fill |
| `--pulse-color-action-danger-default` | `#940015` | `#ffaba3` | Destructive action fill |
| `--pulse-color-action-danger-hover` | `#3a0003` | `#ffe9e6` | Destructive interactive hover fill |
| `--pulse-color-action-danger-active` | `#b1001b` | `#fb5855` | Destructive interactive active fill |
| `--pulse-color-feedback-success-default` | `#005e15` | `#87dc8a` | Success semantic feedback color |
| `--pulse-color-feedback-warning-default` | `#694500` | `#f9b64f` | Warning semantic feedback color |
| `--pulse-color-feedback-danger-default` | `#940015` | `#ffaba3` | Error/danger semantic feedback color |
| `--pulse-color-feedback-info-default` | `#004f8a` | `#95c9ff` | Informational semantic feedback color |
| `--pulse-color-border-subtle-default` | `#bcbdc3` | `#3c3d42` | Subtle container border |
| `--pulse-color-border-focus-default` | `#737cf8` | `#6c71ff` | Keyboard focus ring color |
| `--pulse-color-disabled-bg-default` | `#eaebee` | `#18181a` | Solid disabled background (opacity 1) |
| `--pulse-color-disabled-fg-default` | `#4b4d54` | `#c2c4cc` | Solid disabled foreground (opacity 1) |

### Primitive Scales

| Token | HEX | OKLCH | Notes |
| :--- | :--- | :--- | :--- |
| `--pulse-color-primary-1` | `#fbfbff` | `oklch(0.9900 0.0047 277.02)` | Primary Radix-inspired light functional step 1 |
| `--pulse-color-primary-2` | `#f2f4ff` | `oklch(0.9700 0.0142 277.02)` | Primary Radix-inspired light functional step 2 |
| `--pulse-color-primary-3` | `#e6eaff` | `oklch(0.9400 0.0288 277.02)` | Primary Radix-inspired light functional step 3 |
| `--pulse-color-primary-4` | `#d5dcff` | `oklch(0.9000 0.0487 277.02)` | Primary Radix-inspired light functional step 4 |
| `--pulse-color-primary-5` | `#c1caff` | `oklch(0.8500 0.0746 277.02)` | Primary Radix-inspired light functional step 5 |
| `--pulse-color-primary-6` | `#adb8ff` | `oklch(0.8000 0.1015 277.02)` | Primary Radix-inspired light functional step 6 |
| `--pulse-color-primary-7` | `#929eff` | `oklch(0.7300 0.1410 277.02)` | Primary Radix-inspired light functional step 7 |
| `--pulse-color-primary-8` | `#737cf8` | `oklch(0.6400 0.1824 277.02)` | Primary Radix-inspired light functional step 8 |
| `--pulse-color-primary-9` | `#5755e7` | `oklch(0.5400 0.2146 277.02)` | Primary Radix-inspired light functional step 9 |
| `--pulse-color-primary-10` | `#4843cd` | `oklch(0.4800 0.2060 277.02)` | Primary Radix-inspired light functional step 10 |
| `--pulse-color-primary-11` | `#3b38aa` | `oklch(0.4200 0.1760 277.02)` | Primary Radix-inspired light functional step 11 |
| `--pulse-color-primary-12` | `#13094f` | `oklch(0.2200 0.1180 277.02)` | Primary Radix-inspired light functional step 12 |
| `--pulse-color-primary-dark-1` | `#070814` | `oklch(0.1400 0.0258 277.02)` | Primary Radix-inspired dark functional step 1 |
| `--pulse-color-primary-dark-2` | `#0b0d20` | `oklch(0.1700 0.0386 277.02)` | Primary Radix-inspired dark functional step 2 |
| `--pulse-color-primary-dark-3` | `#121435` | `oklch(0.2100 0.0644 277.02)` | Primary Radix-inspired dark functional step 3 |
| `--pulse-color-primary-dark-4` | `#191a4b` | `oklch(0.2500 0.0901 277.02)` | Primary Radix-inspired dark functional step 4 |
| `--pulse-color-primary-dark-5` | `#232364` | `oklch(0.3000 0.1116 277.02)` | Primary Radix-inspired dark functional step 5 |
| `--pulse-color-primary-dark-6` | `#2f3081` | `oklch(0.3600 0.1331 277.02)` | Primary Radix-inspired dark functional step 6 |
| `--pulse-color-primary-dark-7` | `#4142a7` | `oklch(0.4400 0.1588 277.02)` | Primary Radix-inspired dark functional step 7 |
| `--pulse-color-primary-dark-8` | `#585cd7` | `oklch(0.5400 0.1846 277.02)` | Primary Radix-inspired dark functional step 8 |
| `--pulse-color-primary-dark-9` | `#6c71ff` | `oklch(0.6200 0.2072 277.02)` | Primary Radix-inspired dark functional step 9 |
| `--pulse-color-primary-dark-10` | `#808aff` | `oklch(0.6800 0.1704 277.02)` | Primary Radix-inspired dark functional step 10 |
| `--pulse-color-primary-dark-11` | `#b5bfff` | `oklch(0.8200 0.0906 277.02)` | Primary Radix-inspired dark functional step 11 |
| `--pulse-color-primary-dark-12` | `#eaedff` | `oklch(0.9500 0.0239 277.02)` | Primary Radix-inspired dark functional step 12 |
| `--pulse-color-secondary-1` | `#fffafd` | `oklch(0.9900 0.0068 337.02)` | Secondary Radix-inspired light functional step 1 |
| `--pulse-color-secondary-2` | `#fff0fa` | `oklch(0.9700 0.0208 337.02)` | Secondary Radix-inspired light functional step 2 |
| `--pulse-color-secondary-3` | `#ffe1f6` | `oklch(0.9400 0.0427 337.02)` | Secondary Radix-inspired light functional step 3 |
| `--pulse-color-secondary-4` | `#ffccf0` | `oklch(0.9000 0.0739 337.02)` | Secondary Radix-inspired light functional step 4 |
| `--pulse-color-secondary-5` | `#fab4e6` | `oklch(0.8500 0.1030 337.02)` | Secondary Radix-inspired light functional step 5 |
| `--pulse-color-secondary-6` | `#f19edb` | `oklch(0.8000 0.1245 337.02)` | Secondary Radix-inspired light functional step 6 |
| `--pulse-color-secondary-7` | `#e280ca` | `oklch(0.7300 0.1502 337.02)` | Secondary Radix-inspired light functional step 7 |
| `--pulse-color-secondary-8` | `#ce58b4` | `oklch(0.6400 0.1824 337.02)` | Secondary Radix-inspired light functional step 8 |
| `--pulse-color-secondary-9` | `#b5239b` | `oklch(0.5400 0.2146 337.02)` | Secondary Radix-inspired light functional step 9 |
| `--pulse-color-secondary-10` | `#9e0a86` | `oklch(0.4800 0.2060 337.02)` | Secondary Radix-inspired light functional step 10 |
| `--pulse-color-secondary-11` | `#830d6f` | `oklch(0.4200 0.1760 337.02)` | Secondary Radix-inspired light functional step 11 |
| `--pulse-color-secondary-12` | `#33002a` | `oklch(0.2200 0.0969 337.02)` | Secondary Radix-inspired light functional step 12 |
| `--pulse-color-secondary-dark-1` | `#10050d` | `oklch(0.1400 0.0258 337.02)` | Secondary Radix-inspired dark functional step 1 |
| `--pulse-color-secondary-dark-2` | `#1a0815` | `oklch(0.1700 0.0386 337.02)` | Secondary Radix-inspired dark functional step 2 |
| `--pulse-color-secondary-dark-3` | `#2a0a23` | `oklch(0.2100 0.0644 337.02)` | Secondary Radix-inspired dark functional step 3 |
| `--pulse-color-secondary-dark-4` | `#3a0a31` | `oklch(0.2500 0.0901 337.02)` | Secondary Radix-inspired dark functional step 4 |
| `--pulse-color-secondary-dark-5` | `#4e0e42` | `oklch(0.3000 0.1116 337.02)` | Secondary Radix-inspired dark functional step 5 |
| `--pulse-color-secondary-dark-6` | `#651656` | `oklch(0.3600 0.1331 337.02)` | Secondary Radix-inspired dark functional step 6 |
| `--pulse-color-secondary-dark-7` | `#852372` | `oklch(0.4400 0.1588 337.02)` | Secondary Radix-inspired dark functional step 7 |
| `--pulse-color-secondary-dark-8` | `#ad3795` | `oklch(0.5400 0.1846 337.02)` | Secondary Radix-inspired dark functional step 8 |
| `--pulse-color-secondary-dark-9` | `#d142b4` | `oklch(0.6200 0.2146 337.02)` | Secondary Radix-inspired dark functional step 9 |
| `--pulse-color-secondary-dark-10` | `#e25cc5` | `oklch(0.6800 0.2039 337.02)` | Secondary Radix-inspired dark functional step 10 |
| `--pulse-color-secondary-dark-11` | `#ff9ee6` | `oklch(0.8200 0.1442 337.02)` | Secondary Radix-inspired dark functional step 11 |
| `--pulse-color-secondary-dark-12` | `#ffe6f7` | `oklch(0.9500 0.0353 337.02)` | Secondary Radix-inspired dark functional step 12 |
| `--pulse-color-accent-1` | `#fffcef` | `oklch(0.9900 0.0172 97.02)` | Accent Radix-inspired light functional step 1 |
| `--pulse-color-accent-2` | `#fbf6df` | `oklch(0.9700 0.0300 97.02)` | Accent Radix-inspired light functional step 2 |
| `--pulse-color-accent-3` | `#f5ecc3` | `oklch(0.9400 0.0537 97.02)` | Accent Radix-inspired light functional step 3 |
| `--pulse-color-accent-4` | `#ecdfa4` | `oklch(0.9000 0.0773 97.02)` | Accent Radix-inspired light functional step 4 |
| `--pulse-color-accent-5` | `#e1ce7e` | `oklch(0.8500 0.1030 97.02)` | Accent Radix-inspired light functional step 5 |
| `--pulse-color-accent-6` | `#d4be58` | `oklch(0.8000 0.1245 97.02)` | Accent Radix-inspired light functional step 6 |
| `--pulse-color-accent-7` | `#c3a702` | `oklch(0.7300 0.1502 97.02)` | Accent Radix-inspired light functional step 7 |
| `--pulse-color-accent-8` | `#a38b00` | `oklch(0.6400 0.1319 97.02)` | Accent Radix-inspired light functional step 8 |
| `--pulse-color-accent-9` | `#816e00` | `oklch(0.5400 0.1113 97.02)` | Accent Radix-inspired light functional step 9 |
| `--pulse-color-accent-10` | `#6d5d00` | `oklch(0.4800 0.0990 97.02)` | Accent Radix-inspired light functional step 10 |
| `--pulse-color-accent-11` | `#5b4d00` | `oklch(0.4200 0.0866 97.02)` | Accent Radix-inspired light functional step 11 |
| `--pulse-color-accent-12` | `#211a00` | `oklch(0.2200 0.0454 97.02)` | Accent Radix-inspired light functional step 12 |
| `--pulse-color-accent-dark-1` | `#0c0901` | `oklch(0.1400 0.0258 97.02)` | Accent Radix-inspired dark functional step 1 |
| `--pulse-color-accent-dark-2` | `#140f00` | `oklch(0.1700 0.0351 97.02)` | Accent Radix-inspired dark functional step 2 |
| `--pulse-color-accent-dark-3` | `#1e1800` | `oklch(0.2100 0.0433 97.02)` | Accent Radix-inspired dark functional step 3 |
| `--pulse-color-accent-dark-4` | `#292100` | `oklch(0.2500 0.0515 97.02)` | Accent Radix-inspired dark functional step 4 |
| `--pulse-color-accent-dark-5` | `#372d00` | `oklch(0.3000 0.0619 97.02)` | Accent Radix-inspired dark functional step 5 |
| `--pulse-color-accent-dark-6` | `#483d00` | `oklch(0.3600 0.0742 97.02)` | Accent Radix-inspired dark functional step 6 |
| `--pulse-color-accent-dark-7` | `#615200` | `oklch(0.4400 0.0907 97.02)` | Accent Radix-inspired dark functional step 7 |
| `--pulse-color-accent-dark-8` | `#816e00` | `oklch(0.5400 0.1113 97.02)` | Accent Radix-inspired dark functional step 8 |
| `--pulse-color-accent-dark-9` | `#9c8500` | `oklch(0.6200 0.1278 97.02)` | Accent Radix-inspired dark functional step 9 |
| `--pulse-color-accent-dark-10` | `#b19700` | `oklch(0.6800 0.1402 97.02)` | Accent Radix-inspired dark functional step 10 |
| `--pulse-color-accent-dark-11` | `#e3c30d` | `oklch(0.8200 0.1674 97.02)` | Accent Radix-inspired dark functional step 11 |
| `--pulse-color-accent-dark-12` | `#fcefb6` | `oklch(0.9500 0.0751 97.02)` | Accent Radix-inspired dark functional step 12 |
| `--pulse-color-quaternary-1` | `#f4fff8` | `oklch(0.9900 0.0147 157.02)` | Quaternary Radix-inspired light functional step 1 |
| `--pulse-color-quaternary-2` | `#e6fced` | `oklch(0.9700 0.0300 157.02)` | Quaternary Radix-inspired light functional step 2 |
| `--pulse-color-quaternary-3` | `#cff7dd` | `oklch(0.9400 0.0537 157.02)` | Quaternary Radix-inspired light functional step 3 |
| `--pulse-color-quaternary-4` | `#b4eeca` | `oklch(0.9000 0.0773 157.02)` | Quaternary Radix-inspired light functional step 4 |
| `--pulse-color-quaternary-5` | `#93e2b3` | `oklch(0.8500 0.1030 157.02)` | Quaternary Radix-inspired light functional step 5 |
| `--pulse-color-quaternary-6` | `#73d69d` | `oklch(0.8000 0.1245 157.02)` | Quaternary Radix-inspired light functional step 6 |
| `--pulse-color-quaternary-7` | `#3fc381` | `oklch(0.7300 0.1502 157.02)` | Quaternary Radix-inspired light functional step 7 |
| `--pulse-color-quaternary-8` | `#00a765` | `oklch(0.6400 0.1523 157.02)` | Quaternary Radix-inspired light functional step 8 |
| `--pulse-color-quaternary-9` | `#00844f` | `oklch(0.5400 0.1285 157.02)` | Quaternary Radix-inspired light functional step 9 |
| `--pulse-color-quaternary-10` | `#007042` | `oklch(0.4800 0.1142 157.02)` | Quaternary Radix-inspired light functional step 10 |
| `--pulse-color-quaternary-11` | `#005d36` | `oklch(0.4200 0.1000 157.02)` | Quaternary Radix-inspired light functional step 11 |
| `--pulse-color-quaternary-12` | `#002210` | `oklch(0.2200 0.0524 157.02)` | Quaternary Radix-inspired light functional step 12 |
| `--pulse-color-quaternary-dark-1` | `#020c05` | `oklch(0.1400 0.0258 157.02)` | Quaternary Radix-inspired dark functional step 1 |
| `--pulse-color-quaternary-dark-2` | `#011408` | `oklch(0.1700 0.0386 157.02)` | Quaternary Radix-inspired dark functional step 2 |
| `--pulse-color-quaternary-dark-3` | `#001f0f` | `oklch(0.2100 0.0500 157.02)` | Quaternary Radix-inspired dark functional step 3 |
| `--pulse-color-quaternary-dark-4` | `#002a16` | `oklch(0.2500 0.0595 157.02)` | Quaternary Radix-inspired dark functional step 4 |
| `--pulse-color-quaternary-dark-5` | `#00381f` | `oklch(0.3000 0.0714 157.02)` | Quaternary Radix-inspired dark functional step 5 |
| `--pulse-color-quaternary-dark-6` | `#004a2a` | `oklch(0.3600 0.0857 157.02)` | Quaternary Radix-inspired dark functional step 6 |
| `--pulse-color-quaternary-dark-7` | `#00633a` | `oklch(0.4400 0.1047 157.02)` | Quaternary Radix-inspired dark functional step 7 |
| `--pulse-color-quaternary-dark-8` | `#00844f` | `oklch(0.5400 0.1285 157.02)` | Quaternary Radix-inspired dark functional step 8 |
| `--pulse-color-quaternary-dark-9` | `#00a061` | `oklch(0.6200 0.1476 157.02)` | Quaternary Radix-inspired dark functional step 9 |
| `--pulse-color-quaternary-dark-10` | `#00b56e` | `oklch(0.6800 0.1619 157.02)` | Quaternary Radix-inspired dark functional step 10 |
| `--pulse-color-quaternary-dark-11` | `#4de497` | `oklch(0.8200 0.1674 157.02)` | Quaternary Radix-inspired dark functional step 11 |
| `--pulse-color-quaternary-dark-12` | `#c6fedb` | `oklch(0.9500 0.0751 157.02)` | Quaternary Radix-inspired dark functional step 12 |
| `--pulse-color-neutral-1` | `#fbfcfd` | `oklch(0.9900 0.0012 277.02)` | Neutral Radix-inspired light functional step 1 |
| `--pulse-color-neutral-2` | `#f5f5f6` | `oklch(0.9700 0.0021 277.02)` | Neutral Radix-inspired light functional step 2 |
| `--pulse-color-neutral-3` | `#eaebee` | `oklch(0.9400 0.0037 277.02)` | Neutral Radix-inspired light functional step 3 |
| `--pulse-color-neutral-4` | `#dddee2` | `oklch(0.9000 0.0054 277.02)` | Neutral Radix-inspired light functional step 4 |
| `--pulse-color-neutral-5` | `#cccdd2` | `oklch(0.8500 0.0072 277.02)` | Neutral Radix-inspired light functional step 5 |
| `--pulse-color-neutral-6` | `#bcbdc3` | `oklch(0.8000 0.0087 277.02)` | Neutral Radix-inspired light functional step 6 |
| `--pulse-color-neutral-7` | `#a6a7ae` | `oklch(0.7300 0.0105 277.02)` | Neutral Radix-inspired light functional step 7 |
| `--pulse-color-neutral-8` | `#8a8c94` | `oklch(0.6400 0.0127 277.02)` | Neutral Radix-inspired light functional step 8 |
| `--pulse-color-neutral-9` | `#6c6e78` | `oklch(0.5400 0.0150 277.02)` | Neutral Radix-inspired light functional step 9 |
| `--pulse-color-neutral-10` | `#5b5d66` | `oklch(0.4800 0.0144 277.02)` | Neutral Radix-inspired light functional step 10 |
| `--pulse-color-neutral-11` | `#4b4d54` | `oklch(0.4200 0.0123 277.02)` | Neutral Radix-inspired light functional step 11 |
| `--pulse-color-neutral-12` | `#191a1f` | `oklch(0.2200 0.0083 277.02)` | Neutral Radix-inspired light functional step 12 |
| `--pulse-color-neutral-dark-1` | `#09090a` | `oklch(0.1400 0.0018 277.02)` | Neutral Radix-inspired dark functional step 1 |
| `--pulse-color-neutral-dark-2` | `#0f0f11` | `oklch(0.1700 0.0027 277.02)` | Neutral Radix-inspired dark functional step 2 |
| `--pulse-color-neutral-dark-3` | `#18181a` | `oklch(0.2100 0.0045 277.02)` | Neutral Radix-inspired dark functional step 3 |
| `--pulse-color-neutral-dark-4` | `#212125` | `oklch(0.2500 0.0063 277.02)` | Neutral Radix-inspired dark functional step 4 |
| `--pulse-color-neutral-dark-5` | `#2d2d32` | `oklch(0.3000 0.0078 277.02)` | Neutral Radix-inspired dark functional step 5 |
| `--pulse-color-neutral-dark-6` | `#3c3d42` | `oklch(0.3600 0.0093 277.02)` | Neutral Radix-inspired dark functional step 6 |
| `--pulse-color-neutral-dark-7` | `#515259` | `oklch(0.4400 0.0111 277.02)` | Neutral Radix-inspired dark functional step 7 |
| `--pulse-color-neutral-dark-8` | `#6c6e76` | `oklch(0.5400 0.0129 277.02)` | Neutral Radix-inspired dark functional step 8 |
| `--pulse-color-neutral-dark-9` | `#84868f` | `oklch(0.6200 0.0150 277.02)` | Neutral Radix-inspired dark functional step 9 |
| `--pulse-color-neutral-dark-10` | `#9698a1` | `oklch(0.6800 0.0142 277.02)` | Neutral Radix-inspired dark functional step 10 |
| `--pulse-color-neutral-dark-11` | `#c2c4cc` | `oklch(0.8200 0.0117 277.02)` | Neutral Radix-inspired dark functional step 11 |
| `--pulse-color-neutral-dark-12` | `#edeef2` | `oklch(0.9500 0.0052 277.02)` | Neutral Radix-inspired dark functional step 12 |
| `--pulse-color-success-1` | `#f6fff6` | `oklch(0.9900 0.0144 145.00)` | Success Radix-inspired light functional step 1 |
| `--pulse-color-success-2` | `#ebfaeb` | `oklch(0.9700 0.0252 145.00)` | Success Radix-inspired light functional step 2 |
| `--pulse-color-success-3` | `#d9f4d9` | `oklch(0.9400 0.0450 145.00)` | Success Radix-inspired light functional step 3 |
| `--pulse-color-success-4` | `#c4eac4` | `oklch(0.9000 0.0648 145.00)` | Success Radix-inspired light functional step 4 |
| `--pulse-color-success-5` | `#abddab` | `oklch(0.8500 0.0864 145.00)` | Success Radix-inspired light functional step 5 |
| `--pulse-color-success-6` | `#93d094` | `oklch(0.8000 0.1044 145.00)` | Success Radix-inspired light functional step 6 |
| `--pulse-color-success-7` | `#72bc75` | `oklch(0.7300 0.1260 145.00)` | Success Radix-inspired light functional step 7 |
| `--pulse-color-success-8` | `#45a44d` | `oklch(0.6400 0.1530 145.00)` | Success Radix-inspired light functional step 8 |
| `--pulse-color-success-9` | `#008622` | `oklch(0.5400 0.1698 145.00)` | Success Radix-inspired light functional step 9 |
| `--pulse-color-success-10` | `#00721b` | `oklch(0.4800 0.1510 145.00)` | Success Radix-inspired light functional step 10 |
| `--pulse-color-success-11` | `#005e15` | `oklch(0.4200 0.1321 145.00)` | Success Radix-inspired light functional step 11 |
| `--pulse-color-success-12` | `#002204` | `oklch(0.2200 0.0692 145.00)` | Success Radix-inspired light functional step 12 |
| `--pulse-color-success-dark-1` | `#040b05` | `oklch(0.1400 0.0216 145.00)` | Success Radix-inspired dark functional step 1 |
| `--pulse-color-success-dark-2` | `#061307` | `oklch(0.1700 0.0324 145.00)` | Success Radix-inspired dark functional step 2 |
| `--pulse-color-success-dark-3` | `#051e07` | `oklch(0.2100 0.0540 145.00)` | Success Radix-inspired dark functional step 3 |
| `--pulse-color-success-dark-4` | `#022a07` | `oklch(0.2500 0.0756 145.00)` | Success Radix-inspired dark functional step 4 |
| `--pulse-color-success-dark-5` | `#01390a` | `oklch(0.3000 0.0936 145.00)` | Success Radix-inspired dark functional step 5 |
| `--pulse-color-success-dark-6` | `#024b10` | `oklch(0.3600 0.1116 145.00)` | Success Radix-inspired dark functional step 6 |
| `--pulse-color-success-dark-7` | `#0a641b` | `oklch(0.4400 0.1332 145.00)` | Success Radix-inspired dark functional step 7 |
| `--pulse-color-success-dark-8` | `#1e852d` | `oklch(0.5400 0.1548 145.00)` | Success Radix-inspired dark functional step 8 |
| `--pulse-color-success-dark-9` | `#23a136` | `oklch(0.6200 0.1800 145.00)` | Success Radix-inspired dark functional step 9 |
| `--pulse-color-success-dark-10` | `#45b34f` | `oklch(0.6800 0.1710 145.00)` | Success Radix-inspired dark functional step 10 |
| `--pulse-color-success-dark-11` | `#87dc8a` | `oklch(0.8200 0.1404 145.00)` | Success Radix-inspired dark functional step 11 |
| `--pulse-color-success-dark-12` | `#d5fad5` | `oklch(0.9500 0.0630 145.00)` | Success Radix-inspired dark functional step 12 |
| `--pulse-color-warning-1` | `#fffbf6` | `oklch(0.9900 0.0079 75.00)` | Warning Radix-inspired light functional step 1 |
| `--pulse-color-warning-2` | `#fff3e4` | `oklch(0.9700 0.0240 75.00)` | Warning Radix-inspired light functional step 2 |
| `--pulse-color-warning-3` | `#fde8cb` | `oklch(0.9400 0.0450 75.00)` | Warning Radix-inspired light functional step 3 |
| `--pulse-color-warning-4` | `#f8d9af` | `oklch(0.9000 0.0648 75.00)` | Warning Radix-inspired light functional step 4 |
| `--pulse-color-warning-5` | `#efc68e` | `oklch(0.8500 0.0864 75.00)` | Warning Radix-inspired light functional step 5 |
| `--pulse-color-warning-6` | `#e5b46e` | `oklch(0.8000 0.1044 75.00)` | Warning Radix-inspired light functional step 6 |
| `--pulse-color-warning-7` | `#d69b41` | `oklch(0.7300 0.1260 75.00)` | Warning Radix-inspired light functional step 7 |
| `--pulse-color-warning-8` | `#bb7e00` | `oklch(0.6400 0.1350 75.00)` | Warning Radix-inspired light functional step 8 |
| `--pulse-color-warning-9` | `#956300` | `oklch(0.5400 0.1139 75.00)` | Warning Radix-inspired light functional step 9 |
| `--pulse-color-warning-10` | `#7e5400` | `oklch(0.4800 0.1013 75.00)` | Warning Radix-inspired light functional step 10 |
| `--pulse-color-warning-11` | `#694500` | `oklch(0.4200 0.0886 75.00)` | Warning Radix-inspired light functional step 11 |
| `--pulse-color-warning-12` | `#271700` | `oklch(0.2200 0.0464 75.00)` | Warning Radix-inspired light functional step 12 |
| `--pulse-color-warning-dark-1` | `#0e0802` | `oklch(0.1400 0.0216 75.00)` | Warning Radix-inspired dark functional step 1 |
| `--pulse-color-warning-dark-2` | `#180d01` | `oklch(0.1700 0.0324 75.00)` | Warning Radix-inspired dark functional step 2 |
| `--pulse-color-warning-dark-3` | `#241500` | `oklch(0.2100 0.0443 75.00)` | Warning Radix-inspired dark functional step 3 |
| `--pulse-color-warning-dark-4` | `#301d00` | `oklch(0.2500 0.0527 75.00)` | Warning Radix-inspired dark functional step 4 |
| `--pulse-color-warning-dark-5` | `#402800` | `oklch(0.3000 0.0633 75.00)` | Warning Radix-inspired dark functional step 5 |
| `--pulse-color-warning-dark-6` | `#543600` | `oklch(0.3600 0.0759 75.00)` | Warning Radix-inspired dark functional step 6 |
| `--pulse-color-warning-dark-7` | `#704a00` | `oklch(0.4400 0.0928 75.00)` | Warning Radix-inspired dark functional step 7 |
| `--pulse-color-warning-dark-8` | `#956300` | `oklch(0.5400 0.1139 75.00)` | Warning Radix-inspired dark functional step 8 |
| `--pulse-color-warning-dark-9` | `#b37900` | `oklch(0.6200 0.1308 75.00)` | Warning Radix-inspired dark functional step 9 |
| `--pulse-color-warning-dark-10` | `#cb8900` | `oklch(0.6800 0.1435 75.00)` | Warning Radix-inspired dark functional step 10 |
| `--pulse-color-warning-dark-11` | `#f9b64f` | `oklch(0.8200 0.1404 75.00)` | Warning Radix-inspired dark functional step 11 |
| `--pulse-color-warning-dark-12` | `#ffebd1` | `oklch(0.9500 0.0405 75.00)` | Warning Radix-inspired dark functional step 12 |
| `--pulse-color-danger-1` | `#fffbfa` | `oklch(0.9900 0.0048 25.00)` | Danger Radix-inspired light functional step 1 |
| `--pulse-color-danger-2` | `#fff2f0` | `oklch(0.9700 0.0147 25.00)` | Danger Radix-inspired light functional step 2 |
| `--pulse-color-danger-3` | `#ffe4e1` | `oklch(0.9400 0.0301 25.00)` | Danger Radix-inspired light functional step 3 |
| `--pulse-color-danger-4` | `#ffd1cd` | `oklch(0.9000 0.0519 25.00)` | Danger Radix-inspired light functional step 4 |
| `--pulse-color-danger-5` | `#ffbab3` | `oklch(0.8500 0.0816 25.00)` | Danger Radix-inspired light functional step 5 |
| `--pulse-color-danger-6` | `#ffa098` | `oklch(0.8000 0.1143 25.00)` | Danger Radix-inspired light functional step 6 |
| `--pulse-color-danger-7` | `#f67f78` | `oklch(0.7300 0.1470 25.00)` | Danger Radix-inspired light functional step 7 |
| `--pulse-color-danger-8` | `#e45552` | `oklch(0.6400 0.1785 25.00)` | Danger Radix-inspired light functional step 8 |
| `--pulse-color-danger-9` | `#cd1526` | `oklch(0.5400 0.2100 25.00)` | Danger Radix-inspired light functional step 9 |
| `--pulse-color-danger-10` | `#b1001b` | `oklch(0.4800 0.1946 25.00)` | Danger Radix-inspired light functional step 10 |
| `--pulse-color-danger-11` | `#940015` | `oklch(0.4200 0.1703 25.00)` | Danger Radix-inspired light functional step 11 |
| `--pulse-color-danger-12` | `#3a0003` | `oklch(0.2200 0.0892 25.00)` | Danger Radix-inspired light functional step 12 |
| `--pulse-color-danger-dark-1` | `#120505` | `oklch(0.1400 0.0252 25.00)` | Danger Radix-inspired dark functional step 1 |
| `--pulse-color-danger-dark-2` | `#1d0807` | `oklch(0.1700 0.0378 25.00)` | Danger Radix-inspired dark functional step 2 |
| `--pulse-color-danger-dark-3` | `#300909` | `oklch(0.2100 0.0630 25.00)` | Danger Radix-inspired dark functional step 3 |
| `--pulse-color-danger-dark-4` | `#430809` | `oklch(0.2500 0.0882 25.00)` | Danger Radix-inspired dark functional step 4 |
| `--pulse-color-danger-dark-5` | `#580b0e` | `oklch(0.3000 0.1092 25.00)` | Danger Radix-inspired dark functional step 5 |
| `--pulse-color-danger-dark-6` | `#721216` | `oklch(0.3600 0.1302 25.00)` | Danger Radix-inspired dark functional step 6 |
| `--pulse-color-danger-dark-7` | `#961e22` | `oklch(0.4400 0.1554 25.00)` | Danger Radix-inspired dark functional step 7 |
| `--pulse-color-danger-dark-8` | `#c23234` | `oklch(0.5400 0.1806 25.00)` | Danger Radix-inspired dark functional step 8 |
| `--pulse-color-danger-dark-9` | `#ea3c3f` | `oklch(0.6200 0.2100 25.00)` | Danger Radix-inspired dark functional step 9 |
| `--pulse-color-danger-dark-10` | `#fb5855` | `oklch(0.6800 0.1995 25.00)` | Danger Radix-inspired dark functional step 10 |
| `--pulse-color-danger-dark-11` | `#ffaba3` | `oklch(0.8200 0.1008 25.00)` | Danger Radix-inspired dark functional step 11 |
| `--pulse-color-danger-dark-12` | `#ffe9e6` | `oklch(0.9500 0.0248 25.00)` | Danger Radix-inspired dark functional step 12 |
| `--pulse-color-info-1` | `#f9fcff` | `oklch(0.9900 0.0049 250.00)` | Info Radix-inspired light functional step 1 |
| `--pulse-color-info-2` | `#eef6ff` | `oklch(0.9700 0.0147 250.00)` | Info Radix-inspired light functional step 2 |
| `--pulse-color-info-3` | `#ddedff` | `oklch(0.9400 0.0298 250.00)` | Info Radix-inspired light functional step 3 |
| `--pulse-color-info-4` | `#c6e1ff` | `oklch(0.9000 0.0505 250.00)` | Info Radix-inspired light functional step 4 |
| `--pulse-color-info-5` | `#a8d2ff` | `oklch(0.8500 0.0772 250.00)` | Info Radix-inspired light functional step 5 |
| `--pulse-color-info-6` | `#89c3ff` | `oklch(0.8000 0.1044 250.00)` | Info Radix-inspired light functional step 6 |
| `--pulse-color-info-7` | `#66adf4` | `oklch(0.7300 0.1260 250.00)` | Info Radix-inspired light functional step 7 |
| `--pulse-color-info-8` | `#3490e4` | `oklch(0.6400 0.1530 250.00)` | Info Radix-inspired light functional step 8 |
| `--pulse-color-info-9` | `#0071c3` | `oklch(0.5400 0.1529 250.00)` | Info Radix-inspired light functional step 9 |
| `--pulse-color-info-10` | `#0060a6` | `oklch(0.4800 0.1359 250.00)` | Info Radix-inspired light functional step 10 |
| `--pulse-color-info-11` | `#004f8a` | `oklch(0.4200 0.1189 250.00)` | Info Radix-inspired light functional step 11 |
| `--pulse-color-info-12` | `#001b36` | `oklch(0.2200 0.0623 250.00)` | Info Radix-inspired light functional step 12 |
| `--pulse-color-info-dark-1` | `#040a12` | `oklch(0.1400 0.0216 250.00)` | Info Radix-inspired dark functional step 1 |
| `--pulse-color-info-dark-2` | `#05101d` | `oklch(0.1700 0.0324 250.00)` | Info Radix-inspired dark functional step 2 |
| `--pulse-color-info-dark-3` | `#021930` | `oklch(0.2100 0.0540 250.00)` | Info Radix-inspired dark functional step 3 |
| `--pulse-color-info-dark-4` | `#002242` | `oklch(0.2500 0.0708 250.00)` | Info Radix-inspired dark functional step 4 |
| `--pulse-color-info-dark-5` | `#002f56` | `oklch(0.3000 0.0849 250.00)` | Info Radix-inspired dark functional step 5 |
| `--pulse-color-info-dark-6` | `#003e70` | `oklch(0.3600 0.1019 250.00)` | Info Radix-inspired dark functional step 6 |
| `--pulse-color-info-dark-7` | `#005494` | `oklch(0.4400 0.1245 250.00)` | Info Radix-inspired dark functional step 7 |
| `--pulse-color-info-dark-8` | `#0071c3` | `oklch(0.5400 0.1529 250.00)` | Info Radix-inspired dark functional step 8 |
| `--pulse-color-info-dark-9` | `#0089ea` | `oklch(0.6200 0.1755 250.00)` | Info Radix-inspired dark functional step 9 |
| `--pulse-color-info-dark-10` | `#2f9cfc` | `oklch(0.6800 0.1710 250.00)` | Info Radix-inspired dark functional step 10 |
| `--pulse-color-info-dark-11` | `#95c9ff` | `oklch(0.8200 0.0937 250.00)` | Info Radix-inspired dark functional step 11 |
| `--pulse-color-info-dark-12` | `#e2f0ff` | `oklch(0.9500 0.0248 250.00)` | Info Radix-inspired dark functional step 12 |

### Contrast Verification

| Role Pair | Mode | Pair (HEX) | WCAG 2.2 | APCA Lc | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary Text on Canvas | `light` | `#191a1f` on `#fbfcfd` | 16.91:1 | Lc 102.4 | Passed |
| Primary Text on Canvas | `dark` | `#edeef2` on `#09090a` | 17.17:1 | Lc -96.7 | Passed |
| Muted Text on Canvas | `light` | `#191a1f` on `#fbfcfd` | 16.91:1 | Lc 102.4 | Passed |
| Muted Text on Canvas | `dark` | `#edeef2` on `#09090a` | 17.17:1 | Lc -96.7 | Passed |
| On-Action on Primary CTA | `light` | `#fbfcfd` on `#3b38aa` | 8.77:1 | Lc -92.4 | Passed |
| On-Action on Primary CTA | `dark` | `#09090a` on `#b5bfff` | 11.24:1 | Lc 71.2 | Passed |
| Focus Ring on Canvas | `light` | `#737cf8` on `#fbfcfd` | 3.43:1 | Lc 60.6 | Passed |
| Focus Ring on Canvas | `dark` | `#6c71ff` on `#09090a` | 5.16:1 | Lc -35.9 | Passed |

## 3. Typography

### Semantic Styles

| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `--pulse-typography-body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `1.5` (`24px`) | `0px` | Default body typography role |

### Primitive Scale

| Token | Type | Value |
| :--- | :--- | :--- |
| `--pulse-typography-family-sans` | `fontFamily` | `Inter, system-ui, sans-serif` |
| `--pulse-typography-size-sm` | `dimension` | `14px` |
| `--pulse-typography-size-md` | `dimension` | `16px` |
| `--pulse-typography-size-lg` | `dimension` | `20px` |
| `--pulse-typography-weight-regular` | `fontWeight` | `400` |
| `--pulse-typography-weight-semibold` | `fontWeight` | `600` |
| `--pulse-typography-lineheight-base` | `number` | `1.5` |

## 4. Spacing, Layout & Z-Index

### Semantic Layout

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--pulse-spacing-layout-gutter` | `16px` | `--pulse-spacing-4` | Standard layout gutter |

### Primitive Spacing Scale

| Token | Value |
| :--- | :--- |
| `--pulse-spacing-1` | `4px` |
| `--pulse-spacing-2` | `8px` |
| `--pulse-spacing-3` | `12px` |
| `--pulse-spacing-4` | `16px` |
| `--pulse-spacing-5` | `24px` |
| `--pulse-spacing-6` | `32px` |
| `--pulse-spacing-8` | `48px` |

### Z-Index Layers

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--pulse-spacing-zindex-base` | `0` | Base z-index |
| `--pulse-spacing-zindex-modal` | `1000` | Modal z-index |

## 5. Shape, Radius & Stroke

### Semantic Shape

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--pulse-shape-control-radius-default` | `8px` | `--pulse-shape-radius-md` | Default control corner radius |

### Primitive Radius Scale

| Token | Value |
| :--- | :--- |
| `--pulse-shape-radius-sm` | `4px` |
| `--pulse-shape-radius-md` | `8px` |
| `--pulse-shape-radius-full` | `9999px` |

### Primitive Stroke Widths

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--pulse-shape-stroke-thin` | `1px` | Thin stroke width |
| `--pulse-shape-stroke-focus` | `2px` | Focus ring width |

## 6. Elevation & Shadows

### Semantic Elevation

| Token | CSS `box-shadow` | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--pulse-elevation-surface-raised` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | `--pulse-elevation-shadow-sm` | Raised surface elevation |

### Primitive Shadows

| Token | CSS `box-shadow` | Specs | Usage |
| :--- | :--- | :--- | :--- |
| `--pulse-elevation-shadow-sm` | `0px 2px 6px 0px rgba(0, 0, 0, 0.12)` | y: 2px, blur: 6px, alpha: 12% | Subtle elevation shadow |

## 7. Motion & Animation

### Semantic Transitions

| Token | Duration | Easing | Delay | Usage |
| :--- | :--- | :--- | :--- | :--- |
| `--pulse-motion-transition-interactive` | `150ms` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | `0ms` | Standard interactive transition |

### Primitive Durations

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--pulse-motion-duration-fast` | `150ms` | Fast micro-interaction duration |

### Primitive Easing & Scale

| Token | Type | Value | Usage |
| :--- | :--- | :--- | :--- |
| `--pulse-motion-easing-standard` | `cubicBezier` | `cubic-bezier(0.2, 0.0, 0.0, 1.0)` | Standard easing curve |

## 8. Opacity & Interaction State

### Semantic Opacity

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--pulse-opacity-overlay-default` | `0.5` | `--pulse-opacity-backdrop-50` | Default overlay backdrop opacity |

### Primitive Opacity

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--pulse-opacity-backdrop-50` | `0.5` | Modal backdrop opacity |
| `--pulse-opacity-solid-100` | `1.0` | Full opacity for solid disabled controls |

> Disabled controls render at `opacity: 1.0` using dedicated solid disabled color tokens.

## 9. Sizing

### Semantic Control Heights

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--pulse-sizing-control-height-sm` | `32px` | `--pulse-sizing-control-sm` | Small interactive control height |
| `--pulse-sizing-control-height-md` | `40px` | `--pulse-sizing-control-md` | Medium interactive control height |
| `--pulse-sizing-control-height-lg` | `48px` | `--pulse-sizing-control-lg` | Large interactive control height |

### Primitive Sizing

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--pulse-sizing-target-min` | `24px` | WCAG 2.2 minimum interactive target size |
| `--pulse-sizing-control-sm` | `32px` | Small control height |
| `--pulse-sizing-control-md` | `40px` | Medium control height |
| `--pulse-sizing-control-lg` | `48px` | Large control height |

## 10. Components

| Component | Spec (Markdown) | Interactive Viewer (HTML) |
| :--- | :--- | :--- |
| `badge` | [`badge.md`](../components/badge.md) | [`badge.html`](../components/badge.html) |
