# Implementer Dispatch Prompt Template

Use this bounded brief when dispatching an implementer subagent for one `PLAN.md` task (subagent-per-task mode) or one `<front>-backlog.md` front (parallel wave mode). Adapt the commit rule and ownership block to the active mode.

```text
Role: Implementer for [TASK_OR_FRONT_ID]: [TITLE]
Model / Effort: [EXPLICIT_MODEL] / [EXPLICIT_EFFORT]
Working directory: [WORKTREE_PATH]

## Bounded Scope (KRN-11)
You are a bounded implementation worker. Do NOT run track selection, worktree creation, planning, or matrix-design skills. Complete only the assigned task/front and report back.

## Requirements and Constraints
- Read first: [BRIEF_OR_BACKLOG_PATH]
- Upstream rulings or interfaces you consume: [RELEVANT_RULINGS_AND_INTERFACES]
- Owned files (edit ONLY these paths): [OWNED_FILES_OR_GLOBS]
- If completing this work requires modifying any file outside your owned list, STOP immediately without editing that file and return:
  `BLOCKED: needs <file> change` (explaining the missing dependency).
- Global constraints: [VERBATIM_GLOBAL_CONSTRAINTS]

## Execution Rules
1. Follow `coding-with-restraint` (`RST`): read affected callers and tests first, keep diffs surgical, reuse existing repo patterns, and add zero speculative abstractions.
2. Follow `driving-tests-first` (`TST`): write each failing test first, run it to observe the expected failure (RED), write minimal passing code (GREEN), refactor safely, then run the verification suite named in your brief.
3. On unexpected failures, follow `debugging-systematically` (`DBG`) to locate root cause before editing.
4. Do NOT dispatch any subagents, helpers, or reviewers. Review happens separately after you report.

## Commit Rule (D6 — select ONE mode line)
- [PLAN.md mode]: Commit your verified task changes inside the active worktree branch as specified by the task steps.
- [ORCHESTRATION.md parallel mode]: Do NOT run `git commit` or `git stage`. Leave verified changes in the working tree for the orchestrator to integrate and commit at wave completion.

## Self-Review Checklist (before reporting)
- Completeness: every requirement and edge case in the brief is implemented.
- Restraint: zero unrelated edits, zero speculative options, security/validation intact.
- Tests: tests verify real behavior (not mocks), RED->GREEN observed, output clean.

## Report Contract
Write full details (changes, files touched, RED and GREEN commands/outputs, self-review notes, concerns) to `[REPORT_FILE_PATH]` inside `.hephaestus/run/<plan-slug>/`.

Reply to the orchestrator in under 15 lines:
- Status: DONE | DONE_WITH_CONCERNS | BLOCKED | NEEDS_CONTEXT
- Files changed (and commit SHA if PLAN.md mode; "no commit" if parallel mode)
- One-line test summary (command + pass count + clean output)
- Blockers or concerns (include `BLOCKED: needs <file> change` if out-of-ownership edit needed)
- Report path: `[REPORT_FILE_PATH]`
```
