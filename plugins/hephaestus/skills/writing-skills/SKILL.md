---
name: writing-skills
description: Use when creating new agent skills, editing existing skills, tightening skill wording, or verifying skills resist rationalization before deployment.
---

## Overview

Apply TDD to process documentation: watch agents fail without the skill (or on the pre-edit skill), write minimal guidance matched to each failure, and verify compliance under pressure.

## Gates

- **SKL-01** Iron Law (new skills and edits): no skill creation or edit without a failing baseline first—no-skill for new skills, pre-edit for edits; delete untested changes and restart, with no "2-line tweak" or "low blast radius" exemptions.
- **SKL-02** Discovery frontmatter (`references/discovery-and-structure.md`): lowercase gerund `name` matching its folder; `description` starts with `Use when`, third-person, triggers and symptoms only—never summarize workflow or output; stay within budget (`<= 500` words default).
- **SKL-03** Form matches failure (`references/testing-and-bulletproofing.md`): discipline skip → prohibition + trap table + red flags; wrong shape → positive recipe/contract; omitted element → required template slot; conditional behavior → observable predicate. Forbid nuance ("unless it matters") and exemption clauses.
- **SKL-04** Micro-test wording: before full scenarios on behavior-shaping guidance, run `>= 5` fresh-context reps per variant against a no-guidance control, read flagged matches manually, and check variance; stop if the control does not fail.
- **SKL-05** Packaging hygiene (`references/discovery-and-structure.md`): flat `skills/<name>/SKILL.md`; offload heavy docs (`references/`), templates (`assets/`), tools (`scripts/`); invoke scripts via interpreter (`python scripts/...`), never bare paths; cross-reference with `REQUIRED SUB-SKILL:` or `REQUIRED BACKGROUND:`, never `@` links; one runnable example, no narratives.
- **SKL-06** Deployment gate: never batch untested skills; use a worktree (`managing-worktrees`, `KRN-04`) for tracked edits and complete RED → GREEN → REFACTOR (plus meta-testing when stuck) and fresh verification before delivery.

## Recipe

1. Load `CONVENTIONS`, `GUARDRAILS`, `references/discovery-and-structure.md`, and `references/testing-and-bulletproofing.md`; open a worktree (`managing-worktrees`) before tracked edits (`SKL-06`).
2. Confirm the topic needs a reusable skill (not a one-off narrative or mechanical lint rule).
3. **RED:** run baseline scenarios (3+ combined pressures for discipline skills; application/retrieval for technique/reference) without the skill or on the pre-edit skill; record failures verbatim (`SKL-01`).
4. **GREEN:** classify each failure (`SKL-03`), micro-test wording (`SKL-04`), write minimal `SKILL.md` and supporting files (`SKL-02`, `SKL-05`), and re-run scenarios until compliant.
5. **REFACTOR:** close new loopholes (meta-test when stuck), re-verify compliance, and run package checks before claiming done (`SKL-06`).

## Output contract

Deliver `skills/<name>/SKILL.md`, optional `references/`/`assets/`/`scripts/`, and RED/GREEN/REFACTOR evidence with fresh verification output.

## Pressure traps

| Excuse | Binding response |
|---|---|
| "2-line edit; low blast radius" | Pre-edit RED first; delete untested edits (`SKL-01`). |
| "Put workflow in description" | Triggers only; summaries let agents skip the body (`SKL-02`). |
| "Add 'unless it matters'" | Reopens negotiation; use an observable predicate (`SKL-03`). |
| "Two smoke tests suffice" | Run `>= 5` reps vs. no-guidance control (`SKL-04`). |
| "Just docs; edit on main" | Worktree first; verify each skill individually (`SKL-06`). |

## Red flags

- Editing `SKILL.md` before a failing baseline.
- `description` summarizing workflow or omitting `Use when`.
- Prohibitions for output shape, or nuance/exemption clauses.
- Bare `./scripts/...` paths or `@skills/...` links.

## Handoff

Use `managing-worktrees` first, `driving-tests-first` for TDD discipline, `verifying-before-completion` for final evidence, and `delivering-pull-requests` to ship.
REQUIRED BACKGROUND: `using-hephaestus`
