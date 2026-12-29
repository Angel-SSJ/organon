# Settings Web (Web) (`prototype:settings-web`)

- **Prototype:** [`settings-web.html`](./settings-web.html)
- **Design System:** Harbor Cloud, System Revision `1`
- **Components:** [`button.html`](../components/button.html)
- **Target:** `web` (User explicitly selected web for the workspace settings flow.)
- **Actors:** `Workspace admin`

## Purpose & Entry

Responsive web workspace settings flow with desktop, tablet, and mobile breakpoints.

- **Entry:** User enters `settings-web` on `web` at system revision `1`.

## Scenarios

- **name**: update-billing-email, **result**: saved

## Flows and State Transitions

- `idle` -> `success` (save)
- `idle` -> `error` (api-error)

## Simulated Services

- `workspace-settings-mock` (simulated, non-production mock)

## Verification

| Check | Method | Status |
| :--- | :--- | :--- |
| Token bindings, zero CDN, light/dark, owned markers | `static` | `passed` |
| Interactive transitions, focus routing, keyboard parity | `browser` | `unverified` |
| Native `web` rendering, OS gestures, assistive technology (VoiceOver / TalkBack) | `native` | `unverified` |
