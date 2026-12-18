# Accessibility

Key distinctions MUST use `>= 2` channels: color + shape/dash/label/pattern/position.

## Contrast & Vision

- Min contrast: body `4.5:1`; large text, data marks, focus, UI borders `3:1`.
- `#888888` on white (~`3.5:1`): non-critical footnotes ONLY.
- NEVER light yellow on white; NEVER blue on `<10px` text.
- Red/green gain/loss: add `▲▼` or `+/−`, or swap to blue-orange diverging.
- Continuous & print: Viridis; verify grayscale.

## Redundant Encoding

| Chart | Secondary Channel |
|---|---|
| Multi-line | Dash + endpoint direct labels |
| Bar / stacked | White stroke + labels/hatch |
| Pie / donut | Name + `%` direct labels |
| Categorical scatter | Circle/triangle/square/cross |
| Heatmap | Cell values + Viridis |
| Candlestick / waterfall | `▲▼`, solid/dashed borders, values |
| Choropleth | Values / classed legend + Viridis |
| Sankey / alluvial / chord | Full labels + tooltip / data table |

Shape order: circle, triangle, square, diamond, cross, star. Dash order: solid, `6,3`, `3,3`, `1,2`, `6,3,1,3`.

## Alt Text & Data Export

Every chart MUST provide: (1) type & subject, (2) key trend/extrema/takeaway, (3) exact data outlet (HTML table, CSV, or accessible list; mandatory for complex charts). FORBID generic alt ("chart", "image").

```
{chart_type} showing {data_description}. X-axis: {x_axis_label}, Y-axis: {y_axis_label}.
```

## Interaction & Sizing

- Focusable marks; arrow keys browse; Enter/Space activates. Focus outline `>= 2px` (`>= 3:1`); touch target `>= 44×44px`.
- Coincident/overlapping points: FORBID coordinate jitter; MUST allow independent mouse + keyboard focus/select per entity (overlap switcher list, radial layer split, or linked controls).
- Tooltip triggers on hover, focus, AND click. States use border/icon/opacity/text, NOT color alone.
- Respect `prefers-reduced-motion`; provide static fallback; FORBID `> 3/s` flash. Canvas MUST provide equivalent DOM/table.
- Fonts: critical labels `>= 9px` (screen `>= 11px` recommended; `>= 9px` after mobile zoom); line-height `>= 1.3`; drop labels BEFORE shrinking font.
