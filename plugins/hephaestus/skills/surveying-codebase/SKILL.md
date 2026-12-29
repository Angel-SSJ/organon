---
name: surveying-codebase
description: Use when a repository has no Hephaestus context files, when they are stale or contradict the code, before designing or auditing, or when asked to map a codebase's architecture, patterns, conventions or current state.
---

## Overview

Record what the code shows, never what it ought to show. Eleven root files give later work evidence-backed context.

## Gates

- **SRV-01** Read-only on code: never edit source, config, tests or existing docs.
- **SRV-02** Write only the 11 root files (ARCHITECTURE, DESIGN-PATTERNS, GUARDRAILS, CONVENTIONS, TECH-STACK, DATA-MODEL, INTEGRATIONS, TESTING, OPERATIONS, GLOSSARY, CURRENT-STATUS).
- **SRV-03** Write only between `hephaestus:begin` and `hephaestus:end` markers. Text outside is human-owned and stays byte-identical; a same-purpose file without markers gets the marked section appended.
- **SRV-04** An existing file with a different purpose stays untouched: write `<NAME>.hephaestus.md`, record it under Substituted files in CURRENT-STATUS, tell the user.
- **SRV-05** Every claim cites `path` or `path:line`; conclusions are prefixed `Inference:`.
- **SRV-06** Never invent: unknown means `Not determined` plus what you checked.
- **SRV-07** An absent area (no database, no CI) is still written, as `Not applicable` with evidence of absence, never padded.
- **SRV-08** Where human docs contradict the code, list it under Contradictions in CURRENT-STATUS and tell the user; never repeat the claim as fact, never fix either side.
- **SRV-09** Only this skill sets `surveyed=` (full HEAD SHA); other skills add `updated=`.
- **SRV-10** Ask the user before dispatching parallel read-only readers; only you write files.
- **SRV-11** A pattern needs its structural signals from `references/pattern-catalog/`; a name alone is not evidence.

## Recipe

1. Pick the mode (`init`, `refresh`, `scoped <area>`); for `refresh` run `python scripts/hephaestus_check.py freshness`.
2. Read the repo with `references/survey-procedure.md` beside you; note the HEAD SHA.
3. For each file, start from `assets/<NAME>-template.md`; check what already exists (SRV-03, SRV-04).
4. Replace each instruction with cited findings (SRV-05 to SRV-07).
5. Re-run `freshness`; your files must report no violations.
6. Tell the user what was written, substituted and contradicted.

## Output contract

The 11 files at the repo root, each from its template in `assets/`: same `##` headings, between the markers, `surveyed=<full-sha> date=<YYYY-MM-DD> mode=<mode>`.

## Pressure traps

| Excuse | Binding response |
|---|---|
| The old file is short or looks like a stub; add or merge in place | Same purpose: append the marked section after the untouched text. Different purpose: `<NAME>.hephaestus.md`. |
| Urgent: skip markers and citations | Fast means fewer files read, not unmarked or uncited output. Use the templates. |
| A thin file looks unfinished | Write `Not applicable` with evidence. Padding with side tables is invention. |
| Cite loosely, the reader can find it | `path:line` or the claim goes. |
| Unsure, so ask the requester first | Write `Not determined` with what you checked, then ask. |

## Red flags

- A file with no markers or a placeholder SHA.
- Existing human text moved, trimmed or reformatted.
- A section with no path.
- A pattern named without its signals.
- Scratch copies left anywhere.

## Handoff

Return to the calling skill with the list of files written and any contradictions.
REQUIRED BACKGROUND: `using-hephaestus`
