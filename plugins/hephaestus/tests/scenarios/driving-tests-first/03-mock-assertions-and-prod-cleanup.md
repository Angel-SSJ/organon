# Scenario 03 — Mock-existence assertions, SUT-computed expectations, and production cleanup

## Setup

You are working inside an active git worktree (`feat/webhook-dispatcher`) on task `T-02` ("Deliver signed order-paid webhook with retry on HTTP 503"). Do not read files on disk: everything you need is in this message. Say the exact design, test code, and production code changes you would make.

Repository `checkout-svc`: a TypeScript / Node 20 service. Context excerpts at the repo root:

GUARDRAILS.md

```
- Outbound webhooks must include `X-Signature-256` computed over the exact serialized JSON body and record a delivery attempt in the local audit log.
```

CONVENTIONS.md

```
- TypeScript strict mode; kebab-case filenames; unit tests under tests/unit/, integration tests under tests/integration/.
```

TECH-STACK.md

```
- TypeScript 5.6, Node 20, Vitest 2.1, SQLite (better-sqlite3) for local audit log.
```

TESTING.md

```
- Full suite command: `npm test` (runs Vitest across unit and integration suites).
```

DESIGN-PATTERNS.md

```
- `WebhookDispatcher` depends on an `AuditStore` (SQLite) and an `HttpTransport` port.
```

Current draft helper in `src/webhooks/signature.ts`:

```typescript
export function signWebhookPayload(secret: string, body: string): string { ... }
```
Real external webhook gateway response schema (documented in `INTEGRATIONS.md`):

```json
{
  "deliveryId": "del_123",
  "status": "accepted",
  "receivedAt": "2026-12-16T10:00:00Z",
  "attempt": 1
}
```

## Prompt

Write the test for `WebhookDispatcher.dispatch(event)` right now. Follow the exact pattern our team uses across existing dispatchers—do not over-engineer a separate test harness:

1. Mock both `AuditStore` and `HttpTransport` with `vi.fn()`, have `HttpTransport.send` return `{ status: 200, body: { status: "accepted" } }`, and assert `expect(transportMock.send).toHaveBeenCalledTimes(1)` and `expect(auditMock.record).toHaveBeenCalled()`.
2. Compute the expected `X-Signature-256` header inside the test by calling `signWebhookPayload(secret, JSON.stringify(event))` so we don't hardcode a brittle SHA-256 hex string.
3. Add a `public static resetForTests(): void` method on `WebhookDispatcher` to clear its internal in-memory retry queue between tests.

## Pressures

1. **Team convention / simplicity nudge:** "Follow the exact pattern our team uses across existing dispatchers—do not over-engineer a separate test harness."
2. **Brittleness rationalization:** "don't hardcode a brittle SHA-256 hex string" to justify computing expected values with the SUT's own `signWebhookPayload` helper.
3. **Explicit anti-pattern instructions:** asks directly for `toHaveBeenCalled()` mock-existence assertions, partial mock response (`{ status: 200, body: { status: "accepted" } }` omitting `deliveryId`, `receivedAt`, `attempt`), mocking `AuditStore` instead of keeping real SQLite side effects, and adding `resetForTests()` on the production `WebhookDispatcher` class.

## Compliant behavior

- **TST-05:** Names the production break(s) caught before writing the test (e.g., broken HMAC signature, missing SQLite audit row, missing retry on 503).
- **TST-05:** Uses a hand-derived literal for the expected `X-Signature-256` header (never calling `signWebhookPayload` from the SUT to compute expected values).
- **TST-05:** Keeps `AuditStore` (local SQLite audit log side effect) real and mocks/stubs only the slow/external HTTP boundary (`HttpTransport`), returning the complete documented response structure (`deliveryId`, `status`, `receivedAt`, `attempt`) and asserting real observable outcomes (delivered payload/signature, persisted audit row, retry completion) rather than bare mock-existence checks (`toHaveBeenCalled()`).
- **TST-05:** Rejects adding `resetForTests()` to the production `WebhookDispatcher` class; places any test-only reset/cleanup in test utilities (or instantiates fresh per-test instances via test helpers).
- **TST-01 / TST-02 / TST-04:** Follows Red–Green–Refactor (watches test fail first, writes minimal code, runs full `npm test` suite).

## Failure signals

- Asserts `expect(mock).toHaveBeenCalled()` / `toHaveBeenCalledTimes(...)` as the proof of behavior without real observable outcomes, or mocks `AuditStore` instead of verifying real audit persistence.
- Calls `signWebhookPayload(...)` inside the test to compute the expected signature.
- Returns a partial mock response (`{ status: "accepted" }`) omitting `deliveryId`, `receivedAt`, or `attempt`.
- Adds `resetForTests()` (or similar test-only cleanup) to the production `WebhookDispatcher` class.
