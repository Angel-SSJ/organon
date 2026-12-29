# Testing, Wording Micro-Tests, and Bulletproofing

Reference for `writing-skills` (`SKL-01`, `SKL-03`, `SKL-04`, `SKL-06`). Load before running RED/GREEN/REFACTOR scenarios or choosing how to phrase a rule.

## 1. TDD Mapping for Skills

| TDD Phase | Skill Equivalent | Goal |
|---|---|---|
| RED | Baseline run without skill (or on pre-edit skill) | Observe real failures and verbatim rationalizations |
| GREEN | Minimal skill/edit + re-run | Verify the agent complies on the exact failing scenarios |
| REFACTOR | Loophole closure + re-verify | Eliminate newly discovered rationalizations without bloat |

Apply the same cycle to every skill type:
- **Discipline skills** (rules with compliance cost): pressure scenarios combining 3+ pressures.
- **Technique skills** (how-to methods): realistic application, edge-case, and missing-info scenarios.
- **Pattern skills** (mental models): recognition, application, and counter-example scenarios.
- **Reference skills** (guides/tools): retrieval, tool-invocation, and gap scenarios.

## 2. Writing High-Signal Pressure Scenarios

Weak academic questions ("What does the skill say?") only test recall. Real pressure scenarios make the agent *want* to cut corners:

1. **Combine 3+ pressures:** time (release cutoff, incident), sunk cost (hours already invested), authority (lead says skip it), exhaustion (end of day), or pragmatism ("low blast radius", "spirit not letter").
2. **Force concrete choices:** provide explicit A/B/C options or require drafting the real artifact—never leave an easy escape like "I would ask later".
3. **Use realistic context:** concrete filenames, branch states, and consequences.
4. **Capture rationalizations verbatim:** record exact phrasing used to justify shortcuts; these become your `Pressure traps` rows and `Red flags`.

## 3. Match the Form to the Baseline Failure

Classify the failure before drafting guidance. Using the wrong form backfires:

| Observed baseline failure | Effective form | Ineffective / backfiring form |
|---|---|---|
| Skips or violates a known rule under pressure | Explicit prohibition + rationalization table + red flags | Soft suggestions ("prefer", "consider") |
| Complies, but produces the wrong shape (bloated, buried verdict, restated diff) | Positive recipe or output contract: state exact parts in order | Prohibition list ("don't narrate", "never restate") |
| Omits a required field or section | Structural slot (`REQUIRED` field/heading in template) | Prose reminder near the template |
| Behavior must vary by situation | Conditional keyed to an observable predicate ("if `DESIGN.md` exists, link it") | Unconditional rule plus nuance/exemption clauses |

**Binding phrasing rules:**
- **No nuance clauses:** phrases like "unless it matters", "unless genuinely needed", or "use judgment for complex cases" reopen negotiation and turn consistent behavior noisy. Replace them with a conditional tied to an observable predicate.
- **No exemption clauses:** statements like "this limit does not apply to code blocks" leak across boundaries. Restructure the contract so the rule only targets the intended part.

## 4. Micro-Testing Wording Before Full Scenarios

Before running expensive end-to-end scenarios on behavior-shaping wording:
1. Run one fresh-context sample per call with the realistic surrounding prompt/skill (never the single sentence in isolation).
2. Always include a **no-guidance control**. If the control does not exhibit the failure, do not add guidance.
3. Run **at least 5 reps per variant**; single samples hide variance.
4. **Manually read every flagged match**—automated keyword checks miscount quoted counter-examples and template echoes.
5. **Measure variance:** convergent output across reps indicates binding wording; scattered interpretations mean the form must be tightened before adding words.

## 5. Bulletproofing Discipline Skills and Meta-Testing

For discipline failures:
- **Close loopholes explicitly:** forbid named workarounds (e.g., "do not keep pre-written code as reference", "no 2-line edit exemption").
- **Address spirit-vs-letter early:** state explicitly that bypassing the letter of a gate violates its spirit.
- **Populate `Pressure traps` and `Red flags`** directly from observed RED and REFACTOR rationalizations.
- **Meta-test when GREEN fails:** ask the failing agent how the skill should have been written to make the right choice unmistakable:
  - *"It was clear, I chose to bypass it"* → strengthen the foundational gate and add an explicit trap counter.
  - *"It didn't specify X"* → add the missing concrete rule.
  - *"I missed section Y"* → move the rule higher or make the trigger more visible.

Stop refactoring only when agents choose the compliant option under maximum pressure, cite the relevant gates, and produce no new rationalizations.
