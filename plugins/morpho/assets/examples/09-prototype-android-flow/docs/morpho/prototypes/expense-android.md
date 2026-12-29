# Expense Android (Android) (`prototype:expense-android`)

- **Prototype:** [`expense-android.html`](./expense-android.html)
- **Design System:** Ledger Field, System Revision `1`
- **Components:** *(none)*
- **Target:** `android` (User explicitly selected Android for the field expense approval flow.)
- **Actors:** `Field supervisor`

## Purpose & Entry

Interactive Android expense approval flow with simulated error recovery and confirmation sheet.

- **Entry:** User enters `expense-android` on `android` at system revision `1`.

## Scenarios

- **name**: approve-expense, **result**: approved
- **name**: offline-failure, **result**: queued-retry

## Flows and State Transitions

- `idle` -> `success` (approve)
- `idle` -> `error` (offline)

## Simulated Services

- `expense-approval-mock` (simulated, non-production mock)

## Verification

| Check | Method | Status |
| :--- | :--- | :--- |
| Token bindings, zero CDN, light/dark, owned markers | `static` | `passed` |
| Interactive transitions, focus routing, keyboard parity | `browser` | `unverified` |
| Native `android` rendering, OS gestures, assistive technology (VoiceOver / TalkBack) | `native` | `unverified` |
