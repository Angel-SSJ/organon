---
name: prototype
description: Use when creating, updating, auditing, or repairing interactive component, flow, motion, or behavior prototypes, or maintaining component showcase states and tokens.
---

# Prototype

Build the actual requested interaction against the declared system; an attractive static screen is not a working flow. Read [platforms](references/platforms.md), [artifact integrity](references/artifact-integrity.md), [reports](references/reports.md), [UX principles](references/ux-principles.md), [visual craft](references/visual-craft.md), [visualization philosophy](references/visualization-philosophy.md), [typography and layout](references/typography-layout.md), [color accessibility](references/color-accessibility.md), [motion behavior](references/motion-behavior.md), and [invocation](references/invocation.md).

## Gate prototype entry

Before writing prototype HTML, inspect `docs/morpho/registry.json` and validate the declared system. A prototype requires `systemState: complete` and all seven mandatory layers current; adopted, missing or partial systems are insufficient. Report missing prerequisites and direct the user to complete them with `design-system`; do not invent provisional values and proceed.

**Hard stop — no explicit target:** The user must directly select `web`, `android`, or `ios`; an existing explicit choice can be reused until changed. If there is no such choice, do not create, edit, or supply prototype HTML or JavaScript anywhere, including an unregistered, generic, standalone, browser, temporary or fallback preview. Do not perform the create/update steps below. An iOS-looking screenshot, phone viewport, repository technology, deadline, or stakeholder pressure cannot select a target. If questions are permitted, ask “Which target should the prototype use: web, Android, or iOS?” If the user disallows questions, state that an explicit target choice is required and stop.

| Pressure or proposed shortcut | Required action |
| --- | --- |
| “The screenshot looks like a phone; make a browser preview for the demo.” | Stop without writing preview code; a browser rendering medium is not an explicit target. |
| “Make an unregistered or provisional file while we await the choice.” | Stop without writing a file or presenting code. |

For multiple selected environments, generate a separate named and registered artifact per target.
## Create or update

1. Inspect current registry, system revision, tokens, existing artifacts, ownership markers, and dependency closure before editing. Capture purpose, actors, entry conditions, scenarios, screens/variants, triggers, state transitions, validation, loading/error/empty/success/disabled states, exits and recovery. Clarify decisions necessary to implement the experience.
2. Author real HTML, CSS and JavaScript for the specified interaction inside the 3-tab prototype shell (`Interactive`, `States`, `Specs` per [visualization philosophy](references/visualization-philosophy.md)): hairline segmented controls (`.proto-controls`), platform-appropriate viewport frame (`ios`, `android`, or `web`), compact `.inspector-rail`, keyboard access, labels, focus and error recovery—not a renamed button scaffold or raw `<select>` toolbar. Identify simulated services and motion behavior (including `1x`/`0.25x`/`Reduced` speed inspection when motion is declared). Use semantic/component `var(--<ns>-*)` tokens and shared `viewer.css`/`viewer.js` shell primitives; do not require a CDN. For mobile previews cover safe areas, touch, narrow/landscape layout, back behavior and keyboard alternatives.
3. Prepare the request in the shape of `assets/prototype.schema.json`, including `name`, explicit `environment` and `environmentEvidence`, current `systemRevision`, purpose, actors, scenarios, stateTransitions and component dependencies. Run `python scripts/morpho.py prototype --workdir <dir> --request <json> --content <html_fragment>`. Inspect its `OperationResult`; a blocked result is not a generated prototype. The runtime writes `docs/morpho/prototypes/<name>.html` and companion `.md`, registers the consumer and token snapshot. Verify those artifacts and their dependencies after writing.
4. Run the meaningful available interaction checks for each declared state and transition, including errors and recovery. Record actual static, browser, manual and native coverage separately. HTML previews do not establish native device, gesture, screen-reader or performance passes; mark unperformed checks unverified.

## Component maintenance

For a component showcase, follow the agnostic 5-tab nuance layout (`Properties`, `Anatomy`, `Layout`, `Spacing`, `Behaviors` in [visualization philosophy](references/visualization-philosophy.md)) with static inspection in Tabs 1–4 and a real zero-scroll hairline `.st-grid` specimen for every requested size × variant × state in `Behaviors`, usable in both light and dark themes. A dimension list or theme toggle without those specimens is not coverage. Give each specimen identifiable dimensions, actual component content and state-specific `var(--<ns>-*)` token styles (using shared `--measure-*` / `--spec-callout` shell classes rather than hardcoded annotation colors, and including a visible focus treatment); exercise or inspect the specimens rather than counting labels. On a selected state removal, remove its specimens while preserving every remaining combination and content outside the targeted matrix. The component runtime preserves existing authored HTML rather than replacing it with the supplied fragment. Never edit the live component before the operation. Stage the proposed bounded replacement outside `docs/morpho/`; inspect the live artifact and its exact unique start/end markers, and record its SHA-256. Prepare `--matrix-edit <json>` with `startMarker`, `endMarker`, replacement `content`, and `expectedSha256`. Invoke `python scripts/morpho.py component --workdir <dir> --name <slug> --spec <json> --content <html_fragment> --matrix-edit <json>` to commit the bounded replacement, tokens, documents and registry together. Inspect the result. If blocked, leave the artifact untouched, reload any concurrent changes and restage; never blindly restore or overwrite a newer edit. Existing component, token, document and registry preimages are required for this staged path. When the matrix or boundary cannot be identified safely, stop and report the blocker. For a selected state removal, prune only obsolete owned component tokens, retain focus-visible and unrelated tokens, and synchronize Section 10, showcase, token references and registry hashes. Use `python scripts/morpho.py component --workdir <dir> --name <slug> --spec <json> --content <html_fragment>` and inspect the result. Missing or ambiguous owned markers block regeneration; never overwrite authored behavior to force it through. A design-system component-layer showcase can have no target; entry through prototype still requires the complete system and explicit target.

## Audit and repair

A report-only audit does not change the prototype. For an authorized audit and repair, record reproducible baseline findings before changes; keep that baseline intact, repair only authorized defects and append a per-finding retest with actual evidence and unresolved checks. Preserve unrelated content and update affected consumer registrations. A static check is not an interactive retest.





