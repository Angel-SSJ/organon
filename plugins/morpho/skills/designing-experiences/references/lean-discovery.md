# Lean UX Discovery, Hypothesis Testing & Collaborative Design

Practice-driven discovery framework distilled from *Lean UX* and bound to Morpho's evidence integrity rules (`U01`–`U04`, `E03`).

## 1. Core Principle: Outcomes Over Outputs

Design value is measured by the verified change in user behavior (outcome), not deliverable fidelity (output). Compress the distance between assumption and evidence: declare assumptions, state falsifiable hypotheses with pre-committed decision criteria, run the lowest-fidelity experiment that can answer the question, and remove invalidated items from the backlog.

## 2. Assumption Mapping (Risk × Uncertainty)

Surface hidden beliefs collaboratively before designing screens:

- **Business assumptions:** Revenue model, acquisition/retention expectations, support capacity, operational feasibility.
- **User assumptions:** Who users are, what job they are trying to accomplish, what current workarounds they rely on, how they interpret controls.
- **Prioritization matrix:** Rank every assumption on **Risk** (damage if wrong) and **Uncertainty** (how little evidence exists). Test **High-Risk + High-Uncertainty** assumptions first; do not pretend leadership-mandated constraints are open hypotheses—document constraints honestly (`U01`).

## 3. Testable Hypothesis Statements & Pre-Committed Criteria

Use the canonical hypothesis structure:

> *"We believe **[measurable behavioral outcome]** will happen if **[specific persona/segment]** attains **[user benefit]** with **[proposed feature/change]**."*

- Break large bets into independently testable **sub-hypotheses**.
- **Pre-commit decision rules before running the test:** Define the exact metric (same unit, same base, complete by decision date), the comparison baseline (run concurrently when possible), the minimum lead worth acting on (accounting for sampling noise: approximate noise band `~2 * sqrt(2p(1-p)/n)` for rate `p` with `n` per variant), and unambiguous boundaries between **keep**, **adjust**, and **stop**—zero cherry-picking after launch.
- **Behavior outweighs opinion:** Polite interview interest proves little compared to observed behavior. With small qualitative samples (5–8 users), findings can pause or reorder work and surface ~85% of usability issues, but cannot prove market demand rates.

## 4. Experiment Fidelity Ladder

Choose the **lowest fidelity** capable of answering the target riskiest assumption:

| Fidelity | Experiment Pattern | Best For | Ethical / Evidence Guardrail (`E03`, `U02`) |
| :--- | :--- | :--- | :--- |
| Low | **Paper / clickable prototype** (5–8 users) | Comprehension, task flow, mental model alignment | Test tasks without repeating UI label words |
| Low–Med | **Landing-page smoke test / painted door** | Measuring real intent before building | Disclose test/early-access status transparently; offer clean opt-out (`E03`) |
| Medium | **Concierge** (manual service visible to user) | Learning workflow steps and edge cases | Check staff capacity vs. daily case load before launching |
| Medium | **Wizard of Oz** (manual backend behind real UI) | Validating automated experience before engineering backend | Protect privacy and disclose human review when material |
| High | **Live A/B or split experiment** | Measuring behavioral lift on existing traffic | Verify sample-size power before running; judge side effects against concurrent control |

## 5. Collaborative Design (Design Studio) & Dual-Track Agile

- **Design Studio protocol (60–90 min, scaled to real participant availability):**
  1. Align on facts, constraints, and target hypothesis *before* sketching.
  2. **Diverge individually:** Everyone (except facilitator) sketches silently first (e.g., 6-up sketches in 5 min) so anchoring bias does not dominate.
  3. **Present & critique:** Explain each sketch before voting/marking; senior stakeholders speak last; teams who must operate the solution have real decision weight.
  4. **Converge:** Synthesize one testable direction (informed commitment—not design by committee or pixel voting).
- **Dual-track Agile:** One cross-functional team with one shared backlog runs discovery (learning what to build) and delivery (building validated work) in the same cadence. Attach hypotheses and leading/lagging outcome metrics alongside acceptance criteria (`acceptance.md`).
- **Non-negotiable boundary (`E03`):** Never treat accessibility (`D16`–`D23`), security, privacy, or compliance as "assumptions to test later."
