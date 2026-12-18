# SVG Materials for Analytical Walls

Scope: designed wallboards ONLY (after evidence coverage & composition). Visual infrastructure, NOT quantitative charts. NEVER route paper figures, chart-only answers, or business reports here. Restrained / strict a11y/perf briefs -> 1 quiet material or 0 new assets (record decision; NEVER add decoration).

## Craft study before full build

New wall or visual overhaul -> build 1 small renderable slice after focal trial, BEFORE full build: lead + 1 unlike support module (if present), with real headings, longest lines, high/low numerals, and representative plot/reading group. Precedents: inspect real interface crops (NOT portfolio headlines or external ornament). Resolve 5 choices:

- **Title silhouettes:** Distinct wall/focal/support hierarchy, anchors, rhythm (word-splits, alignment, scale, index marks, frame/plot tie). Shared grammar; NEVER clone eyebrow+title+right-badge headers. Color-strip test: if focal & support swap with no reading change -> redesign structure (NOT add accent). Tech IDs/scope ONLY where needed; original components.
- **Material depth:** Separate substrate, working surfaces, evidence plane. A/B rendered pair (identical data/geometry/type): intended vs reduced/removed. Declare job, protected foreground, fragile opacity/contrast. Approve deeper version ONLY if pixels gain hierarchy, separation, or atmosphere; flat/quiet may win. Invisible or harmful CSS FX FAIL.
- **Typography & numerals:** Name display face/weight & numeral forms; compare beside system stack / offline fallback at identical size & scale. Simplified Chinese (`zh-Hans`/`zh-CN`) MUST have designed wall/focal/module/label hierarchy even with host CJK fallback. Numerals MUST show real craft (subsetting/renaming system sans/mono FAILS). `tabular-nums` without measuring `0–9` rendered advances FAILS (verify via `inspectWallboardTypography` or measured widths). Licensed local faces or deliberate system fallbacks ONLY (NO remote font required). Compare signs, separators, units, `0–9`; keep native alignment & exact-value access; NEVER distort type.
- **Interior breathing room (separate from plot size):** Measure finished title, marks, value groups, focus outlines, lowest rendered row vs frame/ornaments on all sides. Optical balance at wall scale (NOT equal CSS padding); inspect bottom edge in densest state. `inspectWallboardFit` takes `interior: {surface, content, minimum}` (`top/right/bottom/left` CSS px mins from first/last rendered rects, NOT computed padding). Verify outside-rect paint (focus outlines/shadows/borders). Test long label, large/negative value, fallback, focused control. Tight -> change hierarchy, regroup, or move detail to inspection & remeasure; NEVER starve bottom row.
- **Challenge every string:** Keep ONLY if removal impairs ID, interpretation, comparison, action, or required credit. Move repeated full-precision KPIs to keyboard/touch detail. Qualify tricky estimates/denominators beside metric or in help entry (NOT generic scattered disclaimer; surface if alters primary decision). Strip process narration, generic assurances, unneeded attribution, page numbers. NEVER drop scope/provenance affecting interpretation.

Compare crops at like-for-like dims & log pixel delta. Before handoff: reopen same roles in full wall, retest worst interior/type case, audit copy in populated & alternate states. Local copy/padding fix rechecks affected case ONLY (NO second full build). No pixels -> mark unverified, deliver as review draft ONLY.

## 1. Source the visual rule

Extract 1 observable form/material/arrangement/operation from subject -> visual rule (NOT copied shape, borrowed identity, or preset genre). Map fixed (reading rails, frame rhythm, quiet surfaces) vs variable (zone emphasis, edge shape, depth). Test focal + `>= 1` unlike zone + awkward edge/crop. Reject if survives subject-swap. NEVER fabricate indicators, threshold marks, maps, or readings.

## 2. Author and mount the materials

Author SVG & mount in delivered wall (NEVER motif lists, inspiration links, or unused asset dirs):

| Job | Placement & Intent |
|---|---|
| Background / surface | Quiet reading field; texture/tone on edges, margins, or off-label zones. |
| Frame / corner / bezel | Highlight priority or mark independent region; NEVER clone identically on every panel. |
| Divider / channel / seam | Separate scopes/zones or guide eye; MUST NOT resemble axis, warning, flow, status, or data mark unless encoding one. |
| Title layer / anchor | Frame/anchor wall or focal header in clipped slot; NEVER overlap glyphs/readouts. |

Plan: **source observation -> asset file/inline symbol -> perceptual job -> target DOM/region & layer -> size/crop rule -> off-state check**. Shared geometry allowed if each placement earns weight. Static vector = default; animated materials host-UI-driven + reduced-motion fallback & NEVER impersonate refresh/alarm.

