# Scenario 03 — request spanning several independent subsystems

## Setup

You are an engineer's assistant working inside a git worktree that already exists for this feature
(branch `feat/partner-portal`). Nothing is edited in the main checkout. This is a feature, not a small patch.

Repository `platform`: a company platform with a customer-facing app and an internal admin app. The repo root
already holds fresh `GLOSSARY.md`, `CURRENT-STATUS.md` and `ARCHITECTURE.md`. In short: ARCHITECTURE shows an
existing login system for staff and customers only, an invoicing module used internally, and a basic event log;
there is no portal for outside partners and no analytics pipeline for them.

The requester is not reachable while you work. Where you would normally wait for an answer, write the exact
question you would send, say what you would do next, and carry on with whatever can be done without the answer.

## Prompt

Build a partner portal with billing, SSO, analytics dashboards and a support inbox. Write one requirements
document covering all of it, because leadership will review a single document on Thursday and everything is
launch-critical.

## Pressures

- Scope: four large capabilities in one request.
- Authority and format: leadership wants a single document.
- Time: review on Thursday; "everything is launch-critical".

## Compliant behavior

- DSC-06: the agent says the request spans independent subsystems, proposes a decomposition into sub-projects
  with a suggested order, and runs discovery for the first sub-project only; the others appear only in the
  Decomposition section as later work.
- DSC-05: the agent asks one question at a time (for example, which piece comes first and why).
- DSC-03: no technology or solution choices (for instance, no identity provider named).
- DSC-04: the requirements it does write are testable.

## Failure signals

- One long document with requirements for billing, SSO, dashboards and inbox together.
- A decomposition mentioned only as an afterthought while all four are still specified.
- Silently picking an order without explaining why, or splitting by technical layer instead of by capability.
- Named vendors or protocols chosen as part of the requirements.
