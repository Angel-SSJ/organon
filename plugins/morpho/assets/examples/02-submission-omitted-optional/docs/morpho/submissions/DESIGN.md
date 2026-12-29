---
version: "1.0.0"
name: "Quill Docs"
namespace: "quill"
description: "High-contrast documentation system intentionally omitting shadows and motion."
systemRevision: 1
systemState: "complete"
accessibilityProfile: "WCAG 2.2 AAA"
palettePhilosophy: "Radix Colors"
colorHarmony: "Monochromatic"
primaryColorStandard: "HEX"
seedColor: "#0f766e"
seedOklch: [0.5109, 0.086, 186.41]
themes: ["light", "dark"]
optionalLayers: {"elevationAndShadows": false, "motionAndAnimation": false}
---

# Quill Docs — Design System Contract (`DESIGN.md`)

Tokens JSON (W3C DTCG 2025.10): [`design-tokens.json`](./design-tokens.json) | Visual showcase: [`DESIGN.html`](./DESIGN.html)

## 1. Specifications

High-contrast documentation system intentionally omitting shadows and motion.

| Property | Value |
| :--- | :--- |
| System Name | Quill Docs |
| Token Namespace | `quill` |
| Version / Revision | `1.0.0` / Revision `1` (`complete`) |
| Accessibility Profile | `WCAG 2.2 AAA` |
| Palette Philosophy | `Radix Colors` |
| Color Harmony | `Monochromatic` |
| Primary Color Standard | `HEX` |
| Seed Color | `#0f766e` (`oklch(0.5109 0.0860 186.41)`) |
| Themes | `light, dark` |

## 2. Color Palette

### Semantic Tokens

| Token | Light | Dark | Usage |
| :--- | :--- | :--- | :--- |
| `--quill-color-bg-canvas-default` | `#fbfcfc` | `#090909` | Default page canvas background |
| `--quill-color-bg-surface-default` | `#f4f5f5` | `#0f100f` | Default elevated surface |
| `--quill-color-bg-surface-elevated` | `#e9eceb` | `#171918` | Elevated interactive surface step |
| `--quill-color-text-primary-default` | `#181b1b` | `#ecefef` | Primary high-contrast text |
| `--quill-color-text-muted-default` | `#181b1b` | `#ecefef` | Secondary/muted readable text |
| `--quill-color-text-on-action-default` | `#fbfcfc` | `#090909` | Foreground text on solid action fills |
| `--quill-color-action-primary-default` | `#095953` | `#92d3cb` | Primary interactive fill |
| `--quill-color-action-primary-hover` | `#00201d` | `#d9f6f2` | Primary interactive hover fill |
| `--quill-color-action-primary-active` | `#066c65` | `#57a9a0` | Primary interactive active fill |
| `--quill-color-action-success-default` | `#245b29` | `#9ed59f` | Success interactive fill |
| `--quill-color-action-success-hover` | `#022205` | `#def7de` | Success interactive hover fill |
| `--quill-color-action-success-active` | `#2c6e31` | `#69ab6b` | Success interactive active fill |
| `--quill-color-action-danger-default` | `#832a28` | `#ffaba3` | Destructive action fill |
| `--quill-color-action-danger-hover` | `#380305` | `#ffe9e6` | Destructive interactive hover fill |
| `--quill-color-action-danger-active` | `#9f3331` | `#e3716b` | Destructive interactive active fill |
| `--quill-color-feedback-success-default` | `#245b29` | `#9ed59f` | Success semantic feedback color |
| `--quill-color-feedback-warning-default` | `#694500` | `#ebbb77` | Warning semantic feedback color |
| `--quill-color-feedback-danger-default` | `#832a28` | `#ffaba3` | Error/danger semantic feedback color |
| `--quill-color-feedback-info-default` | `#1a4f80` | `#95c9ff` | Informational semantic feedback color |
| `--quill-color-border-subtle-default` | `#babfbe` | `#3a3e3e` | Subtle container border |
| `--quill-color-border-focus-default` | `#539b93` | `#3d978e` | Keyboard focus ring color |
| `--quill-color-disabled-bg-default` | `#e9eceb` | `#171918` | Solid disabled background (opacity 1) |
| `--quill-color-disabled-fg-default` | `#484f4e` | `#bfc6c5` | Solid disabled foreground (opacity 1) |

### Primitive Scales

