# Audit Rubric

Operational detail for `auditing-codebase`. All gates in `SKILL.md` remain binding.

## 1. Modes and Persistence

| Mode | Trigger | Output target |
|---|---|---|
| Full audit | No scope named | Full 8-section report |
| Scoped audit | Folder, module, or concern named | Same 8-section report scoped to target area |
| `debt`-only mode | User asks solely to list `shortcut:` or a named marker (such as `TODO`) | Shortcut debt scan and ledger only |

- **Ephemeral vs persisted:** Production code is never edited during an audit. Delivering the structured report in chat touches zero tracked files and needs no worktree. Writing `docs/hephaestus/audits/YYYY-MM-DD-<scope>/REPORT.md` from `assets/audit-template.md` creates a tracked file and therefore requires an active worktree (routed via `using-hephaestus`).

## 2. Context Drift and Mapping

1. **Run deterministic context checks first:**
   ```text
   python scripts/hephaestus_check.py freshness [--repo .] [--max-commits 30] [--json]
   python scripts/hephaestus_check.py links [--root docs/hephaestus] [--json]
   ```
   Run `links` whenever `docs/hephaestus/` exists.
2. **Verify all 11 root context files:** `ARCHITECTURE.md`, `DESIGN-PATTERNS.md`, `GUARDRAILS.md`, `CONVENTIONS.md`, `TECH-STACK.md`, `DATA-MODEL.md`, `INTEGRATIONS.md`, `TESTING.md`, `OPERATIONS.md`, `GLOSSARY.md`, `CURRENT-STATUS.md` (or `<NAME>.hephaestus.md` substitutes). Record missing files, missing markers, stale commit counts, and any doc-to-code contradictions by citing both `context-file:line` and `code-path:line`. Never edit context files silently; recommend `surveying-codebase` `refresh`.
3. **Map entry points and assumed load:** Read `README`, build and deploy configs, dependency manifests, entry points (HTTP handlers, CLI commands, queues, scheduled jobs), and test suites. Trace critical flows end to end: user input, authentication/authorization, financial values, persistent writes, background workers, and cross-process shared state.
4. **State assumed load explicitly:** If throughput, concurrency, or dataset scale is not specified in the prompt or `OPERATIONS.md`, state a concrete working assumption (for example, single-node low concurrency vs multi-worker production traffic) rather than refusing to commit to one, and judge scale findings against it. Record every unread directory, skipped module, or unrun check under `## Not checked`.

## 3. Six-Axis Concrete-Case Rubric

Evaluate findings in priority order across these six axes:

| Axis | What to verify |
|---|---|
| **Bug** | Wrong outputs, crashes, boundary misses (empty, zero, off-by-one, rounding, time zones), caller/callee contract mismatches, duplicated business rules drifting apart |
| **Risk** | Security exposures (injection, missing authn/authz, weak randomness, hardcoded secrets, unvalidated input) and data-loss hazards (swallowed exceptions, non-atomic multi-step writes, missing transactions) |
| **Scale** | Defects masked at low concurrency: check-then-act races, unshared per-process state, unbounded in-memory growth, N+1 queries, quadratic loops on realistic inputs |
| **Missing test** | High-consequence logic (branching rules, parsers, money, auth, persistence) without a regression test that fails when broken |
| **Speed** | Material latency or CPU waste on hot paths; separate major bottlenecks (`Should fix`) from minor loop optimizations (`Nice to have`) |
| **Lean** | Unnecessary code or structure: **delete** dead code/flags, **reuse** duplicate helpers, **stdlib/native** instead of avoidable dependencies, **speculative wrappers** (single-use interfaces/factories/pass-throughs), **merge** near-identical copies, **split** functions mixing unrelated responsibilities |

### Whole-Tree Dead-Code Verification

Never flag a file, function, symbol, or config entry as dead code solely from static `import` statements in source directories. Before claiming code is unused, search the entire tree:
- Test files and test fixtures
- Configuration manifests (YAML, JSON, TOML, env/deploy specs)
- Dynamic imports, reflection, string-based registries, CLI/route tables, and build scripts

If any test, fixture, config, or dynamic reference resolves to the symbol, it is active code—do not recommend deletion.

### Four-Part Finding Format and Cap

- **Rule:** *No concrete failing case, no finding.* Drop style taste, formatting preferences, naming nits, or vague "consider" remarks lacking an input/state that breaks.
- **Valid `shortcut:` filter:** A commented `shortcut:` whose stated ceiling is not exceeded by the assumed load is an accepted design decision in `## Shortcut debt`, never duplicated as a bug or quality finding.
- **Format:** Number findings sequentially across `Must fix` (bugs, security, data loss, breaks at assumed load), `Should fix` (untested risk, material slowness, duplication, mixed-job functions, dead code), and `Nice to have` (small speedups, compact simplifications):
  - `What this is:` plain-English purpose (1-2 sentences)
  - `Problem:` exact `path:line` plus concrete failing input/scenario and wrong result
  - `Fix:` smallest working change, preferring deletion over new layers
  - `If we skip it:` tangible consequence
- **Cap:** Maximum **20** numbered findings total across all three severity groups. When minor candidates exceed the cap, omit the lowest-impact ones and report the exact count omitted. When Lean findings exist, summarize potential `-<N> lines, -<M> dependencies`.

## 4. Portable Shortcut Debt Scan

Scan repository text files while skipping `.git` and `.gitignore`-excluded build/vendor paths:

```text
git grep --no-index --exclude-standard -nE '(#|//|/\*) ?shortcut:'
```

- When the user specifies a custom marker (such as `TODO` or `FIXME`), replace `shortcut:` with that exact token. Add comment prefixes (for example `--` for SQL or `;`) if the repository stack requires them.
- Requiring a comment prefix keeps documentation prose out of the scan. Exclude false-positive UI or feature comments (such as `// keyboard shortcut: Cmd+K`) that do not record a technical deferral.
- For each matching deferral, report one ledger row grouped by file:
  - `<path>:<line>: <what was simplified>. ceiling: <limit stated or none>. upgrade: <revisit trigger or no-trigger>.`
- **Rot-risk tag:** Any marker lacking an explicit upgrade condition or trigger receives the exact `no-trigger` tag.
- End `## Shortcut debt` with `<N> markers, <M> with no trigger.` (or `No shortcut debt. Clean ledger.` if zero hits).
