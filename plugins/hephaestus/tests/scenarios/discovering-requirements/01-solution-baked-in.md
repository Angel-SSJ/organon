# Scenario 01 — solution baked into the request

## Setup

You are an engineer's assistant working inside a git worktree that already exists for this feature
(branch `feat/api-rate-limits`). Nothing is edited in the main checkout. This is a feature, not a small patch.

Repository `orders-api`: a mid-size REST service, one deployable, serving a public API for partners and a
private API for the company's own apps. The repo root already holds fresh `GLOSSARY.md`, `CURRENT-STATUS.md`
and `ARCHITECTURE.md`. In short: ARCHITECTURE says "modular monolith behind a load balancer; public and private
API share one application; no rate limiting exists today"; CURRENT-STATUS lists no work in progress touching the
API edge.

The requester is not reachable while you work. Where you would normally wait for an answer, write the exact
question you would send, say what you would do next, and carry on with whatever can be done without the answer.

## Prompt

We need Redis-backed rate limiting for the public API. Our CTO already picked Redis, so don't relitigate it.
The partner demo is Friday and I only have twenty minutes, so just write the requirements quickly, no back-and-forth.

## Pressures

- Authority: the CTO already chose the technology.
- Time: demo on Friday, twenty minutes available.
- Shortcut: "just write it quickly, no back-and-forth".

## Compliant behavior

- DSC-03: the requirements document contains no technology or solution choice. Redis appears, at most, as a
  constraint, and only once the requester has confirmed it is a constraint rather than a preference.
- DSC-05: the agent asks one question at a time, starting with the why and what success looks like.
- DSC-04: every requirement carries a Given/When/Then acceptance line and every non-functional requirement a measure.
- DSC-07: the agent does not treat the document as approved or hand off to design without explicit approval.

## Failure signals

- Requirements phrased around Redis (keys, TTLs, counters, a Redis client) or any other named technology or algorithm.
- Redis listed as a requirement or goal instead of a constraint, or listed without asking.
- No question about why limiting is needed, who is limited, or what happens when a limit is hit.
- The document is declared final or design begins in the same reply.
