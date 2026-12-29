# Usability Heuristics, Conflict Resolution & Cultural UX Audit Guide

Comprehensive read-only audit rubric for `auditing-interfaces`, synthesizing Nielsen's 10 Usability Heuristics, Krug's *Don't Make Me Think* (*Trunk Test* & *Fresh Eyes Walk*), heuristic conflict resolution, and Cultural UX checks. Pair with [cognitive-interaction-model.md](../../using-morpho/references/cognitive-interaction-model.md), [ethical-ux.md](../../using-morpho/references/ethical-ux.md), [color-accessibility.md](../../using-morpho/references/color-accessibility.md), and [reports.md](../../using-morpho/references/reports.md).

## 1. Nielsen's 10 Usability Heuristics (Mapped to Interface Checks)

| # | Heuristic | Concrete Inspection Checks |
| :- | :--- | :--- |
| **H1** | **Visibility of System Status** | Immediate acknowledgment (`<= 100ms`), loading cues (`> 400ms`), progress (`> 1s`/`> 10s`), honest saving/saved/unknown states (`I02`), visible active selection |
| **H2** | **Match System & Real World** | Plain domain language (no raw codes/jargon), natural ordering, localized dates/units, intuitive metaphors |
| **H3** | **User Control & Freedom** | Clear emergency exits (cancel, back, Escape on modals), Undo for reversible actions (`I04`), intact browser/OS back behavior |
| **H4** | **Consistency & Standards** | One term per concept across screens, uniform button hierarchy & icon meanings, alignment with Web/iOS/Android platform conventions |
| **H5** | **Error Prevention** | Constrained inputs, forgiving formats (`Postel`), smart user-serving defaults (`E03`), separated destructive actions, explicit consequences on rare irreversible confirmations (`I06`) |
| **H6** | **Recognition Rather Than Recall** | Visible options, breadcrumbs, recent items, pre-filled known values, labels always visible (never placeholder-only), no hover-only critical info |
| **H7** | **Flexibility & Efficiency of Use** | Keyboard shortcuts, bulk actions, search/filter, progressive disclosure serving both novices and experts |
| **H8** | **Aesthetic & Minimalist Design** | No competing visual noise, grayscale/squint hierarchy clarity (`visual-craft.md`), single unmistakable primary CTA per screen |
| **H9** | **Recognize, Diagnose & Recover from Errors** | Plain-language inline errors beside the offending field (**What happened + Why + How to fix**), preserved user input (`B02`), non-premature validation (`I03`) |
| **H10** | **Help & Documentation** | Contextual inline hints/tooltips where non-obvious, concise task-focused help; if a basic control needs paragraphs of instructions, simplify the control first |

## 2. Krug's Fresh Eyes Walk (7-Step Expert Inspection)

Run this structured walkthrough (explicitly classified `method: "manual"` expert evaluation—never reported as human user testing, `U02`):

1. **Trunk Test:** Can a visitor dropped directly on this screen answer all 6 orientation questions (product, page, major sections, local options, "you are here" location, search/exit)?
2. **Primary Task Path:** Is the primary action obvious within ~2 seconds without reading instructions? Does every click feel obvious and confidence-building?
3. **Scanning & Squint Check:** Does visual hierarchy guide the eye cleanly (1st -> 2nd -> 3rd) in grayscale and while squinting?
4. **Label Audit:** Is every button/link label self-evident (`verb + noun`) without reading surrounding paragraphs? Are icons paired with text or clear accessible names?
5. **Content Trim:** Does chrome contain happy talk or redundant instructions that obscure real content—without cutting required disclosures (`E02`)?
6. **Error & Recovery States:** Do errors sit beside fields, preserve input, distinguish refused vs. unknown outcome (`I02`), and give a direct fix?
7. **Empty & Loading States:** Do zero-data and waiting states tell users what this is, why it is empty/waiting, and what to do next?

## 3. Resolving Heuristic Conflicts

When two valid heuristics pull in opposite directions, document the explicit tradeoff rather than inventing a defect (`classification: "valid-tradeoff"` / `"non-defect"`):

| Tension | Resolution Pattern |
| :--- | :--- |
| **Simplicity vs. Flexibility** | Progressive disclosure: clean default path for novices + keyboard shortcuts/advanced drawer for experts |
| **Consistency vs. Context** | Keep shared interaction grammar consistent; vary visual prominence to match task stakes |
| **Efficiency vs. Error Prevention** | Prefer reversible **Undo** over modal confirmation dialogs (`I04`); reserve blocking confirmations for rare irreversible harm |
| **Discoverability vs. Minimalism** | Keep primary actions and active state permanently visible; tuck secondary/infrequent actions into clear menus—never hide critical info behind hover-only |

## 4. Cultural & Cross-Locale UX Checks

Inspect global readiness beyond simple string translation ([typography-layout.md](../../using-morpho/references/typography-layout.md)):
- **RTL & BiDi:** Logical layout mirroring (`dir="rtl"`), directional icon mirroring (arrows/back) vs. unmirrored clocks/media, `<bdi>` isolation for embedded LTR codes/URLs.
- **Form conventions:** International name support (mononyms, 1-char names, accents, CJK), country-adaptive addresses/postal codes, unambiguous date formatting.
- **Color & imagery semantics:** Verify cultural meaning of status colors (e.g., red/green financial conventions) and ensure non-color cues (`D31`) and culturally neutral icons/imagery.

## 5. Audit Prioritization & Outcome Discipline

- **Count success as the right outcome:** Flag flows where users finish *believing* they succeeded while choosing the wrong option or incurring unintended charges as **Severity 4 (Catastrophic)** (`high` defect in `reports.md`).
- **Rank by harm (Frequency × Impact × Persistence):** Unnoticed errors and live financial/safety harm outrank visible cosmetic issues; always name an immediate stopgap when active harm exists.
- **Check adjacent surfaces:** Audit upstream/downstream screens, emails, and help copy so fixing one screen does not relocate confusion to another.
