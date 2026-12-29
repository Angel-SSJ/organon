---
id: REVIEW-<branch-slug>
type: review
status: draft  # draft|in-progress|done|superseded
created: YYYY-MM-DD
links:
  # design: ../../specs/<YYYY-MM-DD>-<slug>/DESIGN.md
  # plan: ../../plans/<plan>/PLAN.md
  # matrix: ../../qa/<matrix>/MATRIX.md
---

# Code Review — `<branch-name>`

## Summary

<Two to three sentences describing what the commit range `<merge-base>..<head>` implements, the assumed load from `OPERATIONS.md` or repo configuration, and whether the review ran via a fresh read-only subagent or inline fallback.>

## Strengths

- <Specific well-implemented aspect with `path/to/file:line` evidence.>

## Must fix

1. **<Short defect title>** (`path/to/file:line`)
   - **Context:** <One sentence describing what this code is responsible for.>
   - **Failing case:** <Concrete input, state, or caller sequence that triggers the bug, security hole, data loss, or assumed-load failure.>
   - **Smallest fix:** <Minimal change needed, preferring deletion or existing helpers.>
   - **If skipped:** <Concrete operational or data consequence.>

## Should fix

2. **<Short gap or bloat title>** (`path/to/file:line`)
   - **Context:** <One sentence describing the component or test gap.>
   - **Failing case:** <Concrete break lacking a test, measurable bottleneck, duplication risk, or unused code proven by grep.>
   - **Smallest fix:** <Minimal test or cleanup needed.>
   - **If skipped:** <Concrete maintenance or regression consequence.>

## Nice to have

- <Optional non-blocking optimization or tightening with `path/to/file:line` and concrete gain, or `None.` Zero style-only nitpicks.>

## Declined to judge

- **Excluded items:** <One line per considered behavior set aside as outside design scope, with reason; or `None.`>
- **Cannot verify from diff:** <Any cross-file runtime behavior, external contract, or unchanged caller needing verification in `verifying-before-completion`; or `None.`>

## Verdict

- **Decision:** <Ship | Fix Must/Should items in one consolidated pass + scoped re-review | Clean after fix pass>
- **Lean impact:** <-N lines removable (if lean findings exist) | None>
- **Resolution log:** <After fix pass and scoped re-review over `<pre-fix-head>..<post-fix-head>`, list resolved item numbers and any residual `Nice to have` items carried to the PR body.>
