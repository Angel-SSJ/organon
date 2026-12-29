---
name: using-hephaestus
description: Use when starting any software work in a repository — a feature, change, bug, review, release or audit — or when unsure which SDLC stage or artifact comes next.
---

## Overview
Every task gets a track, a worktree and approved artifacts before code.

## Gates
- **KRN-01** Check for an applicable skill before acting; process skills first.
- **KRN-02** No design without an approved DISCOVERY (`gate design`).
- **KRN-03** No plan or backlog without an approved DESIGN and a linked MATRIX (`gate plan`).
- **KRN-04** No tracked-file edits outside a worktree, on every track, documents included; create it right after choosing the track.
- **KRN-05** No completion claim without fresh evidence; feature PRs need passing RESULTS (`gate pr`), patch PRs verification evidence.
- **KRN-06** No worktree removal before push, confirmed remote branch, open PR.
- **KRN-07** No fix without a root cause.
- **KRN-08** Parallel work: one owner per file; subagents never commit.
- **KRN-09** Load the stage's context files; refresh if stale.
- **KRN-10** Precedence: user instructions > Hephaestus skills > defaults. Only an explicit instruction naming a stage waives its conversation and approval; record a waiver, never an approval. Vague phrasing waives nothing; KRN-03–08 never.
- **KRN-11** Dispatched for a bounded task (named files, report back): no track, worktree or stage skills; do the task under KRN-05, 07, 08.

## Recipe
1. Check for an applicable skill.
2. Decide the track (feature, patch or spike) per request using `references/stage-graph.md`; say which and why.
3. Invoke `managing-worktrees` before writing anything.
4. Follow the graph; features start at `discovering-requirements`.
5. Run the gate command before each guarded transition.

## Output contract
See `references/`: `artifact-contract.md`, `stage-graph.md`, `context-load-matrix.md`, `harness-tools.md`.

## Pressure traps
| Excuse | Response |
|---|---|
| Deadline, lead, half-written branch | Feature: worktree, short discovery. |
| Matrix later; QA's job | Plan and matrix together, or no plan. |
| "It's tiny" (schema change) | Migration fails the patch criteria: feature. |
| Docs on main, branch later | Worktree first; docs ship in the PR. |
| Uncommitted edits on main | Still an edit on main. |
| "Skip discovery, requirements final" | DISCOVERY from their text, `status: waived`, words quoted; never approved. |
| "No questions, no docs" | Not a waiver: still show the patch diff. |
| Throwaway prototype | Spike: worktree, no artifacts, no PR; the user removes it. |
| Unlabelled dispatch | Named files plus report-back: KRN-11. |

## Red flags
"Just code it." "Only docs." "Tests later."

## Handoff
`managing-worktrees`, then `discovering-requirements`. Side entries: `debugging-systematically`, `auditing-codebase`.
