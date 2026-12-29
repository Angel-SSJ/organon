---
name: design-engineering
description: Use when executing general UI/UX work or scoped source repairs in an existing project, adopting existing UI conventions without a formal design system, or running a standalone accessibility audit.
---

# Design Engineering

Execute general UI/UX repairs and standalone accessibility audits in the project's existing stack—preserving framework independence and synchronizing `docs/morpho/`. Read [invocation.md](references/invocation.md), [ux-principles.md](references/ux-principles.md), [ux-copy.md](references/ux-copy.md), [copy-craft.md](references/copy-craft.md), [visual-craft.md](references/visual-craft.md), [typography-layout.md](references/typography-layout.md), [color-accessibility.md](references/color-accessibility.md), [motion-behavior.md](references/motion-behavior.md), [platforms.md](references/platforms.md), [artifact-integrity.md](references/artifact-integrity.md), [reports.md](references/reports.md), and [rules.json](assets/rules.json).

## Invocation & Routing

- **Bare invocation** (no task supplied): ask **one** concise clarifying question for the missing task and touch zero files.
- **Specified request:** act directly without greeting fluff, without forcing a framework/toolkit migration, and without refusing work merely because a narrower specialist command also exists.

## Existing-App Adoption Before Scoped Repair

When `docs/morpho/registry.json` is absent or `systemState` is `"adopted"`, never invent a complete `design-tokens.json` or rely solely on a root `README.md`.

1. Inspect existing style, token, component, and test locations plus unknowns.
2. Run `python scripts/morpho.py adopt --workdir <dir> --observations <json>` to create/update `docs/morpho/guidelines/adoption-baseline.md` and `docs/morpho/registry.json` (`systemState: "adopted"`, `systemRevision: 0`, consumers registered).
3. Apply minimal scoped edits in the project's actual stack (e.g., solid disabled colors `D22` at `opacity: 1`, visible `:focus-visible` `D19`, dual-gate WCAG + APCA contrast `D16`–`D18`, target size `D20`, semantic HTML/ARIA `D27`, non-color cues `D31`).
4. Re-run `adopt` (with updated consumer SHA-256 digests and remaining unknowns) and `python scripts/morpho.py validate --workdir <dir> --scope all`.

## Standalone Accessibility Audit (Read-Only)

Never require `design-system` creation or `prototype` generation before an accessibility audit, and never modify audited source files (`D30`).

- **Declared system present:** run `python scripts/morpho.py audit --workdir <dir> --mode accessibility --format md --date YYYY-MM-DD`.
- **No formal system (`adopted` / raw source):** evaluate inspected color pairs with `morpho_runtime.color.evaluate_contrast_pair` (using [apca-lookup-table.json](assets/apca-lookup-table.json) for both WCAG 2.2 and APCA) and rules `D16`–`D23`, `D27`, `D31`, `P06`; persist versioned `docs/morpho/audits/<YYYY-MM-DD>[-vN]/` (`00-comprehensive-summary.md`, `01-accessibility-audit.md`, `findings.json`) via `morpho_runtime.audit.write_report(...)`.
- Label `authority` accurately (`WCAG`, `APCA`, `plugin-policy`, `platform-guidance`) and separate `CheckRecord.method` (`static`, `browser`, `manual`, `native`). Mark unexecuted browser, screen-reader, and native device checks explicitly `unverified`.

## Runnable CLI Example

```bash
python scripts/morpho.py adopt --workdir . --observations observations.json
```

## Quick Reference

| Scenario | Required Action & Outputs |
| :--- | :--- |
| Bare command | One clarifying question; 0 files written |
| Scoped repair (no system) | `adopt` baseline -> edit existing stack -> refresh `adopt` + `validate` |
| Standalone a11y audit | Read-only source -> `audit` or `write_report()` under `docs/morpho/audits/<date>[-vN]/` |
| Native / mobile UI edit | Preserve native stack (Kotlin/Swift); keep device/AT checks `unverified` (`P06`) |

## Pressure & Common Mistakes

| Rationalization / Mistake | Binding Rule |
| :--- | :--- |
| "Document conventions in `README.md` only—skip `registry.json`" | Record `adoption-baseline.md` + `registry.json` (`systemState: "adopted"`) via `morpho.py adopt`. |
| "Can't audit accessibility until a design system or prototype exists" | Run standalone read-only audit directly (`design-engineering`). |
| "Report native iOS/Android or browser focus as verified from static read" | Static checks never prove `browser`, `manual`, or `native` checks—mark them `unverified`. |
| "Generate `design-tokens.json` or migrate to React/HTML to fix a bug" | Preserve existing stack; adoption is never a fake complete system. |
