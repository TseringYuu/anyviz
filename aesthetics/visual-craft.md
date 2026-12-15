# Visual Craft Primitives (`anyviz` Infrastructure)

Composable aesthetic infrastructure + guardrails ([`visual-craft.json`](visual-craft.json)) across all **8 aesthetic dimensions** (`lighting`, `opacity`, `shadows`, `gradients`, `proportions`, `data_aesthetics`, `colorblind_and_grayscale`, `restraint`) — prevents objective defects without forcing one template.

## 1. Lighting (`lighting`)

Keep lighting coherent within one work; NEVER mix conflicting light grammars:

| World | Use | Model | Hierarchy | Avoid |
|---|---|---|---|---|
| **Print Diffuse** | Journals, Swiss sheets, magazine reports | Uniform diffuse, ZERO shadow/glow | `#FFFFFF`/`#FAF8F4`/`#F4F5F7` + type + `0.5–1px` rules | Shadow cards, gradient banners, glow |
| **Daylight Modern UI** | Bright ops, products, dashboards | Soft diffuse / light top key | Crisp ground + hairlines + 1 accent; lift overlays ONLY | Heavy shadow card walls |
| **Industrial Precision Dark** | GPU clusters, fabs, power, trading | Low-glare matte dark + crisp scales | `#0B0D10`/`#07120E` + ticks + 1 accent (amber/emerald/white) | Rainbow neon borders, harsh white glare |
| **Dark Optical Single-Light** | 3D geo networks, aero/maritime/air | Single directional key + glass depth | Deep void + glass hairlines + `lighter` glow | Milky fog, static wires, black outer shadows |

## 2. Opacity, Shadows & Gradients (`opacity`, `shadows`, `gradients`)

- **Opacity ladder:** Aux grids/ticks `0.06–0.14`; Structural hairlines `0.10–0.18`; CI/area fills `0.12–0.22`; Receded context `0.18–0.32`; Sankey/dense scatter `0.45–0.75`. Stack `<= 2` translucent fills; composited text `>= 4.5:1`.
- **Shadows:** Print/briefs `box-shadow: none`; dark wallboards FORBID black outer shadows (use luminance wells + `inset 0 1px 0` top rim); interactive web soft shadows on transient Tooltip/Modal ONLY.
- **Gradients allowed (functional/optical ONLY):** single-hue area fade, monotonic sequential/diverging legends, 3D sphere/Fresnel lighting, pure-light comet tail decay.
- **Gradients forbidden:** purple-blue/pink-purple KPI card fills, cheap light-report top banners, multi-hue decorative bars, Rainbow/Jet ramps.

## 3. Proportions, Data Honesty, CVD & Restraint (`proportions`, `data_aesthetics`, `colorblind_and_grayscale`, `restraint`)

1. **Proportions (`proportions`, [`chart-proportions.json`](chart-proportions.json)):** Natural chart ratios drive grid; NEVER squish time-series into `1:1` towers or `32px` slits, nor leave dead voids below donuts.
2. **Data Honesty (`data_aesthetics`):** Bars/columns/waterfalls/positive lengths MUST anchor **`0`** (NEVER truncate); ratio axes (`Hazard Ratio`/`Odds Ratio`) MUST mark **`1.0`**; non-zero narrow lines MUST state start (e.g. `axis begins at 35%`); NEVER jitter coincident points; distinguish `0`, missing (`—`), zero-denom (`not available`); page totals reconcile identically; `tabular-nums`; direct-label `<= 4` series; AVOID dual-Y & pseudo-3D.
3. **CVD & Grayscale (`colorblind_and_grayscale`, [`scripts/check_aesthetics_math.py`](../scripts/check_aesthetics_math.py)):** Built-in 5 palettes pass WCAG (primary `>= 7.0:1`, secondary `>= 4.5:1`, marks `>= 3.0:1`), grayscale `ΔL* >= 6.5`, Viénot CVD (Deuteranopia `>= 42`, Protanopia `>= 42`, Tritanopia `>= 35`), monotonic sequential luminance. Custom palettes encouraged -> ensure contrast, monotonic ramps, B&W/CVD dual encoding (`solid`/`dashed`, filled/hollow, shapes, `▲/▼`).
4. **Restraint (`restraint`):** **90 / 8 / 2** ratio (90% neutral ground/structure, 8% domain-chosen signal, 2% true alert/highlight — ratio rule, NEVER fixed hue). Font families `<= 2`/screen (excl. mono numerals), weights `<= 3`; zero debug buttons or redundant legend boxes.

## 4. Visual Gravity, Micro-Bar Alignment & Flow Layering

Visual weight follows **filled graphic area mass**, NOT thin text peak luminance or DOM box width.

### Optical Centroids (`scripts/wallboard_gate.py` Area-Weighted `visualGravity`)
- **Per-module:** Area-weighted mass `clamp((contrast - 0.06) / 0.14, 0, 1)` -> **`gx ∈ [0.38, 0.62]`**, **`gy ∈ [0.32, 0.68]`**, outer 35% left/right `>= 13%`; outermost quarters **`L25` vs `R25`** MUST NEVER starve one side (`< 9.5%`) while opposite `>= 2.5×`.
- **Full-screen:** Horizontal **`[0.38, 0.62]`**, vertical **`[0.35, 0.65]`** (symmetric center+wings OR `62%` hero + `38%` dense counterweight).

### Five Gravity Traps & Fixes
1. **Matrix/heatmap right-heavy** (`[24% labels] + [76% blocks]` -> `62%` center, `L25 < 9%`, `R25 > 26%`): **Fix A (best):** add right `SUM`/`SHARE` col (`~16–20%`) + subtle left row-header frame/micro-swatch -> blocks center at `[20%..80%]` (`50%`). **Fix B:** row label+total in top brow bar, blocks `0%..100%`. Use muted luminance fills.
2. **Scatter/bubble crushed at top-right by `(0,0)`:** Crop X/Y to true data span + `12–15%` margin (explicitly label start, e.g. `Axis: 74–100%`) + mean/median crosshairs.
3. **Asymmetric card (ring left + faint text right):** Add right micro-bars, bold tabular values, centered dividers — OR center ring above 2-col compact legend.
4. **Left-heavy ranked bars:** Center track across `52–60%` width; status badges left, fixed-width aligned 2-col values right.
5. **Monotonic rising vertical bars:** Add faint `100%` backing track + threshold ruler, OR horizontal bullet matrix tracks.

### Micro-Bar Zero-Baseline & Flow Corridor Paint-Order Laws
- **Inline Table Bar Zero-Baseline:** Columns with inline micro-bars + values (`PORT. WT`, `RETURN CONTRIB.`) MUST NEVER pair auto-sized bars with variable-width digits (`+112 bps` vs `+84 bps`) inside `flex-end`. MUST use fixed-width 2-slot grid (e.g. `grid-template-columns: 64px 62px`): fixed bar track (`left` aligned `<= 2px`) + fixed right-aligned `tabular-nums` slot (checked by `publication_gate.py` & `wallboard_gate.py`).
- **Flow Corridor & Paint-Order (Sankey/Flow):** Corridor width `>= 76–104px`. `<g class="flow-links">` MUST paint BEFORE `<g class="flow-nodes">` (underneath). Prefer closed filled Bézier ribbons flush to node vertical edges over thick `stroke-width`. Flow value badges strictly inside blank corridor (`>= 6px` from card & stage borders; NEVER straddle borders).
