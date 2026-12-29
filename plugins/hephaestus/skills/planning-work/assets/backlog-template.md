---
id: BACKLOG-<plan-slug>-<front>
type: backlog
status: draft
created: YYYY-MM-DD
links:
  design: ../../specs/YYYY-MM-DD-<slug>/DESIGN.md
  matrix: ../../qa/<front-matrix-slug>/MATRIX.md
---

# Backlog <FRONT> — <title>

> **Worker commit & scope rule (D6 / KRN-08):** **NEVER run `git commit` or `git add`.** Edit only the files listed under `## Owned files` below. Leave verified changes in the working tree and report back; the orchestrator commits in wave order.

## Goal

<One sentence stating this front's deliverable, its wave, and how it fits into `ORCHESTRATION.md`.>

## Global constraints

- Edit only files in `## Owned files`; read shared/upstream files without modifying them.
- Do not run `git commit`, switch branches, or create nested worktrees.
- Follow project conventions, guardrails, and tech-stack rules from `DESIGN.md`.
- <Front-specific constraints from DESIGN.md.>

## Owned files

Exclusive write scope for this front (must match `ORCHESTRATION.md` `## Ownership` exactly):

- `<exact/path/to/source_file>`
- `<exact/path/to/test_file>`

Read-only interfaces consumed (do not edit):
- `<exact/path/to/shared_contract_file>`

## Review focus

Spec-implied failure modes or edge inputs owned by this front, each pinned to a task below:

1. <Edge condition and expected behavior> — pinned to `T-<front>-01`.

## Tasks

### T-<front>-01 <Task title>

- **Traces:** `REQ-01`
- **Files:**
  - Create: `<exact/path/to/source_file>`
  - Test: `<exact/path/to/test_file>`
- **Interfaces:**
  - **Consumes:** <exact upstream types/signatures read from frozen contracts or earlier waves>
  - **Produces:** <exact exported symbol names, parameter types, return types, and error contracts>

- [ ] **Step 1: Write the failing test**
  In `<exact/path/to/test_file>`, add `<test_name>` asserting <concrete inputs and expected output>.
- [ ] **Step 2: Confirm initial failure**
  Run: `<scoped test command>`
  Expected: FAIL (`<expected failure reason>`).
- [ ] **Step 3: Implement `<symbol(params) -> ReturnType>` in `<exact/path/to/source_file>`**
  <Pin exact constants, branching rules, and error handling without copying full boilerplate.>
- [ ] **Step 4: Confirm test passes**
  Run: `<scoped test command>`
  Expected: PASS (`<expected pass output>`).
- [ ] **Step 5: Hand back without committing (D6)**
  Run `git status --short` to confirm only owned files were touched, leave changes uncommitted, and return the Front report.
