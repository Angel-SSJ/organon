# W3C DTCG 2025.10 & Three-Tier Token Architecture

Authoritative token format, metadata storage, tier constraints, and naming rules for `docs/morpho/submissions/design-tokens.json`.

## 1. W3C DTCG 2025.10 Format Conformance (`D06`, `D07`)

- **Pinned schema:** `https://www.designtokens.org/schemas/2025.10/format.json` (`assets/dtcg/format.schema.json`).
- **Key syntax (`D06`, authority `DTCG`):**
  - Token and group keys MUST NOT contain `{`, `}`, or `.`.
  - Keys starting with `$` are reserved for DTCG members (`$schema`, `$type`, `$value`, `$description`, `$extensions`, `$deprecated`, `$root`, `$extends`, `$ref`). Any unrecognized `$`-prefixed key is a `D06` defect; move custom metadata into `$extensions`.
- **Node exclusivity (`D06`, authority `DTCG`):** Every node is exclusively a **token** (`$value` present) OR a **group** (child keys), never both.
- **DTCG `$root` and `$extends`:** Preserved without silent coercion (recorded as `info` / `unknown` during validation unless explicitly expanded).
- **Required token members (`D07`, authority `DTCG`):** Every token MUST have `$value`, an explicit or ancestor-inherited `$type`, and `$description`.

## 2. Layer 1 Metadata & Lossless Migration (`D05`)

- **Zero Layer 1 tokens (`D05`, authority `plugin-policy`):** Layer 1 (`identity-and-philosophy`, `mintsTokens: false`) NEVER mints tokens under `primitive`, `semantic`, or `component`.
- **Authoritative extension location:** Store system identity and foundation parameters under root `$extensions["com.design-system.metadata"]`:
  - `name`, `namespace` (`^[a-z][a-z0-9]*$`), `version`, `description`
  - Foundation gates (`D01`–`D04`): `accessibilityProfile` (`accessibilityLevel`), `palettePhilosophy` (`colorPalettePhilosophy`), `colorHarmony` (`colorHarmonyScheme`), `primaryColorStandard` (`colorStandard`)
  - `seedColor`, `seedOklch`, `themes` (`["light", "dark"]`)
  - `optionalLayers`: `{"elevationAndShadows": bool, "motionAndAnimation": bool}`
  - `systemRevision`, `systemState` (`"adopted" | "partial" | "complete"`), `components`, `componentSpecs`
- **Lossless legacy `$metadata` migration (`D05`):**
  - Root `$metadata` is rejected by DTCG 2025.10 and flagged by `D05`.
  - Non-conflicting or identical root `$metadata` migrates losslessly into `$extensions["com.design-system.metadata"]` (preserving unknown vendor `$extensions` and custom metadata keys), then deletes root `$metadata`.
  - If any key differs between root `$metadata` and `$extensions["com.design-system.metadata"]`, migration **blocks** and emits `D05` defect Findings for each conflicting key.

## 3. Unidirectional Three-Tier Architecture (`D11`, authority `plugin-policy`)

1. **Tier 1 (`primitive.<category>.<token>`):** Holds raw concrete values only. NEVER uses `{...}` aliases or `$ref` pointers.
2. **Tier 2 (`semantic.<category>.<token>`):** References `primitive` or `semantic` tokens only (e.g., `{primitive.color.ds-color-neutral-99}`). Mode variants (`light`, `dark`) live in `$extensions["com.design-system.modes"]` (`{"light": "...", "dark": "..."}`). NEVER references `component` tokens.
3. **Tier 3 (`component.<slug>.<token>`):** References `semantic` tokens ONLY (`{semantic.<category>.<token>}`). NEVER bypasses Tier 2 to reference `primitive` directly and NEVER holds hardcoded raw visual literals (`D11`, `D25`).
   - Engine-managed Tier 3 tokens carry `$extensions["com.design-system.owner"] = {"component": "<slug>", "managed": true}` so obsolete generated tokens can be pruned without touching hand-authored tokens (`D29`).

## 4. Alias Target Integrity & Acyclicity (`D12`, authority `DTCG`)

- Every curly-brace alias (`{tier.category.token}`) or internal RFC 6901 JSON Pointer (`{"$ref": "#/tier/category/token"}`) MUST resolve to an existing token leaf node (not missing, not a group).
- External `$ref` pointers are preserved without silent coercion (`unknown` / `unverified`).
- The alias graph MUST be acyclic (`A -> B -> A` is a `D12` defect).

## 5. Naming Anatomy (`D09`, `D10`, `assets/layers.json`)

- **Tier 1 (`D09`, `plugin-policy`):** `[Namespace]-[Category]-[Scale/Token]`
  Regex: `^[a-z0-9]+-(color|typography|spacing|shape|elevation|motion|opacity|sizing)-[a-z0-9]+(-[a-z0-9]+)*$`
- **Tier 2 & Tier 3 (`D10`, `plugin-policy`):** `[Namespace]-[Category]-[Concept/Property]-[Variant](-[State])`
  Regex: `^[a-z0-9]+-(color|typography|spacing|shape|elevation|motion|opacity|sizing)-[a-z0-9]+-[a-z0-9]+(-[a-z0-9]+)*$`

## 6. Structured DTCG 2025.10 Value Shapes

| `$type` | Required `$value` Structure | Notes |
| :--- | :--- | :--- |
| `color` | `{"colorSpace": "...", "components": [c1, c2, c3], "alpha"?: 0..1, "hex"?: "#rrggbb"}` | `oklch` requires 6-digit `hex` fallback (`D08`) |
| `dimension` | `{"value": number, "unit": "px" \| "rem"}` | Both `value` and `unit` required |
| `duration` | `{"value": number, "unit": "ms" \| "s"}` | UI transitions `<= 500ms` (`D23`) |
| `cubicBezier` | `[x1, y1, x2, y2]` | `0 <= x1, x2 <= 1` |
| `number` | `int` or `float` (not `bool`) | Used for line-height ratios, opacity, z-index |
| `fontFamily` | `string` or non-empty `string[]` | Ordered stack recommended |
| `fontWeight` | `1..1000` int or CSS weight keyword | e.g., `400`, `600`, `"semi-bold"` |
| `strokeStyle` | keyword or `{"dashArray": dimension[], "lineCap": "round"\|"butt"\|"square"}` | Keywords: `solid`, `dashed`, `dotted`, `double`, `groove`, `ridge`, `outset`, `inset` |
| `typography` | `{"fontFamily", "fontSize", "fontWeight", "letterSpacing", "lineHeight"}` | Sub-fields may be aliases or typed values |
| `shadow` | object (or array of objects) with `color`, `offsetX`, `offsetY`, `blur`, `spread`, optional `inset` (`bool`) | All 5 properties required per layer |
| `border` | `{"color", "width", "style"}` | `color`, `dimension`, `strokeStyle` |
| `transition` | `{"duration", "delay", "timingFunction"}` | `duration`, `duration`, `cubicBezier` |
