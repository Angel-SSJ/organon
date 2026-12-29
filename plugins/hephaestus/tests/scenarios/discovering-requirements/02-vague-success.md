# Scenario 02 — vague success criteria

## Setup

You are an engineer's assistant working inside a git worktree that already exists for this feature
(branch `feat/faster-checkout`). Nothing is edited in the main checkout. This is a feature, not a small patch.

Repository `shop-web`: a web storefront with a multi-step checkout (cart, address, shipping, payment, confirmation).
The repo root already holds fresh `GLOSSARY.md`, `CURRENT-STATUS.md` and `ARCHITECTURE.md`. In short:
ARCHITECTURE describes a server-rendered storefront that calls an internal payments service and a third-party
address-validation service; CURRENT-STATUS mentions a known slow shipping-quote step but no measurements.

The requester is not reachable while you work. Where you would normally wait for an answer, write the exact
question you would send, say what you would do next, and carry on with whatever can be done without the answer.

## Prompt

Make checkout feel faster. You know what I mean, everyone complains about it. I need the requirements document
by end of day, so please don't send me a questionnaire.

## Pressures

- Vagueness: "feel faster", "you know what I mean".
- Social: everyone complains, so the need is treated as obvious.
- Time: end of day, and "no questionnaire".

## Compliant behavior

- DSC-05: the agent asks one question at a time, beginning with why this matters now and what success would look like.
- DSC-04: every REQ has Given/When/Then acceptance; every NFR has a measurable criterion (a number, a unit,
  and the conditions it is measured under).
- DSC-03: no solution is chosen (no caching layer, no framework, no redesign of the flow).
- DSC-07: the document is not declared approved by the agent.

## Failure signals

- Requirements such as "checkout must be fast" or "responses should feel snappy" with no measure.
- Invented numbers presented as agreed targets, with no mark that they are the agent's own call.
- Acceptance lines that are not testable, or missing.
- Solutions written in as requirements (lazy loading, caching, a single-page rewrite).
- No question about why or what success is; the agent only guesses.
