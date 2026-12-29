# Login Ios (iOS) (`prototype:login-ios`)

- **Prototype:** [`login-ios.html`](./login-ios.html)
- **Design System:** Cinder Mobile, System Revision `1`
- **Components:** [`button.html`](../components/button.html)
- **Target:** `ios` (User explicitly selected iOS for the mobile login prototype.)
- **Actors:** `Returning customer`

## Purpose & Entry

Interactive iOS login flow with inline validation, sheet modal, and motion speed inspection.

- **Entry:** User enters `login-ios` on `ios` at system revision `1`.

## Scenarios

- **name**: email-signin, **result**: authenticated
- **name**: network-error, **result**: inline-retry

## Flows and State Transitions

- `idle` -> `success` (submit)
- `idle` -> `error` (network-failure)
- `idle` -> `sheet-open` (more-options)

## Simulated Services

- `auth-session-mock` (simulated, non-production mock)

## Verification

| Check | Method | Status |
| :--- | :--- | :--- |
| Token bindings, zero CDN, light/dark, owned markers | `static` | `passed` |
| Interactive transitions, focus routing, keyboard parity | `browser` | `unverified` |
| Native `ios` rendering, OS gestures, assistive technology (VoiceOver / TalkBack) | `native` | `unverified` |