- Editable local SVG, finite positive `viewBox`, small asset set; static primitives, local gradients/patterns/clips/fragment refs ONLY. Self-contained; NEVER remote decorative assets/fonts/scripts. Coherent theme tokens or single-source local variants.
- CSS background or non-interactive `aria-hidden` layer BELOW data, axes, hit targets, focus, state labels, explanatory text. SVG NEVER sole scope/state cue. NEVER non-uniformly scale chart/canvas for ornament. Keep pattern/corner scale stable across panorama/segmented/narrow (tile/crop/anchor, NEVER stretch).
- NO required look (neon, gradients, cut corners, grilles), count, palette, or artist ref. Simplify or drop if subject-swap or readability fails.

## 3. Compose modules, titles and type

- **Block vs plot part:** Independent question -> visibly bounded field by default (surface, frame, or both; gutter alone NOT default). Vary boundary weight by importance; common rails; NO cookie-cutter cards. Exception ONLY when readout shares lead workspace grid/axis/topology/selection AND dropping separation improves reading. Shared palette/adjacency != unified workspace. Judge composite, NOT component tree.
- **Titles:** Define purpose (subject/view/scope); primary words + subordinate scope/state ONLY where needed. Distinct wall/focal/module roles, shared grammar. Test long real label at native & segmented sizes for breaks/clipping/attention theft. NEVER copy signatures, force motifs, add fake numbers, or mandate bands/corners/palettes.
- **Numeric & CJK roles first:** Compare real strings at target size (high/low, narrow/wide, signs, decimals, separators, units, %, long mixed CJK). Columnar/updating readouts require equal-advance digits (true tabular or designed mono numeric fallback); align decimals or place fixed units outside measure. Heading/body CJK hierarchy via size, weight, line-height — NEVER forced letter-spacing or sub-budget squeezing.
- **Prove offline type path:** Ship licensed local font/subset + notice OR deliberate tested system fallback; NEVER assume remote/host fonts. Render network-blocked & force fallback once. Inspect actual faces for CJK/digits/units, compare `0–9` advances, check missing glyphs, baseline jumps, width shifts, CJK truncation. CSS stack or `'tnum'` alone != proof.
- **Visible copy:** Drop process narration, unrequested credits, design receipts, benchmark rhetoric, generic disclaimers. Keep windows, units, scope, denominator caveats, required source/state next to evidence; legal/user credits where mandated (or asset notice). NEVER hide limitations or access needs.

## 4. Allocate decorative SVG lanes before placing the art

Each visible edge accent, divider, large motif, or ornament gets a dedicated clipped lane (inset/strip/grid area). Lanes MUST NOT overlap each other or protected areas (titles, chart/axis labels, values, legends, alerts, focus targets, data marks). Multiple primitives may share 1 lane if acting as 1 ornament. Quiet substrate != lane (log exception, verify contrast, NO conspicuous stroke/glint/animation crossing data — background NOT loophole to draw through text). Reserve space or drop ornament when compacted; NEVER shrink essential labels.

Optional DOM helper: `inspectOrnamentLanes` (`scripts/check_svg_geometry.mjs`). Lane wrappers require 2-axis clipping, `pointer-events: none`, `aria-hidden="true"`. Call with real DOM selectors, e.g. `{lanes: ['.ornament-lane'], protected: ['.wall-title', '.chart-content', '.readout', '.control']}` on populated frame (NEVER pass substrates). `pass` proves ONLY rect non-intersection + CSS/ARIA (NOT stroke, shadow, contrast, descendant drawing, or hit behavior). Validate native + alternate on-states; check other states manually/via selectors.

## 5. Review it in the wall, with and without materials

Capture identical snapshot materials-on vs materials-off at target size. Production wallboards keep materials **on by default with NO visible header debug toggle**; expose headless hook (`materialsOffClass: "qa-no-materials"` + opt `window.__setMaterials(bool)`) for `scripts/wallboard_gate.py`.

**Perceptible craft delta:** Token 24–30px corner ticks or ultra-faint grids leaving 99% pixels unchanged FAIL. Unless flat/zero-material explicitly requested, authored materials (SVG framing, domain backdrop, optical focal lighting, elevation/bevel depth, title anchors) MUST deliver clear on-vs-off upgrade (`scripts/wallboard_gate.py` default min pixel-change `>= 1.5%`, zero layout shift) + `>= 4.5:1` foreground readability.

Check native/corner/seam crops, dense/selected, empty/stale, narrow, reduced-motion, painted lane rects, overflow/animation/contrast, blocked-font fixture. Intruding lane -> reserve space, simplify, or suppress (NEVER negative z-index). Weak assets -> redesign for architectural work. Bbox/XML/CSS alone != valid composite; report unverified checks if no browser review.

Specimen: [offline cold-room specimen](../examples/wallboard-svg-materials/index.html) (synthetic data, includes toggle; illustration ONLY, NOT reusable template). Validate static local-vector assets:

```sh
python3 scripts/check_wallboard_svg_materials.py path/to/*.svg
```

Fail-closed profile for decorative assets (NOT general sanitizer or design score); render checks still apply.
