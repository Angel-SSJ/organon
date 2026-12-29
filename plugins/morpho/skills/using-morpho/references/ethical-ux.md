# Ethical UX, Dark-Pattern Prevention & Honest Defaults

Shared ethical guardrails (`E01`–`E03`) for `designing-experiences`, `writing-ux-copy`, `designing-interactions`, and `auditing-interfaces`.

## 1. Two Litmus Tests

Apply both tests when designing or auditing flows, pricing, consent, onboarding, or notifications:

1. **The Deception Test (`E02`):** *Does a reasonable user leave the screen with a false belief about what happened, what they agreed to, or what they will pay?* If yes, the design is deceptive and MUST be flagged as a high-severity defect. If not, classify clearly whether it obstructs, pressures, or merely irritates.
2. **The Asymmetry Test (`E01`):** *Does undoing, canceling, unsubscribing, or opting out require more effort, steps, or friction than subscribing, opting in, or performing the action?* If undo/exit effort exceeds entry effort, it is a dark pattern.

## 2. Dark-Pattern Taxonomy & Ethical Alternatives

| Pattern | Manipulative Behavior | Ethical Alternative | Rule |
| :--- | :--- | :--- | :--- |
| **Roach Motel** | One-click signup, multi-step maze or phone call required to cancel | Self-serve cancellation in the same account surface with equal or fewer steps | `E01` |
| **Forced Continuity** | Free trial silently converts to paid billing without notice or easy opt-out | Clear billing date upfront, advance renewal reminder, one-action cancellation | `E01` / `E02` |
| **Confirm-Shaming** | Guilt-inducing decline copy (*"No thanks, I hate saving money"*) | Neutral, respectful action labels (*"Keep current plan"*, *"No thanks"*) | `E02` |
| **Visual Misdirection & Buried Disclosures** | Highlighting the vendor-preferred option while hiding opt-out, fees, or disclaimers in tiny low-contrast type | Equal legibility and contrast (`D16`–`D18`) for all choices, total price upfront, honest hierarchy | `E02` |
| **Pre-Checked Consent / Bad Defaults** | Pre-checking marketing opt-ins, data-sharing, or paid add-ons as "smart defaults" | Smart defaults serve the user's task; opt-ins for marketing, tracking, or add-ons default to unchecked | `E03` |
| **False Urgency / Scarcity** | Fake countdown timers or fabricated *"Only 2 left!"* banners | Show inventory or deadlines only when verified and truthful | `E02` |
| **Nagging / Escalating Loops** | Repeatedly re-prompting dismissed upsells or escalating notification frequency without consent | Respect dismissal permanently or offer explicit user-controlled cadence | `E01` / `E03` |
| **Fake Progress & Deceptive Smoke Tests** | Fabricated progress bars or painted-door tests deceiving users into thinking a feature exists | Honest deterministic progress (or indeterminate spinner when unknown); disclose smoke-test status transparently with opt-out | `E03` |

## 3. Non-Negotiable Quality Standards

- **Never treat accessibility, security, privacy, or legal disclosure as "assumptions to test later."** Even in Lean UX MVPs and rapid prototypes, WCAG/APCA compliance (`D16`–`D23`), informed consent in user research (`U02`), and transparent pricing/terms are mandatory baselines.
- **Keep brevity honest (`ux-copy.md`):** Cutting needless words never justifies hiding recurring charges, cancellation deadlines, or side effects.
