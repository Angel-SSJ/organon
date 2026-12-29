# Hephaestus Plugin (`hephaestus`)

Stack-agnostic sixteen-skill SDLC suite: discovery, living codebase context, architecture design, worktree safety, parallel-ready planning, rigorous test matrices, disciplined execution, TDD, systematic debugging, code review, evidence-based verification, safe pull requests, audits, and skill authoring.

## Metadata

- **ID:** `hephaestus`
- **Category:** `development`
- **Version:** `0.1.1`
- **License:** `MIT`
- **Providers:** Agent Plugins 1.0 (`plugin.json`, `mcp.json`), Antigravity, Claude (Code & Cowork), Codex, Cursor, Kimi Code, OpenCode

## Bundled Skills

Sixteen skills make up the suite across all four SDLC phases plus skill authoring.

| Skill                         | Purpose                                                                                                                      | Status    |
| :---------------------------- | :--------------------------------------------------------------------------------------------------------------------------- | :-------- |
| `using-hephaestus`            | Kernel: picks the patch, feature or spike track, defines the artifact contract, and runs the deterministic checker.          | available |
| `discovering-requirements`    | Turns a vague request into a reviewed discovery document with testable requirements and quality measures.                    | available |
| `surveying-codebase`          | Builds and refreshes the living context files that describe how an existing repository is put together.                      | available |
| `designing-architecture`      | Produces a design document and decision records, grounded in the repository's own context and a pattern catalog.             | available |
| `managing-worktrees`          | Isolates every track in a git worktree and guards safe post-PR/MR removal.                                                   | available |
| `planning-work`               | Splits an approved design into a single-agent plan or parallel front backlogs with exclusive file ownership.                 | available |
| `designing-test-matrices`     | Writes traceable test matrices covering every requirement, NFR, and failure mode.                                            | available |
| `executing-plans`             | Executes gated plans or parallel wave backlogs cleanly with a crash-resilient ledger.                                        | available |
| `coding-with-restraint`       | Keeps implementation minimal, surgical, pattern-aligned, and free of speculative abstractions.                               | available |
| `driving-tests-first`         | Enforces strict unit and integration test-first discipline with full-suite verification.                                     | available |
| `debugging-systematically`    | Enforces root-cause investigation, 3-fix architectural stop, and regression tests before fixes.                              | available |
| `reviewing-code`              | Runs independent pre-PR code review and technical, non-performative review reception.                                        | available |
| `verifying-before-completion` | Requires fresh execution evidence across all test matrices or patch checks before completion claims.                         | available |
| `delivering-pull-requests`    | Updates living context inside markers, detects GitHub (`gh`) or GitLab (`glab`), opens PR/MRs, and hands off safe cleanup.   | available |
| `auditing-codebase`           | Runs read-only whole-repo or scoped audits for bugs, security risks, context drift, and `shortcut:` debt.                    | available |
| `writing-skills`              | Applies TDD (RED/GREEN/REFACTOR, wording micro-tests, and bulletproofing) to create, edit, and verify reusable agent skills. | available |

## Tracks

- **Patch:** small, well-understood changes go through a short path with minimal artifacts.
- **Feature:** new capabilities go through discovery, design, planning, and test matrices before any code.
- **Spike:** a throwaway exploration the user asks for explicitly; no artifacts, no pull request, and the agent never removes its worktree.
- Every track edits tracked files only from inside a worktree.
- An explicit instruction that names a stage waives that stage's conversation and approval; it is recorded as a waiver, never as an approval. Worktree, test matrix, evidence and safe worktree removal are never waived.

## Runtime layout

What the suite creates inside a target repository (`WORKDIR`):

```
WORKDIR/
  ARCHITECTURE.md  DESIGN-PATTERNS.md  GUARDRAILS.md  CONVENTIONS.md  TECH-STACK.md  DATA-MODEL.md
  INTEGRATIONS.md  TESTING.md  OPERATIONS.md  GLOSSARY.md  CURRENT-STATUS.md        # living context
  docs/hephaestus/
    specs/YYYY-MM-DD-<slug>/DISCOVERY.md
    specs/YYYY-MM-DD-<slug>/DESIGN.md
    specs/YYYY-MM-DD-<slug>/decisions/ADR-NNN-<slug>.md
    plans/<plan>/PLAN.md
    plans/<plan>/ORCHESTRATION.md + <front>-backlog.md
    qa/<matrix>/MATRIX.md + RESULTS.md
    debug/YYYY-MM-DD-<slug>/INVESTIGATION.md
    reviews/<branch>/REVIEW.md
    audits/YYYY-MM-DD-<scope>/REPORT.md
```

A second artifact on the same day in the same folder gets a `-v2`, `-v3` suffix. Slugs are lowercase kebab-case, at most 40 characters.

## Package Validation

```bash
python scripts/validate-package.py
python scripts/validate-package.py --self-test
python -m unittest discover -s tests/checker -v
```

The first command checks the package against the rules in the validator; the second proves the validator itself catches each failure class; the third runs the unit tests of the artifact checker.
