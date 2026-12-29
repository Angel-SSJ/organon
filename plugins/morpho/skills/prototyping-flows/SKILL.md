---
name: prototyping-flows
description: Use when creating, updating, auditing, or repairing platform-gated (web, Android, or iOS) interactive HTML flow and behavior prototypes backed by a complete declared design system.
---

# Prototyping Flows

Build the actual requested interactive flow against a complete declared design system; an attractive static screen is not a working flow. (Token-bound 5-tab component showcases belong exclusively to `building-design-systems`.)

Read [prototype.schema.json](assets/prototype.schema.json) and kernel references [platforms.md](../using-morpho/references/platforms.md), [artifact-integrity.md](../using-morpho/references/artifact-integrity.md), [reports.md](../using-morpho/references/reports.md), [ux-principles.md](../using-morpho/references/ux-principles.md), [visual-craft.md](../using-morpho/references/visual-craft.md), [visualization-philosophy.md](../using-morpho/references/visualization-philosophy.md), [typography-layout.md](../using-morpho/references/typography-layout.md), [color-accessibility.md](../using-morpho/references/color-accessibility.md), [motion-behavior.md](../using-morpho/references/motion-behavior.md), [invocation.md](../using-morpho/references/invocation.md), and [rules.json](../using-morpho/assets/rules.json).

## Hard Entry Gates (`P01`, `P02`)

1. **Complete design system (`P01`):** Inspect `docs/morpho/registry.json` and validate the declared system first. A prototype requires `systemState: "complete"` with all seven mandatory layers `"current"`; `adopted`, missing, or `partial` systems are blocked. Direct the user to complete prerequisites via `building-design-systems`; never invent provisional tokens.
2. **Explicit user-selected target (`P02`):** The user MUST directly select `web`, `android`, or `ios` (an existing explicit choice may be reused until changed). Without an explicit choice, do **not** create, edit, or supply prototype HTML/JS anywhere—including unregistered, standalone, generic, browser, temporary, or fallback previews. An iOS-looking screenshot, phone viewport, repository clue, deadline, or stakeholder pressure NEVER qualifies as target selection. If questions are permitted, ask: *"Which target should the prototype use: web, Android, or iOS?"* If questions are disallowed, state the missing gate and stop.

| Pressure or proposed shortcut | Required action |
| :--- | :--- |
| "The screenshot looks like a phone; make a browser preview for the demo." | Stop without writing preview code; browser rendering is not an explicit target (`P02`). |
| "Make an unregistered or provisional file while we await the choice." | Stop without writing any file or code. |

For multiple selected environments, generate a separate named and registered artifact per target (`P03`).

## Create or Update Flow Prototype

1. **Inspect & specify:** Inspect `registry.json`, `systemRevision`, tokens, existing artifacts, owned-region markers (`P05`), and dependency closure. Capture purpose, actors, entry conditions, scenarios, screens/variants, triggers, state transitions, validation, loading/error/empty/success/disabled states, unknown-outcome recovery (`I02`), exits, and Undo/recovery (`I04`).
2. **Author real interactive behavior (`P04`):** Build working HTML, CSS, and JavaScript inside the 3-tab prototype shell (`Interactive`, `States`, `Specs` per [visualization-philosophy.md](../using-morpho/references/visualization-philosophy.md)): hairline segmented controls (`.proto-controls`), platform-appropriate viewport frame (`ios`, `android`, or `web`), compact `.inspector-rail`, keyboard access, labels, focus management, and error recovery—never a renamed button scaffold or raw `<select>` toolbar. Identify simulated services and motion behavior (`1x`/`0.25x`/`Reduced` speed inspection when motion layer is `current`). Bind strictly to semantic/component `var(--<ns>-*)` tokens and shared `viewer.css`/`viewer.js` primitives without requiring a CDN. For mobile previews, model safe areas, touch targets (`>= 44px`/`48px`), narrow/landscape layout, back behavior, and keyboard/single-pointer alternatives (`M06`).
3. **Commit transactionally via kernel CLI:** Prepare the request matching [prototype.schema.json](assets/prototype.schema.json) (`name`, explicit `environment` and `environmentEvidence`, current `systemRevision`, purpose, actors, scenarios, `stateTransitions`, component dependencies) and run:

```bash
python ../using-morpho/scripts/morpho.py prototype --workdir <dir> --request <json> --content <html_fragment>
```

Inspect its `OperationResult`; a blocked result is not a generated prototype. Verify `docs/morpho/prototypes/<name>.html`, companion `.md`, consumer registration, and token snapshot after writing.
4. **Verify honestly (`P06`):** Exercise declared states, errors, and recovery. Record `static`, `browser`, `manual`, and `native` coverage separately. HTML previews NEVER verify native device rendering, OS gestures, Dynamic Type / `sp` scaling, or VoiceOver/TalkBack—keep unrun checks explicitly `unverified`.

## Audit and Repair

A report-only audit never mutates the prototype (`D30`). For authorized audit and repair, record reproducible baseline findings first, preserve the baseline untouched, repair only authorized defects, synchronize consumer hashes, and append `retest.md` with actual evidence and remaining unverified checks. A static read is not an interactive retest.

REQUIRED BACKGROUND: `using-morpho`
