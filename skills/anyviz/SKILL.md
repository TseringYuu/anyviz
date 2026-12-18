---
name: anyviz
description: >-
  Decide if visualization needed, then build verified direct answer, table, single chart,
  publication figure, operating report, monitoring wallboard, or 3D digital twin.
---

# anyviz

4 core laws:
1. **Data-first, honest form**: pick minimal truthful form (direct answer, table, chart, or 3D twin). NEVER chart for show; NEVER truncate baselines or invent metrics.
2. **Aesthetics = composable craft, NOT one house mold**: palettes, lighting, proportions, typography, CVD/grayscale gates, offline geo assets = mixable building blocks per domain.
3. **Domain guidance for non-specialists**: concrete pitfall checks + diverse layout/style menus for wallboards, reports, papers, twins.
4. **Anti-isomorphism (zero `anyviz` house look)**: different domains/data/audiences MUST produce distinct visual identities and layouts, NEVER reskinned clones.

Load ONLY files needed for chosen path.

## Workflow

### 0. Pick Deliverable First (Before Charting)

Infer from context: **who decides what? One-off read, reconciliation, monitoring, or spatial ops?** Verify time grain, dimensions, units, aggregation, gaps. NEVER ask user to pick chart type. Pick smallest deliverable that finishes job:

| Need | Deliverable & Next Step |
|---|---|
| Single total, top item, one-sentence fact | **Direct answer & stop**: number, scope, unit; report ties honestly. NO chart, theme, code, or design note. |
| Exact lookup, copy, reconcile, many labels | **Table**: explicit row grain, columns, units, subtotals, missing marks. NO decorative chart. |
| Trend, distribution, gap better read visually | **Single chart**: run steps 1–5; include direct labels + data/table fallback. |
| Paper / print citable figure | **Publication figure**: read `guides/academic-publication.md`, `aesthetics/journal-presets.json`, `aesthetics/visual-craft.md`, `aesthetics/themes/academic.json`. Match journal + data shape; gate via `scripts/publication_gate.py --mode academic` + pixel review. |
| Leader explains change, slices period, reconciles, exports | **Operating report**: read `guides/operating-report.md`, `aesthetics/visual-craft.md`, `aesthetics/themes/analytics.json`. Pick layout/palette from domain menu; reconcile all sums; gate via `scripts/publication_gate.py --mode report` + pixel review. |
| Operator spots anomalies at distance or reads multi-view shared wall | **Monitoring wallboard**: read `guides/monitoring-wallboard.md`. Audit system evidence before layout; pick focal centerpiece, topology, palette from data; gate via `scripts/wallboard_gate.py` + pixel review. |
| Decision needs 3D position, cutaway structure, kinematics, volumetric flow/what-if | **Digital twin (3D capability advisory: requires strong 3D modeling/coding model)**: read `guides/digital-twin.md`, `aesthetics/digital-twin.json`, scale template `templates/twin/*.md`, stack adapter `adapters/twin/*.md` (Three.js/R3F/CesiumJS/Babylon.js or UE5/Unity/Blender). Web: gate via `scripts/twin_gate.py`. Weak 3D model -> mount external GLB/BIM asset or downgrade to 2.5D isometric SVG twin. |

Combine only for complex requests; NEVER inflate single total into full page. Ask ONLY missing info that changes conclusion. Missing detail -> NO fake filter; missing event time -> NO live claim; missing denominator -> NEVER add percentages. See `guides/delivery-examples.md`.

### 0.5 Full Page: Compose -> Render -> Critique (NO Fixed Templates)

For full page, interactive data app, report, or wallboard: **read & run [Page Design Loop](guides/page-design-loop.md)**. Compare 2 distinct reading paths on same data; state why one wins & what gets cut. Let hero encode data essence before picking palette/materials. **Subject-swap test**: swap topic labels only -> if layout/skin still works unchanged, rebuild from data structure. Render at target viewport + narrow width; inspect real pixels and fix objective defects.

Skip loop for direct answers, plain tables, single charts, standalone print plates.

