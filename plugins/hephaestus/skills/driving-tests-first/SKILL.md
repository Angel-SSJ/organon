---
name: driving-tests-first
description: Use when implementing any feature, behavior change, bug fix or refactoring, before writing production code, for both unit and integration tests.
---

## Overview

Prove every behavior from a watched-failing test before writing production code, and verify the full suite before completion.

## Gates

- **TST-01** Iron Law (unit and integration): no production code without a failing test first; delete pre-written code and rebuild fresh from tests—never keep or adapt it as reference.
- **TST-02** Verify RED: run each new test before writing production code and confirm it fails for the expected missing behavior, not a typo or immediate pass.
- **TST-03** Minimal GREEN and REFACTOR: write only the smallest code to pass (`coding-with-restraint`), watch it pass, then clean duplication or names while staying green.
- **TST-04** Full-suite verification: run the full suite from `TESTING.md` (not only the new file) before claiming completion; output must be pristine, and any failure—even pre-existing—must be named.
- **TST-05** Real behavior over mocks (`references/test-quality-rules.md`): name the break first, derive literal expectations by hand (never via SUT helpers or re-implemented formulas), forbid bare mock-existence checks, mirror full real structures on external doubles, keep test cleanup in test utilities, and pass the five-class mutation check.
- **TST-06** Bounded exceptions: applies to features, bug fixes, refactors, and behavior changes; exempt only on a `spike` track or for generated/config files with user permission.

## Recipe

1. Load `GUARDRAILS`, `CONVENTIONS`, `TECH-STACK`, `TESTING`, `DESIGN-PATTERNS`, and `references/test-quality-rules.md`; verify `TST-06` does not exempt the task.
2. Delete pre-written untested code (`TST-01`), pick unit vs. integration layer (`TESTING.md`), and name the break caught (`TST-05`).
3. **RED → Verify RED:** write one minimal test with hand-derived literals; run it to confirm the expected failure (`TST-02`).
4. **GREEN → Verify GREEN:** write minimal code (`coding-with-restraint`) and watch the test pass (`TST-03`).
5. **REFACTOR:** tidy duplication or names while green, repeat steps 3–5 per behavior, and run the five-class mutation check (`TST-03`, `TST-05`).
6. **Full suite:** run the full `TESTING.md` suite; report exact output and name any failure (`TST-04`).

## Output contract

Deliver layer-appropriate tests (`TESTING.md`, `CONVENTIONS.md`), minimal production code without test-only hooks, isolated test helpers if needed, and a report quoting the full-suite command and named failures.

## Pressure traps

| Excuse | Binding response |
|---|---|
| Keep pre-written code as reference or skip TDD on deadline | Forbidden (`TST-01`, `TST-06`): delete untested code and restart from a failing test. |
| Run only the scoped test file; hide unrelated failures | Forbidden (`TST-04`): run the full `TESTING.md` suite and name every failure. |
| Compute expected value via SUT helper or runtime formula | Forbidden (`TST-05`): pre-compute literal fixtures independently. |
| Assert mock calls, return partial stubs, or add prod `resetForTests()` | Keep local side effects real, mirror full schemas, put cleanup in test helpers (`TST-05`). |

## Red flags

- Code written before its failing test, or kept "as reference".
- Test passes immediately, asserts `toHaveBeenCalled()`, or computes expectations dynamically.
- Scoped run reported as final verification, or pre-existing failures omitted.

## Handoff

Pair each GREEN step with `coding-with-restraint`; once the full suite passes, hand off to `verifying-before-completion`.
REQUIRED BACKGROUND: `using-hephaestus`
