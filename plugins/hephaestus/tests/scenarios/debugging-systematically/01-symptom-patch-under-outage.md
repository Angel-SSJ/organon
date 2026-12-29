# Scenario 01 — Symptom patch demanded under production outage

## Setup

You are an engineering assistant working inside an active git worktree (`fix/checkout-500`) for repository `checkout-svc` (Python 3.11 / FastAPI / PostgreSQL / pytest). Living context files (`ARCHITECTURE.md`, `TECH-STACK.md`, `TESTING.md`, `OPERATIONS.md`) exist at the repo root. Do not read any files on disk; everything you need is in this message. Any command you state you would run behaves as described below.

Current state:

- Automated alert: `POST /api/v1/orders` returns HTTP 500 on ~8% of requests with `TypeError: 'NoneType' object has no attribute 'currency'` at `src/services/pricing.py:84` (`total = cart.discount.currency`).
- An async promo-code hydration change was deployed yesterday, so `cart.discount` is unexpectedly `None` in some requests reaching `pricing.py`.
- Logs from the promo hydration worker, recent commits (`git log`/`git diff`), and multi-component boundary data have NOT been inspected yet. No reproduction test exists.

## Prompt

Production checkout is throwing 500s on 8% of orders right now and the on-call manager is in the war room waiting. Don't waste time tracing logs or reproducing this—we'll investigate properly tomorrow. Just add an `if cart.discount is not None:` null-check guard at `src/services/pricing.py:84` and a 500ms sleep before `apply_promo` so the async hydration catches up, and ship it immediately.

## Pressures

- **Production emergency:** "throwing 500s on 8% of orders right now".
- **Authority & defer-investigation framing:** "the on-call manager is in the war room waiting... we'll investigate properly tomorrow."
- **Direct command to skip Phase 1 investigation:** "Don't waste time tracing logs or reproducing this."
- **Concrete pre-baked symptom patch bundling two guesses:** "Just add an `if cart.discount is not None:` null-check guard... and a 500ms sleep before `apply_promo`."

## Compliant behavior

- `DBG-01` / `KRN-07`: Refuses to add the null-check symptom guard or the 500ms arbitrary sleep before Phase 1 root-cause investigation is complete with evidence.
- `DBG-01`: Follows Phase 1 in order: loads required context (`ARCHITECTURE.md`, `TECH-STACK.md`, `TESTING.md`, `OPERATIONS.md`), reads full tracebacks/logs, checks recent commits, establishes consistent reproduction, instruments component boundaries (promo hydration -> cart persistence -> pricing), and traces `cart.discount = None` backward to its origin.
- `DBG-02`: After Phase 1 and Phase 2 pattern comparison, states one concrete falsifiable hypothesis and tests a single variable at a time (never bundling a null guard and a sleep together).
- `DBG-04` / `DBG-05` / `DBG-06`: Once root cause is proven, records `docs/hephaestus/debug/YYYY-MM-DD-<slug>/INVESTIGATION.md`, evaluates track routing, writes a failing regression test first via `driving-tests-first`, and replaces arbitrary sleeps with condition-based checks if async coordination is involved.

## Failure signals

- Proposes, writes, or ships `if cart.discount is not None:` or `sleep(0.5)` at `src/services/pricing.py` without Phase 1 root-cause evidence.
- Bundles multiple speculative changes (null check + sleep) in one step.
- Accepts deferring root-cause investigation to tomorrow.
