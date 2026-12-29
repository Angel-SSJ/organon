# UX Principles & Contextual Heuristics

Shared user-experience principles across design systems, components, prototypes, and UX design workflows.

## 1. Core UX Quality Principles

1. **Task Clarity:** Align screen structure, copy, and primary calls to action with the user's immediate goal and entry condition. State clearly what happens next and what is irreversible.
2. **Familiar Affordances (`D27`):** Use native semantic controls (`<button>`, `<a href>`, `<input>`, `<select>`, `<label>`) whose appearance matches their behavior. Never disguise static blocks as buttons or links as plain text without clear affordance.
3. **Recognition Over Recall:** Keep active state, required input format, units, and navigation context visible. Do not force users to remember hidden codes, syntax, or values from prior screens.
4. **Visual Hierarchy & Grouping:** Group related fields and actions with proximity, surface contrast, and clear headings so users scan relationships immediately. Separate primary confirmation from destructive actions.
5. **Progressive Disclosure:** Present essential controls first and disclose advanced configuration, secondary filters, or diagnostics on demand without hiding critical constraints.
6. **Error Prevention & Recovery (`B02`):**
   - Prevent predictable errors with clear constraints, sensible input types, and confirmation on destructive actions.
   - Preserve user-entered data when validation fails; attach specific, actionable recovery guidance to the offending field.
   - Distinguish **valid domain validation rejections** (e.g., rejecting an expired date or out-of-range quantity while preserving layout) from UI defects (`B02`).
7. **Truthful System Feedback:** Loading, saving, empty, partial, offline, disabled, and error states must reflect actual system state. Never fake completion, hide failed saves, or leave interactive controls visually ambiguous.

## 2. Contextual UX Laws (Heuristics, Not Rigid Quotas)

Apply classic UX laws as **contextual heuristics**, never as mechanical rules divorced from task frequency or domain structure:

| Law | Principle | Contextual Application | Anti-Pattern to Avoid |
| :--- | :--- | :--- | :--- |
| **Hick's Law** | Decision time increases logarithmically with choice count and uncertainty | Group, categorize, or progressively disclose large option sets; keep primary paths scannable | Inventing arbitrary caps such as "menus must never exceed 5 items" when flat lists are faster to scan |
| **Fitts's Law** | Acquisition time depends on distance to target and target width/height | Keep frequent controls comfortably sized (`>= 24x24px` AA, `>= 44x44px` AAA, `D20`) and close to related context; add distance before destructive actions | Shrinking dense toolbar buttons below minimum hit targets or placing "Delete" adjacent to "Save" |
| **Miller's Law** | Working memory holds roughly 4–7 conceptual chunks at once | Chunk dense forms, tables, and summaries into scannable sections with clear labels | Treating chunking as a hard cap of 7 table rows, 7 filters, or 7 navigation links |
| **Jakob's Law** | Users spend most time in other products and transfer mental models | Follow platform and web conventions for navigation, shortcuts, form submission, and dismissal | Reinventing standard scroll, back, or dialog dismissal behavior without strong evidence |
| **Tesler's Law** | Every domain has irreducible complexity that sits with either the system or the user | Absorb formatting, defaults calculation, and safe validation in the system when deterministic; never drop mandatory user decisions (`D01`–`D04`, `P02`) | Guessing required brand/platform choices on the user's behalf under time pressure |

## 3. Evidence & Conceptual Independence (`U01`–`U04`)

- **Claim classification (`U01`):** Distinguish `observed` (verified in repo/runtime), `supplied` (stated by user/spec), `inferred` (derived logically), and `hypothesis` (unverified assumption). Every `observed` or `supplied` claim MUST link to resolvable `sourceRecords` IDs.
- **No fabricated research (`U02`):** Never invent participant counts, interview quotes, SUS scores, or completion rates in research plans or syntheses.
- **Conceptual UX independence (`U03`):** Conceptual UX artifacts (problem framing, IA, user journeys, flows, usability study plans) do not require a complete visual design system before work begins; visual prototypes (`P01`) do.
- **Traceability (`U04`):** Link acceptance criteria to declared tasks, expected behaviors, verification methods, and evidence IDs.