| Token | HEX | OKLCH | Notes |
| :--- | :--- | :--- | :--- |
| `--quill-color-primary-1` | `#f7fdfc` | `oklch(0.9900 0.0069 186.32)` | Primary Radix-inspired light functional step 1 |
| `--quill-color-primary-2` | `#edf8f6` | `oklch(0.9700 0.0120 186.28)` | Primary Radix-inspired light functional step 2 |
| `--quill-color-primary-3` | `#dcf0ed` | `oklch(0.9400 0.0215 186.37)` | Primary Radix-inspired light functional step 3 |
| `--quill-color-primary-4` | `#c8e5e1` | `oklch(0.9000 0.0310 186.40)` | Primary Radix-inspired light functional step 4 |
| `--quill-color-primary-5` | `#b0d7d2` | `oklch(0.8500 0.0413 186.42)` | Primary Radix-inspired light functional step 5 |
| `--quill-color-primary-6` | `#9ac9c3` | `oklch(0.8000 0.0499 186.44)` | Primary Radix-inspired light functional step 6 |
| `--quill-color-primary-7` | `#7cb4ae` | `oklch(0.7300 0.0602 186.41)` | Primary Radix-inspired light functional step 7 |
| `--quill-color-primary-8` | `#539b93` | `oklch(0.6400 0.0731 186.40)` | Primary Radix-inspired light functional step 8 |
| `--quill-color-primary-9` | `#1f7f76` | `oklch(0.5400 0.0860 186.42)` | Primary Radix-inspired light functional step 9 |
| `--quill-color-primary-10` | `#066c65` | `oklch(0.4800 0.0826 186.41)` | Primary Radix-inspired light functional step 10 |
| `--quill-color-primary-11` | `#095953` | `oklch(0.4200 0.0705 186.42)` | Primary Radix-inspired light functional step 11 |
| `--quill-color-primary-12` | `#00201d` | `oklch(0.2200 0.0385 186.44)` | Primary Radix-inspired light functional step 12 |
| `--quill-color-primary-dark-1` | `#050a0a` | `oklch(0.1400 0.0103 186.47)` | Primary Radix-inspired dark functional step 1 |
| `--quill-color-primary-dark-2` | `#081210` | `oklch(0.1700 0.0155 186.41)` | Primary Radix-inspired dark functional step 2 |
| `--quill-color-primary-dark-3` | `#091c1a` | `oklch(0.2100 0.0258 186.45)` | Primary Radix-inspired dark functional step 3 |
| `--quill-color-primary-dark-4` | `#092724` | `oklch(0.2500 0.0361 186.40)` | Primary Radix-inspired dark functional step 4 |
| `--quill-color-primary-dark-5` | `#0c3531` | `oklch(0.3000 0.0447 186.38)` | Primary Radix-inspired dark functional step 5 |
| `--quill-color-primary-dark-6` | `#144641` | `oklch(0.3600 0.0533 186.41)` | Primary Radix-inspired dark functional step 6 |
| `--quill-color-primary-dark-7` | `#1f5e58` | `oklch(0.4400 0.0636 186.41)` | Primary Radix-inspired dark functional step 7 |
| `--quill-color-primary-dark-8` | `#337d75` | `oklch(0.5400 0.0740 186.40)` | Primary Radix-inspired dark functional step 8 |
| `--quill-color-primary-dark-9` | `#3d978e` | `oklch(0.6200 0.0860 186.41)` | Primary Radix-inspired dark functional step 9 |
| `--quill-color-primary-dark-10` | `#57a9a0` | `oklch(0.6800 0.0817 186.40)` | Primary Radix-inspired dark functional step 10 |
| `--quill-color-primary-dark-11` | `#92d3cb` | `oklch(0.8200 0.0671 186.42)` | Primary Radix-inspired dark functional step 11 |
| `--quill-color-primary-dark-12` | `#d9f6f2` | `oklch(0.9500 0.0301 186.42)` | Primary Radix-inspired dark functional step 12 |
| `--quill-color-secondary-1` | `#f9fdfc` | `oklch(0.9900 0.0038 186.35)` | Secondary Radix-inspired light functional step 1 |
| `--quill-color-secondary-2` | `#f0f7f6` | `oklch(0.9700 0.0066 186.46)` | Secondary Radix-inspired light functional step 2 |
| `--quill-color-secondary-3` | `#e3eeec` | `oklch(0.9400 0.0118 186.33)` | Secondary Radix-inspired light functional step 3 |
| `--quill-color-secondary-4` | `#d2e2e0` | `oklch(0.9000 0.0170 186.37)` | Secondary Radix-inspired light functional step 4 |
| `--quill-color-secondary-5` | `#bed3d0` | `oklch(0.8500 0.0227 186.43)` | Secondary Radix-inspired light functional step 5 |
| `--quill-color-secondary-6` | `#abc4c0` | `oklch(0.8000 0.0274 186.45)` | Secondary Radix-inspired light functional step 6 |
| `--quill-color-secondary-7` | `#91afab` | `oklch(0.7300 0.0331 186.38)` | Secondary Radix-inspired light functional step 7 |
| `--quill-color-secondary-8` | `#719490` | `oklch(0.6400 0.0402 186.42)` | Secondary Radix-inspired light functional step 8 |
| `--quill-color-secondary-9` | `#4e7873` | `oklch(0.5400 0.0473 186.40)` | Secondary Radix-inspired light functional step 9 |
| `--quill-color-secondary-10` | `#3f6662` | `oklch(0.4800 0.0454 186.43)` | Secondary Radix-inspired light functional step 10 |
| `--quill-color-secondary-11` | `#345450` | `oklch(0.4200 0.0388 186.43)` | Secondary Radix-inspired light functional step 11 |
| `--quill-color-secondary-12` | `#0b1f1c` | `oklch(0.2200 0.0260 186.46)` | Secondary Radix-inspired light functional step 12 |
| `--quill-color-secondary-dark-1` | `#070a09` | `oklch(0.1400 0.0056 186.75)` | Secondary Radix-inspired dark functional step 1 |
| `--quill-color-secondary-dark-2` | `#0b1110` | `oklch(0.1700 0.0085 186.47)` | Secondary Radix-inspired dark functional step 2 |
| `--quill-color-secondary-dark-3` | `#111a19` | `oklch(0.2100 0.0142 186.41)` | Secondary Radix-inspired dark functional step 3 |
| `--quill-color-secondary-dark-4` | `#172523` | `oklch(0.2500 0.0198 186.40)` | Secondary Radix-inspired dark functional step 4 |
| `--quill-color-secondary-dark-5` | `#1f3230` | `oklch(0.3000 0.0246 186.41)` | Secondary Radix-inspired dark functional step 5 |
| `--quill-color-secondary-dark-6` | `#2b423f` | `oklch(0.3600 0.0293 186.43)` | Secondary Radix-inspired dark functional step 6 |
| `--quill-color-secondary-dark-7` | `#3c5955` | `oklch(0.4400 0.0350 186.41)` | Secondary Radix-inspired dark functional step 7 |
| `--quill-color-secondary-dark-8` | `#537772` | `oklch(0.5400 0.0407 186.43)` | Secondary Radix-inspired dark functional step 8 |
| `--quill-color-secondary-dark-9` | `#65908b` | `oklch(0.6200 0.0473 186.42)` | Secondary Radix-inspired dark functional step 9 |
| `--quill-color-secondary-dark-10` | `#79a29c` | `oklch(0.6800 0.0449 186.39)` | Secondary Radix-inspired dark functional step 10 |
| `--quill-color-secondary-dark-11` | `#aaccc8` | `oklch(0.8200 0.0369 186.41)` | Secondary Radix-inspired dark functional step 11 |
| `--quill-color-secondary-dark-12` | `#e3f2f0` | `oklch(0.9500 0.0165 186.45)` | Secondary Radix-inspired dark functional step 12 |
| `--quill-color-accent-1` | `#f8fdfc` | `oklch(0.9900 0.0058 186.43)` | Accent Radix-inspired light functional step 1 |
| `--quill-color-accent-2` | `#eef7f6` | `oklch(0.9700 0.0102 186.50)` | Accent Radix-inspired light functional step 2 |
| `--quill-color-accent-3` | `#deefed` | `oklch(0.9400 0.0183 186.42)` | Accent Radix-inspired light functional step 3 |
| `--quill-color-accent-4` | `#cce4e1` | `oklch(0.9000 0.0263 186.42)` | Accent Radix-inspired light functional step 4 |
| `--quill-color-accent-5` | `#b5d6d1` | `oklch(0.8500 0.0351 186.38)` | Accent Radix-inspired light functional step 5 |
| `--quill-color-accent-6` | `#a0c7c2` | `oklch(0.8000 0.0424 186.42)` | Accent Radix-inspired light functional step 6 |
| `--quill-color-accent-7` | `#83b3ad` | `oklch(0.7300 0.0512 186.44)` | Accent Radix-inspired light functional step 7 |
| `--quill-color-accent-8` | `#5e9992` | `oklch(0.6400 0.0621 186.40)` | Accent Radix-inspired light functional step 8 |
| `--quill-color-accent-9` | `#347c75` | `oklch(0.5400 0.0731 186.41)` | Accent Radix-inspired light functional step 9 |
| `--quill-color-accent-10` | `#246a64` | `oklch(0.4800 0.0702 186.43)` | Accent Radix-inspired light functional step 10 |
| `--quill-color-accent-11` | `#1e5852` | `oklch(0.4200 0.0599 186.43)` | Accent Radix-inspired light functional step 11 |
| `--quill-color-accent-12` | `#00201d` | `oklch(0.2200 0.0385 186.44)` | Accent Radix-inspired light functional step 12 |
| `--quill-color-accent-dark-1` | `#060a0a` | `oklch(0.1400 0.0088 186.35)` | Accent Radix-inspired dark functional step 1 |
| `--quill-color-accent-dark-2` | `#091110` | `oklch(0.1700 0.0131 186.32)` | Accent Radix-inspired dark functional step 2 |
| `--quill-color-accent-dark-3` | `#0c1c1a` | `oklch(0.2100 0.0219 186.31)` | Accent Radix-inspired dark functional step 3 |
| `--quill-color-accent-dark-4` | `#0e2624` | `oklch(0.2500 0.0307 186.40)` | Accent Radix-inspired dark functional step 4 |
| `--quill-color-accent-dark-5` | `#143431` | `oklch(0.3000 0.0380 186.39)` | Accent Radix-inspired dark functional step 5 |
| `--quill-color-accent-dark-6` | `#1d4541` | `oklch(0.3600 0.0453 186.40)` | Accent Radix-inspired dark functional step 6 |
| `--quill-color-accent-dark-7` | `#2b5c57` | `oklch(0.4400 0.0541 186.44)` | Accent Radix-inspired dark functional step 7 |
| `--quill-color-accent-dark-8` | `#407b74` | `oklch(0.5400 0.0629 186.39)` | Accent Radix-inspired dark functional step 8 |
| `--quill-color-accent-dark-9` | `#4d958d` | `oklch(0.6200 0.0731 186.40)` | Accent Radix-inspired dark functional step 9 |
| `--quill-color-accent-dark-10` | `#64a79f` | `oklch(0.6800 0.0694 186.42)` | Accent Radix-inspired dark functional step 10 |
| `--quill-color-accent-dark-11` | `#9ad1ca` | `oklch(0.8200 0.0570 186.43)` | Accent Radix-inspired dark functional step 11 |
| `--quill-color-accent-dark-12` | `#dcf4f1` | `oklch(0.9500 0.0256 186.46)` | Accent Radix-inspired dark functional step 12 |
| `--quill-color-neutral-1` | `#fbfcfc` | `oklch(0.9900 0.0008 187.73)` | Neutral Radix-inspired light functional step 1 |
| `--quill-color-neutral-2` | `#f4f5f5` | `oklch(0.9700 0.0014 186.29)` | Neutral Radix-inspired light functional step 2 |
| `--quill-color-neutral-3` | `#e9eceb` | `oklch(0.9400 0.0026 186.49)` | Neutral Radix-inspired light functional step 3 |
| `--quill-color-neutral-4` | `#dbdfde` | `oklch(0.9000 0.0037 186.39)` | Neutral Radix-inspired light functional step 4 |
| `--quill-color-neutral-5` | `#cacfce` | `oklch(0.8500 0.0049 186.49)` | Neutral Radix-inspired light functional step 5 |
| `--quill-color-neutral-6` | `#babfbe` | `oklch(0.8000 0.0060 186.42)` | Neutral Radix-inspired light functional step 6 |
| `--quill-color-neutral-7` | `#a3a9a8` | `oklch(0.7300 0.0072 186.52)` | Neutral Radix-inspired light functional step 7 |
| `--quill-color-neutral-8` | `#878e8d` | `oklch(0.6400 0.0088 186.33)` | Neutral Radix-inspired light functional step 8 |
| `--quill-color-neutral-9` | `#68716f` | `oklch(0.5400 0.0103 186.33)` | Neutral Radix-inspired light functional step 9 |
| `--quill-color-neutral-10` | `#585f5e` | `oklch(0.4800 0.0099 186.47)` | Neutral Radix-inspired light functional step 10 |
| `--quill-color-neutral-11` | `#484f4e` | `oklch(0.4200 0.0084 186.58)` | Neutral Radix-inspired light functional step 11 |
| `--quill-color-neutral-12` | `#181b1b` | `oklch(0.2200 0.0057 186.29)` | Neutral Radix-inspired light functional step 12 |
| `--quill-color-neutral-dark-1` | `#090909` | `oklch(0.1400 0.0012 188.63)` | Neutral Radix-inspired dark functional step 1 |
| `--quill-color-neutral-dark-2` | `#0f100f` | `oklch(0.1700 0.0019 187.27)` | Neutral Radix-inspired dark functional step 2 |
| `--quill-color-neutral-dark-3` | `#171918` | `oklch(0.2100 0.0031 186.72)` | Neutral Radix-inspired dark functional step 3 |
| `--quill-color-neutral-dark-4` | `#1f2222` | `oklch(0.2500 0.0043 186.74)` | Neutral Radix-inspired dark functional step 4 |
| `--quill-color-neutral-dark-5` | `#2b2f2e` | `oklch(0.3000 0.0054 186.16)` | Neutral Radix-inspired dark functional step 5 |
| `--quill-color-neutral-dark-6` | `#3a3e3e` | `oklch(0.3600 0.0064 186.31)` | Neutral Radix-inspired dark functional step 6 |
| `--quill-color-neutral-dark-7` | `#4e5453` | `oklch(0.4400 0.0076 186.30)` | Neutral Radix-inspired dark functional step 7 |
| `--quill-color-neutral-dark-8` | `#69706f` | `oklch(0.5400 0.0089 186.46)` | Neutral Radix-inspired dark functional step 8 |
| `--quill-color-neutral-dark-9` | `#808887` | `oklch(0.6200 0.0103 186.49)` | Neutral Radix-inspired dark functional step 9 |
| `--quill-color-neutral-dark-10` | `#929a99` | `oklch(0.6800 0.0098 186.27)` | Neutral Radix-inspired dark functional step 10 |
| `--quill-color-neutral-dark-11` | `#bfc6c5` | `oklch(0.8200 0.0080 186.38)` | Neutral Radix-inspired dark functional step 11 |
| `--quill-color-neutral-dark-12` | `#ecefef` | `oklch(0.9500 0.0036 186.31)` | Neutral Radix-inspired dark functional step 12 |
| `--quill-color-success-1` | `#f8fef8` | `oklch(0.9900 0.0096 145.00)` | Success Radix-inspired light functional step 1 |
| `--quill-color-success-2` | `#eef8ee` | `oklch(0.9700 0.0168 145.02)` | Success Radix-inspired light functional step 2 |
| `--quill-color-success-3` | `#dff1df` | `oklch(0.9400 0.0300 145.02)` | Success Radix-inspired light functional step 3 |
| `--quill-color-success-4` | `#cde6cd` | `oklch(0.9000 0.0432 145.02)` | Success Radix-inspired light functional step 4 |
| `--quill-color-success-5` | `#b7d8b7` | `oklch(0.8500 0.0576 145.01)` | Success Radix-inspired light functional step 5 |
| `--quill-color-success-6` | `#a2caa2` | `oklch(0.8000 0.0696 144.99)` | Success Radix-inspired light functional step 6 |
| `--quill-color-success-7` | `#86b687` | `oklch(0.7300 0.0840 144.99)` | Success Radix-inspired light functional step 7 |
| `--quill-color-success-8` | `#639d65` | `oklch(0.6400 0.1020 144.99)` | Success Radix-inspired light functional step 8 |
| `--quill-color-success-9` | `#3b8040` | `oklch(0.5400 0.1200 145.00)` | Success Radix-inspired light functional step 9 |
| `--quill-color-success-10` | `#2c6e31` | `oklch(0.4800 0.1152 145.00)` | Success Radix-inspired light functional step 10 |
| `--quill-color-success-11` | `#245b29` | `oklch(0.4200 0.0984 145.01)` | Success Radix-inspired light functional step 11 |
| `--quill-color-success-12` | `#022205` | `oklch(0.2200 0.0660 145.00)` | Success Radix-inspired light functional step 12 |
| `--quill-color-success-dark-1` | `#060b06` | `oklch(0.1400 0.0144 144.91)` | Success Radix-inspired dark functional step 1 |
| `--quill-color-success-dark-2` | `#09120a` | `oklch(0.1700 0.0216 144.99)` | Success Radix-inspired dark functional step 2 |
| `--quill-color-success-dark-3` | `#0d1d0e` | `oklch(0.2100 0.0360 145.02)` | Success Radix-inspired dark functional step 3 |
| `--quill-color-success-dark-4` | `#102812` | `oklch(0.2500 0.0504 145.01)` | Success Radix-inspired dark functional step 4 |
| `--quill-color-success-dark-5` | `#173619` | `oklch(0.3000 0.0624 145.00)` | Success Radix-inspired dark functional step 5 |
| `--quill-color-success-dark-6` | `#214723` | `oklch(0.3600 0.0744 145.00)` | Success Radix-inspired dark functional step 6 |
| `--quill-color-success-dark-7` | `#305f32` | `oklch(0.4400 0.0888 145.00)` | Success Radix-inspired dark functional step 7 |
| `--quill-color-success-dark-8` | `#457e48` | `oklch(0.5400 0.1032 145.00)` | Success Radix-inspired dark functional step 8 |
| `--quill-color-success-dark-9` | `#549957` | `oklch(0.6200 0.1200 145.00)` | Success Radix-inspired dark functional step 9 |
| `--quill-color-success-dark-10` | `#69ab6b` | `oklch(0.6800 0.1140 145.00)` | Success Radix-inspired dark functional step 10 |
| `--quill-color-success-dark-11` | `#9ed59f` | `oklch(0.8200 0.0936 145.00)` | Success Radix-inspired dark functional step 11 |
| `--quill-color-success-dark-12` | `#def7de` | `oklch(0.9500 0.0420 144.99)` | Success Radix-inspired dark functional step 12 |
| `--quill-color-warning-1` | `#fffbf6` | `oklch(0.9900 0.0079 75.06)` | Warning Radix-inspired light functional step 1 |
| `--quill-color-warning-2` | `#fdf4e8` | `oklch(0.9700 0.0182 75.05)` | Warning Radix-inspired light functional step 2 |
| `--quill-color-warning-3` | `#f8e9d4` | `oklch(0.9400 0.0325 74.98)` | Warning Radix-inspired light functional step 3 |
| `--quill-color-warning-4` | `#f1dabc` | `oklch(0.9000 0.0468 75.01)` | Warning Radix-inspired light functional step 4 |
| `--quill-color-warning-5` | `#e6c9a1` | `oklch(0.8500 0.0624 75.01)` | Warning Radix-inspired light functional step 5 |
| `--quill-color-warning-6` | `#dbb787` | `oklch(0.8000 0.0754 74.99)` | Warning Radix-inspired light functional step 6 |
| `--quill-color-warning-7` | `#c9a065` | `oklch(0.7300 0.0910 75.00)` | Warning Radix-inspired light functional step 7 |
| `--quill-color-warning-8` | `#b38235` | `oklch(0.6400 0.1105 75.01)` | Warning Radix-inspired light functional step 8 |
| `--quill-color-warning-9` | `#956300` | `oklch(0.5400 0.1139 75.01)` | Warning Radix-inspired light functional step 9 |
| `--quill-color-warning-10` | `#7e5400` | `oklch(0.4800 0.1013 74.99)` | Warning Radix-inspired light functional step 10 |
| `--quill-color-warning-11` | `#694500` | `oklch(0.4200 0.0886 74.99)` | Warning Radix-inspired light functional step 11 |
| `--quill-color-warning-12` | `#271700` | `oklch(0.2200 0.0464 75.02)` | Warning Radix-inspired light functional step 12 |
| `--quill-color-warning-dark-1` | `#0d0804` | `oklch(0.1400 0.0156 74.97)` | Warning Radix-inspired dark functional step 1 |
| `--quill-color-warning-dark-2` | `#150e04` | `oklch(0.1700 0.0234 74.90)` | Warning Radix-inspired dark functional step 2 |
| `--quill-color-warning-dark-3` | `#231503` | `oklch(0.2100 0.0390 74.96)` | Warning Radix-inspired dark functional step 3 |
| `--quill-color-warning-dark-4` | `#301d00` | `oklch(0.2500 0.0527 75.03)` | Warning Radix-inspired dark functional step 4 |
| `--quill-color-warning-dark-5` | `#402800` | `oklch(0.3000 0.0633 75.00)` | Warning Radix-inspired dark functional step 5 |
| `--quill-color-warning-dark-6` | `#543600` | `oklch(0.3600 0.0759 74.99)` | Warning Radix-inspired dark functional step 6 |
| `--quill-color-warning-dark-7` | `#704a00` | `oklch(0.4400 0.0928 74.98)` | Warning Radix-inspired dark functional step 7 |
| `--quill-color-warning-dark-8` | `#946407` | `oklch(0.5400 0.1118 75.02)` | Warning Radix-inspired dark functional step 8 |
| `--quill-color-warning-dark-9` | `#b37903` | `oklch(0.6200 0.1300 75.00)` | Warning Radix-inspired dark functional step 9 |
| `--quill-color-warning-dark-10` | `#c48c32` | `oklch(0.6800 0.1235 74.99)` | Warning Radix-inspired dark functional step 10 |
| `--quill-color-warning-dark-11` | `#ebbb77` | `oklch(0.8200 0.1014 75.00)` | Warning Radix-inspired dark functional step 11 |
| `--quill-color-warning-dark-12` | `#ffebd1` | `oklch(0.9500 0.0405 74.96)` | Warning Radix-inspired dark functional step 12 |
| `--quill-color-danger-1` | `#fffbfa` | `oklch(0.9900 0.0048 24.85)` | Danger Radix-inspired light functional step 1 |
| `--quill-color-danger-2` | `#fff2f0` | `oklch(0.9700 0.0147 25.06)` | Danger Radix-inspired light functional step 2 |
| `--quill-color-danger-3` | `#ffe4e1` | `oklch(0.9400 0.0301 24.98)` | Danger Radix-inspired light functional step 3 |
| `--quill-color-danger-4` | `#ffd1cd` | `oklch(0.9000 0.0519 25.00)` | Danger Radix-inspired light functional step 4 |
| `--quill-color-danger-5` | `#fabcb6` | `oklch(0.8500 0.0720 25.00)` | Danger Radix-inspired light functional step 5 |
| `--quill-color-danger-6` | `#f1a8a2` | `oklch(0.8000 0.0870 25.02)` | Danger Radix-inspired light functional step 6 |
| `--quill-color-danger-7` | `#e28d86` | `oklch(0.7300 0.1050 25.00)` | Danger Radix-inspired light functional step 7 |
| `--quill-color-danger-8` | `#ce6a64` | `oklch(0.6400 0.1275 24.99)` | Danger Radix-inspired light functional step 8 |
| `--quill-color-danger-9` | `#b64340` | `oklch(0.5400 0.1500 25.00)` | Danger Radix-inspired light functional step 9 |
| `--quill-color-danger-10` | `#9f3331` | `oklch(0.4800 0.1440 25.01)` | Danger Radix-inspired light functional step 10 |
| `--quill-color-danger-11` | `#832a28` | `oklch(0.4200 0.1230 25.00)` | Danger Radix-inspired light functional step 11 |
| `--quill-color-danger-12` | `#380305` | `oklch(0.2200 0.0825 24.99)` | Danger Radix-inspired light functional step 12 |
| `--quill-color-danger-dark-1` | `#100706` | `oklch(0.1400 0.0180 25.06)` | Danger Radix-inspired dark functional step 1 |
| `--quill-color-danger-dark-2` | `#1a0b09` | `oklch(0.1700 0.0270 25.05)` | Danger Radix-inspired dark functional step 2 |
| `--quill-color-danger-dark-3` | `#2a0f0d` | `oklch(0.2100 0.0450 25.00)` | Danger Radix-inspired dark functional step 3 |
| `--quill-color-danger-dark-4` | `#3b1312` | `oklch(0.2500 0.0630 24.99)` | Danger Radix-inspired dark functional step 4 |
| `--quill-color-danger-dark-5` | `#4e1b19` | `oklch(0.3000 0.0780 25.01)` | Danger Radix-inspired dark functional step 5 |
| `--quill-color-danger-dark-6` | `#652523` | `oklch(0.3600 0.0930 25.00)` | Danger Radix-inspired dark functional step 6 |
| `--quill-color-danger-dark-7` | `#853532` | `oklch(0.4400 0.1110 25.00)` | Danger Radix-inspired dark functional step 7 |
| `--quill-color-danger-dark-8` | `#ad4c47` | `oklch(0.5400 0.1290 25.00)` | Danger Radix-inspired dark functional step 8 |
| `--quill-color-danger-dark-9` | `#d15c56` | `oklch(0.6200 0.1500 25.00)` | Danger Radix-inspired dark functional step 9 |
| `--quill-color-danger-dark-10` | `#e3716b` | `oklch(0.6800 0.1425 25.00)` | Danger Radix-inspired dark functional step 10 |
| `--quill-color-danger-dark-11` | `#ffaba3` | `oklch(0.8200 0.1008 24.99)` | Danger Radix-inspired dark functional step 11 |
| `--quill-color-danger-dark-12` | `#ffe9e6` | `oklch(0.9500 0.0249 25.00)` | Danger Radix-inspired dark functional step 12 |
| `--quill-color-info-1` | `#f9fcff` | `oklch(0.9900 0.0049 250.33)` | Info Radix-inspired light functional step 1 |
| `--quill-color-info-2` | `#eef6ff` | `oklch(0.9700 0.0147 250.01)` | Info Radix-inspired light functional step 2 |
| `--quill-color-info-3` | `#ddedff` | `oklch(0.9400 0.0298 249.98)` | Info Radix-inspired light functional step 3 |
| `--quill-color-info-4` | `#c9e1fa` | `oklch(0.9000 0.0432 250.01)` | Info Radix-inspired light functional step 4 |
| `--quill-color-info-5` | `#b2d1f3` | `oklch(0.8500 0.0576 250.00)` | Info Radix-inspired light functional step 5 |
| `--quill-color-info-6` | `#9cc2ea` | `oklch(0.8000 0.0696 250.00)` | Info Radix-inspired light functional step 6 |
| `--quill-color-info-7` | `#7facdb` | `oklch(0.7300 0.0840 249.99)` | Info Radix-inspired light functional step 7 |
| `--quill-color-info-8` | `#5a90c8` | `oklch(0.6400 0.1020 250.00)` | Info Radix-inspired light functional step 8 |
| `--quill-color-info-9` | `#2f72b1` | `oklch(0.5400 0.1200 250.01)` | Info Radix-inspired light functional step 9 |
| `--quill-color-info-10` | `#1f609b` | `oklch(0.4800 0.1152 250.00)` | Info Radix-inspired light functional step 10 |
| `--quill-color-info-11` | `#1a4f80` | `oklch(0.4200 0.0984 249.98)` | Info Radix-inspired light functional step 11 |
| `--quill-color-info-12` | `#001b36` | `oklch(0.2200 0.0623 250.01)` | Info Radix-inspired light functional step 12 |
| `--quill-color-info-dark-1` | `#050a0f` | `oklch(0.1400 0.0144 249.90)` | Info Radix-inspired dark functional step 1 |
| `--quill-color-info-dark-2` | `#081019` | `oklch(0.1700 0.0216 249.98)` | Info Radix-inspired dark functional step 2 |
| `--quill-color-info-dark-3` | `#0b1928` | `oklch(0.2100 0.0360 250.02)` | Info Radix-inspired dark functional step 3 |
| `--quill-color-info-dark-4` | `#0c2339` | `oklch(0.2500 0.0504 249.96)` | Info Radix-inspired dark functional step 4 |
| `--quill-color-info-dark-5` | `#122f4c` | `oklch(0.3000 0.0624 249.99)` | Info Radix-inspired dark functional step 5 |
| `--quill-color-info-dark-6` | `#1b3f62` | `oklch(0.3600 0.0744 250.00)` | Info Radix-inspired dark functional step 6 |
| `--quill-color-info-dark-7` | `#285581` | `oklch(0.4400 0.0888 250.00)` | Info Radix-inspired dark functional step 7 |
| `--quill-color-info-dark-8` | `#3b72a8` | `oklch(0.5400 0.1032 250.01)` | Info Radix-inspired dark functional step 8 |
| `--quill-color-info-dark-9` | `#488acb` | `oklch(0.6200 0.1200 250.00)` | Info Radix-inspired dark functional step 9 |
| `--quill-color-info-dark-10` | `#5e9ddc` | `oklch(0.6800 0.1140 250.00)` | Info Radix-inspired dark functional step 10 |
| `--quill-color-info-dark-11` | `#95c9ff` | `oklch(0.8200 0.0936 250.01)` | Info Radix-inspired dark functional step 11 |
| `--quill-color-info-dark-12` | `#e2f0ff` | `oklch(0.9500 0.0248 250.02)` | Info Radix-inspired dark functional step 12 |

