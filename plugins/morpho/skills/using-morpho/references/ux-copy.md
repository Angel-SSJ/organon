# UX Copy & Microcopy Guidelines

Shared microcopy, voice-and-tone, brevity, and localization reference for `writing-ux-copy`, `designing-experiences` (`content-and-feedback.md`), and `crafting-interfaces`. Pair with [copy-craft.md](copy-craft.md) and [ethical-ux.md](ethical-ux.md).

## 1. Context Inputs

Gather before writing or reviewing copy (state assumptions explicitly when any input is missing; ask at most one targeted question only if a missing constraint changes the copy materially):

- **Context:** Screen, component, user flow, or trigger.
- **User state:** What the user is trying to accomplish and their likely emotional state (rushed, uncertain, frustrated, celebratory).
- **Voice & tone:** Brand voice baseline (e.g., formal, professional-warm, concise-technical, reassuring).
- **Constraints:** Character or line budgets, narrow mobile/RTL viewports, platform conventions (web, Android, iOS), or legal/domain rules (`B02`).

## 2. Core Principles (Including Krug Brevity & State Honesty)

1. **Clear:** State exact meaning without jargon, internal error codes, or ambiguity (`Sign in` not `Authenticate`, `Remove` not `Disassociate`).
2. **Concise (Omit Needless Words):** Cut "happy talk" (*"Welcome to our platform!"*), redundant instructions that repeat what the UI already shows, and polite fluff (*"Please kindly note that..."*). **Ethical boundary (`E02`):** Brevity must NEVER omit prices, recurring terms, consequences, or what is excluded—even when the screen gets longer.
3. **Consistent:** Use one term per concept, object, and action across the product (never mix `Projects` and `Workspaces` or `Delete` / `Remove` / `Trash` for the same action).
4. **Useful & State-Accurate (`I02`, `I04`):** Every status line must be true on every path that reaches it (`"Posted"` ≠ `"Delivered"`, `"Saving..."` ≠ `"Saved"`, timeout/no-answer ≠ `"Not saved"`). Never say `"Approved"` when human review is still pending.
5. **Human & Non-Manipulative (`E02`):** Write like a calm, helpful person—never robotic, blaming, overly cute during failure, or guilt-tripping (zero confirm-shaming).

## 3. Copy Patterns

| Element | Required Structure | Good Example | Anti-Pattern |
| :--- | :--- | :--- | :--- |
| **CTA** | Start with a specific verb + concrete object/outcome matching what happens next | `Create workspace`, `Save changes`, `Download report` | `Submit`, `OK`, `Click here`, `Continue` on a billing charge without disclosure |
| **Error message** | **What happened + Why + How to fix** (never blame the user; preserve entered data per `B02`; place beside the offending field) | `Payment declined. Your bank declined this card. Try a different card or contact your bank.` | `Error 402: Payment failed`, `Invalid input` |
| **Unknown outcome / timeout** | State that the result is unconfirmed + safe next step (never claim `"Not saved"` when server outcome is unknown, `I02`) | `Connection timed out. We couldn't confirm whether your payment went through. Check your activity before trying again.` | `Payment failed. Try again.` (risks double charge) |
| **Empty state** | **What this is + Why it is empty + How to start** | `No projects yet. Create your first project to organize tasks with your team.` | `0 results found`, `Nothing here` |
| **Confirmation dialog** | Explicit action in title + concrete consequence (`This can't be undone`) + **action-labeled buttons** for both confirm and safe exit; use only for rare irreversible actions (prefer Undo otherwise, `I04`) | Title: `Delete 3 archived projects?` / Buttons: `Delete 3 projects` and `Keep projects` | `Are you sure?` with `OK` / `Cancel` |
| **Undo notice** | State honestly what was reversed or what remains if partially committed + next step (`I04`) | `Message archived. Undo` / `Email already sent; reply-all notice canceled.` | Promising `"Undone"` after an irreversible external dispatch |
| **Tooltip** | Short clarification of non-obvious behavior or icon meaning; never repeat the visible label | `Exports filtered rows as CSV` | `Save button — click to save` |
| **Loading state** | Set expectation honestly without faking progress (`E03`) | `Importing 42 contacts...` | `Please wait...` on long multi-step work |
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

Every `writing-ux-copy` deliverable (standalone or review) MUST include these four sections in order:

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
[Tie choices to user state, clarity, action-orientation, ethical honesty, and any domain/layout constraints.]

### Localization Notes
[Character expansion (~30–50% for German/Finnish/French/Spanish), pluralization/ICU variables, idioms to avoid, RTL or cultural notes.]
```

When reviewing multiple elements in one request, keep the `Alternatives` table concise (covering the primary/highest-risk elements or grouped by element) without dropping `Rationale` or `Localization Notes`.

## 6. Standalone + Connected Context

- **Standalone (default):** Work directly from the user's description, pasted strings, or screenshots.
- **When workspace docs or connected tools are available:** Check existing brand voice guides, terminology glossaries, `docs/morpho/ux/*/content-and-feedback.md`, or linked design screens to match existing product vocabulary and layout character limits. Never invent brand guidelines, reply-time SLAs, or billing terms that were not supplied or observed (`U01`–`U02`).
