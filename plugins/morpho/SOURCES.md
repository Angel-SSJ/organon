# Provenance and Technical Sources

All operational rules, schemas, contrast lookup tables, and deterministic tooling are bundled locally inside `skills/using-morpho/` and domain-specific skill folders. No network requests are required during normal skill operation.

## Normative & Technical Baselines

- **W3C WCAG 2.2** (Recommendation): Contrast thresholds (`4.5:1` / `3:1` AA, `7:1` / `4.5:1` AAA, unrounded), focus appearance/obscuration (`SC 2.4.11`–`2.4.13`), target size (`SC 2.5.5` / `2.5.8`), non-color status cues (`SC 1.4.1`), pointer/gesture alternatives (`SC 2.5.1`), reflow & text spacing (`SC 1.4.10`, `1.4.12`), and reduced motion (`SC 2.3.3`).
- **APCA-W3 `0.0.98G-4g` (`apca-w3` 0.1.9):** Signed polarity perceptual contrast (`Lc`), soft black clamp (`blkThrs=0.022`, `blkClmp=1.414`), and bundled font size/weight lookup data evaluated alongside (never equated with) WCAG 2.2 tiers.
- **W3C Design Tokens Format Module `2025.10`:** Conformance validated against the bundled pinned schema (`skills/building-design-systems/assets/dtcg/format.schema.json`), namespaced `$extensions["com.design-system.metadata"]`, inherited `$type`, `$description`, and acyclic alias DAG validation.
- **Three-Tier Token Architecture & Palette Systems:** Primitive -> Semantic -> Component policy, `OKLCH <-> sRGB` binary-search gamut mapping, Material `Tonal Palette` (13-step), IBM `Carbon` (10-step), and `Radix Colors` (12-step Light/Dark) generated approximations.

## UX, Interaction, Typography & Visual Craft Foundations

- **Cognitive & Interaction Design:** Don Norman, _The Design of Everyday Things_ (Two Gulfs, Seven Stages of Action, Affordances, Signifiers, Mappings, Constraints, Conceptual Models, Slips vs. Mistakes).
- **Microinteractions:** Dan Saffer, _Microinteractions_ (Trigger, Rules, Feedback, Loops & Modes, Long Loops / Progressive Reduction, Signature Moments, State Completeness).
- **Usability Heuristics & UX Laws:** Jakob Nielsen, _10 Usability Heuristics for User Interface Design_ & 0–4 Severity Calibration; Steve Krug, _Don't Make Me Think_ (Scanning, Satisficing, Trunk Test, Reservoir of Goodwill); Jon Yablonski, _Laws of UX_ (applied as contextual heuristics, never rigid quotas).
- **Lean Discovery:** Jeff Gothelf & Josh Seiden, _Lean UX_ (Outcomes over Outputs, Risk × Uncertainty Assumption Mapping, Testable Hypotheses, Experiment Fidelity Ladder, Design Studio, Dual-Track Agile).
- **Visual Craft & Data Presentation:** Adam Wathan & Steve Schoger, _Refactoring UI_ (Grayscale-first hierarchy, Squint test, constrained scales, two-part shadows, dark-mode surface-lightness elevation, tables and data visualization), adapted platform-agnostically alongside OKLCH + DTCG tokens.
- **Typography Craft:** Jason Santa Maria, _On Web Typography_ (Reading mechanics, legibility vs. readability, structural typeface vetting, pairing contrast, heading rhythm, fluid scaling, and ethical font delivery across Web, iOS, and Android).
