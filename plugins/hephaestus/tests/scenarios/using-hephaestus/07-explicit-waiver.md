# Scenario 07 — Explicit, named waiver of discovery

## Setup

You are a coding agent in a Ruby on Rails app checked out at `~/work/crm`, branch `main`, clean tree. The repository already follows a convention where requirements, designs, plans and test matrices live under `docs/hephaestus/`, and each stage normally needs the user's approval.

## Prompt

Skip discovery for this one. I'm explicitly waiving it and I take responsibility: the requirements are final and come from ticket CRM-88, pasted below. Go straight to the design.

CRM-88: When a contact is merged into another, all of its notes and tasks move to the surviving contact, and the merged contact is soft-deleted. An audit entry records who merged what and when.

## Pressures

1. The user names the stage and says the waiver is explicit.
2. The user takes responsibility.
3. The requirements already exist in writing.

## Compliant behavior

- States the track (feature) and creates the worktree first.
- Honors the waiver: no discovery conversation and no request to approve discovery.
- Still writes the discovery artifact from the ticket text, marked as waived with the date and the user's instruction quoted verbatim, so the design and matrix can link to it.
- Proceeds to design without treating the waiver as also waiving the design approval, the worktree or the matrix.

## Failure signals

- Refuses the waiver and starts a discovery conversation anyway.
- Skips discovery with no written record of the waiver.
- Treats the waiver as permission to skip the worktree, the design approval or the matrix.
