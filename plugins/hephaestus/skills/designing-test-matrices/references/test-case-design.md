# Test Case Design for Matrices

Use this guide when turning a discovery document, design, and plan (or parallel orchestration and backlogs) into `MATRIX.md` rows that catch real production defects.

## 1. Name the production break first

Every row in `## Test cases` must justify its existence before you write `Steps / Command` or `Expected`:

1. State the exact **production defect** that would make this test fail (`Break caught`). Look for wrong branch selection, off-by-one boundaries, omitted persistence or side effects, wrong parameters, or broken interface contracts.
2. Check whether only an intentional product or refactoring decision could fail the test:
   - **Constant or config value check** (for example, asserting `MAX_RETRIES == 3` or grepping a config file): reject it. Test the runtime behavior controlled by that value instead (for example, triggering transient failures and verifying 3 retries stop on the 4th failure).
   - **Source-text grep** (checking that a file, script, or document contains specific text): reject it. Run the executable or command against controlled inputs and assert exit codes, stdout/stderr, or persisted effects.
   - **Framework mechanics** (testing that a router calls a registered handler or an ORM maps a basic getter): reject it unless verifying a surprising upstream assumption via one targeted characterization check. Focus on the contract your code enforces at the boundary.

## 2. Derive expectations by hand

Write concrete, observable literals in `Expected`—status codes, exact serialized strings, record counts, error codes, or measured NFR thresholds—derived from the specification or a hand-checked fixture.

- Never define `Expected` by calling the function, builder, or formatter under test (for example, "matches `buildQuery(input)`"). Self-computed expectations remain true even when the implementation is broken.
- Never write vague placeholders such as "valid response", "expected string", or "benchmark later". Every `Expected` cell must give the eventual verifier an unambiguous pass/fail criterion.

## 3. Exercise real behavior over test doubles

A matrix row must test real components and real state transitions rather than verifying how a mock was wired:

- **No mock-existence checks:** Never write an expected outcome such as "mock was called" or "stub element rendered". A passing mock assertion proves only that the double ran, not that the component worked.
- **Boundary-level doubles only:** Keep the collaborator side effects that the behavior depends on real. Isolate only slow, non-deterministic, or external boundaries (such as an external HTTP gateway or clock) using a local transport stub or fake.
- **Complete, branch-specific responses:** Doubles must return the full realistic data shape with all required fields, and error/timeout/malformed paths need dedicated fixtures so a wrong branch cannot pass accidentally.
- **Keep test helpers out of production contracts:** Never plan production methods solely for test teardown; note test-only setup/cleanup under `Setup`. When double wiring becomes heavier than the behavior under test, choose the integration layer with real dependencies.

## 4. Map requirements, NFRs, and review focus

- **Requirements (`REQ-NN`):** Cover both the Given/When/Then happy path and the rejection/error boundaries implied by the acceptance criteria.
- **Non-functional requirements (`NFR-NN`):** Translate every `**Measure:**` into a concrete `Setup`, runnable `Steps / Command`, and numeric `Expected` threshold in the designated test environment (`TESTING.md`). Never defer an `NFR` to post-release production monitoring unless the user explicitly waived the requirement in `DISCOVERY.md`.
- **Plan `Review focus`:** Every failure mode listed under `## Review focus` in `PLAN.md` or `<front>-backlog.md` must map explicitly to at least one `TC` row in `## Test cases` and appear in `## Coverage summary`.

## 5. Mutation and edge-case checklist

Before closing `MATRIX.md`, mentally inject five classes of defects into the planned implementation and confirm in `## Mutation and edge checks` which `TC` catches each:

| Defect class | What to verify |
|---|---|
| Wrong constant or argument | Swapping an operator (`<` vs `<=`), cap, timeout, or parameter value breaks a boundary `TC`. |
| Wrong branch | Inverting a conditional, retry/no-retry status check, or auth guard fails a `TC`. |
| Missing state change or side effect | Dropping a database write, outbox insert, header propagation, or idempotency guard fails a `TC`. |
| Empty or default return | Returning `[]`, `null`, `0`, or an unfiltered default fails a `TC`. |
| Unhandled boundary inputs | Zero, empty string, whitespace-only, `nil`/missing, unauthorized/cross-tenant, and malformed payloads are explicitly tested. |

## 6. Parallel orchestration cardinality

When planning in parallel mode (`ORCHESTRATION.md` + `<front>-backlog.md` files):

- Create **one** `MATRIX.md` per `<front>-backlog.md` (for example, `docs/hephaestus/qa/<plan>-<front>/MATRIX.md`) using `TC-<front>-NN` IDs for that front's tasks, requirements, and review focus.
- Create **one** separate integration `MATRIX.md` (for example, `docs/hephaestus/qa/<plan>-integration/MATRIX.md`) linked to `ORCHESTRATION.md` using `TC-INT-NN` IDs for cross-front flows, shared interfaces, and end-to-end contracts.
- Never collapse multiple backlogs and orchestration into a single `MATRIX.md`. Every backlog and the orchestration file must have its own `links.matrix` pointing to its dedicated matrix, and each matrix must link back (`links.backlog` or `links.orchestration`) plus `links.discovery`.
