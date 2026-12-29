---
id: AUDIT-YYYY-MM-DD-<scope>
type: audit
status: draft
created: YYYY-MM-DD
links:
---

# Codebase Audit: <scope>

## Scope and assumed load

- **Target scope:** <whole repository or named folder/package>
- **What this codebase does:** <two or three plain-English sentences summarizing purpose>
- **Assumed load:** <explicit workload baseline: single user/script vs concurrent users, request rate, data volume, and instance count>

## Context drift

- **Checker commands:** `<freshness exit code and summary; links exit code if docs/hephaestus exists>`
- **Missing or stale context files:** <none, or list of missing/stale files and commit lag>
- **Doc-to-code contradictions:** <none, or `context-file:line` vs `code-path:line` with `surveying-codebase` `refresh` recommended; never silently edit>

## Must fix

<Numbered items across Must fix / Should fix / Nice to have, capped at 20 total; omit empty groups or state None.>

1. **<Concise issue title>** (`<path:line>`)
   - **What this is:** <one or two sentences on what the code does>
   - **Problem:** <concrete failing input or scenario and wrong result>
   - **Fix:** <smallest working change, preferring deletion>
   - **If we skip it:** <operational, security, or data consequence>

## Should fix

<Numbered continuation from Must fix, up to the shared 20-finding cap; or None.>

## Nice to have

<Numbered continuation; state how many minor items were omitted beyond the 20-finding cap, and Lean deletion/dependency totals when relevant; or None.>

## Shortcut debt

<One row per commented `shortcut:` marker (or user-named marker), grouped by file; tag entries lacking an upgrade trigger with `no-trigger`.>

- `<path:line>`: <what was simplified>. ceiling: <stated limit or none>. upgrade: <trigger to revisit, or `no-trigger`>.

**Summary:** `<N> markers, <M> with no trigger.` (or `No shortcut debt. Clean ledger.`)

## Verdict

<`Healthy` or prioritized first fixes with finding numbers, plus follow-up routing through `using-hephaestus` or `surveying-codebase`.>

## Not checked

<Files, directories, legacy subsystems, or runtime checks not read or not executed, with reason.>
