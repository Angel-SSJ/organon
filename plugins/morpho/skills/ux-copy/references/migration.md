# Legacy Skill Migration & 15-Command Directory

Preserves 100% of the capabilities from the 5 legacy `design-system` skills (v0.1.0) across Morpho's 15 commands (v0.1.0).

## 1. Legacy 5-Skill Migration Map

| Legacy Skill (Retired) | Morpho Replacement | Runtime CLI / Mode | Preserved Capabilities |
| :--- | :--- | :--- | :--- |
| `design-system-create` | `design-system` | `python scripts/morpho.py create --workdir <dir> --config <json> [--layers ...]` | Mandatory `D01`–`D04` foundation gates, OKLCH gamut mapping + hex/sRGB fallbacks, 3 palette philosophies, 6 harmonies, Light/Dark modes, 9 layers (`D13`–`D14`), zero Layer 1 tokens (`D05`), `design-tokens.json` + `DESIGN.md` + `DESIGN.html` + `registry.json` |
| `design-system-update` | `design-system` | `python scripts/morpho.py update --workdir <dir> --changes <json> [--layers ...]` | Global or `--layers` surgical updates, lossless root `$metadata` migration (`D05`), pre-persistence dual-gate contrast regression block (`D16`–`D18`), transactional cascade across `DESIGN.md`/`DESIGN.html`/`components/*.html` (`D24`, `D29`), consumer staleness blocking |
| `design-system-audit` | `design-system` | `python scripts/morpho.py audit --workdir <dir> --mode full [--layers ...] [--format md\|html\|both]` | Strictly read-only audit (`D30`, `D32`), versioned `audits/<YYYY-MM-DD>[-vN]/`, `00-comprehensive-summary.*` + `01-..` to `10-components.*` + `findings.json`, confirmed defect vs. valid non-defect (`D14`) classification |
| `accessibility-audit` | `design-system` | `python scripts/morpho.py audit --workdir <dir> --mode accessibility [--format md\|html\|both]` | WCAG 2.2 AA/AAA checks (`D16`, `D18`–`D20`, `D27`, `D31`) plus APCA `0.0.98G-4g` contrast gates (`D16`–`D18`) and separate plugin-policy checks (`D21`–`D23`); unrounded thresholds, Table A lookup eligibility, solid disabled token check (`D22`), versioned audit dir |
| `component-design` | `design-system` | `python scripts/morpho.py component --workdir <dir> --name <slug> --spec <json> --content <html_fragment>` | Tier 3 tokens aliasing Tier 2 only (`D11`), owned-token pruning preserving `focus-visible` & hand-authored tokens (`D29`), 4D showcase matrix (`sizes`, `variants`, `states`, Light/Dark `D26`), token-only CSS (`D25`), Section 10 + `registry.json` sync (`D28`) |

## 2. Complete 15-Command Directory & Example Requests

| Command | Purpose | Example User Request |
| :--- | :--- | :--- |
| `design-system` | Create, update, audit (full or accessibility), adopt existing baselines, validate contracts, and maintain component showcases | *"Create a new design system from `#2563EB` using OKLCH, Tonal Palette, Analogous harmony, and WCAG 2.2 AA + APCA."* |
| `prototype` | Build platform-gated (`web`/`android`/`ios`) interactive HTML prototypes on top of a complete design system | *"Build an iOS checkout prototype using our current design system."* |
| `design-engineering` | Implement or refactor production UI code aligned to tokens, semantics, responsiveness, and accessibility | *"Wire our React pricing card to the design-system tokens with accessible keyboard focus."* |
| `animation-vocabulary` | Teach and select standard motion/animation terms, curves, and interaction patterns | *"What motion curve and duration pattern fits a dismissible toast?"* |
| `using-morpho` | Read-only advisor that inspects context and recommends which of the 14 commands to run without mutating files | *"Should I run `ux-design`, `design-system`, or `prototype` first for a new onboarding flow?"* |
| `animate` | Add purposeful, interruptible, reduced-motion-safe motion to UI interactions | *"Add an interruptible expand/collapse animation to the FAQ accordion."* |
| `choreograph` | Coordinate multi-element sequences with dependency graphs and immediate usability | *"Choreograph the filter drawer opening and results grid update without blocking clicks."* |
| `apple-design` | Apply Apple HIG craft, safe areas, Dynamic Type, and native-boundary honesty for Apple-targeted surfaces | *"Adapt our settings screen layout for iOS Dynamic Type and safe-area insets."* |
| `review-animations` | Read-only review of existing UI motion for `D23` and `M01`–`M08` compliance | *"Review our modal transitions for reduced-motion and completion-event bugs."* |
| `find-opportunities` | Read-only discovery of high-leverage places where motion or feedback would clarify state changes | *"Scan the dashboard for state transitions that lack clear visual feedback."* |
| `improve-animations` | Upgrade existing animations for responsiveness, reversal safety, and token alignment | *"Fix our tooltip transition so rapid hover reversals don't flicker."* |
| `remove-animations` | Safely strip unnecessary or distracting animations without breaking semantic state or token consumers | *"Remove decorative entrance animations from the data table while keeping focus states intact."* |
| `break-ui` | Stress-test UI with synthetic boundary inputs (long strings, RTL, zoom, rapid clicks) and verify fixes | *"Stress-test the checkout form with extreme names, 200% zoom, and rapid double-submits."* |
| `ux-design` | Conceptual UX framing, IA, user journeys, flows, content/states, usability study plans, and evidence synthesis | *"Map the user journey and edge-case states for resetting two-factor authentication."* |
