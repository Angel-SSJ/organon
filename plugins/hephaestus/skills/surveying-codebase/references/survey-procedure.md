# Survey procedure

Detail behind `surveying-codebase`. The gates in `SKILL.md` are binding; this file explains how to carry them out.

## Modes

| Mode | When | What you write |
|---|---|---|
| `init` | No context files, or most are missing | All 11 files |
| `refresh` | Files exist but `freshness` reports stale, or the code moved | Only files whose area changed since the surveyed SHA |
| `scoped <area>` | One directory or concern needs mapping | Only the sections of the affected files that concern that area |

For `refresh`, run the freshness command (below), read the changed paths it lists, and map them to files:

| Changed paths | Re-survey |
|---|---|
| Source layout, imports, entry points | ARCHITECTURE, DESIGN-PATTERNS, GLOSSARY |
| Dependency manifests, tool configs, scripts | TECH-STACK, CONVENTIONS, GUARDRAILS |
| Schemas, migrations, models | DATA-MODEL |
| Routes, clients, message handlers, contracts | INTEGRATIONS |
| Tests, fixtures, test configs | TESTING |
| CI, deploy, infrastructure, runtime config | OPERATIONS |

CURRENT-STATUS is re-surveyed on every mode, because its Last refresh section always changes.

## Writing rules

1. **Read-only on code.** The only files you create or change are the 11 root files and, on a collision, their `.hephaestus.md` substitutes. Leave no copies, scratch files or backups anywhere in the tree.
2. **Markers.** All content you manage sits between these two lines, and the begin line carries the full 40-character HEAD SHA from `git rev-parse HEAD`, today's date and the mode:

   ```
   <!-- hephaestus:begin surveyed=<full-sha> date=YYYY-MM-DD mode=<init|refresh|scoped> -->
   <!-- hephaestus:end -->
   ```

   Everything outside the markers is human-owned and is never modified, reflowed or re-wrapped. Start from the matching template in `assets/`: the headings stay exactly as given, and every angle-bracket instruction is replaced by findings.
3. **`surveyed=` belongs to this skill.** Only a survey changes it. A different skill that edits a managed section (for example, a delivery step updating CURRENT-STATUS) adds or replaces an `updated=YYYY-MM-DD` attribute on the begin line and leaves `surveyed=` untouched.
4. **File already exists.**
   - No markers and it serves the same purpose (an architecture note for ARCHITECTURE.md): keep every byte as is and append the marked section after it.
   - It has markers: replace only what lies between them.
   - It serves a different purpose (a manual QA script sitting at TESTING.md, a marketing page at GLOSSARY.md): leave it unchanged and write `<NAME>.hephaestus.md` beside it, with markers. Record the substitution under Substituted files in CURRENT-STATUS and tell the user.
5. **Evidence.** Every claim cites `path` or `path:line` for the code or document that shows it. Anything you concluded rather than read is prefixed `Inference:`. Never cite a line you did not open.
6. **Unknown.** Write `Not determined` and name what you checked. Never fill a gap with a plausible guess.
7. **Absent area.** The file is still written. The section says `Not applicable` and cites the evidence of absence: no storage dependency in the manifest, no CI directory, input arriving only on standard input.
8. **Contradictions.** When a human document disagrees with the code, quote the claim and the code evidence under Contradictions in CURRENT-STATUS, and tell the user in your reply. Do not repeat the wrong claim as fact in your managed text, do not edit the human text, and do not change the code.
9. **Large repositories.** If one pass cannot cover the repo, propose splitting the reading by area across read-only subagents and ask the user before dispatching any. Subagents return findings with evidence; only you write files.

## Content contract

| File | Must contain |
|---|---|
| ARCHITECTURE | System purpose; layers and modules at container/component level; dependency direction and boundaries; main data and control flows; entry points; deployment topology summary |
| DESIGN-PATTERNS | Patterns in use (pattern, location, conformance consistent/partial/violated); sanctioned patterns for new code; anti-patterns with evidence |
| GUARDRAILS | MUST and MUST NOT rules with evidence or an owner decision; security rules (secrets, authentication and authorization, input validation, sensitive data); protected areas; forbidden dependencies or practices |
| CONVENTIONS | Naming; folder layout; error handling; logging; code style and formatters; commit, branch and PR conventions |
| TECH-STACK | Languages and versions; frameworks; key dependencies; tooling; commands to install, build, test, lint and run; environments and variable names only |
| DATA-MODEL | Entities and relationships; storage engines; where schemas and migrations live; data ownership; invariants |
| INTEGRATIONS | External services; APIs exposed and consumed; events and messages; where contracts live; extension points |
| TESTING | Test layers and where they live; frameworks; how to run each layer; fixtures and test data; coverage gates; known flaky tests |
| OPERATIONS | CI/CD pipelines; environments; release and deploy process; observability; configuration and feature flags; runbooks |
| GLOSSARY | Domain term, its meaning, where it appears in the code |
| CURRENT-STATUS | Done; in progress; known issues; technical debt; open audit findings; contradictions; substituted files; last refresh |

Never record secret values, tokens or personal data: names of variables only.

## Pattern detection

Judge a pattern by its structure, never by a name. A class called `*Factory` that only holds fields is not a Factory; a list of callbacks with subscribe and notify methods is an Observer whatever it is called.

1. Read the entry in `references/pattern-catalog/` that matches the candidate: `creational.md`, `structural.md`, `behavioral.md` or `architectural.md`.
2. Check each detection signal it lists against the code. Cite the file and line of every signal you found.
3. Report the pattern only when its core signals are present; partial matches are reported as `partial` with what is missing.
4. Report a name-only match as a naming note, not as a pattern, and say which signals are absent.
5. For non-object-oriented code, look for the entry's functional equivalent (pipelines, higher-order functions, message passing).

## Freshness

Run from the root of the surveyed repo:

```
python scripts/hephaestus_check.py freshness [--repo .] [--max-commits 30] [--json]
```

Exit 0 means the context files are current. Exit 1 lists missing files, missing markers, a surveyed SHA that is not an ancestor of HEAD, and the commits and paths changed since the survey. Run it before a `refresh`, and again after writing: your own files must report no violations.
