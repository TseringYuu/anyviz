# Pie & Donut Chart

## Use
- Part-to-whole shares. Slices: 2-5
- WARNING: NOT for precise comparison (eyes judge angles poorly)

## Data
```json
{
  "total": 1000,
  "slices": [
    { "name": "Mobile", "value": 520 },
    { "name": "Desktop", "value": 310 },
    { "name": "Tablet", "value": 120 },
    { "name": "Other", "value": 50 }
  ]
}
```

## Params
```json
{
  "point": {},
  "bar": {},
  "annotation": { "data_label_offset": 6 }
}
```

## Rules
- **Sort**: 12 o'clock start, descending clockwise
- **Color**: `categorical` order; avoid similar hues on adjacent slices
- **Labels**: >5% -> name + %; <=5% -> name ONLY, merge % or leader line
- **Prefer Donut**: hollow center improves reading + displays total/KPI
- **3D Pie**: NEVER use 3D perspective (distorts area) EXCEPT explicit decorative mandate
- **A11y**: direct-label name + % on slices (NEVER color-legend ONLY); clear neighbor hue separation

## Variants
- **Donut**: hollow center for total/KPI; recommended default
- **Rose / Polar Area (Nightingale)**: equal angles, radius = value; cyclic categories (12 mos); caution: radius nonlinearly inflates area
- **Half Donut / Gauge**: 180° arc for single-KPI completion

## Avoid
- NEVER >7 slices -> horizontal bar chart
- NEVER show change over time -> static shares ONLY
- NEVER compare two pies -> eyes CANNOT compare two pies accurately
