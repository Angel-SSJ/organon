# Subagent Orchestration and Ledger Guide

Reference for `executing-plans` across `PLAN.md` (inline or subagent-per-task) and `ORCHESTRATION.md` (parallel waves) modes. All commands work portably across Windows, macOS, and Linux without shell-specific scripts.

## 1. Untracked Run Ledger and Linked-Worktree Exclude

Maintain progress, interface checks, rulings, and deferred minors in `.hephaestus/run/<plan-slug>/ledger.md` inside the active worktree. Never rely solely on conversation memory or harness task lists, which do not survive compaction.

Before creating the ledger:
1. Run `git rev-parse --git-path info/exclude` from the worktree root.
   - In linked worktrees, `.git` is a regular file pointing to the main repository metadata, so hardcoding `.git/info/exclude` fails. Always write to the exact path printed by `git rev-parse --git-path info/exclude`.
2. Ensure `.hephaestus/` appears once in that exclude file. Never modify the repository's tracked `.gitignore`.
3. Create `.hephaestus/run/<plan-slug>/ledger.md` with header `# Execution Ledger — <plan-path>`.
4. Verify with `git status` that `.hephaestus/` is ignored and untracked.

Each plan owns only its own `<plan-slug>` folder; leave sibling plan folders untouched.

## 2. Pre-Flight Interface Scan and Rulings vs. Hard Stops

Before executing Task 1 or Wave 1, scan `Interfaces` (`Consumes`/`Produces`) across tasks or fronts and record a compact table in the ledger checking every producer/consumer pair and internal task consistency.

- **Resolve minor ambiguities immediately** against `DESIGN.md` (binding authority) and `DISCOVERY.md`. Append to the ledger:
  `Ruling: <decision> — <why> — <cost if wrong>`
- **Continuous execution:** Never pause between tasks or waves to ask whether to continue.
- **Four hard stops only:** Pause and ask the user only when encountering:
  1. An irreversible or destructive operation.
  2. A security-sensitive action.
  3. A side effect outside the active worktree (push, merge, publish).
  4. A plan so broken that every path forward is a pure guess.

## 3. Clean-Context Spawning and Model Routing (`KRN-11`)

Every subagent starts with a clean, isolated context—never copy full session history or accumulated summaries from earlier tasks into a prompt. Pass only:
1. The bounded task or backlog brief (exact values, files, constraints, interfaces).
2. Relevant prior `Ruling:` lines or interface signatures the task consumes.
3. The `KRN-11` boundary instruction (do not run track selection, worktree creation, or stage planning; do not spawn subagents).
4. The output/report file path inside `.hephaestus/run/<plan-slug>/` and short status contract.

Always specify **both** `model` and `effort` explicitly on every dispatch so defaults are not silently inherited or reset:
- Mechanical single-front or 1–2 file tasks with exact specs: fast/mid model, standard effort.
- Multi-file integration, judgment, or debugging tasks: standard/capable model, high effort.
- Task reviewers and scoped re-reviewers: mid-to-capable model scaled to diff risk (never let a reviewer silently drop to low effort on complex concurrency or boundary changes).
- Fix-loop escalation (rounds 4–5): at least one capability tier above the stalled implementer.

## 4. Resuming, Waiting, and Parallel Waves

- **Resuming implementers:** When a harness supports messaging or resuming an existing subagent (such as `followup_task`), resume the original implementer for fix rounds 1–3 so its file context remains intact. Only spawn a fresh implementer if the harness cannot message live subagents or when escalating at round 4.
- **Event-based waiting:** Never poll child status with short timeouts (< 5 minutes), and never block indefinitely without reconciliation. Perform local bookkeeping while workers run. When genuinely idle, wait in bounded 5–10 minute stretches (such as `wait_agent` with `timeout_ms` 300000–600000), then post one status line and inspect live child states to catch any child that finished silently.
- **Parallel `ORCHESTRATION.md` waves:** Dispatch one fresh subagent per `<front>-backlog.md` in the current wave. Workers must stay strictly inside their `## Ownership` paths (`KRN-08`), return `BLOCKED: needs <file> change` on any cross-front dependency, and never run `git commit` (`D6`). After every wave worker finishes, verify `git status` against `## Ownership`, run wave tests, and commit the wave in order as the orchestrator before starting the next wave.
- **Opt-in nested orchestrator (`PLAN.md`):** Only when the user explicitly requests lower coordinator cost on a full plan, dispatch one mid-tier orchestrator subagent for the whole `PLAN.md` (never for a single task), instructing it to preserve `.hephaestus/run/<plan-slug>/ledger.md`, return verbatim `Rulings` and `Deferred minors`, and clean up scratch files before handoff.

## 5. Handoff Cleanup

When all tasks or waves finish:
1. Copy every `Ruling:` line and every `Deferred minor:` line from `ledger.md` verbatim into your final report.
2. Delete `.hephaestus/run/<plan-slug>/` completely so `git status` shows zero untracked scratch directories before handing off to `reviewing-code` and later `gate worktree-remove`.
