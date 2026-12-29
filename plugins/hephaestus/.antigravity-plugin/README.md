# Hephaestus

Stack-agnostic sixteen-skill SDLC suite (`v0.1.1`): discovery, living codebase context, architecture design, worktree safety, parallel-ready planning, rigorous test matrices, disciplined execution, TDD, systematic debugging, code review, evidence-based verification, safe pull requests, audits, and skill authoring.

## Prerequisites

- `python3` (3.10 or newer) for the package validator and artifact gate checker; standard library only.
- `git` with worktree support for branch isolation and history-based freshness checks.
- Optional forge CLI (`gh` for GitHub or `glab` for GitLab) when delivering pull or merge requests.

## Included Skills

- **`/using-hephaestus`**: Kernel router selecting Patch, Feature, or Spike tracks and running deterministic gate checks.
- **`/discovering-requirements`**: Produces reviewed discovery specifications with verifiable requirements.
- **`/surveying-codebase`**: Builds and refreshes living repository context files inside managed markers.
- **`/designing-architecture`**: Produces architecture design documents and Architecture Decision Records (ADRs).
- **`/managing-worktrees`**: Isolates every track in a git worktree and enforces safe post-PR removal.
- **`/planning-work`**: Splits approved designs into single-agent plans or parallel front backlogs.
- **`/designing-test-matrices`**: Writes traceable test matrices covering requirements and failure modes.
- **`/executing-plans`**: Executes gated plans or parallel wave backlogs with a crash-resilient ledger.
- **`/coding-with-restraint`**: Keeps implementation minimal, surgical, and aligned with repository conventions.
- **`/driving-tests-first`**: Enforces strict test-first development with full-suite verification.
- **`/debugging-systematically`**: Enforces root-cause analysis, three-fix architectural escalation, and regression tests.
- **`/reviewing-code`**: Runs independent pre-PR code review and evidence-based review reception.
- **`/verifying-before-completion`**: Requires fresh execution evidence before any completion claim.
- **`/delivering-pull-requests`**: Refreshes living context inside markers and opens GitHub/GitLab PR/MRs.
- **`/auditing-codebase`**: Runs read-only audits for bugs, security risks, context drift, and technical debt.
- **`/writing-skills`**: Applies test-first discipline to author and verify reusable agent skills.

## Runtime Layout

Living context files (`ARCHITECTURE.md`, `GUARDRAILS.md`, `CONVENTIONS.md`, and companions) sit at the root of the target repository. Specs, plans, matrices, reviews, and audits live under `docs/hephaestus/`.

## Installation in Antigravity

```bash
agy plugin validate ./plugins/hephaestus
agy plugin install ./plugins/hephaestus
```
