# Harness tools

Hephaestus skills describe actions, not tool names. This table maps five actions to the six harnesses the package supports. A cell marked `unverified` could not be confirmed from the documentation consulted; use the fallback it names, and prefer your actual tool list over this table whenever they disagree.

| Capability | Claude Code / Cowork | Codex | Cursor | Kimi Code | Antigravity | OpenCode |
|---|---|---|---|---|---|---|
| Invoke a skill | `Skill` | unverified — fallback: read the skill's `SKILL.md` directly and follow it | unverified — fallback: read the skill's `SKILL.md` directly and follow it | unverified — fallback: read the skill's `SKILL.md` directly and follow it | unverified — fallback: read the skill's `SKILL.md` directly and follow it | unverified — fallback: read the skill's `SKILL.md` directly and follow it |
| Dispatch a subagent | `Agent` | `spawn_agent` (start children with a clean context) | unverified — fallback: run the step inline, sequentially | unverified — fallback: run the step inline, sequentially | `invoke_subagent` | unverified — fallback: run the step inline, sequentially |
| Keep a task list | the built-in todo list | unverified — fallback: a Markdown checklist file in the worktree | unverified — fallback: a Markdown checklist file in the worktree | unverified — fallback: a Markdown checklist file in the worktree | a task artifact (a Markdown checklist saved as an artifact of type task) | unverified — fallback: a Markdown checklist file in the worktree |
| Ask a multiple-choice question | `AskUserQuestion` | unverified — fallback: numbered options in plain text | unverified — fallback: numbered options in plain text | unverified — fallback: numbered options in plain text | unverified — fallback: numbered options in plain text | unverified — fallback: numbered options in plain text |
| Manage a git worktree | `EnterWorktree` / `ExitWorktree` (when the session should move into the worktree; otherwise `git worktree add` via the shell) | `create_worktree` (Codex CLI; work in the directory it returns) | unverified — fallback: `git worktree add` via the shell | unverified — fallback: `git worktree add` via the shell | unverified — fallback: `git worktree add` via the shell | unverified — fallback: `git worktree add` via the shell |

## Fallbacks

- **No subagent tool:** run the step inline, one step after another, in the current session. Never invent a tool call to simulate a dispatch.
- **No question dialog:** put numbered options in plain text, state a recommended option, and wait for the user's reply.
- **No worktree tool:** run `git worktree add <path> -b <branch>` through the shell, then do all further work inside that path. Tell the user before the first write if the harness ties its diff or pull-request controls to the original checkout.

## Notes

- On Codex, children inherit the whole transcript unless started with a clean context; ask for a clean one.
- On Antigravity, the process-management tool is not a task list. Keep the checklist as a task artifact instead.
- Where a harness has no hook for loading a skill automatically at session start, the user may need to name the skill once.
