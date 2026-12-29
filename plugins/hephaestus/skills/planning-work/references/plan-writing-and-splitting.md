# Plan Writing and Splitting Guide

Reference guide for `planning-work`. Use this when decomposing an approved or waived `DESIGN.md` into `PLAN.md` or `ORCHESTRATION.md` + `<front>-backlog.md`.

## 1. Analyze Dependencies Before Proposing Parallelism

Map files and boundaries first, before choosing or asking about execution mode:

1. List every file to create or modify from `DESIGN.md` and note what each file owns.
2. Trace read/write dependencies: which files define shared schemas, central routers, registries, or public types, and which modules only consume them.
3. Group modules into candidate domains by responsibility, not by technical layer alone.

**When parallel fronts are viable (all must hold):**
- At least two domains can be worked on concurrently without editing the same file or overlapping directory globs.
- Shared contracts (types, schemas, interfaces) are either already on disk, isolated into an earlier sequential wave, or stable enough to freeze upfront.
- Each front can verify its own behavior locally with scoped tests before integration.

**When to keep a single `PLAN.md` (do not ask to parallelize):**
- Changes touch tightly coupled files where splitting leaves almost nothing concurrent.
- Nearly every task modifies a single shared module, schema, or central wiring file.
- The total scope is small enough that wave coordination costs more than sequential tasks.

If parallel fronts are viable, present the file/dependency map and wave structure to the user, recommend either parallel backlogs or `PLAN.md` with a one-sentence reason, and ask the user to choose. If not viable, write `PLAN.md` directly and state why sequential execution fits better.

## 2. Disjoint Ownership and Wave Ordering

- **One owner per file (`KRN-08`):** Two fronts in `ORCHESTRATION.md` may never list the same path, a parent directory containing another front's file, or overlapping globs.
- **Isolate shared foundations into earlier waves:** When downstream modules depend on a shared schema or type definition, put that shared file in Wave 1 with a single owner, commit Wave 1, then run independent feature fronts in Wave 2.
- **Isolate central wiring into a later wave:** When multiple fronts add modules that must register in one central router or index file, keep that wiring file out of parallel Wave 1 fronts and assign it to a single integration front in Wave 2.
- **Explicit commit authority (`D6`):**
  - Single-agent `PLAN.md`: the executing agent may commit after each verified task.
  - Parallel `ORCHESTRATION.md` + backlogs: subagents never run `git commit` or `git add`. They leave verified changes in the working tree; the orchestrator commits wave by wave in order.

## 3. Task Right-Sizing

Size each task (`### T-NN` or `### T-<front>-NN`) as the smallest deliverable worth an independent review gate:
- Bundle configuration, test fixtures, or tiny helper edits into the task whose behavior needs them rather than creating separate micro-tasks.
- Split at boundaries where a reviewer could accept one deliverable while rejecting its neighbor.
- Every task ends with its own runnable check and a concrete pass signal.

## 4. Unambiguous Steps Without Code Transcripts

Write plans for an engineer who knows the language but was not present during design:
- **Pin what cannot be guessed:** exact file paths, symbol names, parameter and return types, constants/thresholds from the spec, error behaviors, and test assertions.
- **Avoid empty placeholders:** never write "TBD", "handle edge cases", "add validation", "appropriate tests", or refer to types/functions not defined in `Interfaces`.
- **Avoid full code transcripts:** once the signature, spec constraints, and test assertions determine the implementation, describe the approach in one or two sentences instead of pasting the entire function body. Include pseudocode only when an algorithm or state transition would otherwise remain ambiguous.
- **Keep `Interfaces` (`Consumes` / `Produces`) explicit on every task:** a worker in parallel mode may only see its own backlog, so `Interfaces` is how it learns exact upstream and downstream contracts.

## 5. Five-Item `Review focus` Rule

A design spec states intended behavior, not every awkward input in production. Before closing the plan:
1. Re-read `DISCOVERY.md` and `DESIGN.md` for implied failure modes not yet exercised by task tests (empty inputs, concurrency races, boundary timestamps/quotas, malformed payloads, partial failures).
2. List up to the five highest-risk items under `## Review focus`, naming the condition and expected behavior.
3. Pin each listed item to its owning task and add the corresponding test case step inside that task. If none apply, state `None identified after checking boundaries.` rather than leaving the section blank.

## 6. Self-Review Checklist (Before `designing-test-matrices` and `gate plan`)

Run all six checks yourself before handing over:
1. **Requirement trace:** every `REQ-NN`, `NFR-NN`, and `ADR-NNN` in `DESIGN.md` traces to at least one task.
2. **Step scan:** zero "TBD" or vague placeholders; zero oversized function-body transcripts where signatures + tests suffice.
3. **Interface consistency:** symbol names, parameter order, and return types in `Produces` match every downstream `Consumes`.
4. **Review focus:** every listed failure mode has a test step in its pinned task.
5. **Ownership & commits (parallel mode):** `ORCHESTRATION.md` `## Ownership` has zero path/prefix/glob overlap across fronts, and D6 commit banners appear in `ORCHESTRATION.md` and every backlog.
6. **Linked matrix & gate:** `designing-test-matrices` has produced bidirectional `MATRIX.md` links covering 100% of `REQ`/`NFR`, and both `gate plan` and `links` exit 0.
