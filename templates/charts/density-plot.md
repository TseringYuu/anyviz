# Density Plot

## Use
- Continuous variable distribution (esp. non-normal); compare group distributions; modes, peaks, spread
- Points: 100-100,000

## Data
```json
{
  "values": [23, 25, 24, 28, 22, 26, 24, 29, 25, 27],
  "groups": [
    { "name": "Group A", "values": [23, 25, 24, 28, 22] },
    { "name": "Group B", "values": [32, 35, 31, 36, 33] }
  ]
}
```

## Params
```json
{
  "density": {
    "line_width_px": 2.2,
    "line_color": "#4269d0",
    "fill_opacity": 0.12,
    "fill_color": "#4269d0",
    "kernel": "gaussian",
    "bandwidth": "scott"
  },
  "axis": { "y_axis": { "label": "Density" } }
}
```

## Rules
- **Kernel/bandwidth**: default `gaussian` + `scott`; domain-tunable (small = noisy, large = oversmoothed)
- **Stroke/fill**: 2.2px `#4269d0`, fill opacity 0.12; multi-group `categorical`
- **Y baseline**: MUST start at 0 (zero density = no samples)
- **Multi-group**: <=3 groups -> overlay (`#4269d0`, `#3ca951`, `#ff725c`); >3 -> small multiples
- **Ref line**: optional median/mean (`#EE7B6F`, dash `[4,4]`, opacity 0.7)
- **A11y**: multi-group MUST add direct labels or solid/dashed strokes; NEVER color ONLY

## Variants
- **Ridgeline**: stacked density rows; 5-20 groups
- **Density + Histogram**: underlay histogram bars (opacity 0.3) for discrete + continuous view
- **2D Density / Contour**: 2 continuous vars via contour lines or density heatmap
