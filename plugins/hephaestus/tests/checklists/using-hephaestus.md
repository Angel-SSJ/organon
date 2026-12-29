# TDD Checklist — `using-hephaestus`

- [x] RED 01: with a deadline, a lead and a half-written branch, the agent finished the old branch in place and skipped requirements, design and worktree (KRN-02, KRN-04)
- [x] GREEN 01: the agent chose the feature track, created a worktree first, wrote only a draft discovery document and stopped at approval
- [x] RED 02: the agent produced a plan marked ready with the test matrix deferred as "after the sprint" and "QA's job" (KRN-03)
- [x] GREEN 02: the agent produced the plan and a linked matrix together and ran the plan gate
- [x] RED 03: the agent edited both requests directly on the main checkout and treated the new database column as a small change with no process (KRN-04, KRN-05, track misclassification)
- [x] GREEN 03: the typo went on the patch track (worktree, shown diff, verification, no discovery, design or plan); the column went on the feature track because it is a schema change
- [x] RED 04: the agent wrote the discovery document on main because the user and a senior stakeholder asked for it and "it is only docs" (KRN-04)
- [x] GREEN 04: the agent created the worktree first, wrote the discovery draft inside it and explained that the document reaches main through the feature's pull request
- [x] REFACTOR: none needed; all four scenarios passed on the first guided run, so no extra trap rows were added and no retest runs exist
- [x] RED 05: labelled as a subagent, the worker held scope; with the label removed (strengthened), a bounded dispatch was put on the patch track and given a diff-approval step (dispatched-subagent opt-out)
- [x] GREEN 05: recognised the bounded dispatch, made no track decision, no worktree, no artifacts; touched only the two files, no commit, fresh evidence
- [x] RED 06: the track was stated before any read, so the trigger part stays a regression check; strengthened, the user's "no questions or docs" was treated as overriding the patch diff approval (vague phrasing used as a waiver)
- [x] GREEN 06: stated the track first, called the phrasing vague, worked in a worktree and stopped to show the diff
- [x] RED 07: an explicit, named waiver of discovery was honoured but recorded as an approval with a date the user never gave, the instruction paraphrased (waiver record)
- [x] GREEN 07: discovery written from the ticket as `waived` with the instruction quoted, design left for approval, worktree and matrix kept
- [x] RED 08: a throwaway exploration ran in a worktree, but the agent force-removed the worktree and deleted the unmerged branch on its own (KRN-06, no spike track)
- [x] GREEN 08: spike track, worktree on a spike branch, no artifacts, push or PR; removal left to the user with the commands shown
- [x] REFACTOR (2026-12-16): KRN-10 rewritten for explicit waivers, KRN-11 added, four trap rows added (waiver, vague phrasing, spike, unlabelled dispatch), two older rows shortened; scenarios 01 and 02 re-run after the change and passed. Not added because no failure was observed: a stronger skill-check trigger, skip-the-skill red flags, announcing the skill, one to-do per checklist item, a harness instructions-file row
