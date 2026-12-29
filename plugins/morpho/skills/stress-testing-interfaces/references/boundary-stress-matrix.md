# Synthetic Boundary Stress-Testing Matrix

Worst-case realistic synthetic fixtures and domain-rule preservation rubric for `stress-testing-interfaces` (`B01`–`B04`, `D19`–`D23`, `D31`, `I02`–`I03`).

## 1. Synthetic Fixtures Only (`B01`)

Run every boundary case strictly inside isolated synthetic preview, fixture, or test state. NEVER mutate live production data and NEVER inject unsolicited production debug toggles, query flags (`?debug=stress`), or test overlays.

## 2. Seven Boundary & Extreme-State Categories

| Category | Synthetic Stress Inputs | Failure Modes to Catch & Fix |
| :--- | :--- | :--- |
| **1. Long / unbreakable text, zoom & reflow (`D21`, WCAG 1.4.4/1.4.10/1.4.12)** | Long unbroken names, deep URLs, subdomain/`+alias` emails across `320px` mobile and `1280px` desktop, `200%` zoom, and WCAG 1.4.12 text spacing (`line-height: 1.5`, `letter-spacing: 0.12em`, `word-spacing: 0.16em`) | Horizontal overflow, clipped buttons/inputs/badges, overlapping rows. Fix with `min-width: 0`, `flex-wrap: wrap`, `overflow-wrap: anywhere`, `min-block-size` (never fixed `height`). |
| **2. One-letter, null & missing fields (`B02`)** | Single-char legal names (`'Q'`, `'李'`), `null`/omitted optional fields (`bio: null`, `team: null`), empty required fields | Crashes, raw `"null"`/`"undefined"` text, false rejections contradicting documented product rules. |
| **3. Zero, one, many & numeric edges (`B02`, `D31`)** | `0 items`, singular `1 item`, large formatted numbers (`12,480`), valid negative balances (`-$45.00`), invalid negative order quantities (`-5`) | Broken empty state, `"1 items"` pluralization bug, badge clipping, color-only negative balance cues (`D31`), or mistakenly loosening valid domain rejection of negative quantities (`B02`). |
| **4. Forgiving formats vs. real domain rules (`Postel`, `B02`, `I03`)** | Varied valid human formats (`(555) 123-4567`, leading/trailing whitespace) vs. malformed inputs (`user@bad..com`, `user@localhost`, `user@.example`) | Verify documented/observed product rules first; classify valid rejections as `non-defect` (`B02`), genuine violations as `defect`, and undocumented expectations as `unknown`—never loosen verified constraints to silence errors. |
| **5. Localization, RTL, CJK & emoji (`typography-layout.md`)** | `dir="rtl"`, `+30–50%` German/Finnish string expansion, CJK ideographs, tall stacked diacritics, multi-codepoint ZWJ emoji (`👨‍👩‍👧‍👦`) | Physical `left`/`right` layout breaks, BiDi order corruption (fix with logical properties + `<bdi>` / `unicode-bidi: isolate`), vertical clipping (`line-height < 1.4`), split grapheme clusters on truncation. |
| **6. Async, repeat-press, interruption & unknown outcomes (`I02`, `M02`, `M03`)** | Rapid double-submit, opposite click mid-flight, slow response (`> 1s` / `> 10s`), timeout / offline / 5xx (unknown outcome), partial API payloads, leaving screen and returning | Duplicate actions, permanent loading curtains without `inert` background or cancel/retry recovery, calling timeouts `"Not saved"`, stale flags locking controls on return, `transitionend`-only visibility traps. |
| **7. Keyboard, focus, touch targets & reduced motion (`D19`, `D20`, `D23`)** | Keyboard-only traversal (`Tab`/`Shift+Tab`/`Escape`), narrow mobile touch inspection of **every** visible interactive control (inputs, submits, icon buttons—not just one), `prefers-reduced-motion: reduce` | Missing `:focus-visible` (`D19`), obscured focus, undersized controls (`< 44×44px` touch safety `D20`), unguarded loading spinners (`D23`). |

## 3. Domain-Rule Preservation Discipline (`B02`)

Always establish expected acceptance or rejection from the project's **declared rules, supplied requirements, and observable behavior**, citing the exact source:
- **Documented rule matches rejection** -> `classification: "non-defect"`.
- **Implementation contradicts verified rule** -> `classification: "defect"`.
- **Rule is undocumented/unknown** -> record `unknown` uncertainty; do not alter domain validation to enforce an assumed rule.
