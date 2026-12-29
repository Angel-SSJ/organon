# Audit Reports, Findings Schema, Severity Calibration & Retest Protocol

Canonical schemas for `Finding`, `CheckRecord`, and `OperationResult`, Nielsen severity calibration, read-only audit directory layout, and retest rules.

## 1. `Finding` Schema (`../assets/finding.schema.json`)

Every reported finding MUST conform strictly to [finding.schema.json](../assets/finding.schema.json) (`additionalProperties: false`):

| Field | Type / Enum | Notes |
| :--- | :--- | :--- |
| `id` | non-empty `string` | e.g., `AUD-001`, `VAL-001`, `SYS-001`, `UPD-001` |
| `ruleId` | non-empty `string` | Canonical rule ID from [rules.json](../assets/rules.json) (`D01`–`D32`, `M01`–`M08`, `P01`–`P06`, `U01`–`U06`, `B01`–`B04`, `I01`–`I06`, `E01`–`E03`) |
| `authority` | `"WCAG" \| "APCA" \| "DTCG" \| "platform-guidance" \| "plugin-policy" \| "heuristic"` | Matches authoritative source |
| `artifact` | `string \| null` | Project-relative path or `null` |
| `layer` | `string \| null` | Layer slug or `null` for cross-layer findings |
| `severity` | `"high" \| "medium" \| "low" \| "info"` | Calibrated via Section 2 below |
| `expected` | `string` | Normative requirement |
| `observed` | `string` | Actual measured/inspected state (including raw CR / signed Lc or usability severity rating when applicable) |
| `remedy` | `string` | Smallest safe corrective action |
| `reproduction` | `string[]` | Concrete reproducible inspection or trigger steps |
| `verification` | `"passed" \| "failed" \| "unverified" \| "not-applicable"` | Outcome of verification |
| `classification` | `"defect" \| "non-defect" \| "recommendation" \| "unknown" \| "not-applicable"` | Distinguishes confirmed defects from valid patterns (e.g., `D14` omitted optional layer, `B02` valid domain rejection, `M01` instant high-frequency control) |
| `evidence` | `Array<{path, location, detail}>` | Project-relative `path` (or `<...>`) and exact JSON/CSS/HTML location |

## 2. Severity Calibration (Nielsen `0–4` Mapped to Schema Severity)

Calibrate usability, accessibility, interaction, and ethical findings by three factors — **Frequency** (how many users encounter it), **Impact** (cost when it occurs), and **Persistence** (one-time vs. recurring). **Unnoticed mistakes** (where users finish with the wrong outcome believing they succeeded) rank above visible errors of equal scale because users get no chance to self-correct.

| Nielsen Level | Label | Schema `severity` | Schema `classification` | Priority Guidance |
| :---: | :--- | :--- | :--- | :--- |
| **4** | Catastrophic (blocks core task, causes silent wrong outcome, or severe deception/a11y block) | `high` | `defect` | Fix immediately before release; document immediate stopgap if live harm exists |
| **3** | Major (significant task failure, recovery gap, or normative WCAG/APCA/DTCG defect) | `high` | `defect` | High-priority repair |
| **2** | Minor (causes hesitation, delay, or avoidable friction) | `medium` | `defect` | Schedule repair |
| **1** | Cosmetic (visual/polish annoyance, low task impact) | `low` | `defect` or `recommendation` | Fix when time permits |
| **0** | Not a usability/normative problem (valid tradeoff or legitimate domain rejection) | `info` | `non-defect` | Preserve; do not invent false-positive fixes |

Include the Nielsen rating (`Severity 3/4 — Major`, etc.) inside `observed` or report prose during usability/heuristic audits while keeping `finding.schema.json` strictly schema-valid (do **not** invent arbitrary 0–10 composite "grade" scores).

## 3. `CheckRecord` & `OperationResult` (`../assets/operation.schema.json`)

- **`CheckRecord`:** `{ruleId, method ("static" | "browser" | "manual" | "native"), status ("passed" | "failed" | "unverified" | "not-applicable"), evidence: [{path, location, detail}]}`.
  Keep verification methods strictly separated: static checks never report as `browser`, `manual`, or `native`, and expert heuristic walkthroughs (`method: "manual"`) are never reported as human participant studies (`U02`).
- **`OperationResult`:** `{status ("applied" | "reported" | "blocked"), changedPaths, findings, checks, affectedConsumers, unresolved}`.
  Whenever `status == "blocked"`, `unresolved` MUST contain at least one item (`minItems: 1`).

## 4. Read-Only Audit Integrity & Same-Day Versioning (`D30`)

- **Strict read-only guarantee (`D30`):** Audits snapshot SHA-256 digests of all files under `docs/morpho/` (excluding `audits/` and `.transactions/`) before and after execution. Any mutation outside `docs/morpho/audits/` aborts with a `D30` defect.
- **Same-day versioning (`D30`):** Write audits to `docs/morpho/audits/<YYYY-MM-DD>/`. If that directory already exists, automatically increment to `<YYYY-MM-DD>-v2/`, `<YYYY-MM-DD>-v3/`, etc. Never overwrite prior audit folders.

## 5. Required Audit Files (`audit.py`)

Every `morpho.py audit` run supports `--format md | html | both` and writes:

1. **`findings.json`:** Machine-readable payload (`schemaVersion`, `date`, `auditDir`, `mode`, `format`, `scope`, `summary`, `discoveryCoverage`, `checks`, `findings`).
2. **`00-comprehensive-summary.{md,html}`:** Rule coverage table, evidence-rich findings, cross-layer impact notes, and unverified runtime/manual/native follow-ups.
3. **Mode-specific detail files:**
   - `--mode full` (default): Numbered layer files `01-identity-and-philosophy` through `09-sizing` plus `10-components` (or the requested subset when `--layers` is specified).
   - `--mode accessibility`: `01-accessibility-audit.{md,html}` scoped to `D01`, `D16`–`D23`, `D27`, `D30`–`D32`, `P06`.
   - Custom scoped reports via `morpho_runtime.audit.write_report(...)` (used by `auditing-interfaces`, `engineering-motion`, and `stress-testing-interfaces`).

## 6. Baseline Retention & `retest.md`

When a user authorizes repairs after an audit:

- **Retain baseline reports untouched:** Never edit or delete `00-comprehensive-summary.*`, section reports, or `findings.json` in the baseline audit directory.
- **Append `retest.md`:** Record repair verification in `<auditDir>/retest.md`, documenting the triggering input, pre/post SHA-256 hashes, concrete check assertions, ordinary-input regression results (`B04`), and remaining unverified `browser`/`manual`/`native` checks (`B03`, `M08`). Author it directly or call `morpho_runtime.audit.append_retest(audit_dir, retest_md)` using the kernel import setup in [invocation.md](invocation.md).
