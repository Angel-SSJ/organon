# Artifact contract

Every Hephaestus skill reads and writes the same set of files. This page is the single definition of where they live, how they are headed, how they link to each other and which transitions the checker guards.

## Layout in the target repository

```
WORKDIR/
  ARCHITECTURE.md  DESIGN-PATTERNS.md  GUARDRAILS.md  CONVENTIONS.md  TECH-STACK.md  DATA-MODEL.md
  INTEGRATIONS.md  TESTING.md  OPERATIONS.md  GLOSSARY.md  CURRENT-STATUS.md      # living context
  docs/hephaestus/
    specs/YYYY-MM-DD-<slug>/DISCOVERY.md
    specs/YYYY-MM-DD-<slug>/DESIGN.md
    specs/YYYY-MM-DD-<slug>/decisions/ADR-NNN-<slug>.md
    plans/<plan>/PLAN.md
    plans/<plan>/ORCHESTRATION.md  +  <front>-backlog.md
    qa/<matrix>/MATRIX.md  +  RESULTS.md
    debug/YYYY-MM-DD-<slug>/INVESTIGATION.md
    reviews/<branch>/REVIEW.md
    audits/YYYY-MM-DD-<scope>/REPORT.md
```

- The eleven living context files sit at the root of the working directory. The skill `surveying-codebase` creates and refreshes them.
- Everything under `docs/hephaestus/` is a runtime artifact. All of it is written and committed inside the worktree and travels in the feature's pull request.
- If a dated folder already exists for the same day and slug, suffix the new one `-v2`, `-v3`, and so on.
- Slugs are lowercase kebab-case, at most 40 characters.

## Front-matter

Every artifact under `docs/hephaestus/` opens with a front-matter block. The checker reads a deliberately small YAML subset: `key: value` scalars, one level of nested mapping under `links:`, and inline lists such as `[a, b]`. No anchors, no multi-line scalars.

```yaml
id: DISCOVERY-2026-12-15-checkout-retry
type: discovery
status: draft
created: 2026-12-15
approved: 2026-12-16
links:
  discovery: ../DISCOVERY.md
```

| Key | Meaning |
|---|---|
| `id` | `<TYPE>-<folder-name>`, with the type in upper case |
| `type` | one of `discovery`, `design`, `adr`, `plan`, `orchestration`, `backlog`, `matrix`, `results`, `investigation`, `review`, `audit` |
| `status` | one of `draft`, `approved`, `waived`, `in-progress`, `done`, `superseded` |
| `created` | ISO date |
| `approved` | ISO date; required whenever `status` is `approved`, `in-progress` or `done` |
| `waived` | ISO date; required when `status` is `waived` (discovery and design only), together with a `## Waiver` section that quotes the user's instruction verbatim |
| `links` | relative paths to related artifacts; which keys are required depends on the type (see Required links and ID formats) |

## Required links and ID formats

| Type | Required links | IDs defined inside |
|---|---|---|
| discovery | none | `REQ-NN`, `NFR-NN` |
| design | discovery | `ADR-NNN` references; maps every REQ and NFR to components |
| adr | design | none |
| plan, backlog | design, matrix | `T-NN` (backlogs: `T-<front>-NN`) |
| orchestration | design, backlogs (a list), matrix (the integration one) | wave table, ownership table |
| matrix | plan or backlog or orchestration; discovery | `TC-NN`; each row lists the REQ and NFR IDs it covers |
| results | matrix | one row per `TC-NN`: pass, fail or waived (waived needs a reason) |

### Traceability chain

`REQ-NN` leads to `ADR-NNN` (when a decision applies), then to `T-NN`, then to `TC-NN`, then to a row in RESULTS. A requirement that cannot be followed to a result row is untested.

### Scope fixed by the first release

The `discovery`, `design` and `adr` templates are fully defined (see Template registry). For the types owned by later skills, only the minimum syntax the checker reads is fixed. Their owners may add sections and columns but must never remove or rename what follows.

#### Requirement blocks inside a DISCOVERY

- A functional requirement is a heading `### REQ-NN <title>`, followed by a line that starts with `**Acceptance:**` and contains the words `Given`, `When` and `Then`.
- A non-functional requirement is a heading `### NFR-NN <title>`, followed by a line that starts with `**Measure:**`.
- A block ends at the next `###` or `##` heading.

#### Minimal syntax for plan, matrix and results