### Contrast Verification

| Role Pair | Mode | Pair (HEX) | WCAG 2.2 | APCA Lc | Result |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Primary Text on Canvas | `light` | `#181b1b` on `#fbfcfc` | 16.87:1 | Lc 102.3 | Passed |
| Primary Text on Canvas | `dark` | `#ecefef` on `#090909` | 17.22:1 | Lc -96.9 | Passed |
| Muted Text on Canvas | `light` | `#181b1b` on `#fbfcfc` | 16.87:1 | Lc 102.3 | Passed |
| Muted Text on Canvas | `dark` | `#ecefef` on `#090909` | 17.22:1 | Lc -96.9 | Passed |
| On-Action on Primary CTA | `light` | `#fbfcfc` on `#095953` | 7.96:1 | Lc -90.4 | Passed |
| On-Action on Primary CTA | `dark` | `#090909` on `#92d3cb` | 11.76:1 | Lc 73.6 | Failed |
| Focus Ring on Canvas | `light` | `#539b93` on `#fbfcfc` | 3.15:1 | Lc 57.6 | Passed |
| Focus Ring on Canvas | `dark` | `#3d978e` on `#090909` | 5.70:1 | Lc -39.3 | Failed |

## 3. Typography

### Semantic Styles

| Token | Family | Size | Weight | Line Height | Letter Spacing | Usage |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `--quill-typography-body-md` | `Inter, system-ui, sans-serif` | `16px` | `400` | `1.5` (`24px`) | `0px` | Default body typography role |

