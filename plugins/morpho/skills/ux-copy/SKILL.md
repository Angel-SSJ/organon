---
name: ux-copy
description: Use when writing or reviewing interface microcopy, CTAs, error messages, empty states, confirmation dialogs, tooltips, loading states, onboarding text, voice-and-tone alignment, or localization notes.
---

# UX Copy

Write or review interface microcopy for any screen, flow, or state. Read [ux-copy.md](references/ux-copy.md), [copy-craft.md](references/copy-craft.md), [ux-principles.md](references/ux-principles.md), [invocation.md](references/invocation.md), and [migration.md](references/migration.md). Read [platforms.md](references/platforms.md) when platform conventions or character budgets matter.

## Mode & Scope

- **Default mode is read-only proposal/review:** Recommend copy, alternatives, rationale, and localization notes without modifying application files or `docs/`.
- **Authorized edit mode:** Modify source files or `docs/morpho/ux/<workId>/content-and-feedback.md` only when the user explicitly authorizes edits within a named scope. Preserve existing stack, i18n keys, and valid domain validation rules (`B02`).

## Workflow

1. Identify the context (screen, flow, component), user state (goal and emotion), target tone, and constraints (character/line budgets, platform, legal/domain rules). Check existing workspace terminology, brand voice docs, or connected design/knowledge sources when available; otherwise operate 100% standalone without inventing brand rules.
2. Apply the five principles (Clear, Concise, Consistent, Useful, Human) and the element-specific patterns in [ux-copy.md](references/ux-copy.md):
   - **CTAs:** start with a specific verb matching the real outcome.
   - **Errors:** include **What happened + Why + How to fix** without blaming the user.
   - **Empty states:** include **What this is + Why it is empty + How to start**.
   - **Confirmation dialogs:** state the explicit action and consequence, and label both confirm and safe-exit buttons with concrete actions (never vague `OK` / `Cancel`).
3. Adapt tone to system state (Success, Error, Warning, Neutral) while keeping product terminology consistent. Apply [copy-craft.md](references/copy-craft.md) to eliminate 1st/2nd-generation AI slop words, stock phrases, self-praise virtue words, default AI cast names, and template residue, respecting the Fact Sheet (`U01`–`U02`), Voice Card, and Device Budget. When auditing an existing HTML, Markdown, or text file, run `python scripts/morpho.py lint-copy --file <path> [--workdir <dir>] [--brand-word <word>]` (read-only).
4. Deliver the response in the required four-part shape from [ux-copy.md](references/ux-copy.md):
   - **Recommended Copy**
   - **Alternatives** (Options A/B/C with Tone and Best For)
   - **Rationale**
   - **Localization Notes** (expansion budget, pluralization, idioms, RTL/cultural considerations)
5. Even when the user asks for a quick or brief replacement, keep the four sections compact rather than dropping the error recovery explanation, action-labeled confirmation buttons, rationale, or localization risks.

## Common Mistakes

| Mistake | Binding Rule |
| :--- | :--- |
| Using `Submit`, `OK`, or `Cancel` on critical actions | Label buttons with the concrete action and safe exit (`Delete key` / `Keep key`, `Save changes`). |
| Writing an error that omits why it failed or how to recover | Always structure errors as What happened + Why + How to fix. |
| Skipping Alternatives, Rationale, or Localization Notes under brevity pressure | Keep each section concise (1–3 lines), never omit them. |
| Editing application code when the user only asked for copy review | Stay read-only unless edits to a specific scope are explicitly authorized. |
| Inventing billing guarantees, trial terms, or brand rules not given | Mark unconfirmed product/legal specifics as placeholders or assumptions. |
