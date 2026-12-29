---
id: RESULTS-<matrix-folder>
type: results
status: draft
created: YYYY-MM-DD
links:
  matrix: ./MATRIX.md
---

# Verification Results: <title>

<!--
Rules:
- Save next to the verified MATRIX.md as docs/hephaestus/qa/<matrix>/RESULTS.md.
- Every TC row from MATRIX.md must appear once under ## Results with Result in {pass, fail, waived}.
- Any `fail` blocks PR delivery and routes back to fix + full fresh re-verification.
- Any `waived` row requires a concrete Reason (and verbatim user approval under ## Waivers for REQ/NFR tests).
-->

## Summary

- **Matrix:** `<MATRIX.md path>`
- **Track / Target:** `<PLAN.md | <front>-backlog.md | ORCHESTRATION.md>`
- **Verdict:** `<PASS | FAIL>` (`<passed> passed, <failed> failed, <waived> waived`)
- **Review diff-unresolved items:** `<all resolved | <N> gap(s) failed>`
- **Checker status:** `gate pr` exit `<0|1>`, `links` exit `<0|1>`

## Results

| TC | Result | Reason |
|---|---|---|
| TC-01 | pass | Observed `<expected literal/threshold>` (exit 0) |
| TC-02 | fail | Expected `<X>`, observed `<Y>` at `<file:line>` — blocks handoff |
| TC-03 | waived | `<Concrete technical reason and user waiver reference>` |

## Evidence

Record exact commands executed fresh in the current verification pass, exit codes, key output counts, and proof resolving any `"cannot verify from diff"` code-review items:

- **Suite / Build / Lint:** `<exact command>` -> exit `<code>` (`<summary output>`)
- **Matrix cases (`TC-01`..`TC-NN`):** `<exact command(s)>` -> exit `<code>` (`<observed result>`)
- **Unresolved review items (`REV-03`):** `<file:line or command check>` -> `<verified or gap description>`

## Waivers

<None, or quote the user's explicit waiver instruction verbatim with date and affected TC IDs.>
