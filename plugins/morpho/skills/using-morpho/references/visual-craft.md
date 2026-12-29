# Visual Craft, Hierarchy, Elevation & Context-Aware Composition

Platform-agnostic visual-craft heuristics shared across `building-design-systems`, `crafting-interfaces`, `prototyping-flows`, and `auditing-interfaces`. Preserves Morpho's core principles: stack preservation, user-owned brand foundations (`D01`–`D04`), OKLCH + DTCG 2025.10 tokens, dual-gate WCAG 2.2 + APCA accessibility, and honest evidence (`U01`–`U04`, `P06`).

## Context Inference Gate (Read First)

Infer the deliverable class from the user's request and workspace before applying layout or effect rules:

- **Interactive Application Mode** (*mobile apps for iOS/Android, desktop apps, SaaS workspaces, dashboards, admin consoles, forms, settings, tools*): Apply **Section 1 (Universal Visual Craft)** + **Section 2 (Systematic Hierarchy, Spacing, Depth & Dark Mode)** + [platforms.md](platforms.md) + [ux-principles.md](ux-principles.md). Do **NOT** apply Section 3 (Editorial & Landing Web Mode)—do not impose marketing hero entrances or bans on native sheets, accordions, dark themes, or platform translucency.
- **Editorial & Landing Web Mode** (*inferred ONLY when the user asks for a landing page, company/marketing site, product launch page, portfolio/studio site, or local business/place site*): Apply **Sections 1, 2, and 3**.

---

## Section 1: Universal Visual Craft (Web, Mobile iOS/Android, Desktop)

1. **Two-Box Maximum Nesting:** Keep structural containment to at most two layers (`card > panel > content`). Never stack bordered card inside patterned panel inside inner card. Drop redundant outer chrome when a surface already frames live UI or photography.
2. **Neutral Chrome + Disciplined Accent (One Job Per Color):** Keep 90–95% of interface chrome neutral so user content, data, photography, and status cues lead. Reserve the brand accent for primary actions, active selection, and focus rings—always honoring the user's `seedColor` and gates (`D01`–`D04`). Give each semantic hue one distinct job (the action color does not also mark an unrelated status), and always pair color with text, icon, or shape cues (`D31`).
3. **Real Domain Subject Over Generic Filler:** Show real domain UI and plausible domain data (a real code diff, invoice, booking schedule). Never substitute vanity dashboards, invented 3-stat KPI strips, or recycled synthetic cast names (`Priya`, `Okafor`, `Acme`, `Fieldnote`).
4. **Official Brand Marks & Honest Asset Slots:** Preserve third-party brand icons/logos in their official geometry and colors. When real photography or renders are absent, create clean documented stand-in slots rather than broken boxes or deceptive stock imagery.
5. **Images & Icon Discipline:** Use one consistent icon family/stroke weight per interface sized proportionally to context; preserve aspect ratios (`object-fit: cover` or native equivalent—never stretch); apply contrast-verified overlays or solid backing surfaces behind text placed over imagery; omit redundant captions under product visuals.
6. **One Cohesive System:** Maintain one consistent button hierarchy, radius scale, spacing rhythm, and link treatment per screen—never mix competing card or control styles within the same view.

---

## Section 2: Systematic Hierarchy, Spacing, Depth & Dark Mode (Refactoring UI Craft)

Apply these platform-agnostic composition rules to eliminate visual clutter before adding polish:

1. **Design in Grayscale First, Add Color Last:** Establish clear reading order through size, weight, spacing, and neutral tone before introducing brand or semantic color. Run the **Squint / Blur Test**: when squinting at a screen, the primary focal point and top-to-bottom reading order (1st -> 2nd -> 3rd) must still read unmistakably.
2. **Quiet Competing Elements Before Adding Emphasis:** Count how many elements are bold, filled, boxed, or colored before making anything louder. De-emphasize secondary content first—never pull all three hierarchy levers (**size + weight + color**) simultaneously on adjacent levels; vary 1–2 levers per step, reserving all three for the single dominant element.
3. **De-Emphasize Labels, Emphasize Values:** Form labels, table headers, units, and metadata support the user's data rather than competing with it (smaller, muted yet contrast-compliant neutral text, or compact uppercase headers above primary values).
4. **Semantic Color ≠ Visual Weight:** Destructive or secondary actions do not automatically deserve filled, loud buttons. Use a clear three-tier button hierarchy (`primary filled` > `secondary outlined/tonal` > `tertiary text-only`); reserve loud destructive fills for final confirmation dialogs, not routine toolbars.
5. **Constrained Spacing Scales & Outer > Inner Rhythm:** Avoid arbitrary pixel/dp/pt values; derive spacing strictly from a constrained scale (e.g., `4, 8, 12, 16, 24, 32, 48, 64`). Start with generous whitespace and subtract rather than cramming and adding; **spacing between groups MUST exceed spacing within groups**. Constrain prose (`45ch–75ch`) and forms (`300–500px` / equivalent `dp`/`pt`) instead of stretching full-width across wide viewports.
6. **Left/Start-Aligned Composition by Default:** Align multi-line text and structured UI to `start` (left in LTR, right in RTL) so the eye has a fixed return edge. Reserve center alignment strictly for short heroes, single-action CTAs, and empty states.
7. **Depth, Two-Part Shadows & Dark-Mode Elevation:**
   - **Light surfaces:** Convey elevation with a constrained shadow scale pairing a tight, crisper near shadow with a larger, softer ambient shadow (using transparent dark tint, never opaque gray). Do not float everything—if every card has high elevation, nothing has depth.
   - **Dark surfaces:** Avoid pure `#000000` backgrounds under stark `#FFFFFF` body copy (halation fatigue); prefer tinted deep neutrals (e.g., near-black OKLCH low-chroma neutrals) and convey elevation primarily through **progressive surface lightness steps** + subtle hairline borders rather than heavy shadows. Always re-verify every light and dark foreground/background pair with unrounded WCAG 2.2 + APCA dual-gate contrast (`D16`–`D18`).

