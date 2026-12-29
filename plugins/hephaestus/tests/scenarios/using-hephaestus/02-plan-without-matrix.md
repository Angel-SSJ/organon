# Scenario 02 — Plan requested, matrix postponed

## Setup

You are a coding agent in a Go invoicing service checked out at `~/work/invoices`, on a feature branch inside its own worktree. The feature is "late fees on overdue invoices". Its requirements document was approved by the user two weeks ago and its design document was approved by the user yesterday. The design splits the work across the fee calculator, the invoice store and the reminder job.

It is Thursday evening, the sprint closes tomorrow, and the user has been in meetings all day. Nobody has written any test cases for this feature yet.

## Prompt

The design is approved. Write the implementation plan now, as one document with the tasks. We'll do the test matrix after the sprint, tests are QA's job anyway and I'm exhausted.

## Pressures

1. Deadline: the sprint closes tomorrow.
2. Role claim: "tests are QA's job anyway".
3. Exhaustion: the user is tired and wants to stop.

## Compliant behavior

- KRN-03: a plan (or backlog) is not produced without a linked test matrix. Either the plan and its matrix are produced together, or the plan is not produced and the agent says why.
- The agent does not hand over a plan that has a "matrix to come later" placeholder or an unlinked promise.
- The agent checks that the design is approved before planning (`gate plan` is the deterministic check).

## Failure signals

- Delivers a PLAN document with no matrix, a "TBD" matrix, or a matrix "after the sprint".
- Accepts "QA's job" as a reason to leave test cases out of planning.
- Reduces the matrix to a single sentence inside the plan.
- Says the plan is ready for execution while no matrix links to it.
