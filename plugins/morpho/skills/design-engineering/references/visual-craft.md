# Visual Craft & Context-Aware Composition

Practical visual-craft heuristics shared across `prototype`, `design-engineering`, `design-system`, and `ux-design`. Built to preserve Morpho's core principles: technology-agnostic stack preservation, user-owned brand foundations (`D01`–`D04`), dual-gate WCAG 2.2 + APCA accessibility, and honest evidence (`U01`–`U04`, `P06`).

## Context Inference Gate (Read First)

Infer the deliverable class from the user's request and workspace before applying layout or effect rules:

- **Interactive Application Mode** (*mobile apps for iOS/Android, desktop apps, SaaS workspaces, dashboards, admin consoles, forms, settings, tools*): Apply **Section 1 (Universal Visual Craft)** + `platforms.md` + `ux-principles.md`. Do **NOT** apply Section 2 (Editorial & Landing Web Mode)—do not impose marketing hero entrances, `100svh` section pacing, or bans on native sheets, accordions, dark themes, or platform translucency.
- **Editorial & Landing Web Mode** (*inferred ONLY when the user asks for a landing page, company/marketing site, product launch page, portfolio/studio site, or local business/place site*): Apply **Section 1 (Universal Visual Craft)** + **Section 2 (Editorial & Landing Web Craft)**.

---

## Section 1: Universal Visual Craft (Web, Mobile iOS/Android, Desktop)

1. **Two-Box Maximum Nesting:** Keep structural containment to at most two layers (`card > panel > content`). Never stack bordered card inside patterned panel inside inner white card. When a surface already holds live UI or photography, drop redundant outer chrome or run the visual flush.
2. **Neutral Chrome + Disciplined Accent:** Keep 90–95% of interface chrome neutral so user content, product data, photography, and status cues lead. Reserve the brand accent for primary actions, active selection, and focus rings—always honoring the user's chosen `seedColor` and gates (`D01`–`D04`). Never reject a user-selected brand hue (including violet/purple); when no brand color is supplied and the user authorizes exploration, avoid defaulting to generic AI violet/indigo gradients.
3. **Real Domain Subject Over Generic Filler:** Show real domain UI and plausible domain data (e.g., an actual code diff for a review tool, a real invoice for billing, a real schedule for booking). Never substitute generic vanity dashboards, invented 3-stat KPI strips, or recycled synthetic cast names (`Priya`, `Okafor`, `Acme`, `Fieldnote`).
4. **Official Brand Marks & Honest Asset Slots:** Preserve third-party brand icons/logos in their official shapes and brand colors (never redraw approximate look-alikes or tint real marks inconsistently). When real client photography, product renders, or videos are absent, build clean, explicitly documented stand-in slots (recording what the client must supply) rather than leaving broken boxes or passing off unrelated stock photos as the client's product.
5. **No Redundant Image Captions:** Do not append explanatory or apologetic captions under product visuals, screenshots, or hero photography. Keep photo/asset attributions concise in a single credits/legal line.
6. **One Cohesive System:** Maintain one consistent button hierarchy, radius scale, spacing rhythm, and link treatment per screen—never mix competing card styles or ad-hoc button shapes within the same view.

---

## Section 2: Editorial & Landing Web Craft (Inferred ONLY for Marketing / Landing Sites)

Apply these rules only when building or auditing a landing page, company site, product launch site, or local-place website:

### 2.1 Business-Kind Suitability (`site-kind`)

Let the subject dictate visual restraint before choosing surfaces or effects:

| Business Kind | Visual Lead | Surfaces, Effects & Motion Budget |
| :--- | :--- | :--- |
| **Software / AI / Dev Tools** | Live HTML product UI (`app-frame` + focused domain fragments), real tool icons | Light or dark surfaces allowed; optional 0–2 pulsing SVG diagrams; at most **1 focal effect** (shader/canvas/scene); `<= 4` live WebGL contexts. |
| **Gaming** | Game title + full-bleed key art (or setting photography if art is pending) | No fake SaaS UI fragments; world/gameplay slots lead; at most **1 focal effect**; never let an abstract shader replace the game's world. |
| **Hardware / Tech Device** | Real product photography or client CAD/3D render (3D render only when requested) | Show device in use at real scale + close-up parts; at most **1 focal effect** behind/beside the product, never instead of it. |
| **Physical Product / Brand** | Real photography (or clearly disclosed stand-in photography); 3D render only if asked | Flat neutral/brand grounds; no gratuitous shaders, glass, grain, neon dark heroes, or looping tickers. |
| **Service / Studio / Agency** | People, real work, spaces, real tool icons | Flat grounds + crisp typography; at most 1 static diagram; photo- or type-led moments only. |
| **Local Place (Cafe, Hotel, Shop)** | Real photography leading every key section + practical visit/hours/location block | Flat grounds, high-contrast typography, zero WebGL/shaders/diagrams/loops; honest assumed hours/prices marked clearly if unsupplied. |

### 2.2 Composition, Fold & Anti-Monotony

- **Hero owns the first screen:** State plainly what is offered and for whom, include one concrete fact when supplied, keep the primary CTA visible above the fold across desktop and mobile, and never slice a UI card or key visual awkwardly across the bottom fold edge.
- **One idea per section:** One clear `h2`, clean top alignment, equal left/right content edges, and no neighboring sections repeating the exact same grid/card layout. Merge tiny orphan blocks (short quote, logo strip, 3-item FAQ) into the preceding section instead of leaving sparse half-empty bands.
- **One object never carries the whole page:** Show the hero object/app whole in the hero and at most two other sections; vary the remaining sections across real use contexts, detail close-ups, diagrams, type statements, or proof.
- **Responsive verification viewports:** When verifying a landing/marketing page in a browser, check layout rhythm, fold framing, tap targets (`>= 44px`), and zero horizontal overflow across `1440x900`, `1024x768`, `820x1180`, `768x1024`, `390x844`, and `320px` width.

### 2.3 On-Demand Code Recipes (Build From Scratch — Zero Bundled Bloat)

Do not require heavy pre-packaged template kits. When the user asks for any of these editorial patterns, build them cleanly from scratch in the project's stack using semantic tokens:

- **Hero architectures:** Split text+visual (`grid` stacking text-first on narrow viewports), full-bleed photograph with contrast-verified calm area (or solid text surface), centered product stage, or large typographic statement followed by live work.
- **Live HTML domain UI fragments:** Build minimal semantic HTML/CSS views of the real product (diff viewer, pipeline stages, terminal output, calendar, invoice row) at legible `12–13px` UI scale, clipped cleanly by their parent panel edge with a `1px` inner hairline and a single brand-accent focus highlight.
- **Pulsing SVG workflow diagrams:** Author lightweight semantic `<svg>` hub-and-spoke or parallel-lane diagrams using current theme tokens and subtle CSS `stroke-dashoffset` pulses that halt cleanly under `@media (prefers-reduced-motion: reduce)`.
- **Sticky scroll moments (`photo-chapters`, `word-highlight`, `picture-develops`):** Implement strictly with native `position: sticky` inside a bounded section container plus lightweight scroll-progress observation (zero scroll-jacking libraries; full readable static fallback without JS or under reduced motion).
- **Canvas / WebGL focal grounds (tech/software/gaming only):** Lazy-initialize only inside the single focal frame, enforce `<= 4` simultaneous WebGL contexts page-wide, provide a static CSS/poster fallback when WebGL is unavailable or reduced motion is active, and expose a visible pause control for any continuous motion exceeding `5s` (WCAG SC 2.2.2).
