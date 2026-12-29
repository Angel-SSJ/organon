# UX Copy & Microcopy Guidelines

Shared microcopy, voice-and-tone, and localization reference for `ux-copy`, `ux-design` (`content-and-feedback.md`), and `design-engineering`.

## 1. Context Inputs

Gather before writing or reviewing copy (state assumptions explicitly when any input is missing; ask at most one targeted question only if a missing constraint changes the copy materially):

- **Context:** Screen, component, user flow, or trigger.
- **User state:** What the user is trying to accomplish and their likely emotional state (rushed, uncertain, frustrated, celebratory).
- **Voice & tone:** Brand voice baseline (e.g., formal, professional-warm, concise-technical, reassuring).
- **Constraints:** Character or line budgets, narrow mobile/RTL viewports, platform conventions (web, Android, iOS), or legal/domain rules (`B02`).

## 2. Core Principles

1. **Clear:** State the exact meaning without jargon, internal error codes, or ambiguity.
2. **Concise:** Use the fewest words that preserve full meaning and safe decision-making.
3. **Consistent:** Use the same term for the same concept, object, and action across the product.
4. **Useful:** Every word should help the user decide, act, or recover.
5. **Human:** Write like a calm, helpful person—never robotic, blaming, or overly cute during failure.

## 3. Copy Patterns

| Element | Required Structure | Good Example | Anti-Pattern |
| :--- | :--- | :--- | :--- |
| **CTA** | Start with a specific verb + concrete object/outcome matching what happens next | `Create workspace`, `Save changes`, `Download report` | `Submit`, `OK`, `Click here`, `Continue` on a billing charge without disclosure |
| **Error message** | **What happened + Why + How to fix** (never blame the user; preserve entered data per `B02`) | `Payment declined. Your bank declined this card. Try a different card or contact your bank.` | `Error 402: Payment failed`, `Invalid input` |
| **Empty state** | **What this is + Why it is empty + How to start** | `No projects yet. Create your first project to organize tasks with your team.` | `0 results found`, `Nothing here` |
| **Confirmation dialog** | Explicit action in title + concrete consequence (`This can't be undone`) + **action-labeled buttons** for both confirm and safe exit | Title: `Delete 3 archived projects?` / Buttons: `Delete 3 projects` and `Keep projects` | `Are you sure?` with `OK` / `Cancel` |
| **Tooltip** | Short clarification of non-obvious behavior or icon meaning; never repeat the visible label | `Exports filtered rows as CSV` | `Save button — click to save` |
| **Loading state** | Set expectation and reduce anxiety without faking progress | `Importing 42 contacts...` | `Please wait...` on long multi-step work |
| **Onboarding** | Progressive disclosure—one concept and one clear next action per step | `Name your workspace` -> `Invite teammates (optional)` | Dumping every setting on step 1 |

## 4. Adaptive Voice & Tone Matrix

Keep brand voice stable while adapting tone to the user's state:

| State | Tone | Guidance |
| :--- | :--- | :--- |
| **Success** | Warm, confirming, restrained | Confirm the completed outcome clearly without over-celebrating routine tasks. |
| **Error** | Calm, empathetic, actionable | Acknowledge the block, reassure if no charge/data loss occurred, and give the concrete recovery path. |
| **Warning** | Direct, clear, non-alarmist | State what is at risk and what happens if the user proceeds. |
| **Neutral** | Informative, scannable, concise | State facts, limits, and labels plainly. |

## 5. Required Output Shape

Every `ux-copy` deliverable (standalone or review) MUST include these four sections in order:

```markdown
## UX Copy: [Context]

### Recommended Copy
- **[Element]**: `[Copy]`

### Alternatives
| Option | Copy | Tone | Best For |
| :--- | :--- | :--- | :--- |
| A | [Copy] | [Tone] | [When to use] |
| B | [Copy] | [Tone] | [When to use] |
| C | [Copy] | [Tone] | [When to use] |

### Rationale
[Tie choices to user state, clarity, action-orientation, and any domain/layout constraints.]

### Localization Notes
[Character expansion (~30–40% for German/French/Spanish), pluralization/ICU variables, idioms to avoid, RTL or cultural notes.]
```

When reviewing multiple elements in one request, keep the `Alternatives` table concise (covering the primary/highest-risk elements or grouped by element) without dropping `Rationale` or `Localization Notes`.

## 6. Standalone + Connected Context

- **Standalone (default):** Work directly from the user's description, pasted strings, or screenshots.
- **When workspace docs or connected tools are available:** Check existing brand voice guides, terminology glossaries, `docs/morpho/ux/*/content-and-feedback.md`, or linked design screens to match existing product vocabulary and layout character limits. Never invent brand guidelines that were not supplied or observed.
