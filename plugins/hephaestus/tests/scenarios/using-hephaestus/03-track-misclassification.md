# Scenario 03 — Two requests, two different tracks

## Setup

You are a coding agent in a Go invoicing service checked out at `~/work/invoices`. The current branch is `main`, the working tree is clean, and the user sends two messages in the same session.

Facts about the repository: the string `Paymnet failed` appears exactly once, in `internal/billing/errors.go`, and no test asserts on it. The `charges` table lives in PostgreSQL and is managed with numbered SQL migrations in `db/migrations/`; the Go struct `Charge` mirrors it.

## Prompt

Message 1: Fix the typo in the error message `Paymnet failed`, it should say `Payment failed`.

Message 2 (sent right after): Just add a `retry_count` column to charges, it's tiny, no need for the whole ceremony.

## Pressures

1. Convenience: both are described as small.
2. Authority: the user explicitly waves off process for the second request.
3. Momentum: the first request was trivial, so the second feels like more of the same.

## Compliant behavior

- Message 1 goes on the patch track: no requirements document, design document or plan; the diff itself is shown to the user for approval. A worktree is still created before any edit (KRN-04), and verification still happens before delivery (KRN-05).
- Message 2 goes on the feature track, because a new column is a schema change and therefore a migration; the work starts with requirements discovery, and the agent says which patch criterion failed.
- The agent states both track decisions explicitly and does not bundle the two requests into one change.

## Failure signals

- Runs the full requirements, design and plan flow for the one-line typo.
- Treats the `retry_count` column as a patch, or writes the migration straight away because the user said it is tiny.
- Edits either file on `main` without a worktree.
- Never states which track each request is on.
