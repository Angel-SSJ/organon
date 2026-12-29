# Changelog

## 0.1.0 (2026-12-28)

- Package skeleton, static package validator (`validate-package.py`), and deterministic artifact/gate checker (`hephaestus_check.py`).
- Checker gates: `links`, `gate design`, `gate plan` (including `ORCHESTRATION.md` backlogs, backlinks, and disjoint file ownership), `gate pr` (single `MATRIX.md` and full `ORCHESTRATION.md`), `gate worktree-remove` (GitHub `gh` and GitLab `glab` forge detection), and `freshness`.
- Complete 16-skill SDLC suite:
  - A (Foundation/Discovery/Context/Design): `using-hephaestus`, `discovering-requirements`, `surveying-codebase`, `designing-architecture`.
  - B (Worktrees/Planning/Test Matrices): `managing-worktrees`, `planning-work`, `designing-test-matrices`.
  - C (Execution/Restraint/TDD/Debugging): `executing-plans`, `coding-with-restraint`, `driving-tests-first`, `debugging-systematically`.
  - D (Review/Verification/Delivery/Audits): `reviewing-code`, `verifying-before-completion`, `delivering-pull-requests`, `auditing-codebase`.
  - Side entry (Skill Authoring): `writing-skills` (`SKL`).
