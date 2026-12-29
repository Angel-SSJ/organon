# Bounded Fix Loop (Task-Scoped Review)

Use this procedure in `PLAN.md` subagent-per-task mode whenever a task review returns Spec Compliance `FAIL`, any `Critical` or `Important` issue, or a `Cannot verify from diff` item that turns out to be a real gap.

## 1. Pre-Loop Routing

- **Minor findings:** Never enter the fix loop. Record each in `.hephaestus/run/<plan-slug>/ledger.md` as:
  `Task <N>: minor (deferred): <one-liner>`
  Surface the full list verbatim in `Deferred minors` at handoff so `reviewing-code` and the user can triage them.
- **Plan-mandated defects:** If a finding challenges something explicitly required by `PLAN.md`, do not blindly fix or dismiss it. Compare against `DESIGN.md`, make a ruling, and log `Ruling: <decision> — <why> — <cost if wrong>` in the ledger before dispatching a fix.
- **Never fix findings inline in the orchestrator session.** Keep orchestrator context clean and keep every fix subject to review.

## 2. Five-Round Cap

Each round consists of one fix dispatch plus one scoped re-review (maximum 5 rounds per task):

- **Rounds 1–3 (Resume original implementer):** Send the verbatim open findings to the original implementer (`followup_task` or harness resume) so it keeps its task context. If the harness cannot message live subagents, dispatch a fresh implementer with the brief path, report path, and verbatim open findings.
- **Rounds 4–5 (Escalate model/effort):** Dispatch a fresh implementer on a higher-tier model and high effort with the brief path, report path, open findings, and notice of prior failed rounds so fresh eyes break the stall.

On every fix round, the implementer applies minimal fixes, re-runs tests covering the amended code, appends a fix section (changes, test command, output) to `[REPORT_FILE_PATH]`, and returns the short status contract. Confirm test evidence is present before requesting re-review.

## 3. Scoped Re-Review

Save the incremental diff `<PREV_HEAD_SHA>..<NEW_HEAD_SHA>` to `.hephaestus/run/<plan-slug>/task-<N>-round-<R>-diff.patch`. Dispatch a read-only re-reviewer with:
- The verbatim open findings list, brief path, updated report path, and incremental diff path.
- Instruction to verdict every open finding strictly as `ADDRESSED` or `NOT ADDRESSED` (with `file:line` evidence) and check only the fix diff for new breakage.
- Any unrelated issue noticed outside the fix diff is recorded under `Deferred minors`, never extending the loop.

Append one ledger line after every round:
`Task <N>: fix round <R>/5 (<addressed> addressed, <open> open; <a7>..<b7>)`

## 4. Breaker Adjudication at Cap

If findings remain open after Round 5, stop dispatching fix rounds and adjudicate each open item in the ledger:
- **Contestable or non-blocking (no downstream task depends on it):** Park it with a ruling:
  `Task <N>: parked — <finding> — Ruling: <reason code stands or is deferred> — <cost if wrong>`
- **Load-bearing (blocks downstream tasks or exposes a plan defect):** Rule on the smallest fix that unblocks dependent work, record `Ruling: <decision> — <why> — <cost if wrong>`, and pass that ruling into subsequent task dispatches. Stop and ask the user only if every path forward is a guess.

Do not adjudicate early to bypass rounds; adjudicate only at the Round 5 breaker.
