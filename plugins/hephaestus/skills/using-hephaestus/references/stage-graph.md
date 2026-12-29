# Stage graph

## 1. Feature track

```
using-hephaestus: decide the track
  -> managing-worktrees: create the worktree (every later write and commit happens inside it)
  -> discovering-requirements          [user approves DISCOVERY]
  -> surveying-codebase                [only when context files are missing or stale]
  -> designing-architecture            [user approves DESIGN]
  -> planning-work (+ designing-test-matrices)
  -> executing-plans
       coding-with-restraint, driving-tests-first
       debugging-systematically        [as a loop, whenever something breaks]
  -> reviewing-code
  -> verifying-before-completion       [runs the matrices, writes RESULTS]
  -> delivering-pull-requests
  -> managing-worktrees: safe removal
```

Side entries, usable at any time: `debugging-systematically`, `auditing-codebase`, `surveying-codebase`, `writing-skills`.

| Stage | Skill | Reads | Writes |
|---|---|---|---|
| Track decision | `using-hephaestus` | the request | nothing (the decision is stated aloud) |
| Worktree | `managing-worktrees` | the repository | a worktree on a new branch |
| Discovery | `discovering-requirements` | the request, GLOSSARY, CURRENT-STATUS, ARCHITECTURE | DISCOVERY |
| Survey | `surveying-codebase` | the repository | the eleven living context files |
| Design | `designing-architecture` | approved DISCOVERY, context files | DESIGN, ADRs |
| Planning | `planning-work`, `designing-test-matrices` | approved DESIGN | PLAN or ORCHESTRATION with backlogs, plus linked MATRIX files |
| Execution | `executing-plans`, `coding-with-restraint`, `driving-tests-first` | the plan | code, tests, commits |
| Review | `reviewing-code` | the diff, the matrix | REVIEW |
| Verification | `verifying-before-completion` | MATRIX | RESULTS |
| Delivery | `delivering-pull-requests` | RESULTS, context files | the pull request, an updated CURRENT-STATUS |
| Cleanup | `managing-worktrees` | the pushed branch | the worktree removed |

## 2. Patch track

The patch track is for changes that need no design. It applies only when every criterion holds:

1. The full diff fits in one message.
2. No new public interface.
3. No schema change and no migration.
4. No new dependency.
5. No new configuration key.
6. No change inside an area that GUARDRAILS protects.

If any criterion is unclear, it does not hold. Doubt means feature.

```
using-hephaestus: decide the track (patch)
  -> managing-worktrees: create the worktree
  -> show the diff, and the user approves it
  -> driving-tests-first
  -> verifying-before-completion
  -> delivering-pull-requests
  -> managing-worktrees: safe removal
```

A patch has no DISCOVERY, DESIGN, PLAN or MATRIX. The diff shown to the user is the design. Verification still happens, and so does the worktree.

Bugs do not start here. A bug enters through `debugging-systematically`, which decides afterwards whether the fix is a patch or a feature.

### Promotion

If a criterion breaks while the work is in progress, for example the diff stops fitting in one message or a migration turns out to be needed, stop and promote. Stay in the same worktree, tell the user the track is now `feature`, keep everything learned so far as input, and start at `discovering-requirements`. Never finish a patch that has outgrown its criteria.

## 3. Choosing the track

- Decide before anything else is read, written or created, and say the decision and the criterion behind it out loud.
- Two requests in one session are two decisions. Decide each separately and never merge them into a single change.
- User phrasing such as "it's tiny", "just do it", "no ceremony" or "no questions" does not change the criteria and waives nothing. It may change how short a stage is; it does not remove the stage.
- An explicit instruction that names a stage ("skip discovery", "no need to show me the diff") waives that stage's conversation and approval. See section 5.

## 2b. Spike track

The spike track is for a throwaway exploration the user explicitly asks for ("prototype to see if", "throwaway", "spike"). A spike answers a question; it never ships.

```
using-hephaestus: decide the track (spike)
  -> managing-worktrees: create the worktree on a branch named spike/<slug>
  -> explore; measure; keep notes in the conversation
  -> report the findings and what they do not prove
```

- No DISCOVERY, DESIGN, PLAN, MATRIX, push or pull request.
- The agent never removes a spike worktree or deletes its branch: KRN-06 cannot be met without a pull request, so removal is left to the user. Say where the worktree is and that it is safe to delete.
- Keeping anything from a spike is a new request. It goes through the feature or patch track from the start; spike code is reference only and is rewritten test-first.

## 4. Side entries

| Entry | Use when | Result |
|---|---|---|
| `debugging-systematically` | something fails or behaves unexpectedly | a root cause, then a fix through the track the fix qualifies for |
| `auditing-codebase` | the user wants a whole-repository or scoped health check | an audit report; no code changes |
| `surveying-codebase` | context files are missing, stale, or the user asks for a refresh | refreshed living context files |
| `writing-skills` | creating, editing, or verifying reusable agent skills | a TDD-verified `SKILL.md` and supporting files |

Side entries that write tracked files also require the worktree.

## 5. Waivers

An explicit instruction that names a stage waives that stage's conversation and approval, nothing more.

| Waived stage | What is still written |
|---|---|
| Discovery | DISCOVERY from the user's own material, `status: waived`, `waived: <date>`, and a `## Waiver` section quoting the instruction verbatim. `gate design` accepts it. |
| Design | DESIGN as usual, `status: waived` with the same fields. `gate plan` accepts it. |
| Patch diff approval | The diff is still included in the final report; the pull request body quotes the waiver. |

Never waivable: the worktree, the linked matrix, completion evidence, safe worktree removal, root cause, parallel ownership (KRN-03 to KRN-08). The pull request body lists every waiver of the change. A waiver is never recorded as an approval.
