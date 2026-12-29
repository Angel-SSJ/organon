# Trade-off rubric

Score every approach on the same six criteria, from 1 (worst) to 3 (best). A higher number is always better, so for complexity, risk and cost a 3 means little of it. Score from evidence in the context files and the requirements, not from taste. A brief table is enough: the point is that all approaches face the same questions.

| Criterion | 1 | 2 | 3 |
|---|---|---|---|
| Fit with the existing architecture | Crosses or breaks a layer, boundary or guardrail | Works but adds a second way of doing something already done | Uses the structure and patterns already in the codebase |
| Complexity | Many new moving parts, concepts or files for the team to learn | A few new parts, each easy to explain | Fewer parts than the others, or none new |
| Risk | Unproven here, touches shared or protected code, or has a hard-to-test failure mode | Known technique with one real unknown | Well understood, isolated, easy to check |
| Reversibility | Hard to undo once shipped (data migration, public contract, deleted data) | Undoable with a planned migration or a release | Undoable by reverting the change |
| Testability | Needs a full environment or cannot observe the outcome | Needs a few doubles or a partial environment | Checkable with fast, local tests |
| Cost | Largest effort to build and to run | Moderate effort | Smallest effort to build and to run |

## Reading the scores

- Do not sum blindly. A 1 on fit or on risk for a guardrail-protected area outweighs high totals elsewhere: say so in the Chosen line.
- Give each approach a reason in a few words per low score, not only the number.
- An approach that fails an approved requirement is dropped before scoring, with the reason.

## Tie-break

When totals are within one point of each other:

1. Prefer the approach that uses what already exists in DESIGN-PATTERNS.md.
2. If still tied, prefer the more reversible one.
3. If still tied, prefer the one with fewer new parts, and say that the call was close.

The recommendation is not the decision: the user picks.
