---
name: writing-ux-copy
description: Use when writing or reviewing interface microcopy, CTAs, error messages, empty states, confirmation dialogs, tooltips, loading states, onboarding text, voice-and-tone alignment, anti-slop copy linting, or localization notes.
---

# Writing UX Copy

Write or review interface microcopy for any screen, flow, or state. Read kernel references [ux-copy.md](../using-morpho/references/ux-copy.md), [copy-craft.md](../using-morpho/references/copy-craft.md), [ethical-ux.md](../using-morpho/references/ethical-ux.md), [ux-principles.md](../using-morpho/references/ux-principles.md), [invocation.md](../using-morpho/references/invocation.md), and [platforms.md](../using-morpho/references/platforms.md).

## Mode & Scope

- **Default mode is strictly read-only proposal/review (`D30`):** Recommend copy, alternatives, rationale, and localization notes without modifying application files or `docs/`.
- **Authorized edit mode:** Modify source files or `docs/morpho/ux/<workId>/content-and-feedback.md` only when the user explicitly authorizes edits within a named scope. Preserve existing stack, i18n keys, and valid domain validation rules (`B02`).

## Workflow

1. **Establish context & constraints:** Identify screen/flow/component, user goal and emotional state, target brand voice, character/line budgets, platform conventions, and legal/domain rules. Check workspace terminology, brand voice docs, or `docs/morpho/ux/*/content-and-feedback.md` when present; otherwise operate 100% standalone without inventing brand guarantees, reply SLAs, or billing terms (`U01`–`U02`).
2. **Apply core copy principles & element patterns ([ux-copy.md](../using-morpho/references/ux-copy.md)):**
   - **Clear, Concise (Krug brevity), Consistent, Useful, Human:** Cut happy talk and fluff while **never** omitting prices, recurring terms, consequences, or exclusions (`E02`).
   - **CTAs:** Specific verb + concrete outcome matching reality (never `Submit`, `OK`, `Click here`).
   - **Errors:** **What happened + Why + How to fix**, placed beside the field, preserving user input, zero user blame.
   - **Unknown outcomes (`I02`):** Distinguish timeouts / lost connection from confirmed rejections—never label an unknown server outcome `"Not saved"` or an unconfirmed write `"Saved"`.
   - **Empty states:** **What this is + Why it is empty + How to start**.
   - **Confirmation dialogs & Undo (`I04`):** Reserve confirmations for rare irreversible actions (prefer Undo otherwise); state the exact consequence and label both buttons with concrete actions (`Delete 3 projects` / `Keep projects`, never `OK` / `Cancel`).
   - **Ethical guardrails (`E02`):** Zero confirm-shaming, false urgency, or deceptive framing.
3. **Eliminate AI slop & lint deterministically ([copy-craft.md](../using-morpho/references/copy-craft.md)):** Ground editorial/product copy in a Fact Sheet (`U01`–`U02`), define a Voice Card, respect the Device Budget, and strip 1st/2nd-gen AI hype words, virtue words, stock phrases, default AI cast names, and template residue. When auditing an existing HTML, Markdown, or text file, run the read-only offline linter:

```bash
python ../using-morpho/scripts/morpho.py lint-copy --file <path> [--workdir <dir>] [--brand-word <word>]
```

4. **Deliver the required four-part output ([ux-copy.md](../using-morpho/references/ux-copy.md)):**
   - **Recommended Copy**
   - **Alternatives** (Options A/B/C with Tone and Best For)
   - **Rationale**
   - **Localization Notes** (30–50% expansion budget, pluralization/ICU variables, idioms, RTL/cultural considerations)
   Even under brevity pressure, keep all four sections compact (1–3 lines) rather than dropping error recovery, action-labeled confirmation buttons, rationale, or localization notes.

## Common Mistakes

| Mistake | Binding Rule |
| :--- | :--- |
| Using `Submit`, `OK`, or `Cancel` on critical actions | Label buttons with concrete action and safe exit (`Delete key` / `Keep key`). |
| Calling a timeout `"Not saved"` or `"Approved"` before human review | Keep every status line true on every path (`I02`, `I04`). |
| Cutting pricing/terms to make copy shorter | Brevity never justifies omitting material disclosures (`E02`). |
| Editing code during a copy review request | Stay strictly read-only unless edits to a named scope are authorized. |
| Inventing trial terms, reply SLAs, or testimonials | Mark unconfirmed specifics as placeholders/assumptions (`U01`–`U02`). |

REQUIRED BACKGROUND: `using-morpho`
