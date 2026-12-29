# Debugging Techniques

Stack-agnostic techniques used during `debugging-systematically` Phase 1–4.

## 1. Backward root-cause tracing

When a failure surfaces deep in a call stack (a missing field, wrong working directory, corrupt record, or unexpected null), patching at the crash site only hides the downstream symptom.

1. **Record the immediate failure:** capture the exact failing expression, arguments, and full call stack.
2. **Inspect the direct caller:** identify which caller supplied the invalid value or unexpected state.
3. **Walk upward toward creation:** repeat one frame at a time until you reach the line where the invalid value was constructed, omitted, or mutated.
4. **Instrument before the dangerous step:** when static reading cannot show which caller triggered the path, add temporary pre-operation logging capturing the bad inputs, execution context, environment flags, and current call stack, then run the reproduction once.
5. **Fix at the source:** correct the origin that produced the bad state, not only the consumer that tripped on it. Remove temporary instrumentation once the regression test captures the defect.

## 2. Defense-in-depth validation

After fixing the root cause at its origin, add layered checks along the data flow so a future caller, refactor, or test double cannot reintroduce the same failure silently:

1. **Entry boundary:** reject empty, malformed, or out-of-range inputs at public APIs, CLI handlers, or constructors with clear errors.
2. **Domain / business logic:** verify invariants inside internal operations so callers bypassing the outer entry point are still caught.
3. **Environment / context guard:** enforce safety limits specific to the active mode (for example, blocking destructive writes outside temporary directories during test runs).
4. **Diagnostic instrumentation:** emit structured pre-operation context (inputs, environment state, caller identity) when risky operations execute so future failures localize quickly.

## 3. Condition-based waiting

Arbitrary fixed delays (`sleep(500ms)`) guess at asynchronous completion: they waste runtime when work finishes early and still fail unpredictably under CI load.

- **Poll the observable state, not the clock:** wait until the real target state holds (event emitted, record persisted, file written, state machine transitioned) with a short polling interval and a hard timeout that fails with a clear diagnostic message.
- **Keep reads fresh inside the loop:** re-query state on every iteration instead of caching a snapshot before waiting.
- **Exception — testing timed behavior:** use a fixed delay only when the requirement under test is explicitly time-based (such as debounce windows, retry backoff, or periodic ticks). First wait for the starting condition, then wait the known interval, and comment why that exact duration is required.

Illustrative example (stack-agnostic pseudocode):

```text
function wait_for(check_fn, label, timeout_ms = 5000, poll_ms = 10):
  deadline = now_ms() + timeout_ms
  loop:
    value = check_fn()              // re-read live state each pass
    if value is truthy: return value
    if now_ms() >= deadline:
      fail("Timed out after " + timeout_ms + "ms waiting for " + label)
    sleep(poll_ms)
```

## 4. Test-polluter bisection

When a test fails only in a larger suite (or leaves stray files, database rows, cache entries, or mutated globals behind), isolate the leaking test by halving the candidate set instead of running every test one by one.

1. **Confirm the pollution signal:** define a deterministic check `is_polluted()` (file exists, table non-empty, global mutated) and verify a clean baseline before starting.
2. **Establish failing order:** collect the ordered list of test files `T[0..N-1]` that execute up to and including the victim test (exclude tests that run only after the victim if order is deterministic).
3. **Binary search across files:**
   - Clean state, run the first half `L` (`T[0..mid]`), and evaluate `is_polluted()`.
   - If `is_polluted()` is true, discard the second half and recurse on `L`.
   - Otherwise clean state, verify the second half `R` reproduces `is_polluted()`, and recurse on `R`. (If neither half pollutes alone, the leak requires an interaction pair: keep `L` as fixed setup and bisect `R` for the second contributor.)
4. **Narrow inside the winning file:** once `|T| == 1`, apply the same halving across individual test cases inside that file.
5. **Confirm the minimal pair:** verify that running `[polluter, victim]` fails reliably while running `[victim]` alone passes.
