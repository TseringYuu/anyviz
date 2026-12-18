# Sankey Diagram

## Use
- Multi-stage flow/conversion (traffic, energy, funds, users: funnels, journeys, budgets).
- Optimal: `2-6` stages, `3-20` nodes/stage, `50-500` links (`>500` -> filter/group).

## Data
```json
{
  "nodes": [
    { "id": "A0", "name": "Source", "stage": 0 },
    { "id": "B1", "name": "Mid 1", "stage": 1 },
    { "id": "C2", "name": "Target", "stage": 2 }
  ],
  "links": [
    { "source": "A0", "target": "B1", "value": 120 },
    { "source": "B1", "target": "C2", "value": 95 }
  ]
}
```

## Parameters
```json
{
  "sankey": {
    "node_width_px": 15,
    "node_padding_y": 12,
    "node_fill_color": "categorical",
    "node_opacity": 0.85,
    "link_opacity": 0.45,
    "link_opacity_highlight": 0.75,
    "link_opacity_deemphasis": 0.15,
    "link_stroke_width": 0,
    "label_font_size": 10,
    "label_color": "#333333",
    "label_offset_x": 6,
    "stage_gap_x": 80
  }
}
```

## Rules
- **Nodes**: categorical color by `stage` (stage 0 `#4269d0`, stage 1 `#3ca951`, ...), opacity `0.85`; width `15px`, height ∝ total flow, vertical gap `12px`.
- **Links**: inherit source color, opacity `0.45` (hover `0.75`, unrelated `0.15`); width ∝ `value`; NO stroke (`stroke_width: 0`).
- **Labels & a11y**: `name + total` (optional unit) `6px` right, `10px` `#333333`; stage X gap `80px`; color + numeric redundancy; label key flows/outliers.

## Variants
- **Alluvial**: time-indexed Sankey (columns = timepoints) for cohort shifts.
- **Funnel**: single-path Sankey (1 node/stage) for step-down conversion.