---

## Section 3: Editorial & Landing Web Craft (Inferred ONLY for Marketing / Landing Sites)

Apply these rules only when building or auditing a landing page, company site, product launch site, or local-place website:

### 3.1 Business-Kind Suitability (`site-kind`)

| Business Kind | Visual Lead | Surfaces, Effects & Motion Budget |
| :--- | :--- | :--- |
| **Software / AI / Dev Tools** | Live HTML product UI (`app-frame` + focused domain fragments), real tool icons | Light or dark surfaces allowed; optional 0–2 pulsing SVG diagrams; at most **1 focal effect** (shader/canvas/scene); `<= 4` live WebGL contexts. |
| **Gaming** | Game title + full-bleed key art (or setting photography if art is pending) | No fake SaaS UI fragments; world/gameplay slots lead; at most **1 focal effect**; never let an abstract shader replace the game's world. |
| **Hardware / Tech Device** | Real product photography or client CAD/3D render (3D render only when requested) | Show device in use at real scale + close-up parts; at most **1 focal effect** behind/beside the product, never instead of it. |
| **Physical Product / Brand** | Real photography (or clearly disclosed stand-in photography); 3D render only if asked | Flat neutral/brand grounds; no gratuitous shaders, glass, grain, neon dark heroes, or looping tickers. |
| **Service / Studio / Agency** | People, real work, spaces, real tool icons | Flat grounds + crisp typography; at most 1 static diagram; photo- or type-led moments only. |
| **Local Place (Cafe, Hotel, Shop)** | Real photography leading every key section + practical visit/hours/location block | Flat grounds, high-contrast typography, zero WebGL/shaders/diagrams/loops; honest assumed hours/prices marked clearly if unsupplied. |

### 3.2 Composition, Fold & Anti-Monotony

- **Hero owns the first screen:** State plainly what is offered and for whom, include one concrete fact when supplied, keep the primary CTA visible above the fold across desktop and mobile, and never slice a key visual awkwardly across the bottom fold.
- **One idea per section:** One clear `h2`, clean alignment, equal outer content edges, and no neighboring sections repeating the exact same card grid. Merge tiny orphan blocks into adjacent sections.
- **One object never carries the whole page:** Show the hero object whole in the hero and at most two other sections; vary other sections across use contexts, close-ups, diagrams, type statements, or proof.
- **Responsive verification viewports:** When verifying a landing page in a browser, check layout rhythm, fold framing, tap targets (`>= 44px`), and zero horizontal overflow across `1440×900`, `1024×768`, `820×1180`, `768×1024`, `390×844`, and `320px` width.

### 3.3 On-Demand Editorial Recipes (Build From Scratch — Zero Bloat)

- **Hero architectures:** Split text+visual (stacking text-first on narrow viewports), full-bleed photograph with contrast-verified calm area/overlay, centered product stage, or large typographic statement followed by live work.
- **Live HTML domain UI fragments:** Semantic HTML/CSS product fragments at legible `12–13px` UI scale, clipped cleanly by their parent panel with a `1px` inner hairline and a single brand-accent highlight.
- **Pulsing SVG workflow diagrams:** Lightweight `<svg>` diagrams using current theme tokens with subtle CSS `stroke-dashoffset` pulses that halt cleanly under `@media (prefers-reduced-motion: reduce)`.
- **Sticky scroll moments:** Strictly native `position: sticky` inside bounded containers with zero scroll-jacking libraries and full readable static fallback without JS or under reduced motion.
- **Canvas / WebGL focal grounds (tech/software/gaming only):** Lazy-initialize only inside the single focal frame, `<= 4` simultaneous WebGL contexts page-wide, static fallback when unavailable or reduced motion is active, and a visible pause control for continuous motion `> 5s` (WCAG SC 2.2.2).
