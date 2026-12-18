# Layout Rules

Data first; subordinate axes/grids/chrome; align title, legend, plot, and export bounds to full canvas.

**Scope:** Baselines below govern standalone charts, comparable small charts, and exports — NOT full-page UI templates. Full pages follow [page-design-loop.md](../guides/page-design-loop.md); omit unneeded cards; embedded academic figures still follow publication rules.

## Baseline

- **Data-ink & hierarchy:** NO background color blocks; lightest/thinnest grid; drop useless borders. Order: data > axes/ticks > titles/labels > grid/ref lines.
- **Aspect ratio (`chart-proportions.json`, `φ = 1.618`):** time-series `1.45–3.2` (ideal `2.0`), heatmap/polar+legend `~1.618`, flow `~1.85`, 3D globe `0.85–1.45`; FORBID distorted equal squares.
- **Budget & margins:** plot `65–75%`, title/labels `15–20%`, legend `5–10%`. Standard margin `48/36/56/56px` (T/R/B/L); compact `32/24/40/48px`; multi-chart gap `28px`.
- **Canvas centering (hard):** `title.anchor = canvas`, `x = 50%`; full-canvas horizontal legend center; pad asymmetric tight crops; Word/PDF/paper prioritizes optical center over minimal bbox.

## NL Mapping

Generous whitespace -> margin `×1.3`, gap `×1.2`; Compact -> margin `×0.75`, gap `×0.8`; Widescreen/square -> aspect `2.0`/`1.0`; Mobile -> mobile scales; Center -> `title.anchor = canvas` + verify export center; Legend space -> legend->plot `>= 20px` + raise top margin if needed.

## Grid, Multi-Chart & Responsive

- Columns: `<= 640px` -> `1`; `641–1024px` -> `2`; `> 1024px` -> `3–4` (NEVER `> 4`).
- `align-items: start`; match card padding/margin/height/title baseline. Shared Y-axis: aligned domains, outer labels ONLY, equal plot width. Shared legend `<= 4` related charts. Spacing on `4/8px` grid (`24, 28, 32, 40px`).
- Breakpoints (`font_scale` / `margin_scale`): `<= 640px` `0.85` / `0.70`; `641–1024px` `0.92` / `0.85`; `> 1024px` `1.00` / `1.00`.

```json
"spacing": {
  "chart_margin": { "top": 48, "right": 36, "bottom": 56, "left": 56 },
  "chart_margin_small": { "top": 32, "right": 24, "bottom": 40, "left": 48 }
},
"responsive": {
  "breakpoints": {
    "mobile": { "max_width_px": 640, "font_scale": 0.85, "margin_scale": 0.7 },
    "tablet": { "max_width_px": 1024, "font_scale": 0.92, "margin_scale": 0.85 },
    "desktop": { "max_width_px": 999999, "font_scale": 1.0, "margin_scale": 1.0 }
  }
}
```

- Single-chart `< 400px`, mobile, sidebar, or compact 3-col -> `chart_margin_small`. Scaled critical text NEVER `< 9px` (thin labels first). Explicit non-zero container height BEFORE init.

```css
/* Desktop */
.chart-container {
  font-size: 16px;
  padding: 48px 36px 56px 56px;
}

/* Tablet */
@media (max-width: 1024px) {
  .chart-container {
    font-size: 14.7px;  /* 16 * 0.92 */
    padding: 41px 31px 48px 48px;
  }
}

/* Mobile */
@media (max-width: 640px) {
  .chart-container {
    font-size: 13.6px;  /* 16 * 0.85 */
    padding: 33px 25px 39px 39px;
    column: 1;  /* Single-column layout */
  }
}
```

## Focus & Verify

- Primary mark `<= 1.5×` secondary; high-sat `<= 3`; NO competing focal points. Focus = `highlight`; non-focus gray/`0.2–0.3`; ref lines `< 0.5`.
- Key info top-left/top; descending ranks; direct endpoint/extrema labels. KPI: `20px/700`, theme accent, whitespace, target ref line; respect `prefers-reduced-motion`.
- Verify: uniform baselines/cards, zero mobile clip/overlap, shared axis parity, grayscale/print legible, optically centered export.
