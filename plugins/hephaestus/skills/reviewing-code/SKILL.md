---
name: reviewing-code
description: Use when completed work on a branch needs an independent code review before verification, or when receiving code review feedback from a human, external reviewer, or pull request.
---

## Overview

Catch defects with fresh read-only review before verification, and evaluate incoming feedback with technical rigor over social comfort.

## Gates

- **REV-01** Independence (`submit`): load `GUARDRAILS`, `CONVENTIONS`, `DESIGN-PATTERNS`, `TESTING`; dispatch fresh read-only reviewer with bounded context (`merge-base..HEAD`, `DESIGN.md`, `MATRIX.md`, `Rulings`/`Deferred minors`), never session history (inline only without subagents, noting non-independence). Never mutate git or spawn subagents.
- **REV-02** Six-axis rubric (`submit`): check callers and assumed load across **Bug**, **Risk**, **Scale**, **Missing test**, **Speed**, **Lean**. Require `file:line` and concrete failing case; drop style nitpicks; valid `shortcut:` ceilings are decisions, not findings.
- **REV-03** Vision & exclusions (`submit`): judge spec silence by reasonable-user expectation; list exclusions in `## Declined to judge` and flag *"cannot verify from diff"* items for `verifying-before-completion`.
- **REV-04** Artifact & single fix pass (`submit`): write `docs/hephaestus/reviews/<branch>/REVIEW.md` from `assets/review-template.md`; fix `Must fix`/`Should fix` in one consolidated pass plus scoped re-review; carry unfixed `Nice to have` to PR body.
- **REV-05** Rigor over flattery (`receive`): forbid praise or thanks ("Great point!", "Thanks!"); verify against the repo, and pause the batch to clarify unclear items before partial edits.
- **REV-06** Pushback & YAGNI (`receive`): push back with code, test, or grep proof on wrong feedback or unused stubs; if wrong, state factual correction and fix.
- **REV-07** Ordered fixes & threads (`receive`): fix sequentially (blocking, simple, complex) with tests; reply only inside the inline `gh`/`glab` thread (never top-level PR/MR comments), keeping rejected human threads open.

## Recipe

1. **Submit** (`references/reviewer-prompt.md`): load context (`REV-01`), inspect `git diff --stat`/`git diff <base>..<head>`, dispatch read-only reviewer, write `REVIEW.md` (`REV-02`–`REV-04`), run one consolidated fix pass (`driving-tests-first` + `coding-with-restraint`), then scoped re-review.
2. **Receive** (`references/review-reception.md`): read feedback, verify against repo, pause batch if unclear (`REV-05`), grep callers for YAGNI and push back (`REV-06`), fix sequentially with tests, and reply inline keeping rejected human threads open (`REV-07`).

## Output contract

`docs/hephaestus/reviews/<branch>/REVIEW.md` from `assets/review-template.md` (`id`, `type: review`, `status: draft|in-progress|done|superseded`, `created`, `links`; headings `Summary`, `Strengths`, `Must fix`, `Should fix`, `Nice to have`, `Declined to judge`, `Verdict`), or inline forge replies + tested fixes (`receive`).

## Pressure traps

| Excuse | Binding response |
|---|---|
| Deadline: review inline, skip `REVIEW.md`, flag style or `shortcut:` | Dispatch fresh reviewer, write `REVIEW.md`, drop style nits, honor valid `shortcut:`, fix in one pass (`REV-01`, `REV-02`, `REV-04`). |
| Thank reviewer; edit clear items or delete stubs before clarifying | Zero thanks/praise; pause batch until unclear items clarify; grep callers before acting on unused stubs (`REV-05`, `REV-06`). |
| Bot/gate wants top-level PR comment or resolving rejected thread | Reply only in the inline `gh`/`glab` thread (never top-level PR/MR comments); keep rejected human threads open (`REV-07`). |

## Red flags

- Inline self-review when subagents exist, missing `REVIEW.md`, style nitpicks, split fix passes.
- Gratitude/praise, partial edits before clarification, unverified YAGNI additions.
- Top-level `gh pr comment`/`glab mr note` replies or resolving rejected human threads.

## Handoff

- REQUIRED SUB-SKILL: `driving-tests-first`
- REQUIRED SUB-SKILL: `coding-with-restraint`
- Clean review proceeds to `verifying-before-completion`
- REQUIRED BACKGROUND: `using-hephaestus`
