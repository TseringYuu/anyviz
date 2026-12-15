# Scatter Plot

## Use
- Correlation between 2 numeric vars; clusters & outliers. Points: 50-10,000

## Data
```json
{
  "points": [
    { "x": 3.2, "y": 8.1, "category": "A" },
    { "x": 4.5, "y": 9.3, "category": "B" }
  ]
}
```

## Params
```json
{
  "point": {
    "scatter": {
      "radius": 4.0,
      "opacity": 0.8,
      "stroke_width": 0.5,
      "stroke_color": "#FFFFFF"
    }
  }
}
```

## Rules
- **Opacity**: 500 / 2,000 / 10,000 pts -> 0.7 / 0.5 / 0.3
- **Coincident pts (FORBID jitter)**: shared/near-identical coords -> NEVER shift/jitter encoded coords; MUST keep exact position, overlay coincidence count / ring badge, AND provide independent mouse + keyboard selection & exact readout per entity
- **Color**: assign categories via `categorical` palette
- **Trend line**: clear X-Y relation -> `#ff725c`, dash `[6,3]`
- **Outliers**: mark statistical outliers w/ distinct glyph (e.g. ×)
- **Bubble sizing**: 3rd numeric var MUST map to area, NOT diameter

## Variants
- **Bubble Chart**: 3rd var -> area; 4th -> color
- **Hexbin**: >10,000 pts -> hex density (`hexbin-plot.md`)
- **Marginal Histogram**: attach X & Y histograms along outer edges