**Monitoring Wallboard Rules (Data-Subject Centerpiece + Bespoke Craft + Anti-Clone):**
1. **Data-subject C-position anchor (step 1)**: run [evidence coverage](guides/monitoring-wallboard.md#evidence-coverage-before-composition) + **deletion test**; compare conventional reading vs domain-structured centerpiece on same system evidence. Extract ONE primary data subject into visual C-position (grid -> Duck Curve/bus flow; ER -> patient triage-to-bed flow; cluster -> rack thermal fabric; global aviation/shipping -> planetary corridors). Give C-position largest footprint (`>= 2×` support), richest craft, headline readout. NEVER split wall into 4 equal panels or uniform 3-column card walls.
2. **Autonomous architectural SVG craft, lighting & color freedom** (`guides/monitoring-wallboard.md`, `guides/wallboard-svg-materials.md`, `aesthetics/chart-proportions.json`, `aesthetics/visual-craft.md`):
   - **NO flat CSS boxes**: build visible domain-native inline SVG craft (NOT timid 2px ticks): sculpted chamfered/dual-rail header crown, precision corner calipers + specular micro-bevels, directional focal spotlight/compass reticles/depth washes, blueprint grids/datum rulers, HUD leader reticles. Run [craft study](guides/wallboard-svg-materials.md#craft-study-before-full-build); mount real [SVG materials](guides/wallboard-svg-materials.md) targeting perceptible materials-on/off delta (`>= 4%`).
   - **Free topology & palette**: pick topology from data subject (wide waveform, system flow/topology, asymmetric dual-core, daylight high-contrast wall, or opt-in 3D globe `templates/3d/globe-3d.md` + `assets/geo/world-land-110m.json` ONLY for real global lat/lon corridors). `90/8/2` = restraint ratio, NOT one fixed hue.
   - **FORBID thick colored `border-left` accent stripes** to fake hierarchy; differentiate roles via scale, open vs precision-framed zones, surface elevation, typography, bespoke SVG craft.
3. **Visual gravity, zero ordinals, flow isolation, chart variety, pixel gate**:
   - **FORBID decorative sequence ordinals** (`01/02/03`, `1./2.`, `SEC-01`) on simultaneous wall titles (`decorativeOrdinals` gate).
   - **Area-weighted Visual Gravity (`aesthetics/visual-craft.md` §4)**: thin text NEVER balances dense solid cells. Symmetrically flank heatmaps/matrices (compact left label + centered cells + right total/share column, or top-labeled full-width rows); frame scatter axes tightly; add visual counterweight to donut legends. Gate (`visualGravity`): `gx ∈ [0.38, 0.62]`, no outer-25% starvation `>= 2.5×`.
   - **Sankey/flow isolation (`svgFlowOcclusion`)**: flow gutters `>= 76px`; draw link `<g>` BEHIND node cards using flush closed filled ribbons (NEVER thick strokes overlapping cards); place value pills fully inside clear corridor.
   - **Chart-form variety (`duplicateChartTypes`)**: avoid repeating identical chart forms on same wall.
   - **Zero inner-panel dead voids (`innerPanelVoid`)**: NO `>= 56px` empty dead zone inside panels; inline table micro-bars share strict zero baseline (`leftSpread <= 2px`).
   - Let natural chart proportions drive grid; NEVER jitter coincident marks; enforce `tabular-nums`; offline zero-CDN CSP; gate via `scripts/wallboard_gate.py` (including empty/zero-denom/narrow/reduced-motion counterexamples) + open PNGs.

**Operating Report Rules (Diverse Editorial Paradigms + Strict Reconciliation):**
- Read `guides/operating-report.md`, `aesthetics/visual-craft.md`, `aesthetics/themes/analytics.json`. Pick layout per domain (Swiss cold-white brief, 2-column editorial, 65/35 asymmetric diagnostic, 1-page variance ledger) and substrate (`#FFFFFF`, `#FAF8F4`, `#F6F7F9`, restrained header). NEVER clone one report mold.
- Complementary chart forms per page; inline table micro-bars use fixed-width track + right-aligned tabular readout (`leftSpread <= 2px`, gated by `publication_gate.py`).
- Hard floor: full arithmetic reconciliation, zero baseline on bar/waterfall, NO decorative gradients/card-wall shadows/web buttons, compact 1-page zero overflow, zero text overlap. Gate: `scripts/publication_gate.py --mode report` + inspect `native.png`.

**Academic Publication Rules (Frameless Pure-White Plate + Color/Mono Modes):**
- Read `guides/academic-publication.md`, `aesthetics/journal-presets.json`, `aesthetics/visual-craft.md`, `aesthetics/themes/academic.json`. Differentiate typography & subpanel style per journal (*Nature*, *Science*, *Cell*, *IEEE*, *Lancet*, *NeurIPS*). Support both muted color scientific plates and print-ready monochrome grayscale (black/charcoal/mid/light gray + solid/dashed/dotted lines + hatch/stipple fills + open/closed markers).
- **Frameless Submission-Ready Plate**: output pure white `#FFFFFF` frameless multi-panel plate ready for LaTeX/Word (title/panels/legend/stats/caption ONLY; FORBID grey PDF desktop backdrop, fake abstract/2-col body filler, paper drop shadows, web buttons, KPI cards). External pre-built journal frame allowed ONLY outside artifact for showcase display.
- Hard floor: pure `#FFFFFF`, zero web chrome/KPI cards, zero overlaps/line collisions, balanced panel gravity, honest anchors (`0` rates, `1.0` ratios), B&W-distinct curve dual-encoding. Gate: `scripts/publication_gate.py --mode academic` + inspect `native.png`.

**Digital Twin Rules (Diegetic Data-First + Zero Interpenetration + Connected Physics):**
- **Model advisory**: inform user strong 3D modeling/lighting/graphics capability required; if weak -> mount external GLB/BIM model or downgrade to 2.5D isometric SVG twin.
- **Diegetic Data-First**: read `guides/digital-twin.md` + `aesthetics/digital-twin.json`. NEVER dump metrics into wide 2D sidebars or build data-silent 3D walkthroughs. Weave quantitative telemetry softly onto physical surfaces (`>= 3` diegetic channels: floor progress arcs/full-span bay bars `>= 65%` host width, volumetric glass fill curtains, pipeline micro-flow ribbons, matte clay + Gaussian thermal contours). Hero facility occupies `60%–82%` frame; surroundings stay restrained.
- **Hard 3D physics & optics gates**: parametric shared dimensions; `checkCollisions()` enforces `0` collisions / `0` floating / `0` out-of-ground; `checkTopology()` enforces `disconnectedCount === 0` (`gap <= 0.15m`) on continuous flow networks; silhouettes recognizable without labels; sculpted lighting (`environmentIntensity <= 0.35`, `keyToFillRatio >= 2.4`); single-anchor non-duplication (`duplicateDiegeticBindings === 0`); 5 view modes, bidirectional pick, clamped orbit (`polarAngle ∈ [0.08, 1.53] rad`), `SIMULATED SCENARIO` & `STALE` honesty, 5-point visual/physical self-audit. Web gate: `scripts/twin_gate.py`.

### 1. Analyze (Chart/Twin Paths Only)

- Data: variable count, types (quantitative/categorical/temporal/geo/hierarchy), size, distribution, missingness, outliers.
- Intent: compare, distribute, relate, compose, trend, geo, hierarchy, flow, spatial ops.

### 2. Chart Type & Theme

1. Read `guides/chart-selection.md`; use composite/small multiples when single chart insufficient.
2. Read matching template (`templates/charts/`, `maps/`, `graphs/`, `3d/`, `twin/`). New/edited templates follow `templates/TEMPLATE-SPEC.md`.
3. Pick theme by context:

| Context | Theme |
|---|---|
| Operating report, deck, executive brief | `analytics` |
| Monitoring wallboard (after composition chosen) | `dashboard` for status semantics & legibility; task dictates visual language, NOT theme |
| Paper, journal, thesis, print | `academic` |
| Web app, interactive product, social, general | `modern` |

Ask ONLY if ambiguous context changes deliverable; resolve pure style choices from reader + data. Theme = shared baseline, NOT rigid layout.

### 3. Aesthetics

- Read authoritative specs: `aesthetics/default.json`, `aesthetics/visual-craft.md` (lighting, opacity, shadow, gradient, data aesthetics, CVD/grayscale math, restraint), `aesthetics/chart-proportions.json` (golden ratio + 90/8/2 budget), chosen `aesthetics/themes/*.json`.
- Read as needed: `aesthetics/color.md`, `aesthetics/typography.md`, `aesthetics/layout.md`, `guides/color-guide.md`, `guides/customization-guide.md`.
- Precedence: user explicit value > theme > default. Propagate overrides across all charts in deliverable.
- Standalone figure: canvas-centered title, legend clearance, export check. Full page: title follows reading order; NEVER mistake unlabelled giant numbers, centered headers, uniform card walls, or fixed skins for craft.

### 4. Stack Selection

| Environment / Need | Stack | Adapter |
|---|---|---|
| Web w/ ECharts or fast turnkey | ECharts | `adapters/web/echarts.md` |
| Web w/ Mapbox / interactive geo | Mapbox | `adapters/web/mapbox.md` |
| Web w/ Three.js / 3D charts | Three.js | `adapters/web/three.md` |
| Digital twin (Web 3D) | Three.js / R3F / CesiumJS / Babylon.js | `adapters/twin/three-r3f.md`, `cesium.md`, `babylon.md` |
| Digital twin (native / XR / offline) | UE5 / Unity / Blender | `adapters/twin/unreal.md`, `unity.md`, `blender.md` |
| Web no deps / bespoke | D3.js | `adapters/web/d3.md` |
| Python interactive / Jupyter | Plotly | `adapters/python/plotly.md` |
| Python paper / print | Matplotlib | `adapters/python/matplotlib.md` |
| R / statistics | ggplot2 | `adapters/r/ggplot2.md` |

Geo -> Mapbox (Web) or Plotly Mapbox (Python). 3D -> Three.js or Plotly 3D. Check project deps first; NEVER import unrequested libs.

**HTML Wallboard Hard Constraints:**
- Root container MUST be visible with explicit non-zero `width` & `height`/`min-height` before `init` (`flex: 1` alone invalid).
- Maps use local registered assets or verified fallback; NEVER depend solely on remote scripts.
- Dense labels: `hideOverlap`, truncate, thin, or reflow.
- Cards optional; if used, unify spacing/borders/interaction across peer parts.

### 5. Verification

Full pages MUST pass rendered pixel critique; if runtime unavailable, declare unverified items explicitly—NEVER fake visual inspection via DOM/static checks.
- Multi-chart: read `guides/consistency-rules.md` (fonts, entity colors, spacing, strokes, formats, labels, semantics, interaction); legend `>= 4` items -> `2×N` grid (`guides/legend-layout.md`).
- Print/paper: read `guides/academic-publication.md` (captions, sources, legend clearance, timeline nodes, export centering).
- ALL outputs: read `guides/accessibility.md` — text contrast `>= 4.5:1`, large text/data marks `>= 3:1`; dual-encode key states (red/green + `▲▼`/`+−`, or blue/orange); provide alt text + table/CSV for complex charts; keyboard nav, visible focus, `>= 44px` touch targets, non-hover access, `prefers-reduced-motion`.
- Optional config check: `scripts/theme_validator.py`.

## Output Contract

- Direct answer / table: NO theme/code; stop once done. Include scope, units, decision-affecting limits.
- Single chart / figure: deliverable + brief rationale; include reproducible code/transforms/export when needed. NEVER claim unverified render/print passed.
- Operating report: working report + same-grain detail export + reconciliation evidence. Wallboard: summarize kept judgments, deferred/unverified angles, actual viewed native/overview/reduced-motion states (live/replay -> last valid time + gap/recovery check; static -> window & limits).
- Multi-view: list verified shared scope, interaction bounds, exceptions. Label synthetic/sample data clearly inside output.

## Resources

- Page loop & receipt: `guides/page-design-loop.md`, `templates/page-design-receipt.json`
- Selection & craft: `guides/chart-selection.md`, `aesthetics/visual-craft.{md,json}`, `aesthetics/chart-proportions.json`, `aesthetics/digital-twin.json`, `aesthetics/default.json`, `aesthetics/journal-presets.json`, `aesthetics/themes/*.json`, `aesthetics/*.md`
- Domain guides: `guides/digital-twin.md`, `guides/monitoring-wallboard.md`, `guides/wallboard-svg-materials.md`, `guides/operating-report.md`, `guides/academic-publication.md`, `guides/color-guide.md`, `guides/customization-guide.md`, `guides/consistency-rules.md`, `guides/legend-layout.md`, `guides/accessibility.md`, `guides/delivery-examples.md`
- 38 templates: `templates/charts/` (20), `maps/` (3), `graphs/` (8), `3d/` (3), `twin/` (4)
- 13 adapters: `adapters/web/` (4), `adapters/twin/` (6), `adapters/python/` (2), `adapters/r/` (1)
