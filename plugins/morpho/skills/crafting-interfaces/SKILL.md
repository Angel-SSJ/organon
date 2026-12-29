---
name: crafting-interfaces
description: Use when composing, styling, refactoring, or implementing UI in an existing web, iOS, or Android stack—applying Refactoring UI visual hierarchy, typography craft, dark-mode elevation, tables and data visualization, platform visual idioms, or existing-app baseline adoption.
---

# Crafting Interfaces

Compose, refine, and implement clean, hierarchical, accessible UI inside the project's existing stack (HTML/CSS/JS, React/Vue/Svelte, SwiftUI/UIKit, Kotlin/Compose, Flutter, etc.) without forcing framework migrations, while keeping `docs/morpho/` synchronized.

Read [data-visualization.md](references/data-visualization.md) and kernel references [visual-craft.md](../using-morpho/references/visual-craft.md), [typography-craft.md](../using-morpho/references/typography-craft.md), [typography-layout.md](../using-morpho/references/typography-layout.md), [color-accessibility.md](../using-morpho/references/color-accessibility.md), [platforms.md](../using-morpho/references/platforms.md), [ux-principles.md](../using-morpho/references/ux-principles.md), [ux-copy.md](../using-morpho/references/ux-copy.md), [copy-craft.md](../using-morpho/references/copy-craft.md), [artifact-integrity.md](../using-morpho/references/artifact-integrity.md), [invocation.md](../using-morpho/references/invocation.md), and [rules.json](../using-morpho/assets/rules.json).

## Invocation & Routing Boundaries

- **Bare invocation:** Ask **one** concise clarifying question for the screen, component, or visual problem to address; touch zero files.
- **Standalone read-only audit requested:** Route standalone usability, WCAG 2.2 + APCA accessibility, dark-pattern, or visual/typographic audits to `auditing-interfaces` (`D30`).
- **Preserve declared stack (`P06`):** Work in place in the project's actual technology. Never fabricate `design-tokens.json` when no formal system exists, and never migrate native iOS/Android code to HTML.

## Existing-App Adoption Before Scoped Implementation

When `docs/morpho/registry.json` is absent or `systemState` is `"adopted"`:

1. Inspect existing style, token, component, typography, and test locations plus unknowns.
2. Run `python ../using-morpho/scripts/morpho.py adopt --workdir <dir> --observations <json>` to create/update `docs/morpho/guidelines/adoption-baseline.md` and `docs/morpho/registry.json` (`systemState: "adopted"`, `systemRevision: 0`). Never rely solely on a root `README.md`.
3. When a formal complete `design-tokens.json` already exists, bind styling to declared semantic/component tokens (`D25`) without inventing parallel literals.

## Visual Craft & Implementation Workflow

1. **Infer deliverable mode ([visual-craft.md](../using-morpho/references/visual-craft.md)):** Distinguish **Interactive Application Mode** (SaaS, dashboards, forms, mobile/desktop apps) from **Editorial & Landing Web Mode** (marketing/product launch/local-place sites). Never impose marketing hero theater on interactive apps.
2. **Apply Refactoring UI discipline:**
   - **Grayscale first, color last:** Quiet competing bold/boxed/colored elements before adding emphasis; verify top-to-bottom reading order with the **Squint Test**.
   - **De-emphasize labels, emphasize data:** Pull 1–2 hierarchy levers (size, weight, contrast-compliant tone) per step; keep semantic color separate from visual weight (`filled` > `outlined` > `text`).
   - **Spacing & composition:** Use a constrained spacing scale (`4/8/16/24/32/48/64`), ensure outer group gaps exceed inner gaps, cap prose (`45ch–75ch`, `D21`) and forms (`300–500px`), start-align by default, and keep structural nesting `<= 2` boxes.
   - **Depth & dark mode:** Pair crisp + ambient two-part shadows in light mode; avoid pure `#000000` halation in dark mode, using progressive tinted surface lightness + subtle borders for elevation.
3. **Apply Typography & Data Craft:**
   - Follow [typography-craft.md](../using-morpho/references/typography-craft.md) & [typography-layout.md](../using-morpho/references/typography-layout.md): structural legibility (`x-height`, open counters, `Il1`/`O0`), 1–2 families max, heading margin asymmetry (more space above than below), native subpixel smoothing (`D21`), `tabular-nums` for numbers, and platform-appropriate font delivery ([platforms.md](../using-morpho/references/platforms.md): WOFF2/subset/`font-display: swap` on web vs. Dynamic Type on iOS / `sp` scaling on Android).
   - For dashboards, charts, and tables, apply [data-visualization.md](references/data-visualization.md) (zero-based bars, direct labels, end-aligned tabular numbers, colorblind-safe series + non-color cues `D31`).
4. **Apply Platform Visual Idioms Symmetrically ([platforms.md](../using-morpho/references/platforms.md)):**
   - Honor native conventions for the declared target—e.g., Apple HIG hierarchy, safe areas, layered depth, and translucent materials paired with `prefers-reduced-transparency` solid fallbacks; Material tonal elevation and edge-to-edge insets; Web semantic HTML5, `:focus-visible`, and responsive containers. Do not force gesture mechanics onto static screens (hand control behavior and tactile gestures to `designing-interactions` and motion choreography to `engineering-motion`).
5. **Enforce accessibility baselines in every edit:** Verify every foreground/background pairing unrounded against WCAG 2.2 + APCA (`D16`–`D18`), solid disabled tokens at `opacity: 1` (`D22`), visible `:focus-visible` (`D19`), touch/pointer targets (`D20`), semantic HTML/ARIA (`D27`), and non-color status cues (`D31`).
6. **Synchronize & verify honestly:** Re-run `adopt` (updating SHA-256 digests) and `python ../using-morpho/scripts/morpho.py validate --workdir <dir> --scope all`. Keep unexecuted `browser`, `manual`, and `native` (iOS/Android/VoiceOver/TalkBack) checks explicitly `unverified` (`P06`).

## Common Mistakes

| Rationalization / Mistake | Binding Rule |
| :--- | :--- |
| "Skip `adopt` and write conventions in `README.md`" | Sync `adoption-baseline.md` + `registry.json` (`systemState: "adopted"`). |
| "Add bolder boxes and louder colors to fix a flat UI" | Quiet competing chrome first; design in grayscale and refine spacing/hierarchy. |
| "Use pure `#000000` with `#FFFFFF` body text and heavy drop shadows in dark mode" | Use tinted deep neutral grounds + lightness elevation steps verified against WCAG + APCA. |
| "Report native SwiftUI/Kotlin or browser focus verified from static edits" | Static inspection proves `static` only; keep unrun `browser`/`manual`/`native` checks `unverified` (`P06`). |

REQUIRED BACKGROUND: `using-morpho`
