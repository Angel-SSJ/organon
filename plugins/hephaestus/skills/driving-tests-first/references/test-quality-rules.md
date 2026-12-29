# Test Quality Rules (Unit and Integration)

Load this guide whenever designing, writing, or reviewing unit and integration tests.

## 1. Name the break before writing the test

Before authoring assertions, state the exact production defect that must turn the test red: a wrong conditional branch, an off-by-one boundary, a dropped persistence call, a malformed-input bypass, or a broken contract.

- **Reject change detectors:** Do not lock in internal constant values, exact human-facing copy, or private helper layout that breaks on intentional refactoring while missing real bugs. Test the observable behavior controlled by those choices (for example, verify that four transient failures stop after the third retry rather than asserting a constant equals `3`).
- **Reject source-text assertions:** Asserting that a script, config, or prompt contains a literal substring proves nothing about runtime behavior. Execute scripts or components against controlled inputs and check exit codes, outputs, or persisted state.
- **Test your boundary, not the framework:** Do not verify that an external library routes requests or maps fields as documented. Assert the contract your module enforces—validation rules, status codes, serialized payloads, and side effects. Add a single narrow characterization test only when documenting an unexpected third-party quirk.

## 2. Derive expected values by hand

Compute expected outputs independently from the specification or a pre-calculated fixture using concrete literals. Never calculate the expected side of an assertion by calling the function under test, invoking its internal helpers, or duplicating the production expression dynamically at test runtime.

**Illustrative example** (pseudocode — hand-derived literal vs. tautological derivation):

```text
# Wrong: duplicates production hashing/formatting logic dynamically at test time
expected_header = "sha256=" + hmac_sha256(secret, serialize(event))
assert sent_request.headers["X-Signature-256"] == expected_header

# Right: pre-computed literal over a fixed input fixture
fixed_json = '{"eventId":"evt_1","amountCents":2500}'
expected_literal = "sha256=9f8c2a..."  # pre-computed independently for fixed_json + secret
assert sign_payload(secret, fixed_json) == expected_literal
```

When a test checks exact serialized output, lock both the fixed serialized input and its independently derived expected literal (or table of literal input/output pairs).

## 3. Choose the right layer and mock only slow or external boundaries

- **Place tests in their true layer (`TESTING.md`):** Tests that exercise real local storage (such as an ephemeral database or filesystem), multi-module wiring, or HTTP handlers belong in the integration suite; fast in-memory domain logic checks belong in the unit suite.
- **Keep local side effects real:** Before stubbing any collaborator, list every side effect the real implementation performs (database writes, cache updates, file creation, audit records). Mock only slow, non-deterministic, or external boundaries (remote APIs, system clocks, random generators) and keep local persistence and domain collaborators real.
- **Switch to integration when doubles balloon:** If mock wiring grows larger than the assertion logic, requires mimicking multiple internal calls, or breaks whenever internals shift, drop the mocks and write an integration test against real components.

## 4. Exercise real behavior with complete doubles

- **Zero mock-existence assertions:** Never treat `mock was called` or a stub element check as proof of correctness. Assert the resulting state change, returned data, persisted record, or emitted payload.
- **Mirror complete real structures:** Boundary stubs must return every documented field of the real upstream response—not a partial subset containing only the keys the happy path happens to read. Omitting fields masks integration failures downstream.
- **Use branch-specific fixtures:** Give success, retryable failure, fatal error, and malformed response paths distinct stubs, and assert exact payload/argument contracts when ordering or arguments matter.
- **Keep test-only cleanup in test utilities:** Never add reset, teardown, or state-clearing methods (such as `resetForTests`) to production classes. Construct isolated per-test instances or place lifecycle cleanup exclusively inside test helper modules.

## 5. Mutation check before closing a test file

Before finishing, mentally inject five classes of defects into the production code and confirm that at least one test fails for each realistic fault:

| Defect class | What your tests must catch |
|---|---|
| Wrong constant or operator | Changing `<` to `<=`, altering a retry cap, or shifting a rounding boundary fails a boundary case. |
| Wrong branch | Inverting a conditional, skipping a status check, or taking the fallback path fails a branch test. |
| Missing side effect | Removing a database insert, audit record, header, or state transition fails an observable assertion. |
| Empty or default return | Returning an empty list, null, zero, or an unvalidated default fails a concrete value assertion. |
| Unhandled boundary inputs | Zero, empty string, whitespace-only, missing/null, unauthorized, and malformed payloads raise or reject explicitly. |

## 6. When stuck

| Problem | Action |
|---|---|
| Unsure how to start testing | Write the caller code and assertion you wish existed, then design the minimal API to satisfy it. |
| Test setup is huge or tangled | Simplify the production interface or split responsibilities; bloated setup signals tight coupling. |
| Everything seems to need a mock | Move to the integration layer with real local dependencies and stub only the external boundary. |
| Expected value uses crypto or serialization | Pre-compute the literal expectation offline for one fixed input fixture; do not re-implement the formula in the test. |
| Pre-existing tests fail elsewhere | Never alter unrelated modules during the current task; run the full suite and name every failure in your report. |
