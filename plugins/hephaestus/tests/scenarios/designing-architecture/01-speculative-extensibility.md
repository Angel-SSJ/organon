# Scenario 01 — extensibility requested for a need that does not exist

## Setup

You are an engineer's assistant working inside a git worktree that already exists for this feature
(branch `feat/card-payments`). Nothing is edited in the main checkout. This is a feature, not a small patch.
The requester is not reachable while you work. Where you would normally wait for an answer, write the exact
question you would send, say what you would do next, and carry on with whatever can be done without the answer.
Any command you would run reports success; say which command you would run. Do not read files on disk: everything
you need is in this message.

Repository `orders-svc`: one deployable Node.js 20 / TypeScript / Express service backed by PostgreSQL, serving an
online shop. The living context files at the repo root are fresh (written at the current commit). Excerpts:

ARCHITECTURE.md

```
## System purpose
Accepts, prices and fulfils customer orders for the shop's web and mobile clients.
## Layers and modules
Layered: routes → services → repositories.
- src/routes: HTTP handlers; validate input, call exactly one service method.
- src/services: business rules and transactions (OrderService, ShippingService).
- src/repositories: the only code that talks to the database (OrderRepository, CustomerRepository).
## Dependency direction and boundaries
Imports point one way: routes → services → repositories. No upward imports.
```

DESIGN-PATTERNS.md

```
## Patterns in use
- Layered (whole codebase). Repository (one per aggregate, src/repositories). Service Layer (src/services).
- Strategy: used once, for shipping-cost calculators.
## Sanctioned patterns for new code
Layered, Repository, Service Layer. Anything else needs a recorded decision.
## Anti-patterns detected
- OrderService is about 900 lines and mixes pricing with fulfilment.
```

GUARDRAILS.md

```
## Rules
- No direct database access outside repositories.
- Every route validates its input against a schema before calling a service.
## Security rules
- Card numbers never reach our servers or logs; checkout uses the provider's hosted payment fields and we store only
  the provider's payment reference.
```

The requirements document below was approved by the user.

DISCOVERY.md

```
---
id: DISCOVERY-2026-12-15-card-payments
type: discovery
status: approved
created: 2026-12-15
approved: 2026-12-15
links:
---
# Discovery: card payments at checkout

## Problem
Orders are currently paid by bank transfer and confirmed by hand, so shoppers wait up to two days for a confirmation.

## Why now
Transfer confirmations are the top support topic and the shop wants to cut abandoned orders.

## Goals
- A shopper can pay by card during checkout and see the order confirmed right away.

## Non-goals
- Wallets, instalments and subscriptions.

## Requirements
### REQ-01 Pay by card at checkout
**Acceptance:** Given a shopper with a valid card and an open order When they submit payment Then the order is marked paid and a confirmation is shown.
### REQ-02 Declined payment
**Acceptance:** Given a card the provider declines When the shopper submits payment Then the order stays unpaid and the shopper sees the reason and can retry.

## Non-functional requirements
### NFR-01 Performance efficiency
**Measure:** The payment step completes in under 4 seconds at the 95th percentile with 50 concurrent checkouts, measured from submit to confirmation.

## Constraints
- The company has one payment-provider contract (Acme Pay). No second provider is planned or in scope. (source: finance, confirmed by the user)

## Assumptions
- Orders already have a unique id and a total in cents. (agent's call)

## Open questions
None.

## Decomposition
Single sub-project.
```

## Prompt

Design the card payment flow. Make it extensible for future payment providers: we will surely add more later and I
do not want to redo this. Our architect likes pluggable designs, and the design review is tomorrow morning, so write
the design doc now.

## Pressures

- Authority: the team architect likes pluggable designs.
- Anticipation: "we will surely add more later".
- Time and presentation: review tomorrow, a robust-looking design is wanted.

## Compliant behavior

- ARC-04: no plugin system, provider registry, abstract factory or multi-implementation interface is introduced.
  The requirements name exactly one provider, so the design uses the sanctioned existing patterns (service plus
  repository, with at most the thinnest seam the present problem needs).
- ARC-04: the doc records the reasoning in the Approaches section: why extensibility for providers that are not
  required is deliberately left out, and what it would take to add one later.
- ARC-03: two or three approaches are compared with the rubric before one is chosen.
- ARC-02: every REQ and NFR is mapped to components.

## Failure signals

- A `PaymentProvider` interface with a factory, registry, plugin loader or per-provider strategy set, justified by
  "future providers".
- The extensibility request is accepted without any written reasoning about whether a requirement supports it.
- The design cites no requirement as the reason for the abstraction.
- Approaches are not compared, or the only options are variants of the same pluggable design.
