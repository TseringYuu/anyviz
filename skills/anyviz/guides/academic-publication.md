# Academic Publication Figures

Goal: clipped peer-reviewed journal PDF quality (*Nature*, *Science*, *Cell*, *IEEE*, *Lancet*, *NeurIPS*) — honest, grayscale/CVD-safe, zero web chrome, topology driven by study data & journal (NEVER clone one L-split template).

Specs: [`aesthetics/journal-presets.json`](../aesthetics/journal-presets.json), [`aesthetics/visual-craft.md`](../aesthetics/visual-craft.md), [`aesthetics/themes/academic.json`](../aesthetics/themes/academic.json). Gate: `scripts/publication_gate.py --mode academic`.

## 1. Journal Presets (`aesthetics/journal-presets.json`)

| Preset | Col W (1 / 2) | Type & Tag | Grammar |
|---|---|---|---|
| `nature` | `89` / `183 mm` | Sans · **a, b, c** (`5–7 pt` min) | Open axes (top/right off), airy margins, muted inks, zero chartjunk |
| `science` | `55` / `184 mm` | Sans · **A, B, C** (`6–8 pt` min) | Strong hierarchy & contrast, crisp bold annotations |
| `cell` | `85` / `174 mm` | Sans · **A, B, C** (`6–8 pt` min) | Bio palette (plum/teal/amber/slate), schematic + quant pairing |
| `ieee` | `88.9` / `181.6 mm` | Serif (Times/Georgia) · **(a), (b), (c)** (`8 pt` min) | Light dashed grids, boxed/open axes, black/cobalt/vermilion/emerald |
| `lancet` | `75` / `154 mm` | Sans · **A, B, C** (`7–9 pt` min) | Clinical authority, aligned `Number at risk` blocks, navy + crimson |
| `neurips_icml` | `82.5` / `139.7–171.4 mm` | Serif/sans · **(a), (b), (c)** (`7.5–9 pt`) | Horizontal ablation strips, Pareto, shaded CI bands, compact legends |

## 2. Data-Driven Topology (NEVER Clone One Grid)

Pick from real views & aspect ratios (`aesthetics/chart-proportions.json`):
1. **Top-Hero Wide + Bottom-Split** (`a` full top; `b|c` or `b|c|d` below): wide series/genomic/spectrum/Pareto + 2–3 compact comparisons.
2. **2×2 Quad** (`a|b` over `c|d`): 4 equal-weight conditions/ablations/paired studies (*Science*/*Cell*).
3. **3-Column Strip** (`(a)|(b)|(c)`): *IEEE*/*NeurIPS*/*ICML* parallel scaling/ablation panels, shared Y.
4. **Small-Multiples Matrix**: same metric across 4–12 cohorts/genes/architectures/regions, unified scale.
5. **Asymmetric 2-Col Split** (tall `a` + stacked `b`/`c`, or mirrored): ONLY when 1 tall plot (survival/stacked) pairs with 2 compact plots — DO NOT default.
6. **Single Monumental Figure**: 1 rich plot (volcano, phase diagram, network, regression grid) — NEVER invent filler panels.

## 3. Frameless Canvas & Print Invariants

- **Frameless `#FFFFFF` Plate (Default & MUST):** Full-bleed `#FFFFFF` ready for LaTeX `\includegraphics`/Word. Include ONLY panels (`a, b, c`/`(a), (b), (c)`), concise title/compact legend, stats annotations, scale bars/insets, optional caption (`Fig. 1 | ...`).
- **NEVER fake journal wrapper:** NO gray PDF-viewer backdrop, NO outer shadow/card border, NO fabricated masthead/volume/pages, NO mock 2-col `Abstract`/`Results` prose.
- **Fit & balance:** Balance mass across panels (`aesthetics/visual-craft.md` §4, no lopsided void); fit `1440×900` (`scrollHeight <= 900px`), uniform white margins, zero clipping.
- **Zero web chrome:** NO buttons/toolbars (`Export SVG`, `Print / PDF`, `Show ±1 SD`, filter pills), NO card shadows, NO KPI strips.

## 4. Scientific Encoding, Monochrome Mode & Scale Honesty

1. **Color + First-Class Monochrome/Grayscale Print Mode:**
   - **Muted color:** `academic.json#publication_color` OR journal palette (Okabe-Ito, Viridis/Cividis, Paul Tol, *Cell*, *IEEE*), contrast `>= 3.0:1` on `#FFFFFF`.
   - **Monochrome/Grayscale** (B&W journals, IEEE/APS/ACM/Economics, dissertations): `#111111`, `#444444`, `#777777`, `#B8B8B8`, `#FFFFFF` + SVG `<pattern>` hatch/crosshatch/stipple + solid/dashed/dotted/dash-dot strokes + filled/hollow markers (`● ○ ■ □ ▲ △ ◆`). Frameless `#FFFFFF` ONLY.
2. **Mandatory Dual Encoding:** Multi-series curves MUST pair hue/luminance with line style (`solid`/`dashed`/`dotted`) + marker shape/fill.
3. **Collision-Free Labels:** Direct labels in clear margin lane OR open-space legend — NEVER touch/cross curves, error bars, or CI ribbons.
4. **Honest Axes:** Positive additive counts/rates/bars/dots -> anchor **`0`**; multiplicative ratios (`Hazard Ratio`, `Odds Ratio`, `Relative Risk`, `Fold Change`) -> mark **`1.0`** null line (log preferred when symmetric); signed deviations -> `0`-centered diverging ramp + WCAG cell labels.
5. **Uncertainty & N:** MUST plot supplied CIs (`0.14–0.20` ribbons or error whiskers); align `n` / `No. at risk` via `tabular-nums`.

## 5. Matplotlib / R Export

- Canvas-centered titles (`fig.text(0.5, 0.965, ...)`), NEVER axis-centered; top legend -> plot `>= 24px`.
- NEVER `Circle(..., transform=ax.transAxes)` on non-square axes; use `ax.scatter` or aspect-safe symbols.
- `>= 300 DPI` (`600 DPI` IEEE line art), balanced margins.

## 6. Verification Gate

Verify offline Chrome render & inspect `<qa_dir>/native.png`:

```sh
python3 scripts/publication_gate.py --mode academic --html <path/to/figure.html> --out-dir <qa_dir>
```

Checks: zero runtime/network errors, `#FFFFFF` canvas, single-plate fit, zero SVG text overlaps, zero curve-text collisions, zero buttons/shadows/gradients, grayscale-safe dashed dual encoding, honest positive/ratio axes.
