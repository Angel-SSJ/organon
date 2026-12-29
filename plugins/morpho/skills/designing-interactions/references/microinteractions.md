# Microinteractions Architecture & Control State Engineering

Platform-agnostic microinteraction framework distilled from Dan Saffer's *Microinteractions* and integrated with Morpho's accessibility (`D19`–`D22`, `D31`, `M06`) and interaction rules (`I01`–`I06`, `E03`).

## 1. The Four-Part Structure

Every contained interaction (toggle, button, form field, pull-to-refresh, notification, swipe action, inline edit) consists of four engineered parts:

1. **Triggers (`I01`):** Manual (tap, click, keyboard, drag/swipe) or system-initiated (threshold, timer, incoming event, error). A trigger MUST communicate three things: **that it exists**, **what it does**, and **what state it is in** (`default`, `hover`, `focus-visible`, `active/pressed`, `disabled` [solid `D22`], `loading`). Pair every invisible gesture trigger with an explicit visible control and keyboard/single-pointer fallback (`M06`).
2. **Rules (`I02`, `I03`, `I06`):** Define what happens once triggered—sequence, constraints, processing, concurrency, and termination. Derive rules from the user goal and platform conventions; never drop typed characters silently or silently rewrite user values.
3. **Feedback (`I02`, `D31`, `E03`):** Communicates the rules immediately (`<= 100ms` for direct manipulation) using the smallest signal noticed in the real context (prefer animating/updating the control itself over spawning noisy toasts). Scale feedback to event significance, pair primary channel with a non-color/non-sound secondary cue, and keep progress honest (`E03`).
4. **Loops & Modes (`I05`):**
   - **Loops:** *Open loops* run on schedule without sensing outcome; *closed loops* adapt to observed feedback. **Long loops** mature the interaction over repeated uses via **progressive reduction** (fade onboarding hints after mastery; never escalate nagging notifications, `E01`).
   - **Modes:** Forks where the same input produces a different outcome (view vs. edit, select mode). Minimize modes; when unavoidable, make the active mode and its exit unmistakable (`I05`).

## 2. Complete Control State Matrix (`I02`)

Before implementing any stateful or async control, settle every relevant row (merging identical rows cleanly):

| State | Required Visual, Copy & Behavioral Contract |
| :--- | :--- |
| **Rest** | Clear affordance, distinct from static labels (`I01`, `I06`) |
| **Press / Focus** | Immediate acknowledgment (`<= 100ms`), visible `:focus-visible` (`D19`) |
| **Waiting (fast)** | Disable duplicate submission cleanly or coalesce via idempotency key; never claim `"Saved"` before confirmation |
| **Slow wait (`> 400ms` / `> 1s` / `> 10s`)** | Distinct loading cue (`> 400ms`), honest progress bar (`> 1s`), percentage/step + cancel/background option (`> 10s`) |
| **Repeat press / double-tap** | Ignore stray duplicate or coalesce safely; never fire duplicate charges or lock the control permanently |
| **Opposite press midway** | Honor cancellation or reversal immediately—never ignore stop/cancel input because an animation is running (`M02`, `M03`) |
| **Done (confirmed)** | Explicit confirmation signal distinct from error cues; reserve optimistic instant-done strictly for low-stakes, easily reversible actions (e.g., bookmark/like) |
| **Refused (4xx / domain rule)** | Specific inline explanation of what was refused + how to fix; preserve user input (`B02`, `I03`) |
| **No answer (timeout / offline / 5xx)** | Treat outcome as **unknown**—NEVER say `"Not saved"` or `"Failed"` when server commit is unconfirmed; retry safely with the same idempotency key stored before first send (`I02`) |
| **Partial reversal / late Undo** | Match Undo strictly to what is still reversible; state clearly what stands and what the user does next (`I04`) |
| **Leave & return / reload** | Clear stale flags so returning never locks the control or swallows a legitimate first press |

## 3. Input Validation, Undo & Confirmation Discipline (`I03`, `I04`)

- **Ask about odd input; block only impossible input (`I03`):** Never show validation errors while the user is still typing. Validate on blur or submit; if a likely typo is detectable (*"Did you mean gmail.com?"*), suggest it without silently changing it; keep recovery guidance visible while editing; put the safe/non-destructive option where a stray double-press cannot confirm accidentally.
- **Undo over routine confirmations (`I04`):** Prefer Undo for reversible actions (users dismiss routine `"Are you sure?"` prompts on autopilot). Reserve confirmation dialogs for rare irreversible actions, naming the exact consequence and labeling both confirm and safe-exit buttons with concrete verbs (`ux-copy.md`).
- **Safe-side signal assignment:** If a user misses part of a signal, the ambiguity must fail safe (assuming an irreversible/active state is still on rather than falsely assuming it stopped). Keep clear separation between sequential signals so two cues do not merge into a confusing third cue.

## 4. Signature Moments & Simplification

- **Signature moments:** Invest in at most 1–2 frequent, visible brand-aligned interactions (functional first, delightful second). Apply the **Removal Test**: if users would not miss it, it is decoration, not signature. Never trap or delay user input behind a celebration (`M05`).
- **Reduce & simplify:** If a microinteraction needs written instructions, simplify it first. Use smart defaults that serve the user (never dark defaults, `E03`) and collapse multi-step configuration into single confident actions where safe.
