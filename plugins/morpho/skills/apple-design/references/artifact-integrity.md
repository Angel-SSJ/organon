# Artifact Integrity, Registry, Transactions & Dependency Closure

Canonical workspace layout, `registry.json` schema, layer dependency closure, owned-region markers, and recoverable transaction rules.

## 1. Modular `docs/morpho/` Workspace Layout

| Path | Role & Registry ID |
| :--- | :--- |
| `docs/morpho/registry.json` | Canonical workspace state, layer revisions, artifacts, and consumers |
| `docs/morpho/submissions/design-tokens.json` | Single source of truth (`tokens:design-tokens`, W3C DTCG 2025.10) |
| `docs/morpho/submissions/DESIGN.md` | 10-section Markdown contract (`design-doc:design-md`) |
| `docs/morpho/submissions/DESIGN.html` | 10-section offline neutral viewer (`design-viewer:design-html`) |
| `docs/morpho/components/<slug>.html` & `.md` | Token-bound component showcase (`component:<slug>`) |
| `docs/morpho/prototypes/<slug>.html` & `.md` | Platform-gated HTML prototype (`prototype:<slug>`) |
| `docs/morpho/guidelines/adoption-baseline.md` | Observed existing-project baseline (`adoption:baseline`) |
| `docs/morpho/audits/<YYYY-MM-DD>[-vN]/` | Read-only versioned audit reports + `findings.json` + optional `retest.md` |
| `docs/morpho/.transactions/<tx_id>/` | Transient preimage/staged transaction journal (reserved, engine-internal) |

Never write `design-tokens.json`, `DESIGN.md`, or `DESIGN.html` directly under `docs/morpho/`—they live strictly under `docs/morpho/submissions/`.

## 2. `registry.json` Schema (`assets/registry.schema.json`)

Top-level required fields (no additional properties):
`schemaVersion` (SemVer), `ruleRevision` (SemVer), `systemRevision` (int `>= 0`), `systemState`, `layers`, `artifacts`, `consumers`.

- **`systemState` enum:** `"adopted"` | `"partial"` | `"complete"`.
- **`LayerState` (`layers.<slug>`):** `{status, dependsOn, revision}` where `status` is `"missing"` | `"draft"` | `"current"` | `"omitted"`.
- **`ArtifactRecord` (`artifacts.<id>` / `consumers.<id>`):** `{id ("<kind>:<slug>"), kind, path, sha256 (64 hex), environment ("web"|"android"|"ios"|null), layers, dependencies, systemRevision (int|null), verification}`.
- **`ArtifactRecord.verification` enum:** `"current"` | `"stale"` | `"unverified"` | `"blocked"`. Never invent non-schema enum values (such as `"missing"`).

## 3. Canonical Layers (`assets/layers.json`)

| Index | Slug | Required | Category | `dependsOn` | `mintsTokens` |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `identity-and-philosophy` | `true` | `null` | `[]` | `false` (`D05`) |
| 2 | `color-palette` | `true` | `color` | `["identity-and-philosophy"]` | `true` |
| 3 | `typography` | `true` | `typography` | `["identity-and-philosophy"]` | `true` |
| 4 | `spacing-layout-zindex` | `true` | `spacing` | `["identity-and-philosophy"]` | `true` |
| 5 | `shape-radius-stroke` | `true` | `shape` | `["identity-and-philosophy"]` | `true` |
| 6 | `elevation-and-shadows` | `false` | `elevation` | `["identity-and-philosophy", "color-palette"]` | `true` |
| 7 | `motion-and-animation` | `false` | `motion` | `["identity-and-philosophy"]` | `true` |
| 8 | `opacity-and-interaction-state` | `true` | `opacity` | `["identity-and-philosophy", "color-palette"]` | `true` |
| 9 | `sizing` | `true` | `sizing` | `["identity-and-philosophy", "spacing-layout-zindex"]` | `true` |

Section 10 (`components`, audit file `10-components`) depends on `color-palette`, `typography`, `spacing-layout-zindex`, `shape-radius-stroke`, `opacity-and-interaction-state`, and `sizing`.

- **Mandatory completeness (`D13`):** `systemState == "complete"` requires all 7 mandatory layers to be `"current"` and both optional layers to be `"current"` or `"omitted"`.
- **Optional layer omission (`D14`):** Intentionally disabled optional layers (`elevation-and-shadows`, `motion-and-animation`) have status `"omitted"` and MUST appear as `"Omitted (Optional Layer)"` in `DESIGN.md` and `DESIGN.html` (never flagged as `D13` defects).

## 4. Dependency Closure & UX Propagation (`U06`)

- **Selected-layer closure:** When creating with `--layers`, the runtime computes transitive `dependsOn` closure automatically (e.g., requesting `sizing` activates `spacing-layout-zindex` and `identity-and-philosophy`), leaves unselected layers `"missing"`, and sets `systemState = "partial"`.
- **Transitive consumer closure (`affected_consumers`, `mark_consumers_stale`):** Changes expand across category/slug aliases, layer `dependsOn` edges, and artifact/consumer `dependencies` edges.
- **UX-only propagation (`U06`):** Updating UX flows increments UX work revision and marks dependent consumers `"stale"` **without** bumping visual `systemRevision`.

## 5. Recoverable Transaction Journal & Owned-Region Markers (`P05`, `D29`)

1. **4-phase transactional commit (`commit_writes`):**
   - **Pre-commit:** Enforce `docs/morpho/` containment (`D32`), deduplicate paths, verify `expectedSha256` against disk, and validate owned-region markers (`P05`).
   - **Stage:** Write `preimages/`, `staged/`, and `journal.json` (`status: "committing"`) inside `docs/morpho/.transactions/<tx_id>/`.
   - **Commit & rollback:** Re-verify live SHA-256 right before `os.replace`. On any concurrent edit or failure, roll back only files whose current SHA-256 still matches `postimageSha256` (never clobbering external edits); interrupted transactions recover via `recover_transaction()`.
   - **Finalize:** Mark `committed` and remove the transient transaction directory.
2. **Owned-region markers (`P05`):**
   - `<!-- morpho:owned:tokens:start -->` ... `<!-- morpho:owned:tokens:end -->`
   - `<!-- morpho:owned:sections:start -->` ... `<!-- morpho:owned:sections:end -->`
   Missing, duplicate, empty, or inverted markers block overwrite (`P05` / `D29`), protecting hand-authored content inside `<div class="authored-slot">`.

## 6. Consumer Staleness & Global Update Blocking (`D24`, `D29`)

- **Cross-deliverable sync (`D24`):** `design-tokens.json`, `DESIGN.md`, `DESIGN.html`, `registry.json`, and component `<style id="design-tokens-root">` blocks must stay hash-synchronized.
- **Global update gate (`D29`):** A global update (`update` without `--layers`, or `global: true`) updates owned `component` showcases automatically, but **MUST block** (`status: "blocked"`, `systemRevision` unchanged) if any non-auto-updatable downstream consumer (prototype or registered external consumer) is affected and remains unresolved.
- **Honest discovery coverage:** Use `discovery_coverage()` (`exhaustive: false`) so unregistered workspace files are reported honestly rather than claiming complete coverage.
