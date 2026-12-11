# Academic publication figures · 学术出版图表引导

Goal: **indistinguishable from a clipped PDF figure in a peer-reviewed journal (*Nature*, *Science*, *Cell*, *IEEE*, *Lancet*, *NeurIPS*)** — scientifically honest, readable in grayscale and by colorblind readers, free of web-dashboard chrome, and **structurally tailored to the study's actual data and target journal** (NEVER stamp every paper into one identical L-split template!).

Load [`aesthetics/journal-presets.json`](../aesthetics/journal-presets.json), [`aesthetics/visual-craft.md`](../aesthetics/visual-craft.md), and [`aesthetics/themes/academic.json`](../aesthetics/themes/academic.json) as starting infrastructure, then verify standalone HTML/SVG plates with `scripts/publication_gate.py --mode academic`.

---

## 1. Journal physical & stylistic identities (`aesthetics/journal-presets.json`)

Different journals have unmistakable editorial identities — let the target venue or discipline shape typography, panel tags, grid style, and color character:

| Preset key | Column W (1 / 2 col) | Typography & Panel Tag | Characteristic Visual Grammar |
|---|---|---|---|
| `nature` | `89 mm` / `183 mm` | Clean sans · bold **a, b, c** (`5–7 pt` min) | Ultra-minimal open axes (top/right spines off), airy margins, muted scientific inks, zero chartjunk |
| `science` | `55 mm` / `184 mm` | Crisp sans · bold **A, B, C** (`6–8 pt` min) | Confident editorial hierarchy, strong figure-ground contrast, crisp bold annotations |
| `cell` | `85 mm` / `174 mm` | Clean sans · bold **A, B, C** (`6–8 pt` min) | Harmonious organic bio palettes (plum/teal/amber/slate), clear schematic + quantitative pairing |
| `ieee` | `88.9 mm` / `181.6 mm` | Serif (Times/Georgia) · **(a), (b), (c)** (`8 pt` min) | Precision engineering grids (light dashed gridlines), crisp boxed or open technical axes, high-contrast black/cobalt/vermilion/emerald, dense quantitative clarity |
| `lancet` | `75 mm` / `154 mm` | Sans · **A, B, C** (`7–9 pt` min) | Clinical authority, generous aligned `Number at risk` / tabular event blocks, deep clinical navy + brick crimson |
| `neurips_icml` | `82.5 mm` / `139.7–171.4 mm` | Serif or clean sans · **(a), (b), (c)** (`7.5–9 pt`) | Clean multi-column horizontal ablation strips, Pareto frontiers, shaded multi-seed CI bands, compact boxed or direct legends |

---

## 2. Let the data choose the plate topology (NEVER clone one grid!)

Pick the multi-panel layout directly from how many analytical views the dataset genuinely contains and what aspect ratio each plot needs (`aesthetics/chart-proportions.json`):

1. **Top-Hero Wide + Bottom-Split (`a` spanning full top width, `b | c` or `b | c | d` below)**: ideal when a primary wide time series, genomic track, long spectrum, or Pareto frontier needs wide horizontal resolution, with 2–3 compact comparisons underneath.
2. **2×2 Balanced Quad Grid (`a | b` over `c | d`)**: ideal for 4 equal-weight experimental conditions, ablation curves, or paired distribution/correlation studies (*Science* / *Cell* classic).
3. **Horizontal 3-Column Strip (`(a) | (b) | (c)`)**: classic *IEEE* / *NeurIPS* / *ICML* double-column plate for comparing 3 parallel scaling, ablation, or model-behavior panels side-by-side on shared Y-scales.
4. **Small-Multiples Facet Matrix**: ideal when comparing the exact same metric across 4–12 cohorts, genes, architectures, or regions with a unified scale and shared axes.
5. **Asymmetric 2-Column Split (tall left `a` + stacked right `b`/`c`, OR left stacked + tall right)**: use ONLY when 1 tall vertical plot (e.g., deep survival curve or stacked multi-series) genuinely pairs with 2 compact secondary plots — do NOT default to this when another topology fits better!
6. **Single Monumental Figure**: when the dataset supports one rich, self-sufficient scientific visual (e.g., volcano plot, detailed phase diagram, multi-layer phylogenetic/network plot, or complex regression grid), deliver ONE extraordinary figure rather than inventing filler panels.

---

## 3. Frameless submission-ready figure canvas & print invariants

