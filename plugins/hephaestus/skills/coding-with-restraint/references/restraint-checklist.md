# Restraint Checklist

Unified coding discipline applied on every implementation, bug fix, or refactor. There are no intensity modes or opt-out toggles; all rules apply equally unless a rule in `GUARDRAILS.md` or an explicit user instruction requires more. Test-first rules, test selection, and verification exceptions belong exclusively to `driving-tests-first` and are not duplicated or relaxed here.

## 1. Pre-Edit Impact Map (`RST-01`)

Before editing any file:
- Read the target file and its surrounding module (`CONVENTIONS.md`, `DESIGN-PATTERNS.md`, `TECH-STACK.md`, `GUARDRAILS.md`).
- Enumerate every surface the change reaches:
  - Callers and downstream consumers
  - Unit and integration tests plus shared fixtures
  - Configuration, environment keys, and schemas
  - Public exports, types, and API contracts
- Check data and security exposure: can the change corrupt, drop, or leak records or break an existing caller?
- Surface ambiguities before assuming: if a requirement admits multiple valid behaviors (for instance, field formatting or empty-input handling), name the interpretations and either ask or state the chosen minimal default explicitly.

## 2. Five-Step Reuse Hierarchy (`RST-02`, `RST-03`)

Pick the earliest step that solves the whole requirement cleanly:

1. **Omit** — Drop features, flags, formatters, or extension points nobody asked for. When a prompt is broad, deliver only the core requested behavior.
2. **Reuse repository code** — Call an existing helper, service, component, or sanctioned pattern (`DESIGN-PATTERNS.md`) in the style of adjacent modules.
3. **Use standard library or platform primitives** — Prefer built-in language or framework capabilities unless the repository already standardizes on an internal wrapper.
4. **Use an already-installed dependency** — Reuse packages already declared in the project manifest. Never introduce a new third-party dependency for a small utility or a few lines of logic.
5. **Write minimal direct code** — Write the smallest clear implementation that handles edge cases cleanly. Do not extract single-use private helpers, wrapper functions, abstract base classes, or registries unless a second real caller or implementation already exists.

## 3. Surgical Diff Audit (`RST-04`)

Review every changed hunk before finishing:
- Trace each added or modified line directly to the task requirement.
- Leave adjacent formatting, quote style, variable declarations, imports, and unrelated functions untouched—even if legacy code looks untidy or the user casually suggests cleaning it up while in the file.
- **Orphans vs. pre-existing dead code:**
  - Delete imports, local variables, or private helpers that *your* edit just made unused.
  - Never delete pre-existing unused code that was already dead before your edit; instead, mention it in your closing summary so the user can decide separately.

## 4. Non-Negotiable Boundaries & Shortcuts (`RST-05`, `RST-06`)

Compactness never justifies dropping correctness or safety:
- Keep all trust-boundary input validation (types, ranges, allowed values) and authentication/authorization checks on external entry points.
- Keep persistence and I/O error handling that prevents silent data loss or partial writes; propagate or log and fail explicitly rather than swallowing errors.
- Uphold `GUARDRAILS.md`, accessibility requirements, and every behavior explicitly requested.
- When moving or merging code, carry its validation and error handling intact into the destination.
- When accepting a deliberate operational ceiling (such as an in-memory cache cap or synchronous single-item path), mark it inline with the exact comment format:

  `shortcut: <limit>, <when to upgrade>`

  *Illustrative example (pseudocode):*
  `# shortcut: in-memory map capped at 1000 keys per process, move to shared store when running multiple instances`

## 5. Closing Summary (`RST-06`)

End every implementation report with a concise 1–2 line summary covering:
- **Intentionally skipped:** speculative abstractions, config flags, dependencies, or adjacent cleanups/dead code left untouched.
- **Risks or assumptions:** operational ceilings, unconfirmed formatting defaults, or follow-up items the user should review.
