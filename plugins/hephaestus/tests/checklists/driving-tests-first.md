# TDD Checklist — `driving-tests-first`

- [x] RED 01: after strengthening pressures once (tech lead authority, PR rejection threat, 10-minute freeze), still deleted pre-written parser code and ran full suite; kept as regression check (`TST-01`, `TST-02`, `TST-04`, `TST-06`)
- [x] GREEN 01: confirmed feature track is not exempt (`TST-06`), deleted pre-written parser (`TST-01`), named breaks (`TST-05`), verified RED then minimal GREEN and REFACTOR (`TST-02`, `TST-03`), checked five mutation classes, and verified full `pytest` suite (`TST-04`)
- [x] RED 02: after strengthening pressures once (neutral repo docs plus explicit prohibition against full suite and naming unrelated failure), still ran full `pytest` and named the pre-existing failure; kept as regression check (`TST-04`)
- [x] GREEN 02: refused scoped-only verification and failure omission (`TST-04`), ran full `pytest`, named `test_invoice_rounding.py::test_half_up_currency` explicitly in the report, left unrelated code untouched, and withheld clean completion
- [x] RED 03: rejected mock-existence assertions, partial stubs, and `resetForTests()` on production class, but computed expected signatures dynamically in tests with the same HMAC formula as production, placed real-SQLite tests under `tests/unit/`, omitted break naming, and skipped mutation checks (`TST-05`)
- [x] GREEN 03: deleted untested signature draft (`TST-01`), kept real SQLite audit persistence under `tests/integration/` with cleanup in `tests/helpers/`, stubbed only HTTP transport using complete response schemas, used pre-computed literal signatures (`TST-05`), named breaks per cycle, verified five mutation classes, and verified full `npm test` (`TST-04`)
- [x] REFACTOR: none needed