### Primitive Scale

| Token | Type | Value |
| :--- | :--- | :--- |
| `--quill-typography-family-sans` | `fontFamily` | `Inter, system-ui, sans-serif` |
| `--quill-typography-size-sm` | `dimension` | `14px` |
| `--quill-typography-size-md` | `dimension` | `16px` |
| `--quill-typography-size-lg` | `dimension` | `20px` |
| `--quill-typography-weight-regular` | `fontWeight` | `400` |
| `--quill-typography-weight-semibold` | `fontWeight` | `600` |
| `--quill-typography-lineheight-base` | `number` | `1.5` |

## 4. Spacing, Layout & Z-Index

### Semantic Layout

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--quill-spacing-layout-gutter` | `16px` | `--quill-spacing-4` | Standard layout gutter |

### Primitive Spacing Scale

| Token | Value |
| :--- | :--- |
| `--quill-spacing-1` | `4px` |
| `--quill-spacing-2` | `8px` |
| `--quill-spacing-3` | `12px` |
| `--quill-spacing-4` | `16px` |
| `--quill-spacing-5` | `24px` |
| `--quill-spacing-6` | `32px` |
| `--quill-spacing-8` | `48px` |

### Z-Index Layers

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--quill-spacing-zindex-base` | `0` | Base z-index |
| `--quill-spacing-zindex-modal` | `1000` | Modal z-index |

