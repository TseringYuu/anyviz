# Monitoring Wallboards

Run [Page Design Loop](page-design-loop.md) before picking layout, renderer, or theme. Scope: shared large-format surfaces (live monitoring or dated analytical walls). NOT for ordinary reports or print figures.

Wallboard lets across-room viewer decide **whether to act and on what** without scroll or hover. Dated analytical wall uses same shared-read discipline WITHOUT implying live status/alarms. Technical character comes from system legibility, NOT borrowed skins.

## Evidence coverage before composition

Coverage = **distinct supported judgments**, NOT chart count or column dump.

1. **Inventory inputs**: record provenance, window/as-of, coverage, grain, dimensions, measures, units, entity keys, missingness. Separate observed vs target/forecast/estimate. Verify additivity/denominators; NEVER merge sources on label match alone.
2. **Probe decision-changing cuts**: test dimensions & meaningful intersections (cohorts, stages). Check if totals mask mix shifts, opposing moves, or small denominators. Guard against double-counting, selection bias, correlation-as-cause. Missing join/denominator/baseline -> record gap; NEVER synthesize evidence.
3. **Record coverage & run deletion test before styling**: per candidate write `question -> fields/grain -> scope/time -> basis/calc -> limit -> disposition`. **Deletion test**: "if module disappears, which supported decision/proof vanishes?" None -> drop or fold; NO filler KPI cards. Keep redundancy ONLY for distinct read need (e.g. alert text + mark).
4. **Real cross-view links**: link via shared scope, comparable baseline, drill-down, or recalculating selection. State what changes vs stays fixed. Different definitions -> label distinctly; NO fake controls for static views.
5. **Exact truth under coincidence & missingness**: identical/near-identical coords -> **NEVER displace, jitter, or round positions**. Keep exact coords + coincidence cue (stacked ring/split glyph/count halo) + independent mouse & keyboard selection per item. Missing != zero; NEVER backfill across incompatible populations.

## Compose before styling

1. **Extract structure**: pick lead judgment + one **source-backed relation** that changes reading. Separate observed fact from metaphor.
2. **Compare conventional reading vs designed departure**: sketch 2 `first-glance -> context -> verify` paths on same evidence. Alternate MUST change how evidence is found (anchor geometry, axis, inquiry path), NOT just skin/colors/order. Pick geometry/marks/texture ONLY after comparison.
3. **Pick strongest safe plan**: subject-swap test -> if swapped labels work equally well, redesign. Counterfactual test -> name one input change, which visible cue changes, and which comparison basis holds. Reject plans needing invented data, inflated severity, or moving-target chase.
4. **One expressive lead as evidence**: assign lead clear measure, scale/order, units, missing handling, and adjacent freshness/window context. Any quantitative-looking cue MUST have real scale. Motion MUST explain what changes and why; ambient effects NEVER mimic alerts/freshness. Preserve identical answer in paused or **reduced-motion frame**.
5. **Aligned support**: link marks by stable ID when useful; keep unfiltered total + selected scope label; keyboard & text equivalents; NO fake controls on static walls.

Optional note: [wallboard-instrument.md](../templates/wallboard-instrument.md). Existing theme tokens = defaults ONLY after composition chosen.

## Direct the whole wall

Evidence decides **what wall earns right to say**; visual direction decides **how glance becomes reading path**. Sketch whole wall at target aspect ratio before coding:

1. **Primary Data-Subject Centerpiece (C-position)**: extract ONE core operational mechanism from raw data (grid -> Duck Curve/bus flow; ER -> triage-to-bed patient flow; GPU cluster -> rack thermal fabric; global aviation/shipping -> planetary corridors). Give C-position `>= 2×` footprint, richest craft, headline readout. **NEVER split wall into 4 equal panels.**
2. **Scale, Visual Gravity, Density, Flow Isolation & Anti-Clone Bans**:
   - Assign each region a distinct job (centerpiece, corroborate, compare, explain, lookup, pause). NO 3-equal-column card walls or stacked full-wall banners.
   - **FORBID decorative ordinals** (`01`, `02`, `03`, `1.`, `2.`, `SEC-01`) on simultaneous wall titles (`decorativeOrdinals` gate). Real ranks/bay codes OK.
   - **FORBID thick colored `border-left` accent stripes** to fake hierarchy; differentiate roles via scale, open vs precision-framed zones, surface elevation, typography, bespoke SVG framing.
   - **Avoid duplicate chart forms** on same wall (`duplicateChartTypes`).
   - **Area-Weighted Visual Gravity (`aesthetics/visual-craft.md` §4)**: thin left labels NEVER balance right-packed solid matrix cells. Enforce `gx ∈ [0.38, 0.62]`, `gy ∈ [0.32, 0.68]`, `L35/R35 >= 13%`, no outer-25% `< 9.5%` opposite `>= 2.5×` mass (`visualGravity` gate). Symmetrically flank heatmaps (`~18–20%` left label + centered cells + `~16–20%` right total/share, or top-labeled 100%-width rows); frame scatter axes to data span `+ 12–15%`; balance donut legends.
   - **Sankey/Flow Corridor Isolation (`svgFlowOcclusion`)**: flow gutters `>= 76–104px`; render link `<g>` BEHIND node cards using flush closed filled ribbons (NEVER thick `stroke-width` paths crossing card edges); value pills `>= 6px` clear of borders.
   - **Zero dead voids (`innerPanelVoid`)**: NO `>= 56px` dead holes inside panels (`fillRatio >= 0.78`, `gap <= 44px`).
