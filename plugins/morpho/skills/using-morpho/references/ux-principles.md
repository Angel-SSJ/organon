# UX Principles, Contextual Laws & Krug Fundamentals

Shared user-experience principles, all ten contextual Laws of UX, Steve Krug's usability fundamentals, and evidence integrity rules (`U01`–`U04`) across Morpho skills.

## 1. Core UX Quality Principles

1. **Task Clarity & Self-Evidence (Krug's First Law — Don't Make Me Think):** Every screen, label, and primary action should be self-evident without forcing users to decode jargon, clever metaphors, or surrounding paragraphs.
2. **Familiar Affordances & Signifiers (`D27`, [cognitive-interaction-model.md](cognitive-interaction-model.md)):** Use native semantic controls whose appearance matches their behavior. Never disguise static blocks as buttons or hide interactive triggers without clear signifiers.
3. **Recognition Over Recall:** Keep active state, required input format, units, and navigation context visible. Do not force users to memorize codes, syntax, or prior-screen values.
4. **Scanning, Satisficing & Visual Hierarchy:** Users scan (they do not read walls of text), satisfice (they pick the first reasonable option), and muddle through. Group related fields with proximity, surface contrast, and clear headings; separate primary confirmation from destructive actions.
5. **Progressive Disclosure & Clarity Over Click Count:** Show essential controls first and disclose advanced configuration on demand. Three mindless, confident clicks beat one ambiguous click requiring deliberation (never treat "3 clicks" as a mechanical rule, and never add steps to obstruct cancellation — see [ethical-ux.md](ethical-ux.md)).
6. **Error Prevention, Forgiving Input & Recovery (`B02`, `I03`–`I06`):**
   - Prevent slips and mistakes via natural constraints, sensible defaults, and Undo rather than routine "Are you sure?" prompts.
   - Never display validation errors while users are still typing; validate on blur/submit and reward early as soon as a field becomes valid.
   - Preserve user-entered data on failure, attach actionable recovery next to the offending field, and distinguish **valid domain rejections** (`B02`, non-defect) from UI defects.
7. **Truthful System Feedback & Reservoir of Goodwill:** Loading, saving, empty, partial, offline, disabled, and error states must reflect actual system state. Every point of confusion, silent delay, or misleading promise drains the user's reservoir of goodwill.

## 2. Ten Contextual UX Laws (Heuristics, Never Rigid Quotas)

Apply classic UX laws as **contextual heuristics** calibrated to domain structure and interaction frequency—never as arbitrary mechanical caps:

| Law | Principle | Contextual Application | Anti-Pattern to Avoid |
| :--- | :--- | :--- | :--- |
| **Fitts's Law** | Acquisition time increases with distance and shrinks with target size | Size frequent controls comfortably (`>= 24×24px` AA, `>= 44×44px` touch/AAA, `D20`), separate adjacent targets (`>= 8px`), keep primary CTAs near natural focus, and distance destructive actions | Tiny icon-only hit areas or placing `Delete` flush against `Save` |
| **Hick's Law** | Decision time grows logarithmically with choice count and uncertainty | Categorize, filter, or progressively disclose complex option sets; keep modals to one clear decision | Inventing arbitrary caps like "never >5 items" when a flat scannable list is faster |
| **Jakob's Law** | Users spend most time in other products and transfer mental models | Follow platform and web conventions for navigation, shortcuts, back behavior, and dialog dismissal; deviate only with clear evidence | Reinventing standard scroll, close, or back mechanics for novelty |
| **Miller's Law** | Working memory holds roughly 4–7 conceptual chunks at once | Chunk long forms, dense dashboards, and formatted numbers (cards/phones) into scannable groups with clear headers | Treating chunking as a hard cap of 7 table rows or 7 menu links (menus are scanned, not memorized) |
| **Tesler's Law** | Irreducible domain complexity sits either with the system or the user | Absorb deterministic formatting, defaults, and locale detection in the system; never silently guess mandatory user decisions (`D01`–`D04`, `P02`) | Shifting normalization work onto users (e.g., rejecting `"California"` when `"CA"` can be normalized) |
| **Peak-End Rule** | Users judge experiences disproportionately by the peak moment and the ending | Make completion states specific and reassuring (summary, next steps) and ensure error recovery feels calm and supportive | Ending checkout with bare `"Order placed"` or leaving failure states dead-ended |
| **Aesthetic-Usability Effect** | Cohesive, polished interfaces are perceived as more usable and trustworthy | Invest in disciplined spacing, typography, designed loading skeletons, and helpful empty/error states as usability work—not vanity | Shipping unstyled error states or chaotic alignment while claiming "it works functionally" |
| **Von Restorff Effect** | Among similar items, the visually distinct item is noticed and remembered first | Give one primary action unmistakable visual prominence (`filled` > `outlined` > `text`); visually isolate active nav states and key warnings | Styling `Cancel`, `Save Draft`, and `Publish` identically, or shouting with multiple competing accents |
| **Doherty Threshold** | Interaction feels fluent below `~400ms`; beyond that, users perceive lag | Keep direct manipulation `< 100ms`; show loading cues at `> 400ms`, progress bars at `> 1s`, percentages/steps and backgrounding at `> 10s`; use optimistic UI only for low-stakes, easily reversible actions | Letting a button sit silent for 2 seconds after click, or calling an unconfirmed write "Saved" |
| **Postel's Law** | Be liberal in what you accept, strict in what you produce | Accept varied human formats for phones, dates, postal codes, and whitespace; normalize consistently without altering meaning or violating real domain rules (`B02`) | Rejecting `"(555) 123-4567"` because the parser only accepts raw digits |

## 3. Orientation & The Trunk Test (Krug)

On any screen reached directly (deep link, search, notification), a user should answer six orientation questions immediately without guessing:
1. What product/site is this? (clear identity/logo)
2. What screen/page am I on? (heading matching the clicked link)
3. What are the major sections? (consistent primary navigation)
4. What are my options at this level? (local navigation / clear primary & secondary actions)
5. Where am I in the hierarchy? ("you are here" nav highlight or breadcrumb)
6. How do I search or escape? (visible search when applicable, clear back/close exit)

## 4. Evidence & Conceptual Independence (`U01`–`U04`)

- **Claim classification (`U01`):** Distinguish `observed` (verified in repo/runtime), `supplied` (stated by user/spec), `inferred` (derived logically), and `hypothesis` (unverified assumption). Every `observed` or `supplied` claim MUST link to resolvable `sourceRecords` IDs.
- **No fabricated research (`U02`):** Never invent participant counts, interview quotes, SUS scores, or completion rates. An agent walkthrough or synthetic test is never a human participant study.
- **Conceptual UX independence (`U03`):** Conceptual UX artifacts (problem framing, Lean UX hypotheses, IA, journeys, flows, study plans) do not require a complete visual design system before work begins; visual prototypes (`P01`) do.
- **Traceability (`U04`):** Link acceptance criteria to declared tasks, expected behaviors, verification methods, and evidence IDs.
