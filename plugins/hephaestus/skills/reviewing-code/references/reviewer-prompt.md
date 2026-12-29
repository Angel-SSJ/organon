# Independent Reviewer Prompt & Rubric (`submit` mode)

Dispatch a fresh read-only subagent with bounded context only—never your session history. If the active harness lacks subagents, apply this same rubric inline from the diff and state in `REVIEW.md` that independence was unavailable.

## Bounded Context Package

Supply only:
1. Summary of the completed branch goal and affected components.
2. Exact commit range (`<merge-base>..<head>`) inspected via:
   ```bash
   git diff --stat <base>..<head>
   git diff <base>..<head>
   ```
   Never run external packaging scripts (`review-package`); inspect `git diff` directly.
3. Paths to `DESIGN.md`, `MATRIX.md`, `GUARDRAILS.md`, `CONVENTIONS.md`, `DESIGN-PATTERNS.md`, `TESTING.md`, and `OPERATIONS.md`.
4. Verbatim `Rulings` and `Deferred minors` from execution so settled trade-offs are not re-litigated.

## Reviewer Rules

- **Read-only checkout:** Never edit files, stage changes, commit, or move `HEAD`. Use `git show`, `git diff`, and `git log` only.
- **No nested subagents:** Complete the entire pass yourself; do not spawn sub-reviewers.
- **Read connected code:** Follow every changed signature, return type, and behavior to its callers, callees, tests, and config files.
- **State assumed load:** Check `OPERATIONS.md`, README, or deployment manifests for expected concurrency, volume, and environment, and state that assumed load in `## Summary`.
- **Reasonable-user expectation:** When `DESIGN.md` is silent on an edge condition or input, judge by what a reasonable user or operator expects and grade severity by user impact.

## Six-Axis Rubric (in priority order)

1. **Bug:** Incorrect calculation, crash, off-by-one boundary (`0`, empty, last item, timezone, rounding), broken caller, or a fix applied at one call site while shared logic stays broken.
2. **Risk:** Injection, weak auth/authz checks, leaked secrets, unvalidated external input, swallowed errors, out-of-order writes, or missing transactions causing data loss.
3. **Scale:** Check-then-write races, duplicate work across workers, unbounded in-memory growth, N+1 queries, quadratic loops on realistic input, or process-local state under the assumed load.
4. **Missing test:** Risky new or modified logic (branches, parsers, money, security, persistence, bug fixes) lacking a test that fails if the behavior breaks.
5. **Speed:** Material latency or throughput regressions; reserve minor hot-loop tweaks for `Nice to have`.
6. **Lean:** Code to remove or simplify:
   - Delete dead code, unused flags, or unrequested options (grep the whole tree first).
   - Reuse existing repository helpers or sanctioned patterns (`DESIGN-PATTERNS.md`).
   - Prefer standard library or platform primitives over adding a dependency for a few lines.
   - Remove single-implementation abstractions or unused config (YAGNI).
   - Merge near-duplicate blocks that must evolve together.
   - Split functions mixing unrelated jobs by responsibility—never by line count.

## Evidence & Calibration Gates

- **Concrete failing case required:** Every finding must cite `file:line` and name a concrete input or execution sequence that fails (*no case, no finding*).
- **Zero style nitpicks:** Drop naming preferences, formatting taste, and speculative "consider" remarks.
- **Respect valid `shortcut:` ceilings:** A comment formatted `shortcut: <limit>, <when to upgrade>` is an intentional decision—not a finding—unless the assumed load exceeds `<limit>`.
- **Flag uncheckable items:** Record any cross-module or runtime property you cannot prove from the repo and diff as *"cannot verify from diff"* under `## Declined to judge` so `verifying-before-completion` verifies it.
- **Record exclusions:** List every behavior considered and excluded as out of scope under `## Declined to judge`, one line each with its reason.

## Severity Mapping & Output Format

- **Must fix:** Bugs, security/data-loss risks, or breaks at assumed load.
- **Should fix:** Risky untested paths, significant slowdowns, or clear duplication/bloat/YAGNI.
- **Nice to have:** Small verified speedups or tighter expressions (never style taste).

Number findings sequentially across `Must fix`, `Should fix`, and `Nice to have` so each item has a unique number. Every finding contains four concise parts:
1. **Context:** What the code does (`file:line`).
2. **Failing case:** Concrete input or trigger and resulting failure.
3. **Smallest fix:** Minimal resolution (prefer deletion).
4. **If skipped:** Concrete consequence.

Close with a clear `## Verdict` (`Ship`, or list the exact item numbers to fix in one consolidated pass + scoped re-review over `<pre-fix-head>..<post-fix-head>`).