3. **Proportion-Driven Topology Menu (NEVER clone one left-3/globe/right-3 stencil)**: load `aesthetics/chart-proportions.json` (Golden Ratio `φ ≈ 1.618`, 45° banking) so no chart stretches into skyscraper or crushes into `32px` slit. Pick topology from data subject:
   - **A · Hero Waveform / Schematic**: dominant wide illuminated waveform/schematic + subordinate attribution views (grids, trading, telemetry).
   - **B · System Architecture / Live Flow (`52–65%` area)**: physical topology, Sankey bottleneck, or floor/rack schematic. **NEVER force 3D Earth onto non-geo data.**
   - **C · Asymmetric Focus + Diagnostic Wing**: one commanding focal instrument + quieter diagnostic wing.
   - **D · Daylight Architectural Command Wall**: light substrate (`#F4F6F9`/`#FFFFFF`), sculpted depth, hairline drafting instruments, deep ink type, ONE signal accent.
   - **E · Geographic Map / Opt-In 3D Globe**: ONLY for genuine global lat/lon corridors or explicit request. Use `templates/3d/globe-3d.md` + `assets/geo/world-land-110m.json`, kinetic pure-light comet flows, mouse `dragOrbit`.
4. **4-Layer Autonomous SVG Craft, Lighting & Color Worlds**: load `guides/wallboard-svg-materials.md`, `aesthetics/visual-craft.md`, `aesthetics/chart-proportions.json`. NEVER settle for plain boxes + 2px corner ticks; place ornaments cleanly outside text via `inspectOrnamentLanes`:
   - **Header crown & datum rail**: chamfered cradle, segmented load rail, or blueprint ruler + crosshairs `+`.
   - **Bespoke framing & specular depth**: chamfered `clip-path`/SVG calipers, glowing micro-notches, top specular catch-lights, authentic operational tags (`BUS-500`, `UTC-16Z`, `ADS-B` — NEVER `01/02/SEC-01`).
   - **Depth backdrop & focal lighting**: azimuthal compass reticles + atmospheric glow (3D globe), oscilloscope graticules (waveforms), architectural drafting bays (daylight).
   - **Instrument micro-detail & kinetic signals**: callout reticles, elbowed HUD leaders, reduced-motion-aware flow chevrons; target materials-on/off delta `>= 4%` with zero layout shift.
   - **Color worlds (`90/8/2` ratio, NOT one house color)**: Carbon & Amber (`#0B0D10`+`#F59E0B`), Pine & Emerald (`#07120E`+`#34D399`), Daylight Ops (`#F4F6F9`+`#111827`+`#1D4ED8`/`#0F766E`), Obsidian & Glacier (`#030811`+`#4BE3FF`), Deep Slate & Terracotta, or brand palette. Prefer single-hue tonal ramps; NO heavy black exterior drop shadows on dark walls.
   - **Zero debug chrome**: enable craft & motion by default; FORBID header/stage debug toggles (`Auto-Rotate`, `Arcs: LIVE`, `Reset View`, `Data Table`, `Materials On/Off`).
5. **Purposeful motion**: encode sourced change, explain transition, or restrained atmosphere only. Data motion reflects real scale/sequence; non-data motion NEVER resembles status pulse/refresh. Static/reduced-motion read keeps exact focal hierarchy.

### Focal composition trial

Use for new walls or lead-reading changes. Commit testable thesis first: "At default view, [reader] decides [question] from [relation], confirms at [evidence]; if [change], [cue] updates while [basis] holds."
1. Prototype 2 competing focal mechanisms on same snapshot (real awkward strings/missing fields, NOT polished filler). Alternate MUST change focal/inquiry mechanism, NOT skin. 1 screenshot per prototype.
2. Mute headings/ornament briefly -> confirm dominant lead vs support; restore -> trace default answer to visible evidence + trigger state change / second fixture. Reject if lead only works after reading title.
3. Re-run on final rendered build before handoff. Unobserved browser/pixels or unresolved failure -> label draft, NEVER verified.

### Create and apply a small material system

