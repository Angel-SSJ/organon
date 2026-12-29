# Cognitive Interaction Model (Don Norman Foundations)

Platform-agnostic interaction diagnosis and design principles distilled from *The Design of Everyday Things*, shared by `designing-experiences`, `designing-interactions`, and `auditing-interfaces`.

## 1. Core Axiom & The Two Gulfs

**There is no "human error"—only design that fails to match human cognition.** When a user triggers the wrong control or misinterprets an outcome, state plainly what the user did, then diagnose and fix the design flaw that invited it.

Every interaction must narrow two gaps:

- **Gulf of Execution ("How do I do what I want?"):** Bridge with discoverable affordances, unambiguous signifiers, natural mappings, helpful constraints, and familiar conceptual models.
- **Gulf of Evaluation ("What happened? Did it work?"):** Bridge with immediate visible feedback, honest system-state indicators, specific recovery errors, and truthful progress.

## 2. Seven Stages of Action (Walkthrough Diagnostic)

Walk any confusing screen or flow through all seven stages to locate the exact breakdown:

1. **Goal:** What outcome does the user want?
2. **Plan:** Which high-level approach do they choose? *(Gulf of Execution begins)*
3. **Specify:** Which control/action sequence do they select?
4. **Perform:** Can they execute the action cleanly across touch, pointer, and keyboard?
5. **Perceive:** Do they immediately notice the system's response? *(Gulf of Evaluation begins)*
6. **Interpret:** Do they correctly understand what the new state means?
7. **Compare:** Can they verify whether their goal was actually achieved?

## 3. Seven Fundamental Principles

1. **Discoverability:** A new user should identify available actions and current state within seconds without reading a manual.
2. **Affordances (Perceived Matters Most):**
   - *Real* (actual capability), *Perceived* (what users believe is interactive), *Hidden* (exists without visible cue—such as swipe/long-press without fallback, `I01`), *False* (decorative element that looks clickable, `I06`), *Anti-affordance* (blocks invalid action).
   - Guard against flat design erasing perceived affordances: interactive controls must remain visually distinct from static labels and containers.
3. **Signifiers (Where and How to Act):**
   - Deliberate cues (action labels, borders, icons paired with text, cursor/focus/hover states, scroll fades).
   - **Rule (`I06`):** **Remove or correct false/misleading signifiers BEFORE adding true ones**—placing a helper note next to a contradictory signal leaves both competing in view. Never let color carry meaning alone (`D31`).
4. **Natural Mappings:** Connect controls to effects via **Proximity** (edit button beside its item), **Spatial** correspondence (layout mirrors target), **Cultural** convention (platform idioms), and **Sequential** order (clear step progression).
5. **Constraints (Prevent Errors Without Blocking Valid Work):**
   - *Physical/Input* (date pickers, structured keyboards, valid ranges), *Semantic* (context restricts irrelevant options), *Cultural*, *Logical*.
   - **Over-constraint warning (`I03`, `B02`):** Verify that a constraint never blocks legitimate edge inputs; prefer keeping form Submit enabled with explicit field-level guidance rather than opaque disabled Submit buttons.
6. **Feedback (`Doherty` / `I02`):** Acknowledge direct manipulation within `<= 100ms`; show loading at `> 400ms`, progress at `> 1s`, percentages/steps and backgrounding at `> 10s`. Never report a button press as confirmed server completion.
7. **Conceptual Models & System Image:**
   - The **System Image** (UI, copy, states, emails, notifications) is the *only* bridge aligning the **User's Model** with the **Design Model**. Inconsistent behavior or jargon breaks the user's ability to predict outcomes and recover from errors.

## 4. Human Error Taxonomy: Slips vs. Mistakes (`I06`)

Diagnose the exact error class before choosing a fix—slips and mistakes require opposite remedies:

| Class | Mechanism | Subtypes | Design Remedy (Fix the Cause Before Training the User) |
| :--- | :--- | :--- | :--- |
| **Slip** *(right intention, wrong action)* | Execution misfire under habit or speed | **Action slip** (hit `Delete` instead of `Edit`), **Memory lapse** (forgot attachment), **Mode error** (typed in wrong mode), **Capture error** (habit hijacks rare path) | Spatial separation of destructive controls, Undo (`I04`), contextual reminders, unmistakable mode indicators (`I05`), distinct visual framing before irreversible paths |
| **Mistake** *(wrong intention, executed cleanly)* | Flawed mental model or wrong rule applied | **Rule-based** (applied familiar rule to wrong context), **Knowledge-based** (misunderstood how system works), **Goal lapse** | Align the System Image with clear conceptual models, show explicit consequences beside choices, remove ambiguous labels, constrain invalid states |

### Defense-in-Depth & Verification Discipline

- **Fix the design cause first:** Eliminate the trap structurally; if impossible, differentiate choices by wording *and* shape/position (never color alone); place reminders/training last.
- **Test fixes under adverse conditions:** Check a first-time user, a hurried expert, a user with color-vision deficiency, an existing user on migration day, and tasks phrased *without* repeating the UI's own label words.