- Task headings are `### T-NN <title>` or `### T-<front>-NN <title>`.
- A MATRIX is a Markdown table whose header row starts with the cell `TC` and has a cell named `Covers`; the `Covers` cells hold comma-separated REQ and NFR IDs.
- A RESULTS table has the header row exactly `| TC | Result | Reason |`. `Result` is `pass`, `fail` or `waived`; `Reason` is mandatory for `waived`.

## Status lifecycle

`draft` then `approved` then `in-progress` then `done`. Any state may move to `superseded`, and a superseded artifact must carry `links.superseded_by`.

Only the user's explicit approval moves a `discovery` or a `design` to `approved`. An agent never approves on the user's behalf, and silence is not approval. An explicit instruction naming the stage moves it to `waived` instead (see `stage-graph.md` section 5); `waived` counts as passed for `gate design` and `gate plan`.

## Template registry

Each template declares the front-matter keys it carries and the `##` headings it must contain. The package validator compares the templates shipped in each skill against this table. Keys and headings are separated by `, `, and each heading is matched as an exact `## <heading>` line.

| Template | Front-matter keys | Required headings |
|---|---|---|
| discovery-template.md | id, type, status, created, links | Problem, Why now, Users and stakeholders, Goals, Non-goals, Anti-goals, Requirements, Non-functional requirements, Constraints, Assumptions, Open questions, Decomposition |
| design-template.md | id, type, status, created, links | Summary, Requirement map, Approaches, Components and responsibilities, Interfaces and contracts, Data flow, Data model changes, Error handling, Security, Non-functional strategy, Testing strategy, Rollout and migration, Decisions |
| adr-template.md | id, type, status, created, links | Status, Context, Decision, Consequences, Alternatives considered |
| plan-template.md | id, type, status, created, links | Goal, Global constraints, File map, Review focus, Tasks |
| orchestration-template.md | id, type, status, created, links | Goal, Global constraints, Waves, Ownership, Shared interfaces, Front report format, Integration and QA |
| backlog-template.md | id, type, status, created, links | Goal, Global constraints, Owned files, Review focus, Tasks |
| matrix-template.md | id, type, status, created, links | Scope, Test cases, Coverage summary, Mutation and edge checks |
| investigation-template.md | id, type, status, created, links | Symptom, Reproduction, Evidence, Hypotheses, Root cause, Fix and verification, Track decision |
| review-template.md | id, type, status, created, links | Summary, Strengths, Must fix, Should fix, Nice to have, Declined to judge, Verdict |
| results-template.md | id, type, status, created, links | Summary, Results, Evidence, Waivers |
| audit-template.md | id, type, status, created, links | Scope and assumed load, Context drift, Must fix, Should fix, Nice to have, Shortcut debt, Verdict, Not checked |

The templates for the eleven living context files are not artifact types. They are checked against their own required headings, owned by `surveying-codebase`.

## Checker

The deterministic checker never writes files. Text output is the default; `--json` gives machine output. Exit code 0 means pass, 1 means violations, 2 means a usage error.

```
python scripts/hephaestus_check.py links [--root docs/hephaestus] [--json]
python scripts/hephaestus_check.py gate design --artifact <DISCOVERY.md> [--json]
python scripts/hephaestus_check.py gate plan --artifact <PLAN.md|ORCHESTRATION.md|*-backlog.md> [--json]
python scripts/hephaestus_check.py gate pr --artifact <MATRIX.md|ORCHESTRATION.md> [--json]
python scripts/hephaestus_check.py gate worktree-remove --worktree <path> [--remote origin] [--provider github|gitlab] [--json]
python scripts/hephaestus_check.py freshness [--repo .] [--max-commits 30] [--json]
```

| Command | Guards | What it answers |
|---|---|---|
| `gate design` | discovery to design | the DISCOVERY is approved, dated, and every requirement has its acceptance or measure line |
| `gate plan` | design to planning | the DESIGN is approved; the linked matrix exists, links back and covers every REQ and NFR; for orchestrations, backlogs link matrices and ownership is disjoint |
| `gate pr` | verification to delivery | RESULTS sits next to each matrix (or all backlog and integration matrices of an orchestration), every TC has a row, none failed, every waiver has a reason |
| `gate worktree-remove` | pull request to worktree cleanup | the path is a linked worktree (not `spike/*`), tree is clean, branch is pushed, and the detected forge (`gh` or `glab`) reports an open PR/MR |
| `freshness` | before design, and during audits | whether the living context files are present, marked, and recent enough to trust |
| `links` | any time | every artifact parses, required links resolve, and the traceability chain has no gaps |

The checker settles what can be settled mechanically. Judgment calls, such as whether a requirement is well-formed, stay with the agent and the user.
