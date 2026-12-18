# Alluvial Diagram

## Use
- Multi-stage categorical flow/shifts across dimensions or time; band color = source category, width ∝ count.
- Optimal: `2-6` stages, `3-12` categories.

## Data
```json
{
  "dimensions": ["dept_2022", "dept_2023", "dept_2024"],
  "records": [
    { "dept_2022": "Sales", "dept_2023": "Sales", "dept_2024": "Marketing", "count": 15 },
    { "dept_2022": "Sales", "dept_2023": "Tech", "dept_2024": "Tech", "count": 25 },
    { "dept_2022": "Tech", "dept_2023": "Tech", "dept_2024": "Mgmt", "count": 8 },
    { "dept_2022": "Tech", "dept_2023": "Marketing", "dept_2024": "Marketing", "count": 12 }
  ]
}
```

## Parameters
```json
{
  "alluvial": {
    "axis_width": 20,
    "axis_color_mode": "by_source",
    "axis_opacity": 0.8,
    "flow_opacity": 0.5,
    "flow_opacity_highlight": 0.8,
    "flow_opacity_deemphasis": 0.15,
    "flow_interpolation": "monotone",
    "category_label_font_size": 10,
    "category_value_font_size": 9,
    "dimension_label_font_size": 11,
    "dimension_label_font_weight": 600,
    "horizontal_spacing": 100,
    "vertical_spacing": 10,
    "color_by_source": true
  }
}
```

## Rules
- **Axes**: vertical `20px` axis/dim; category height ∝ total flow; label `10px`, value `9px` (`#555555`); dim title `11px` weight `600` above axis.
- **Bands**: Bezier width ∝ count; categorical palette by source (`#4269d0`, `#3ca951`, ...) persisted 1st -> last dim; base opacity `0.5`.
- **Spacing**: `100px` horizontal gap, `10px` vertical category gap; `monotone` interpolation (no sharp kinks).
- **Interaction**: hover -> related flows `0.8`, others `0.15`; click filters source category; tooltip shows count + `%`.
- **A11y & outliers**: source shape/stripe/grid pattern + table (source, target, target category, count) + full labels; annotate extreme flows; optional log scale.

## Variants
- **Sankey**: bipartite left/right nodes for unidirectional flow (energy, funds) vs multi-stage axes.
- **Parallel Sets**: blocks/ribbons emphasizing categorical structure over flow volume.
