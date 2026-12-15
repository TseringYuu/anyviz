# Box Plot

## Use
- 5-number summary (min, Q1, median, Q3, max); compare group spread, skewness, outliers
- Groups: 2-12; points: 100-50,000

## Data
```json
{
  "groups": [
    { "name": "Dept A", "values": [45, 52, 48, 55, 50, 62, 58, 60, 49, 95] },
    { "name": "Dept B", "values": [68, 72, 70, 85, 75, 82, 78, 88, 71, 73] }
  ]
}
```

## Params
```json
{
  "box": {
    "box_width_px": 30,
    "stroke_width_px": 1.5,
    "median_line_width_px": 2.5,
    "whisker_width_px": 1.0,
    "whisker_line_width_px": 1.0,
    "fill_opacity": 0.15,
    "outlier_radius_px": 4.5,
    "outlier_opacity": 0.6,
    "outlier_style": "x"
  }
}
```

## Rules
- **Width/gap**: box 30px, gap 40-60px; scale inversely w/ group count (20px at 12 groups)
- **Color**: single `#4269d0`; multi-group `categorical`; fill opacity 0.15
- **Whiskers**: 1.5 IQR default, 1.0px, cross-cap ends (`cap: round`)
- **Median**: `#333333`, 2.5px stroke
- **Outliers**: × (r 4.5px, opacity 0.6) or ◇; MUST add value labels
- **A11y**: groups = color + legend; outliers = shape (×) + value; NEVER color ONLY

## Variants
- **Violin Plot**: density curve replaces box; shows full shape / multimodality
- **Bee Swarm**: overlays jittered points on box; reveals sample size + detail
- **Strip Plot**: jittered dots ONLY (no box); small samples (<50)
- **Notched Box**: median waist notches; non-overlap = significant median diff
