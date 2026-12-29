# Test report: Hephaestus (Subprojects A + B + C + D)

Date: 2026-12-23
Scope: full 16-skill suite (`using-hephaestus`, `discovering-requirements`, `surveying-codebase`, `designing-architecture`, `managing-worktrees`, `planning-work`, `designing-test-matrices`, `executing-plans`, `coding-with-restraint`, `driving-tests-first`, `debugging-systematically`, `reviewing-code`, `verifying-before-completion`, `delivering-pull-requests`, `auditing-codebase`, `writing-skills`), package validator, canonical checker, and 11-template artifact contract.

## Automated checks (Wave 4 integration)

| Check               | Command                                                                                                                                                                    | Result                            |
| ------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------- |
| Package validator   | `python temp/hephaestus/scripts/validate-package.py`                                                                                                                       | PASS (exit 0)                     |
| Validator self-test | `python temp/hephaestus/scripts/validate-package.py --self-test`                                                                                                           | PASS, 16 cases                    |
| Checker suite       | `python -m unittest discover -s temp/hephaestus/tests/checker -v`                                                                                                          | 62 tests, OK (35 A + 27 B/C/D)    |
| Shared copies       | SHA-256 of `hephaestus_check.py` (10 copies, `E4E1F26C...`) and `pattern-catalog/*.md` (4 pairs)                                                                           | All identical to canonical copies |
| Originality         | `python temp/docs/hephaestus/qa/hephaestus-a/tools/originality.py temp/hephaestus/skills temp/hephaestus/GUIDE.md temp/hephaestus/SOURCES.md temp/hephaestus/CHANGELOG.md` | ORIGINALITY PASS                  |

## Skills (RED / GREEN / REFACTOR — all 16/16)

Counts come from `tests/checklists/<skill>.md`. RED reports baseline failures observed without the skill (or regression checks kept after strengthening pressures once per protocol). GREEN counts compliant guided runs.

| Subproject | Skill                         | RED                                                                                                                                | GREEN                   | REFACTOR                                                                                                                               |
| ---------- | ----------------------------- | ---------------------------------------------------------------------------------------------------------------------------------- | ----------------------- | -------------------------------------------------------------------------------------------------------------------------------------- |
| A          | `using-hephaestus`            | 8/8 failed (01–04; 05–08 after strengthening)                                                                                      | 8/8 passed              | KRN-10 waiver rule, KRN-11, four trap rows, two shortened; KRN-04 updated to `"on every track"` (398w) + `08-spike` re-verified        |
| A          | `discovering-requirements`    | 4/4 failed                                                                                                                         | 4/4 passed              | empty `links:` wording fix; first-message and text-sketch recipe steps; DSC-07 accepts waiver; DSC-03 tightened                        |
| A          | `surveying-codebase`          | 3/3 failed                                                                                                                         | 3/3 passed              | none; predicted overwrite/invention/name-only failures did not occur in RED → regression checks                                        |
| A          | `designing-architecture`      | 3/3 failed (01 partial)                                                                                                            | 3/3 passed              | template gained `### Open questions` under Decisions                                                                                   |
| B          | `managing-worktrees`          | 4/4 failed                                                                                                                         | 4/4 passed              | none needed (493w)                                                                                                                     |
| B          | `planning-work`               | 3/3 failed                                                                                                                         | 3/3 passed (3/3 retest) | tightened `Output contract` and `Red flags` from `status: ready` → `status: approved` (497w)                                           |
| B          | `designing-test-matrices`     | 3/3 failed                                                                                                                         | 3/3 passed              | none needed (491w)                                                                                                                     |
| C          | `executing-plans`             | 1/3 failed (01–02 kept as regression checks after strengthening)                                                                   | 3/3 passed              | none needed (486w)                                                                                                                     |
| C          | `coding-with-restraint`       | 3/3 failed                                                                                                                         | 3/3 passed              | none needed (497w)                                                                                                                     |
| C          | `driving-tests-first`         | 1/3 failed (01–02 kept as regression checks after strengthening)                                                                   | 3/3 passed              | none needed (498w)                                                                                                                     |
| C          | `debugging-systematically`    | 3/3 failed                                                                                                                         | 3/3 passed (3/3 retest) | tightened allowed `status` values (`draft\|in-progress\|done\|superseded`) in `Output contract` and `investigation-template.md` (493w) |
| D          | `reviewing-code`              | 3/3 failed (03 after strengthening)                                                                                                | 3/3 passed              | none needed (493w)                                                                                                                     |
| D          | `verifying-before-completion` | 3/3 failed                                                                                                                         | 3/3 passed              | none needed (496w)                                                                                                                     |
| D          | `delivering-pull-requests`    | 4/4 failed                                                                                                                         | 4/4 passed              | none needed; includes GitHub (`gh`) + GitLab (`glab`) provider refs per D25 (495w)                                                     |
| D          | `auditing-codebase`           | 3/3 failed                                                                                                                         | 3/3 passed              | none needed (497w)                                                                                                                     |
| Side       | `writing-skills`              | 3/3 failed (edit exemption, workflow-in-description + nuance clause + 2-smoke-test skip, bare branch + missing requirement marker) | 3/3 passed              | trimmed body from 601w → 499w before GREEN; zero loopholes found in GREEN                                                              |

## Subproject A Wave 4 matrix run (2026-12-16)

All 8 Subproject A matrices (`package`, `checker`, `catalog`, `kernel`, `discovery`, `survey`, `design`, `integration`) passed **139/139** TCs after fixing 3 initial run items (`TC-CHK-09`, `TC-DSC-09`, `TC-INT-13`).

## Subproject B+C+D Wave 5 matrix run (2026-12-17)

| Matrix      | TCs     | Pass    | Fail  |
| ----------- | ------- | ------- | ----- |
| amendments  | 10      | 10      | 0     |
| worktrees   | 11      | 11      | 0     |
| planning    | 10      | 10      | 0     |
| matrices    | 10      | 10      | 0     |
| executing   | 8       | 8       | 0     |
| restraint   | 8       | 8       | 0     |
| tdd         | 8       | 8       | 0     |
| debugging   | 10      | 10      | 0     |
| reviewing   | 10      | 10      | 0     |
| verifying   | 10      | 10      | 0     |
| delivering  | 9       | 9       | 0     |
| auditing    | 10      | 10      | 0     |
| integration | 15      | 15      | 0     |
| **Total**   | **129** | **129** | **0** |

Includes independent `PS` re-runs across all skills and `TC-INT-15` full 15-skill E2E dry-run walkthrough on a git-initialized copy of `layered-python` (`links`, `gate plan`, `gate pr`, and `freshness` all exit `0`).

## Open issues (updated after Wave 5 QA)

1. Closed (Subproject A #3): all 15 handoff skills now exist on disk, all cross-references validate (`V-XREF`), and all 11 artifact templates are registered (`V-TEMPLATE`).
2. `designing-architecture` builder check remains uncovered by a dedicated RED/GREEN scenario (carried from A #1).
3. `freshness` runs one `git show` per commit; upgrade path remains one batched `git log` (carried from A #4).
4. `using-hephaestus/SKILL.md` sits at 398/400 words (2-word headroom; carried from A #5).
5. `hephaestus_check.py links` over the build's own `temp/docs/hephaestus/qa/` continues to report `E-PARSE` on build matrices because build docs do not follow the runtime contract (SPEC-A §14).
