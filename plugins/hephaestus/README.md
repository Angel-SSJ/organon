![Hephaestus banner](./assets/banner.svg)

# Hephaestus

**Hephaestus** (`hephaestus`, v0.1.0) is a stack-agnostic sixteen-skill software development lifecycle (SDLC) plugin suite. It provides structured Patch, Feature, and Spike tracks spanning requirements discovery, living codebase context, architecture and ADR authoring, git worktree isolation, parallel-ready planning, traceable test matrices, disciplined implementation, TDD, systematic debugging, independent code review, evidence-based verification, pull request delivery, codebase auditing, and skill authoring.

## Table of Contents

- [How It Works](#how-it-works)
  - [Tracks and Non-Waivable Safety Gates](#tracks-and-non-waivable-safety-gates)
  - [Bundled Skills](#bundled-skills)
  - [Runtime Artifact Layout](#runtime-artifact-layout)
- [Getting Started](#getting-started)
  - [Prerequisites](#prerequisites)
  - [Installation by Provider](#installation-by-provider)
  - [Package and Checker Verification](#package-and-checker-verification)
- [Workflows](#workflows)
  - [New Feature Track (End-to-End)](#new-feature-track-end-to-end)
  - [Fast Patch Track](#fast-patch-track)
  - [Codebase Onboarding and Living Context Refresh](#codebase-onboarding-and-living-context-refresh)
  - [Systematic Bug Investigation](#systematic-bug-investigation)
  - [Read-Only Codebase Audit](#read-only-codebase-audit)
  - [Authoring New Reusable Skills](#authoring-new-reusable-skills)
- [Additional Documentation](#additional-documentation)
- [License](#license)

---

## How It Works

### Tracks and Non-Waivable Safety Gates

`using-hephaestus` acts as the kernel router and selects one of three execution tracks:

- **Patch:** Small, well-understood changes following a concise path with minimal artifacts.
- **Feature:** New capabilities moving through discovery, architecture design, planning, and traceable test matrices before implementation begins.
- **Spike:** Explicit throwaway exploration in an isolated worktree with zero committed artifacts, no pull request, and manual cleanup.

Every track edits tracked files exclusively inside a git worktree and runs deterministic gate validation via `hephaestus_check.py` (`links`, `gate design`, `gate plan`, `gate pr`, `gate worktree-remove`, and `freshness`). Explicit user instructions may waive conversational approval on a stage (recorded as a waiver, never as an approval), while worktree isolation, test matrices, fresh execution evidence, and safe worktree removal are never waived.

### Bundled Skills

| Phase      | Skill                         | Purpose                                                                                                                                 |
| :--------- | :---------------------------- | :-------------------------------------------------------------------------------------------------------------------------------------- |
| Foundation | `using-hephaestus`            | Kernel router selecting Patch, Feature, or Spike tracks, enforcing artifact contracts, and invoking the deterministic checker.          |
| Phase A    | `discovering-requirements`    | Turns ambiguous requests into reviewed discovery specifications with verifiable requirements and ISO/IEC 25010 quality measures.        |
| Phase A    | `surveying-codebase`          | Builds and refreshes living repository context files inside managed markers.                                                            |
| Phase A    | `designing-architecture`      | Produces architecture design documents and Architecture Decision Records (ADRs) grounded in repository context and pattern catalogs.    |
| Phase B    | `managing-worktrees`          | Isolates every track in a git worktree and enforces safe post-PR/MR removal.                                                            |
| Phase B    | `planning-work`               | Splits an approved design into a single-agent plan or parallel front backlogs with disjoint file ownership.                             |
| Phase B    | `designing-test-matrices`     | Writes traceable test matrices covering every requirement, non-functional requirement, and failure mode.                                |
| Phase C    | `executing-plans`             | Executes gated plans or parallel wave backlogs cleanly with a crash-resilient progress ledger.                                          |
| Phase C    | `coding-with-restraint`       | Keeps code changes minimal, surgical, pattern-aligned, and free of speculative abstractions.                                            |
| Phase C    | `driving-tests-first`         | Enforces strict unit and integration test-first development with full-suite verification.                                               |
| Phase C    | `debugging-systematically`    | Enforces root-cause analysis, a three-fix architectural stop rule, and regression tests before code edits.                              |
| Phase D    | `reviewing-code`              | Runs independent pre-PR code review and technical, evidence-based review reception.                                                     |
| Phase D    | `verifying-before-completion` | Requires fresh execution evidence across test matrices or patch checks before any completion claim.                                     |
| Phase D    | `delivering-pull-requests`    | Refreshes living context inside markers, detects GitHub (`gh`) or GitLab (`glab`), opens PR/MRs, and hands off safe cleanup.            |
| Phase D    | `auditing-codebase`           | Runs read-only whole-repo or scoped audits for bugs, security risks, context drift, and `shortcut:` technical debt.                     |
| Authoring  | `writing-skills`              | Applies test-first discipline (RED/GREEN/REFACTOR, wording micro-tests, and bulletproofing) to create and verify reusable agent skills. |

### Runtime Artifact Layout

Inside a target repository (`WORKDIR`), Hephaestus maintains living context documents at root and structured track artifacts under `docs/hephaestus/`:

```text
WORKDIR/
├── ARCHITECTURE.md  DESIGN-PATTERNS.md  GUARDRAILS.md  CONVENTIONS.md
├── TECH-STACK.md    DATA-MODEL.md       INTEGRATIONS.md TESTING.md
├── OPERATIONS.md    GLOSSARY.md         CURRENT-STATUS.md
└── docs/hephaestus/
    ├── specs/YYYY-MM-DD-<slug>/DISCOVERY.md
    ├── specs/YYYY-MM-DD-<slug>/DESIGN.md
    ├── specs/YYYY-MM-DD-<slug>/decisions/ADR-NNN-<slug>.md
    ├── plans/<plan>/PLAN.md
    ├── plans/<plan>/ORCHESTRATION.md + <front>-backlog.md
    ├── qa/<matrix>/MATRIX.md + RESULTS.md
    ├── debug/YYYY-MM-DD-<slug>/INVESTIGATION.md
    ├── reviews/<branch>/REVIEW.md
    └── audits/YYYY-MM-DD-<scope>/REPORT.md
```

---

## Getting Started

### Prerequisites

- Git (with worktree support) and Python `>= 3.10` (standard library only for the package validator and artifact gate checker).
- Optional forge CLI (`gh` for GitHub or `glab` for GitLab) when using `delivering-pull-requests` and `managing-worktrees` post-merge checks.
- No external MCP servers are required (`mcp.json`, `.mcp.json`, and `mcp_config.json` ship empty `mcpServers: {}`).

### Installation by Provider

- **Claude (Code and Cowork):**

  ```bash
  claude plugin marketplace add Angel-SSJ/organon
  claude plugin install hephaestus@organon
  ```

- **OpenAI Codex (GPT):**

  ```bash
  codex plugin marketplace add Angel-SSJ/organon
  codex plugin install hephaestus@organon
  ```

- **Google Antigravity:**

  ```bash
  agy plugin install https://github.com/Angel-SSJ/organon/tree/main/plugins/hephaestus
  ```

- **Cursor:** Add `https://github.com/Angel-SSJ/organon` in **Cursor Settings -> Plugins**, then enable `hephaestus`.
- **Kimi Code:** Run `/plugins marketplace https://raw.githubusercontent.com/Angel-SSJ/organon/main/.kimi-plugin/marketplace.json` and install `hephaestus`.
- **OpenCode:** Add `"organon@git+https://github.com/Angel-SSJ/organon.git"` to `opencode.json` (`plugins` in V2, `plugin` in V1).

### Package and Checker Verification

Run the static validator, validator self-tests, and checker unit tests from `plugins/hephaestus/`:

```bash
python scripts/validate-package.py
python scripts/validate-package.py --self-test
python -m unittest discover -s tests/checker -v
```

---

## Workflows

### New Feature Track (End-to-End)

1. Run `surveying-codebase` if living context files are missing or stale.
2. Clarify scope and acceptance criteria with `discovering-requirements` (`DISCOVERY.md`).
3. Author `DESIGN.md` and ADRs with `designing-architecture`, verified via `gate design`.
4. Isolate a branch in a git worktree (`managing-worktrees`), split execution into `PLAN.md` or parallel front backlogs (`planning-work`), and build `MATRIX.md` (`designing-test-matrices`), verified via `gate plan`.
5. Implement with `executing-plans`, `driving-tests-first`, and `coding-with-restraint`.
6. Complete `reviewing-code`, gather fresh evidence in `RESULTS.md` (`verifying-before-completion`), pass `gate pr`, open the PR/MR (`delivering-pull-requests`), and clean up the worktree safely (`gate worktree-remove`).

### Fast Patch Track

For small, well-defined fixes or tweaks: isolate in a worktree (`managing-worktrees`), write a failing test (`driving-tests-first`), apply a minimal surgical change (`coding-with-restraint`), capture fresh test evidence (`verifying-before-completion`), review (`reviewing-code`), and open the PR (`delivering-pull-requests`).

### Codebase Onboarding and Living Context Refresh

Run `surveying-codebase` on an unfamiliar or evolved repository to generate or refresh `ARCHITECTURE.md`, `CONVENTIONS.md`, `GUARDRAILS.md`, `TECH-STACK.md`, `DATA-MODEL.md`, `INTEGRATIONS.md`, `TESTING.md`, `OPERATIONS.md`, `GLOSSARY.md`, and `CURRENT-STATUS.md` strictly inside managed markers.

### Systematic Bug Investigation

Run `debugging-systematically` when diagnosing regressions or unexpected failures: reproduce deterministically, record root-cause hypotheses in `INVESTIGATION.md`, add a failing regression test first, and escalate to an architectural review if three consecutive fixes fail.

### Read-Only Codebase Audit

Run `auditing-codebase` on the full repository or a targeted module to produce a structured `REPORT.md` cataloging confirmed bugs, security risks, living-context drift, and `shortcut:` technical debt without modifying source files.

### Authoring New Reusable Skills

Run `writing-skills` to draft, test, and refine portable `SKILL.md` files using baseline failure tests, concise structure, and loophole-closing iterations.

---

## Additional Documentation

- Technical package specification: [GUIDE.md](./GUIDE.md)
- Release history: [CHANGELOG.md](./CHANGELOG.md)
- Standards and vocabulary sources: [SOURCES.md](./SOURCES.md)
- Verification report: [tests/TEST-REPORT.md](./tests/TEST-REPORT.md)

## License

MIT License. Copyright (c) 2026 Angel Ramirez. See repository [LICENSE](../../LICENSE).
