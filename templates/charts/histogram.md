# Histogram

## Use
- Single numeric variable distribution; skew, kurtosis, multimodality, normality, anomalies
- Points: 100-100,000; bins via Sturges or Freedman-Diaconis

## Data
```json
{
  "values": [45, 52, 48, 55, 50, 62, 58, 60, 49, 95, 51, 54, 57, 61, 59],
  "bins": 10,
  "bin_method": "sturges"
}
```

## Params
```json
{
  "histogram": {
    "bar_fill_color": "#4269d0",
    "bar_fill_opacity": 0.8,
    "bar_stroke_width_px": 0.5,
    "bar_stroke_color": "#FFFFFF",
    "density_line_width_px": 1.5,
    "density_line_color": "#ff725c",
    "density_line_opacity": 0.7
  }
}
```

## Rules
- **Bins**: default Sturges `k = ⌈log₂(n) + 1⌉`; `n > 10,000` -> Freedman-Diaconis to avoid over-merging
- **Bars**: fill `#4269d0`, opacity 0.8; 0.5px white border separating bins
- **X continuity**: equal-width bins, NO gaps (continuous scale vs categorical bar)
- **KDE overlay**: optional density curve (`#ff725c`, 1.5px, opacity 0.7)
- **Y label**: MUST specify count (frequency) or % (relative frequency)
- **A11y**: NEVER color ONLY for bars vs curve; label "Histogram" & "Density" in legend; dashed strokes for multi-group

## Variants
- **Density Histogram**: Y = density (area integrates to 1) for probability work
- **2D Histogram / Heatmap Histogram**: 2 numeric vars in 2D color-encoded density bins
- **Population Pyramid**: mirrored left/right histograms for 2 groups (e.g. age × sex)
