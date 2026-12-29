# Skill Migration Map (`v0.2.0`, `v0.1.0` & Legacy `design-system`)

Preserves 100% of capabilities from both Morpho `v0.1.0` (15 skills) and legacy `design-system-*` (5 skills) inside Morpho `v0.2.0`'s 10 Hephaestus-style skills and centralized `using-morpho` kernel.

## 1. Morpho `v0.1.0` (15 Skills) -> `v0.2.0` (10 Skills)

| `v0.1.0` Skill (Retired) | `v0.2.0` Replacement | Notes & Preserved Capabilities |
| :--- | :--- | :--- |
| `using-morpho` | **`using-morpho`** | Retained as Foundation router and promoted to the shared kernel hosting common references, assets, templates, and the single Python runtime. |
| `ux-design` | **`designing-experiences`** + **`auditing-interfaces`** | Journeys, IA, flows, research planning/synthesis (`U01`–`U04`, `U06`) live in `designing-experiences` (enriched with Lean UX & Norman Conceptual Models); standalone read-only UX/usability auditing moves to `auditing-interfaces`. |
| `ux-copy` | **`writing-ux-copy`** | Microcopy, CTAs, errors, empty states, confirmations, Voice Card, Fact Sheet, `lint-copy`, localization (enriched with Krug brevity & ethical copy checks). |
| `design-system` | **`building-design-systems`** | W3C DTCG 2025.10 tokens, OKLCH harmonies (`D01`–`D15`), dual-gate WCAG+APCA, 9 layers, cascade updates, DTCG audits, and sole canonical ownership of 5-tab component showcases. |
| `design-engineering` | **`crafting-interfaces`** + **`auditing-interfaces`** | Stack-neutral UI craft, Refactoring UI, typography craft, data visualization, and existing-app adoption (`adopt`) live in `crafting-interfaces`; standalone read-only WCAG 2.2 + APCA auditing moves to `auditing-interfaces`. |
| `prototype` | **`prototyping-flows`** | Focused cleanly on platform-gated (`web`/`android`/`ios`) interactive HTML flow prototypes (`P01`–`P06`) in the 3-tab prototype shell. |
| `apple-design` | **`crafting-interfaces`** + **`designing-interactions`** + **`engineering-motion`** | Retires the vendor-named skill for strict platform-agnosticism while preserving 100% of Apple HIG craft across visual idioms (`platforms.md` + `crafting-interfaces`), tactile gestures (`designing-interactions`), and velocity springs/reduced transparency (`engineering-motion`). |
| `animation-vocabulary` | **`engineering-motion`** (`vocabulary` mode) | Strictly read-only motion naming, decomposition, and routing. |
| `find-opportunities` | **`engineering-motion`** (`opportunities` mode) | Strictly read-only motion scan + explicit `0ms` high-frequency restraint. |
| `animate` | **`engineering-motion`** (`implement` — single control) | Single-control interruptible, token-bound, reduced-motion-safe animation. |
| `choreograph` | **`engineering-motion`** (`implement` — multi-element) | Coordinated multi-surface sequences, FLIP, dependency graphs, `t=0` usability (`M05`). |
| `review-animations` | **`engineering-motion`** (`review` mode) | Strictly read-only motion audit with `findings.json` and honest verification boundaries. |
| `improve-animations` | **`engineering-motion`** (`improve` mode) | Baseline preservation, actionable plan, authorized repair, and per-finding `retest.md`. |
| `remove-animations` | **`engineering-motion`** (`remove` mode) | Subtractive removal preserving semantic state, `M03` completion independence, focus, and shared token consumers. |
| `break-ui` | **`stress-testing-interfaces`** | Synthetic boundary stress testing, domain-rule preservation (`B02`), baseline -> fix -> ordinary-input regression (`B01`–`B04`), enriched with Postel's Law and async/interruption edge states. |

## 2. Legacy 5-Skill `design-system-*` Migration Map

| Legacy Skill (Retired) | `v0.2.0` Replacement | Runtime CLI / Mode |
| :--- | :--- | :--- |
| `design-system-create` | `building-design-systems` | `python ../using-morpho/scripts/morpho.py create --workdir <dir> --config <json> [--layers ...]` |
| `design-system-update` | `building-design-systems` | `python ../using-morpho/scripts/morpho.py update --workdir <dir> --changes <json> [--layers ...]` |
| `design-system-audit` | `building-design-systems` | `python ../using-morpho/scripts/morpho.py audit --workdir <dir> --mode full [--layers ...] [--format md\|html\|both]` |
| `accessibility-audit` | `auditing-interfaces` / `building-design-systems` | Standalone via `auditing-interfaces` (any app) or `morpho.py audit --mode accessibility` (declared system) |
| `component-design` | `building-design-systems` | `python ../using-morpho/scripts/morpho.py component --workdir <dir> --name <slug> --spec <json> --content <html_fragment>` |

## 3. Complete 10-Skill Directory & Example Requests

| Phase | Skill | Example Request |
| :--- | :--- | :--- |
| Foundation | `using-morpho` | *"Should I start with `designing-experiences`, `building-design-systems`, or `prototyping-flows` for this redesign?"* |
| Phase A | `designing-experiences` | *"Frame the onboarding assumptions, testable hypothesis, journey, and usability study plan."* |
| Phase A | `writing-ux-copy` | *"Rewrite our payment failure error messages and destructive delete confirmations."* |
| Phase B | `building-design-systems` | *"Create a W3C DTCG 2025.10 design system from `#2563EB` with OKLCH, Tonal Palette, Analogous harmony, and WCAG 2.2 AA + APCA."* |
| Phase B | `crafting-interfaces` | *"Refactor this dense dashboard for clear visual hierarchy, dark mode elevation, and scannable tables in our existing stack."* |
| Phase B | `designing-interactions` | *"Design the complete state matrix, undo behavior, and touch/keyboard parity for our swipeable task row and save button."* |
| Phase B | `engineering-motion` | *"Choreograph the filter drawer and FLIP card grid reorder within 500ms with reduced-motion fallbacks."* |
| Phase C | `prototyping-flows` | *"Build an interactive iOS checkout flow prototype backed by our current complete design system."* |
| Phase C | `auditing-interfaces` | *"Run a read-only usability, WCAG 2.2 + APCA accessibility, and dark-pattern audit on the billing settings page."* |
| Phase C | `stress-testing-interfaces` | *"Stress-test the checkout form with extreme names, 200% zoom, RTL, and rapid double-submits."* |