Run [craft study](wallboard-svg-materials.md#craft-study-before-full-build), then execute [SVG materials pass](wallboard-svg-materials.md). Translate real subject property into editable inline SVG materials; inspect with materials on and off. Unused file != implementation.

### Design an instrument, not a presentation

Dominant workspace enables real inquiry (compare, trace sequence, inspect selection). Compare lead with 2 unlike support roles (size, title anatomy, frame, density). Cohesion = shared visual rules, NOT identical boxes.
- **NO slide clutter**: omit decorative ordinals, process narration ("how designed"), blanket disclaimers, repeated identical time windows, repeated KPI precision, fake controls. Keep ONLY decision-altering qualifiers (units, denominators, coverage, actual-vs-estimate) beside readout.

## A screenful, not a gallery

Monitoring: top-priority active condition, severity in words, affected asset, source observation time + timezone + freshness in first viewport. Saturated warning color ONLY for real conditions. Distinguish `no active alerts`, `no data yet`, and `stale last-known alerts`. NEVER invent thresholds or reassuring status. Analytical snapshots: question, lead answer, scope first — NEVER fake alarms/live clock.

## Explicit ultrawide or multi-panel walls

Decide at **target pixel canvas**, NEVER scaled preview; do NOT stretch normal dashboard.
1. **Work every width**: tie each zone to distinct coverage judgment; show comparisons in parallel instead of hiding behind tabs; NO repeated KPIs or fabricated series.
2. **Real layout boxes**: allocate by reading priority + max content state; non-overlapping header/content/footer lanes; NEVER overlay footer over content; clear seam safe bands; keyboard-accessible unscaled inspection.
3. **Local plots first**: cross-zone spans must prove separation breaks an essential trace; document seam protection and displaced comparison.
4. **Native-pixel gate**: inspect overview + native full-size crops of every panel, seams, bottom corners, richest state + empty/stale states. Fix allocation before shrinking type.

## Rendered fit is a delivery gate

Wait for `document.fonts.ready` before measuring. Inspect actual pixels at native viewport, overview, crops/seams, longest labels, widest numbers, largest lists.
- **Indivisible numeric tokens**: sign, grouping, decimal, unit/percent stay on ONE unclipped line; align peer numeric fields on same baseline (table/grid columns, NOT fragile inline wrapping).
- **Budget complete rows**: compute usable content height after title/insets/legend/ornament/footer; render ONLY complete rows; if truncated, label subset/total explicitly + expose keyboard-accessible full detail/export. NO silent cutoff or half-clipped last row.
- **Check clipping everywhere**: measure child boxes against `overflow:hidden` ancestors, viewport, footer, seams; inspect pixels for clipped strokes/focus rings.
- **Automated gate**: run `scripts/wallboard_gate.py` (orchestrating `scripts/check_svg_geometry.mjs` probes: `inspectWallboardFit`, `inspectWallboardTypography`, `inspectWallboardHierarchy`, `inspectCoincidentMarks`, `inspectOrnamentLanes`, `inspectSvgGeometry`). Probes never replace opening PNGs.

## One snapshot per observation

Derive metrics & incidents from ONE source timestamp/sequence. Keep observation time, reception time, and display clock distinct. Declare cadence & expiry: no new data -> keep last valid reading + age + disable current-health claims. Older/duplicate packet NEVER refreshes; pause freezes replay clock ONLY. Monthly snapshot != 5-min feed; label local synthetic replay honestly.

## Verify the intended surface

Verify at target resolution (e.g. `1920×1080`) + narrow width. Test `normal -> critical -> gap/stale -> recovery`, duplicates, out-of-order packets, pause, reduced motion, offline zero-CDN operation. Run 4 rendered failure-mode checks:
1. **Counterfactual / mix shift**: mutate value/mix -> verify expected cue changes while denominator holds.
2. **Coincident coordinates**: test identical plotted pairs -> ZERO displacement + independent mouse & keyboard selection per item.
3. **Missingness, zero denominators, extreme strings**: ZERO `NaN`/`Infinity`, wrap breaks, or clipping.
4. **Tight interior / overflow trap**: verify final row clears `overflow:hidden` container & bottom insets with real measured room.

**Whole-wall visual critique**:
| View | Concrete Failure to Fix |
|---|---|
| Overview (labels muted) | Interchangeable module row instead of one dominant focal mass leading support? |
| Native + far/near read | Wasted dead voids, cramped busy zone, clipped corners/seams/footer? |
| Neighboring regions | Unexplained mismatch or copy-paste clones? Inconsistent scale/type/material/color roles? |
| Resting, transition, reduced motion | Atmosphere mistaken for data? Transition inventing intermediate fact? Reduced-motion losing lead? |

**Protect mark geometry**: undistorted shapes (arcs, area circles, square/hex bins, aspect-bound maps) MUST use uniform scaling or true-size redraw. **NEVER stretch chart SVGs with `preserveAspectRatio="none"`** when aspect-sensitive marks exist; verify displayed screen geometry via `scripts/check_svg_geometry.mjs` or pixels.

**Art-direction sign-off**: record dominant operation, linked proof, and how `>= 1` unlike support role differs in frame/title/material. Check final surface contrast (normal/selected/stale backgrounds): small text/timestamps/severity `>= 4.5:1`. Offline reference: [examples/iot-energy/index.html](../examples/iot-energy/index.html) (simulated).