- **Pure Frameless `#FFFFFF` Figure Plate (Default & Required)**:
  - Deliver **only the pure, frameless publication figure** on a full-bleed solid white `#FFFFFF` background — ready to embed directly into LaTeX (`\includegraphics`), Word, or a peer-reviewed manuscript!
  - Include ONLY the genuine figure components: figure panels (`a, b, c` / `(a), (b), (c)`), concise figure title or compact legend, direct statistical annotations, scale bars/insets, and a crisp figure caption (`Fig. 1 | ...`) when helpful.
  - **DO NOT generate a fake surrounding journal paper wrapper**: NO gray PDF-viewer desk backdrop, NO outer paper drop shadow or card border, NO fabricated journal masthead / volume / page numbers, and NO mock two-column `Abstract` / `Results` manuscript body paragraphs around the figure! (For external showcases or comparisons, mount the frameless rendered figure externally inside a pre-built uniform paper frame template rather than asking the generator to invent prose.)
  - **Optical Balance & Tight Single-Plate Fit**: balance visual mass evenly across panels (`aesthetics/visual-craft.md` §4) so no sub-panel leaves a lopsided empty corner, and fit cleanly inside `1440×900` (`scrollHeight <= 900px`) with generous uniform white margins and zero clipped edges.
- **Zero web-app chrome**: NO HTML utility buttons or toolbars (`Export SVG`, `Print / PDF`, `Show ±1 SD`, filter pills), NO drop-shadow card containers, and NO business-dashboard KPI strips embedded inside the academic figure.

---

## 4. Scientific encoding, monochrome print mode & scale honesty

1. **Color freedom + First-Class Monochrome / Grayscale Print Mode**:
   - **Muted color publication mode**: use `academic.json#publication_color` OR a custom journal-appropriate palette (Okabe-Ito, Viridis/Cividis, Paul Tol, *Cell* bio-tones, *IEEE* cobalt/orange) with `>= 3.0:1` mark contrast on `#FFFFFF`.
   - **Print-First Monochrome / Grayscale mode** *(essential for black-and-white print journals, IEEE/APS/ACM/Economics papers, dissertations, and print-ready PDF manuscripts)*: use pure black (`#111111`), dark charcoal (`#444444`), mid-gray (`#777777`), light gray (`#B8B8B8`), and pure white (`#FFFFFF`) — paired with **distinct SVG `<pattern>` hatch/crosshatch/stipple fills**, **solid / dashed / dotted / dash-dot strokes**, and **filled vs hollow geometric markers (`●`, `○`, `■`, `□`, `▲`, `△`, `◆`)** so every series, bar group, and confidence envelope is razor-sharp on a laser printer with ZERO color!
   - Keep the output strictly **frameless** (pure `#FFFFFF` canvas, clean figure panels + compact legend/caption only, zero outer paper border or mock article paragraphs) so the plate drops straight into LaTeX/Word or an external showcase paper frame.
2. **Mandatory non-color dual encoding on multi-series curves**: combine luminance/hue with distinct line styles (`solid` vs `dashed` vs `dotted`) and marker shapes/fills so black-and-white print and colorblind readers never confuse series.
3. **Collision-free direct labels or clean legends**: place direct series labels in a clear margin lane OR use an uncluttered open-space legend — NEVER let any label touch or cross a plotted curve, error bar, or CI ribbon!
4. **Statistically honest axis anchors**:
   - Positive additive counts, rates, incidences, bar/dot lengths anchor at **`0`**;
   - Multiplicative ratios (`Hazard Ratio`, `Odds Ratio`, `Relative Risk`, `Fold Change`) prominently mark the **`1.0`** null-effect line (log scale preferred when symmetric);
   - Signed deviations/anomalies use a zero-centered diverging ramp (`0` neutral center) with WCAG-legible cell labels.
5. **Show uncertainty & sample sizes**: always plot supplied confidence intervals (translucent `0.14–0.20` ribbons or crisp error whiskers) and align `n` / `No. at risk` cleanly with `tabular-nums`.

---

## 5. Matplotlib / R static export checklist

- Canvas-centered titles (`fig.text(0.5, 0.965, ...)`), never axis-centered; `>= 24px` clearance between any top legend and plot area.
- Never draw circles with `Circle(..., transform=ax.transAxes)` on non-square axes; use `ax.scatter` or aspect-safe symbols.
- Export at `>= 300 DPI` (`600 DPI` for IEEE line art) with balanced margins.

---

## 6. Verification gate

Run offline Chrome checks on standalone HTML/SVG plates and visually inspect `<qa_dir>/native.png`:

```sh
python3 scripts/publication_gate.py --mode academic --html <path/to/figure.html> --out-dir <qa_dir>
```

Checks objective publication invariants only: zero runtime/network errors, pure `#FFFFFF` canvas, single-plate fit, zero SVG text overlaps, zero curve-text collisions, zero buttons/shadows/gradients, grayscale-safe dashed dual encoding on multi-series curves, and honest positive/ratio axes.
