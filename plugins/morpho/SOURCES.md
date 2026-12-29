# Provenance and Technical Sources

All operational rules, schemas, contrast lookup tables, and deterministic tooling are bundled locally within each skill. No network requests are required during normal skill operation.

## Normative & Technical Baselines

- **W3C WCAG 2.2** (Recommendation): Contrast thresholds (`4.5:1` / `3:1` AA, `7:1` / `4.5:1` AAA, unrounded), focus appearance/obscuration (`SC 2.4.11`–`2.4.13`), target size (`SC 2.5.5` / `2.5.8`), non-color status cues (`SC 1.4.1`), pointer/gesture alternatives (`SC 2.5.1`), reflow & text spacing (`SC 1.4.10`, `1.4.12`), and reduced motion (`SC 2.3.3`).
- **APCA-W3 `0.0.98G-4g` (`apca-w3` 0.1.9):** Signed polarity perceptual contrast (`Lc`), soft black clamp (`blkThrs=0.022`, `blkClmp=1.414`), and bundled font size/weight lookup data evaluated alongside (never equated with) WCAG 2.2 tiers.
- **W3C Design Tokens Format Module `2025.10`:** Conformance validated against the bundled pinned schema (`assets/dtcg/format.schema.json`), namespaced `$extensions["com.design-system.metadata"]`, inherited `$type`, `$description`, and acyclic alias DAG validation.
- **Three-Tier Token Architecture & Palette Systems:** Primitive -> Semantic -> Component policy, `OKLCH <-> sRGB` binary-search gamut mapping, Material `Tonal Palette` (13-step), IBM `Carbon` (10-step), and `Radix Colors` (12-step Light/Dark) generated approximations.
