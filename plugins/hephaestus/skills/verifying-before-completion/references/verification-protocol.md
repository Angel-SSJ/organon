# Verification Protocol

Detailed protocol for `verifying-before-completion`, covering fresh evidence gating, read-only matrix execution, cross-file review resolution, mechanical checker gates, and the four-point `patch` proof contract.

## 1. Five-step evidence gate

Run this sequence before any status report, satisfaction phrase, commit readiness claim, or pull-request handoff:

1. **Identify:** name every exact command or inspection needed to prove the claim (tests, build, typecheck, lint, matrix cases, diff check, checker gates).
2. **Run fresh:** execute each command completely in the current turn against the latest working tree. Prior runs, even minutes old before a final edit, prove nothing.
3. **Read completely:** inspect the full stdout/stderr, exit code, and pass/fail counts rather than skimming or assuming success.
4. **Confirm match:** verify the observed output establishes the claim. If anything fails or disagrees, report the actual failing state with evidence.
5. **State claim with proof:** present the status backed by exact commands, outputs, and exit codes.

## 2. Claim-to-proof standard

| Claim | Required fresh proof | Rejected substitute |
|---|---|---|
| Test suite passes | Full suite command exits 0 with zero failures | Earlier run before edits, targeted single-test run |
| Lint or typecheck clean | Exact tool command from `TECH-STACK.md` exits 0 | Guessing from IDE diagnostics or partial file check |
| Build or compile succeeds | Build command from `TECH-STACK.md` exits 0 | Clean linter output or passing unit tests alone |
| Defect fixed | Reproducing test or symptom check passes after final edit | Reading the changed lines and assuming causality |
| Regression test guards bug | Test watched failing without fix, then passing with fix | Passing once after the fix is already written |
| Subagent task finished | Fresh `git diff` and direct check outputs match expectations | Trusting the worker agent's self-report |
| Requirements satisfied | Every `TC` in every linked `MATRIX.md` passes in `RESULTS.md` | General unit tests passing without matrix coverage |
| Parallel orchestration ready | `gate pr --artifact ORCHESTRATION.md` and `links` both exit 0 | Running `gate pr` only on the integration `MATRIX.md` |

## 3. Fresh read-only matrix runner (`feature` track)

Verification never edits production code, fixes defects silently, or mutates living context files such as `CURRENT-STATUS.md` (context updates belong to `delivering-pull-requests` inside markers).

### Dispatching or running inline

- **With subagent support:** launch one fresh read-only verification subagent carrying no conversation history from implementation. Provide only:
  - Living context: `TESTING.md`, `OPERATIONS.md`, `CURRENT-STATUS.md`.
  - Target artifacts: `PLAN.md` (or `ORCHESTRATION.md` plus every `<front>-backlog.md`), every linked `MATRIX.md`, `DESIGN.md`, `DISCOVERY.md`, and any open `"cannot verify from diff"` notes from `REVIEW.md`.
  - Strict instruction: run every `TC` command verbatim, run full suite/build/lint from `TESTING.md`/`TECH-STACK.md`, make zero edits to source or test files, and report exact commands, exit codes, and observed outputs.
- **Without subagent support:** execute the exact same read-only checklist inline against the current tree and state clearly that verification ran in-session without subagent isolation.

### Resolving `"cannot verify from diff"` items

When `reviewing-code` flags requirements living in unchanged files or spanning multiple tasks:

1. Open each referenced unchanged file, configuration, or caller path and compare it against `DESIGN.md` and `DISCOVERY.md`.
2. Execute any runtime or test check needed to prove behavior at runtime.
3. Log the verified file path, line number, and observed check result under `## Evidence` in `RESULTS.md`.
4. If inspection reveals an actual defect or mismatch, record a failure (under the affected `TC` or an explicit gap note causing `VERDICT: FAIL`), block PR delivery, and route back to fix.

## 4. `RESULTS.md` and mechanical checker gates (`feature` track)

Write `docs/hephaestus/qa/<matrix>/RESULTS.md` next to **each** `MATRIX.md` using `assets/results-template.md`:

- Front-matter keys: `id`, `type: results`, `status` (`draft` while pending/failing, or `done` with `approved: YYYY-MM-DD` once verified), `created`, `links.matrix: ./MATRIX.md`.
- Exact `##` headings: `Summary`, `Results`, `Evidence`, `Waivers`.
- Under `## Results`: exact table header `| TC | Result | Reason |` with one row per `TC` (`pass`, `fail`, or `waived`). Every `waived` row must state a concrete reason, and waiving a `REQ`/`NFR` test requires an explicit user waiver quoted under `## Waivers`.

Run both checker commands from the worktree root:

```text
python scripts/hephaestus_check.py gate pr --artifact <MATRIX.md|ORCHESTRATION.md> [--json]
python scripts/hephaestus_check.py links [--root docs/hephaestus] [--json]
```

- For parallel plans, **always** pass `ORCHESTRATION.md` to `gate pr` rather than only the integration matrix. The checker follows `links.backlogs`, every backlog's `links.matrix`, and the integration `links.matrix`, verifying every sibling `RESULTS.md` in one run (`E-NO-RESULTS`, `E-RESULT-MISSING`, `E-RESULT-FAIL`, `E-WAIVER-REASON`, `E-LINK-MISSING`, `E-LINK-BROKEN`, `E-NO-MATRIX`, `E-PARSE`).
- Both commands must exit `0`. Any `fail` or non-zero exit blocks PR delivery and routes back to `debugging-systematically` or `executing-plans`, followed by full fresh re-verification of all affected matrices (including integration matrices invalidated by code edits).

## 5. Four-point `patch` verification contract

When on the `patch` track (no `MATRIX.md` or `RESULTS.md` exists), collect all four fresh proofs in the current turn before handing off to `delivering-pull-requests`:

1. **Full test suite:** run the complete repository test command from `TESTING.md` / `TECH-STACK.md` (not a single filtered unit test) and observe 0 failures, exit 0.
2. **Build, typecheck, and lint:** run every compile, typecheck, and lint command declared in `TECH-STACK.md` (skipping none that exist) and observe exit 0.
3. **Diff and guardrail verification:** run `git status` and `git diff` against the base commit and verify:
   - Changes stay strictly within the user-approved patch diff (or quote the user's explicit waiver verbatim).
   - No `GUARDRAILS.md` rule or protected area is violated (such as secret/header logging or unapproved interfaces).
4. **Formatted handoff evidence:** assemble a structured proof block containing each exact command, observed output summary/counts, exit code, and diff/guardrail check result ready for the final report and the pull-request body. Do **not** edit `CURRENT-STATUS.md` during verification; `delivering-pull-requests` updates living context inside `hephaestus:begin/end` markers before pushing.
