# Morpho (`morpho`)

Fifteen-command UI/UX, UX copy, design system, HTML prototype, motion engineering, and boundary stress-testing suite (`v0.1.0`).

## Included Commands

- `design-system`: Whole-system or selected-layer creation, cascade updates, read-only audits, and component-layer maintenance.
- `prototype`: Explicit platform-gated (`web` | `android` | `ios`) HTML prototypes and component showcase matrices.
- `design-engineering`: Stack-neutral UI/UX implementation, existing-app adoption, and standalone accessibility auditing.
- `ux-design`: Integral UX framing, journeys, information architecture, flows, content/feedback states, usability study plans, interview guides, and evidence-based research synthesis.
- `ux-copy`: Write or review interface microcopy, CTAs, error messages, empty states, confirmation dialogs, voice/tone alternatives, and localization notes.
- `animation-vocabulary`: Read-only motion terminology lookup and next-command routing.
- `using-morpho`: Read-only router recommending the best command or short sequence for a task.
- `animate`: Implement one purposeful, interruptible, reduced-motion-safe motion interaction.
- `choreograph`: Coordinate multi-element sequences with dependency graphs and immediate usability.
- `apple-design`: Direct-manipulation gestures, springs, reduced transparency/motion, and platform-honest accessibility parity.
- `review-animations`: Read-only motion review with evidence-based verdict and unchanged source.
- `find-opportunities`: Read-only scan for high-leverage motion opportunities vs. tasks that stay instant.
- `improve-animations`: Motion audit, actionable plan, authorized repair, baseline preservation, and per-finding retest.
- `remove-animations`: Subtractive motion removal preserving semantic feedback, cleanup, focus, and shared token consumers.
- `break-ui`: Worst-case realistic UI boundary stress testing, reproduction, fix, and ordinary-input regression retest.

## Static Package Validation

```bash
python scripts/validate-package.py --self-test
```

## Installation in Antigravity

```bash
agy plugin validate ./plugins/morpho
agy plugin install ./plugins/morpho
```
