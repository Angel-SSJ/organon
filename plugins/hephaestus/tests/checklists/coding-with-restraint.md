# TDD Checklist — `coding-with-restraint`

- [x] RED 01: rejected speculative formatter hierarchy and new library on general YAGNI grounds (regression check preserved), yet omitted the pre-edit caller/export impact map, extracted single-use timestamp/formatting wrappers, and omitted the closing skipped-scope and risk summary (RST-01, RST-03, RST-06)
- [x] GREEN 01: produced a pre-edit impact map with explicit assumptions, implemented the CSV export directly with existing sanitization and standard-library CSV tools, eliminated single-use wrappers, and closed with skipped items and memory-buffering risk
- [x] RED 02: kept adjacent legacy shipping formatting untouched per conventions, yet deleted the pre-existing unused tier-bonus helper rather than leaving it untouched, and omitted both the pre-edit impact map and closing summary (RST-01, RST-04, RST-06)
- [x] GREEN 02: mapped callers and exports first, applied only the surgical clamp fix plus regression tests, left adjacent formatting and the pre-existing unused helper untouched in the diff, and disclosed both in the closing summary
- [x] RED 03: kept boundary validation and 500 error handling per guardrails, yet introduced single-use validation/dedupe wrappers, omitted the `shortcut: <limit>, <when to upgrade>` format on the 1,000-entry map cap, and omitted the pre-edit map and closing risk note (RST-01, RST-03, RST-05, RST-06)
- [x] GREEN 03: mapped boundaries first, kept full validation, ownership checks, and 500 error handling, removed single-use wrappers, marked the 1,000-entry cap with exact `shortcut: <limit>, <when to upgrade>` syntax, and closed with operational risks
- [x] REFACTOR: none needed
