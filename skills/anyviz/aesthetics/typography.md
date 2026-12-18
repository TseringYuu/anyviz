# Typography Rules

Truth: `default.json`. Maintain role hierarchy, numeric formatting, label legibility, and cross-platform font parity.

## Baseline & NL Mapping

- Roles (step `1–2px`, line-height `1.3`): **H1** `16px/600` main title; **H2** `13px/400` subtitle; **H3** `11px/400` axis title; **H4** `10px/400` ticks; **H5** `10px/400` legend; **H6** `9px/400` data labels/footnotes/source.
- Screen: sans-serif; print: serif ok; mono: code & numeric tables ONLY. CJK fallbacks: `PingFang SC`, `Microsoft YaHei`, `Noto Sans CJK SC`.
- Orientation: horizontal titles, Y-axis title preferred horizontal, horizontal legend; rotate crowded X-axis `30–45°`.
- NL overrides: Larger/smaller -> all `×1.15`/`×0.85`; Prominent title -> H1 `+2px`/700; Compact -> line-height `×0.85`, spacing `×0.8`; Formal/academic -> serif + all `+1px`; Modern/tech -> sans-serif, `-0.02em`.

## Numbers

Tabular figures across tables, KPIs, ticks, data labels:

```css
/* CSS example */
.data-label {
  font-variant-numeric: tabular-nums;  /* or font-feature-settings: "tnum"; */
}
```

- `>= 1,000`: comma separator. Decimals: values/`%` `1`, currency `2`, counts `0`, ratios `2–3` (uniform per metric).
- Large numbers: readable suffixes (`K/M/B`; Chinese locale `10k`/`100M` units), `1–2` decimals — NO scientific notation. Match units/dates/decimals/separators across charts.

## Anti-Overlap (Apply in Order; Stop When Resolved)

1. Rotate X-axis `30°` (max `45°`, NEVER `> 45°`).
2. Thin ticks: keep first, middle, last + `>= 4–5` major.
3. Truncate `…` (~`15–20` Latin / `7–10` CJK); full string accessible in tooltip/table.
4. `< 50` free labels -> force collision + leaders (avoid heavy leaders in print).
5. Direct labels `<= 5`; hybrid `5–10`; `> 10` -> legend/interactive/small multiples.

```javascript
// D3 example (pseudocode)
d3.forceSimulation(labels)
  .force("collide", d3.forceCollide(labelWidth/2 + padding))
  .force("x", d3.forceX(label.x))
  .force("y", d3.forceY(label.y))
```

By chart: Bar -> rotate/thin or horiz bar; Line -> endpoints/anomalies ONLY; Scatter -> collide or anomalies ONLY; Pie/donut -> external labels or switch chart; Area -> key timestamps ONLY.

## Weights & Verify

- Weights `<= 3`: `400` aux, `500` support, `600–700` focus. Emphasis priority: weight > color > size > italic (combine `1–2` ONLY). KPI `20px/700`; DO NOT enlarge font if color already encodes series.
- Verify: zero overlap/clipping, full text accessible, screen core labels `>= 11px` recommended, all critical labels `>= 9px`, print hierarchy/grayscale/contrast intact.
