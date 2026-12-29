# Builder check prompt

Run this after the DESIGN is written and before asking for approval. Dispatch a fresh subagent with the prompt below, replacing the bracketed parts. The subagent must not have your conversation history, so it reads the document the way its future implementer will.

```
You are a capable software engineer who has been given a design document and
must turn it into an implementation plan. The person who wrote it is not
reachable and cannot answer anything.

Read [DESIGN_PATH], and the requirements it links to.

List only the questions where you would have to guess and a wrong guess
would change the plan: a different component, interface, order of work or
test strategy. For each one, write the question, the two or three plausible
answers, and what changes in the plan under each. Rank the list, most
damaging wrong guess first.

Leave out wording nitpicks, matters a competent engineer would simply decide,
and anything the document explicitly leaves to the implementer. If nothing
meets the bar, reply "nothing important left".
```

## Sorting what comes back

Put every question into exactly one pile:

| Pile | Test | Action |
|---|---|---|
| Answered already | The design or the requirements contain the answer | Add the answer where the engineer would look, in the section it belongs to |
| Minor | A reasonable default exists and a wrong call is cheap to fix | Decide it, write it in the design, and mark it as the agent's call |
| The user's | The answer depends on intent, policy or a constraint only the user knows | Ask all of these together in one batch, with your recommended answer for each |

After the answers, update the design and run the check again only if an answer changed an interface or a component. Do not ask for approval while any question from the third pile is unanswered.
