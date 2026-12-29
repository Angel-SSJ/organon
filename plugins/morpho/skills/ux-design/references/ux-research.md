# UX Research & Synthesis

Practical research planning, interview execution, and evidence-based synthesis bound to Morpho's integrity rules (`U01`–`U04`).

## 1. Evidence Integrity Rules (`U01`–`U04`)

- Separate `observed` (verified in repo/runtime), `supplied` (user-provided transcripts, notes, CSVs, tickets, reviews), `inferred` (analytical interpretation), and `hypothesis` (unverified assumption). Record the source ID for every `observed` or `supplied` claim (`U01`).
- Never invent participants, quotes, prevalence counts, segment percentages, SUS scores, or completion rates (`U02`). When a template field has no real backing data (e.g., researcher name, sample size, or segment size `%`), mark it `unknown` or `not supplied`.
- A study plan may reference prior real research, but a plan is never evidence that a future session occurred. An expert walkthrough is expert evaluation; a synthetic or automated check is a test—neither is a human participant study.
- Link every supported finding to a design decision and a verifiable acceptance condition (`U04`). Mark unperformed checks `unverified`, including native and assistive-technology checks.

## 2. Research Method Selection

Use this matrix when authoring `research-plan.md` to choose a method aligned with the research question:

| Method | Best For | Typical Sample Size | Typical Timeline |
| :--- | :--- | :--- | :--- |
| **User interviews** | Deep understanding of needs, mental models, and motivations | 5–8 per segment | 2–4 weeks |
| **Usability testing** | Evaluating a specific design, prototype, or task flow | 5–8 per round | 1–2 weeks |
| **Surveys** | Quantifying attitudes, frequency, and preferences | 100+ | 1–2 weeks |
| **Card sorting** | Information architecture and navigation grouping decisions | 15–30 | 1 week |
| **Diary studies** | Understanding longitudinal behavior in natural context | 10–15 | 2–8 weeks |
| **A/B testing** | Comparing concrete design variants in production | Statistical significance | 1–4 weeks |

## 3. Study Plan & Interview Guide Structure (`research-plan.md`)

A complete `research-plan.md` covers:
1. **Objective & research questions** (what decision the study informs).
2. **Method, eligibility & recruiting approach** (target audience, sample rationale, accessibility and consent considerations).
3. **Tasks, prompts & Interview Guide** (embed the interview guide as a section inside `research-plan.md` using the 5-block structure when interviews or moderated usability sessions are planned):
   - **Warm-up (5 min):** Build rapport, confirm consent, explain the session and that the product—not the participant—is being tested.
   - **Context (10 min):** Explore current workflow, tools, and baseline habits before introducing new concepts.
   - **Deep dive (20 min):** Probe target tasks, pain points, workarounds, and decision criteria with non-leading questions.
   - **Reaction (10 min):** Present concepts, flows, or prototypes and observe unassisted comprehension and task execution.
   - **Wrap-up (5 min):** Surface missed topics, clarify priorities, and thank the participant.
4. **Capture, analysis approach & limitations** (note what the study cannot prove; mark results `unknown` until real sessions occur).

## 4. Analysis Frameworks

Select frameworks that match the supplied evidence:
- **Affinity mapping:** Cluster raw observations into recurring themes without losing participant attribution.
- **Impact / Effort matrix:** Prioritize opportunities by user/business impact versus implementation effort.
- **Journey mapping:** Plot friction, emotions, and drop-off points across end-to-end stages.
- **Jobs to be Done (JTBD):** Frame functional, emotional, and social outcomes users are trying to achieve.

## 5. Structured Synthesis (`research-synthesis.md`)

**Accepted supplied inputs:** Interview transcripts or notes, survey results (CSV or pasted tables), usability test recordings/notes, support tickets or feedback logs, NPS/CSAT responses, and app store reviews. When workspace repositories, feedback tools, or analytics are available, cross-reference qualitative themes with real usage metrics; otherwise operate 100% standalone.

Author `research-synthesis.md` with these sections (preserving `unknown` / `not supplied` for any missing metadata):

```markdown
## Research Synthesis: [Study Name]
**Method:** [Supplied method or unknown] | **Participants:** [Exact supplied count or unknown]
**Date:** [Supplied date range or unknown] | **Researcher:** [Supplied name or unknown]

### Executive Summary
[3–4 sentences summarizing only supported findings and scope limits.]

### Key Themes
#### Theme 1: [Name]
- **Prevalence:** [Exact X of Y from supplied data — never vague "most" when counts exist, never invented]
- **Claim Status:** `observed` / `supplied` (cite `sourceRecords` IDs) vs. `inferred` interpretation
- **Summary:** [Concise theme description]
- **Supporting Evidence (Highlight Reel):**
  - "[Verbatim quote]" — P[X] (`sourceId`)
- **Implication:** [Product/UX implication]

### Insights -> Opportunities
| Insight (`inferred`) | Supporting Sources | Opportunity | Impact | Effort |
| :--- | :--- | :--- | :--- | :--- |
| [What we learned] | [P1, P3 / source IDs] | [Actionable direction] | High/Med/Low | High/Med/Low |

### User Segments Identified
| Segment | Characteristics | Needs | Size |
| :--- | :--- | :--- | :--- |
| [Name] | [Observed/supplied traits] | [Key needs] | [Supplied % or `not supplied`] |

### Recommendations & Acceptance Links
1. **[High priority]** — [Action, grounded in Theme/Insight IDs, linked to `acceptance.md` criteria]

### Questions for Further Research
- [Explicit open gaps and hypotheses needing future validation]

### Methodology Notes & Limitations
[How data was collected, sample limits, potential biases, and what remains unverified.]
```

**Synthesis discipline:**
1. Include verbatim quotes with participant/source IDs (`Highlight Reel`).
2. Separate **observations** (`2 of 3 users paused on Billing and asked about immediate charges`) from **interpretations** (`The "Connect" CTA implies immediate billing`).
3. Quantify strictly from supplied records (`2 of 3`, never vague `most` or fabricated percentages).