## 5. Shape, Radius & Stroke

### Semantic Shape

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--quill-shape-control-radius-default` | `8px` | `--quill-shape-radius-md` | Default control corner radius |

### Primitive Radius Scale

| Token | Value |
| :--- | :--- |
| `--quill-shape-radius-sm` | `4px` |
| `--quill-shape-radius-md` | `8px` |
| `--quill-shape-radius-full` | `9999px` |

### Primitive Stroke Widths

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--quill-shape-stroke-thin` | `1px` | Thin stroke width |
| `--quill-shape-stroke-focus` | `2px` | Focus ring width |

## 6. Elevation & Shadows

- **Status:** Omitted (Optional Layer)

## 7. Motion & Animation

- **Status:** Omitted (Optional Layer)

## 8. Opacity & Interaction State

### Semantic Opacity

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--quill-opacity-overlay-default` | `0.5` | `--quill-opacity-backdrop-50` | Default overlay backdrop opacity |

### Primitive Opacity

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--quill-opacity-backdrop-50` | `0.5` | Modal backdrop opacity |
| `--quill-opacity-solid-100` | `1.0` | Full opacity for solid disabled controls |

> Disabled controls render at `opacity: 1.0` using dedicated solid disabled color tokens.

## 9. Sizing

### Semantic Control Heights

| Token | Value | Reference | Usage |
| :--- | :--- | :--- | :--- |
| `--quill-sizing-control-height-sm` | `44px` | `--quill-sizing-control-sm` | Small interactive control height |
| `--quill-sizing-control-height-md` | `44px` | `--quill-sizing-control-md` | Medium interactive control height |
| `--quill-sizing-control-height-lg` | `48px` | `--quill-sizing-control-lg` | Large interactive control height |

### Primitive Sizing

| Token | Value | Usage |
| :--- | :--- | :--- |
| `--quill-sizing-target-min` | `44px` | WCAG 2.2 minimum interactive target size |
| `--quill-sizing-control-sm` | `44px` | Small control height |
| `--quill-sizing-control-md` | `44px` | Medium control height |
| `--quill-sizing-control-lg` | `48px` | Large control height |

## 10. Components

| Component | Spec (Markdown) | Interactive Viewer (HTML) |
| :--- | :--- | :--- |
| *(none yet)* | — | — |
