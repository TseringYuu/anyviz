# Chart Selection

Identify data structure -> pick chart by intent -> read `templates/` file.

## Matrix

| Structure | Intent | Primary | Fallback / Condition |
|---|---|---|---|
| 1 num | Distribution | Histogram | Density, box |
| 1 num | Composition | Pie / donut | `<= 5` cats; else waffle/bar |
| Cat + num | Exact compare | Bar | Horizontal bar (rank); dot/lollipop |
| Cat + num | Multi-series | Grouped bar | Small multiples if many |
| Time + num | Trend | Line | Area if `<= 3` series |
| Time + num | Periodicity | Line + cycle markers | Calendar heatmap |
| Time + num | Cumulative/mix | Stacked area | Waterfall |
| Time + num | Volatility/OHLC | Line / candlestick | Ref lines, volatility bands |
| 2 nums | Correlation | Scatter | Bubble (3rd var) |
| 2 nums, large N | Dist + relation | Hexbin | 2D density / contour |
| 3+ nums | Multi-dim | Radar | `<= 10` dims; else parallel coords |
| 3+ nums | Overview/corr | Heatmap / SPLOM | Reduced-dim scatter |
| Cat × cat, val | Cross-tab/corr | Heatmap | Grouped bar, network |
| Geo region, val | Spatial | Choropleth | Area cartogram |
| Lat/lon, val | Location/scale | Bubble map | Symbol map |
| Geo OD, val | Flow | Flow map | Arc map |
| Hierarchy, val | Proportion | Treemap | Sunburst |
| Hierarchy | Structure | Tree / icicle | Sunburst |
| Nodes/edges | Network | Force-directed | Adjacency matrix/arc if dense |
| Src/dst/flow | Flow | Sankey | Alluvial (time); chord (bidir) |

## Limits & Anomalies

- Caps: standard `<= 7` series; pie/donut `<= 5`; area `<= 3`, stacked `<= 5`; heatmap `<= 30×30`; radar `<= 10` dims.
- `>10,000` scatter -> hexbin / 2D density; long line -> LTTB downsampling.
- Long-tail -> log scale or truncated axis (explicitly labeled).
- Negatives -> diverging bar or pos/neg area; FORBID pie.
- Missing -> broken/dashed line + marker; blank or gray-labeled bar slot.

## Templates

- Statistical: `templates/charts/` (20). Maps: `templates/maps/choropleth.md`, `templates/maps/bubble-map.md`, `templates/maps/flow-map.md`.
- Graphs/hierarchy: `templates/graphs/` (8). 3D: `templates/3d/globe-3d.md`, `templates/3d/scatter-3d.md`, `templates/3d/surface-3d.md`. Spec: `templates/TEMPLATE-SPEC.md`.
