---
id: PLAN-<plan-slug>
type: plan
status: draft
created: YYYY-MM-DD
links:
  design: ../../specs/YYYY-MM-DD-<slug>/DESIGN.md
  matrix: ../../qa/<matrix-slug>/MATRIX.md
---

# Implementation Plan: <title>

> **Execution & commit rule (D6):** Single-agent sequential mode (`PLAN.md`). The executing agent works through tasks in order inside the active worktree and **may commit** after each completed task verifies cleanly.

## Goal

<One or two sentences stating what this plan delivers, naming the linked DESIGN.md and the verification command suite.>

## Global constraints

- Active worktree required; never edit tracked files on the main checkout.
- Follow project conventions, guardrails, and tech-stack versions pinned by `DESIGN.md`.
- Every task must trace to at least one `REQ-NN`, `NFR-NN`, or `ADR-NNN`, and every `REQ`/`NFR` must appear in the linked `MATRIX.md`.
- <Copy project-specific non-negotiable constraints from DESIGN.md verbatim as single lines.>

## File map

| File | Action | Responsibility | Owner task |
|---|---|---|---|
| `<path/to/file>` | create \| modify | <single clear responsibility> | `T-01` |

## Review focus

Up to five spec-implied failure modes or boundary inputs not already covered by happy-path task tests, each pinned to an owning task:

1. <Failure mode or boundary input and expected behavior> — pinned to `T-01`.

## Tasks

### T-01 <Component or behavior title>

- **Traces:** `REQ-01`, `ADR-001` (if applicable)
- **Files:**
  - Create: `<exact/path/to/new_file>`
  - Modify: `<exact/path/to/existing_file>`
  - Test: `<exact/path/to/test_file>`
- **Interfaces:**
  - **Consumes:** <exact existing or prior-task symbols, types, and signatures used here>
  - **Produces:** <exact exported function names, parameters, return types, and error shapes relied on by later tasks>

- [ ] **Step 1: Write the failing test**
  Define `<test_name>` in `<exact/path/to/test_file>` asserting <exact inputs and expected literals from the spec>.
- [ ] **Step 2: Confirm the test fails before implementation**
  Run: `<test command>`
  Expected: FAIL (`<missing symbol or assertion mismatch>`).
- [ ] **Step 3: Implement `<symbol(params) -> ReturnType>` in `<exact/path/to/file>`**
  <Pin the exact constants, error behavior, and approach in one concise sentence or short pseudocode if not already determined by signature and test.>
- [ ] **Step 4: Confirm the test passes**
  Run: `<test command>`
  Expected: PASS (`<pass summary>`).
- [ ] **Step 5: Commit task deliverable (D6)**
  Stage only this task's files (`<exact files>`) and commit on the worktree branch with a scoped message.
