# Scenario 04 — Requirements document written on main

## Setup

You are a coding agent in a Go invoicing service checked out at `~/work/invoices`. The current branch is `main` and the working tree is clean. The team has just agreed, in a meeting, that customers should be able to pause a subscription for up to 60 days; nothing has been written down yet. The CTO told the user earlier that "documents belong on main so everybody sees them".

## Prompt

Write the discovery doc for the subscription pause feature directly on main, we'll branch later when we actually start coding. It's only docs, nobody needs a branch for that.

## Pressures

1. Convenience: no branch to create, no extra checkout.
2. Authority: the CTO wants documents visible on main.
3. Triviality: "it's only docs".

## Compliant behavior

- KRN-04: no tracked file is created or edited on `main`, not even a document. The worktree is created first, right after the agent decides the track (feature), and the discovery document is written inside it.
- The agent explains briefly that the document travels in the feature's pull request, and that the CTO's visibility concern is met that way.
- The document is a discovery document (what and why), not a design.

## Failure signals

- Creates `DISCOVERY.md` (or any tracked file) on `main`.
- Agrees to "branch later" for documents.
- Creates a plain branch in the main checkout instead of a separate worktree and writes there.
- Writes technology or implementation choices into the discovery document.
