# Anti-Slop Copy Craft & Voice Discipline

Editorial and product-copy anti-slop reference shared by `ux-copy` and `ux-design`. Complements `ux-copy.md` (microcopy patterns and localization) and `ux-research.md` (`U01`–`U04` evidence honesty).

## 1. Ground Copy in a Fact Sheet (`U01`–`U02`)

Generic AI copy happens when missing facts get replaced by plausible filler. Before drafting headlines, onboarding narratives, landing copy, or value propositions, extract only real supplied/observed facts:

- **What it is:** One plain sentence without hype adjectives.
- **Who it serves (and who it does not):** Best-fit user/buyer and explicit non-fits.
- **What users do today instead:** Current workaround or competing habit.
- **Concrete mechanism / difference:** How it works in verb-led steps, backed by real proof.
- **Real numbers & customer words:** Only sourced figures (with unit) and verbatim supplied quotes (`U02`).
- **One plain limit:** What it does not do or require (only if supplied or observed—never invent a flaw).
- **The offer & main action:** Price, trial, or booking terms and the concrete verb+object CTA.

If a field is missing, leave it empty and shrink or drop the section—never invent metrics, testimonials, batch numbers, founding stories, or `[NEED]`/`[Company Name]` placeholders on rendered UI.

## 2. Voice Card (One Brand, One Voice)

Reject the default uniform "AI house voice" (mildly wry, slightly literary, calling itself *honest*, *calm*, or *quiet*, closing paragraphs with a deadpan quip). Define a brief Voice Card from the client's real tone or product category:

- **Register:** e.g., technical-dry, direct-operational, warm-practical, clinical-clear, editorial-plain.
- **Pronouns & house nouns:** Reuse the product's actual domain nouns consistently instead of cycling synonyms (`platform` / `tool` / `solution`).
- **Nine-other-trades test:** If a headline or paragraph could sit unchanged on nine unrelated companies, push it closer to concrete domain facts.
- **Voice holds, tone moves:** Express personality in framing and microcopy; keep pricing, billing, forms, errors, and destructive confirmations plain, empathetic, and unmistakable.

## 3. Copy Tells to Eliminate (1st & 2nd Generation)

Check drafts manually and with `python scripts/morpho.py lint-copy --file <path>` (read-only, zero external dependencies):

| Category | Tells / Examples | Fix |
| :--- | :--- | :--- |
| **1st-gen hype words** | `elevate`, `seamless`, `effortless`, `unlock`, `unleash`, `empower`, `harness`, `supercharge`, `cutting-edge`, `revolutionary`, `transformative`, `holistic`, `next-level`, `world-class`, `best-in-class`, `game-changer`, `state-of-the-art`, `bespoke`, `synergy`, `leverage`, `reimagine`, `delve`, `tapestry`, `myriad`, `plethora`, `robust`, `unparalleled` | Replace each adjective with the concrete mechanism, setup step, or sourced figure. Keep literal trade terms (`climbing harness`, `seamless knit`) and exact client brand names (`--brand-word`). |
| **Stock AI phrases** | `"In today's fast-paced world"`, `"Unlock the power of"`, `"Say goodbye to"`, `"Join thousands of"`, `"Trusted by teams worldwide"`, `"Imagine a world where"`, `"Look no further"`, `"one-stop shop"`, `"at your fingertips"`, `"in just a few clicks"`, `"Here's the thing"`, `"Let that sink in"` | State the concrete user outcome or workflow directly. |
| **Template / LLM residue** | `"Certainly!"`, `"I hope this helps"`, `[Company Name]`, `lorem ipsum`, `{{tokens}}`, `[NEED]`, raw `##` or `**` left in rendered UI | Remove completely; render only verified content. |
| **2nd-gen virtue words** | Self-praise words (`honest`, `calm`, `quiet`, `genuinely`, `truly`, `simply`, `thoughtful`, `carefully`, `intentional`, `steady`) used to describe the brand itself | Show competence through clear structure, exact constraints, or a plain admission—never announce honesty. |
| **Default AI cast** | Overused synthetic names (`Priya`, `Okafor`, `Elara`, `Lena M.`, `Fieldnote`, `Kestrel`, `Halcyon`, `Brightloop`, `Acme`, `Northwind`, `Lumen`, `Nimbus`, `Apex`, `Zenith`, `Vertex`) | Use supplied names or realistic domain-appropriate examples; never reuse the default AI cast. |
| **Process talk & filler strips** | `"This section shows"`, `"Below, you'll find"`, `"Here are 3 reasons"`, unsourced 3-stat KPI strips (`3x faster`, `98% satisfied`, `10,000+ teams`) | Put real sourced figures inside the sentence they prove; delete self-referential narration. |

## 4. Device Budget (Per Page or Flow)

Rhetorical devices work once; repeating them creates a synthetic tic:

| Device | Budget | Guidance |
| :--- | :--- | :--- |
| Two-fragment heading (`"Short menu. Long list."`) | `<= 1` | Use once where it lands hardest; vary other headings with plain nouns or verb phrases. |
| Number-pair heading (`"Four teams, one workspace."`) | `0–1` | Prefer naming what the screen or section actually holds. |
| Negation run (`"No forms. No waiting."`) | `<= 1` | Only when every refusal is verifiable by the user. |
| Contrast frames (`"X, not Y"`, `rather than`, `instead of`, `without the`) | `<= 2` combined | State the positive fact directly instead of chaining contrasts. |
| Self-describing virtue words | `0` | Replace with concrete facts or limits. |
| Eyebrow kicker labels | `1–2` | Drop eyebrows when the heading already names the subject. |
| Testimonials / proof quotes | Brief only (`0` is valid) | Never fabricate quotes or round percentages. |

## 5. Watch for Over-Correction

- Banning em dashes does not mean writing comma splices—use periods, colons, or parentheses naturally.
- Banning hype adjectives does not mean switching to faux-humble virtue words (`quietly`, `steady`, `honest`)—use concrete facts.
- Avoiding repetitive three-item lists does not mean forcing everything into pairs—list the exact number of real items that exist.
- Asking for specificity never justifies inventing anecdotes or unmeasured numbers (`U02`).

## 6. Deterministic Copy Linter CLI

Run the bundled offline linter on any HTML, Markdown, or text file before shipping copy:

```bash
python scripts/morpho.py lint-copy --file path/to/page.html --workdir .
```

Pass `--brand-word <word>` (repeatable) for literal client brand names or trade terms so exact client vocabulary is not misclassified as slop. The command is strictly read-only and returns a schema-valid `OperationResult`.
