# Review Reception & Forge Thread Guide (`receive` mode)

Evaluate incoming human, peer, or automated review comments with technical verification rather than social compliance.

## Six-Step Verification Loop

1. **Read in full:** Read every comment in the batch before forming edits or replies.
2. **Restate requirement:** Frame each requested change in concrete technical terms.
3. **Verify against codebase:** Inspect target lines, callers, tests, `INTEGRATIONS.md`, and platform constraints—never assume a reviewer saw the whole repository.
4. **Evaluate impact:** Check whether the suggestion breaks existing callers, compatibility guarantees, or prior user decisions (`Rulings`).
5. **Respond factually:** State verified changes, ask clarifying questions, or push back with evidence.
6. **Implement sequentially:** Apply confirmed changes one item at a time with dedicated tests.

## Forbidden Performative Replies

Never write social-filler agreement or gratitude in chat or forge comments:
- Forbidden: `"You're absolutely right!"`, `"Great point!"`, `"Good catch!"`, `"Thanks for catching that!"`, `"Thanks for the review!"`, or any expression of thanks or praise.
- Use instead: direct technical statements (`"Fixed in <file>:<line> — <what changed>."`, `"Verified against <file>: <technical finding>."`, or clarifying questions).

## Unclear Items & YAGNI Checks

- **Ambiguous-batch pause:** If any item in a multi-item review batch is ambiguous or under-specified, **stop the entire batch** and ask for clarification before editing or committing partial items. Related items frequently interact, and partial edits risk rework.
- **YAGNI grep proof:** When a reviewer asks to build out persistence, filters, exports, or config for an endpoint or helper, `grep` the entire repository (routes, callers, tests, `DESIGN.md`). If nothing calls or specifies it, push back with the grep evidence and ask whether to delete the unused stub rather than adding unrequested scope.

## Reasoned Pushback & Factual Correction

Push back with concrete proof when a comment:
- Breaks backward compatibility or active tests (`path/to/test` fails if changed).
- Misses repository context, platform targets, or active config (`config/...`).
- Introduces YAGNI scope on unreferenced code.
- Conflicts with an approved user ruling (stop and confirm with the user first).

If a pushback turns out to be wrong after re-checking, state the factual correction in one or two sentences and implement the fix without long apologies or defensiveness.

## Ordered Single-Item Implementation

Once all ambiguous items are clarified:
1. Blocking defects and security/data-loss issues.
2. Simple localized fixes (typos, missing imports, small guards).
3. Complex logic or structural adjustments.

Pair each fix with a failing test first (`driving-tests-first`) and minimal edits (`coding-with-restraint`), then verify the full suite before replying.

## Forge Inline Thread & Resolution Etiquette

When replying on a remote forge (`github` or `gitlab`):
- **Always reply inside the inline discussion thread.** Never post inline comment responses as a top-level PR/MR comment (`gh pr comment` or `glab mr note`)—not even as a duplicate summary for release bots or scrapers.
- **Never resolve a human thread whose suggestion you rejected.** Leave the thread open so the human reviewer can review your technical evidence and resolve it themselves. Only resolve threads whose requested fix you actually implemented (or leave resolution to the human when policy requires).

### GitHub (`gh api`)

```bash
# Find inline review comment IDs
gh api repos/{owner}/{repo}/pulls/{pr}/comments --jq '.[] | {id, path, line, body}'

# Reply inside the specific inline review thread
gh api repos/{owner}/{repo}/pulls/{pr}/comments/{comment_id}/replies \
  -f body='<concise factual explanation with file:line and test evidence>'
```

- Forbidden for inline feedback: `gh pr comment {pr} ...` and GraphQL `resolveReviewThread` when rejecting a human suggestion.

### GitLab (`glab api`)

```bash
# Find MR discussion thread IDs
glab api projects/:fullpath/merge_requests/{mr}/discussions

# Reply inside the specific inline discussion thread
glab api --method POST \
  projects/:fullpath/merge_requests/{mr}/discussions/{discussion_id}/notes \
  -f body='<concise factual explanation with file:line and test evidence>'
```

- Forbidden for inline feedback: `glab mr note {mr} ...` and resolving (`PUT .../discussions/{discussion_id}?resolved=true`) when rejecting a human suggestion.
