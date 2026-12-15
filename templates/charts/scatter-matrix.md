# Scatter Plot Matrix (SPLOM)

## Use
- Pairwise numeric relationships; correlations & clusters; diagonal = univariate distributions
- Vars: 3-8; points: 50-5,000

## Data
```json
{
  "variables": ["Revenue", "Market Share", "CSAT", "Cost"],
  "records": [
    { "Revenue": 85000, "Market Share": 45, "CSAT": 8.5, "Cost": 32000 },
    { "Revenue": 62000, "Market Share": 32, "CSAT": 7.2, "Cost": 28000 },
    { "Revenue": 95000, "Market Share": 52, "CSAT": 9.1, "Cost": 38000 }
  ],
  "categories": ["Region"],
  "values": ["East", "South", "North"]
}
```

## Params
```json
{
  "splom": {
    "point_radius": 3.5,
    "point_opacity": 0.65,
    "point_stroke_width": 1.0,
    "point_stroke_color": "#FFFFFF",
    "diagonal_opacity": 0.8,
    "diagonal_color": "#4269d0",
    "diagonal_bar_width_ratio": 0.6,
    "correlation_font_size": 9,
    "cell_gap": 8,
    "matrix_font_size": 10,
    "trend_line_width": 1.2,
    "trend_line_color": "#ff725c",
    "trend_line_dash": [6, 3],
    "trend_opacity": 0.5
  }
}
```

## Rules
- **Diagonal (`[i,i]`)**: var `i` histogram (`bar_width_ratio` 0.6) or KDE (`#4269d0`, opacity 0.8), aligned w/ scatter axes
- **Off-diagonal**: `categorical` color by group; r 3.5px, opacity 0.65, 1.0px `#FFFFFF` stroke
- **Symmetry/r**: upper = scatter + trend; lower = correlation heatmap or mirrored scatter; `r` text 9px centered
- **Trend/highlight**: `|r| > 0.3` -> auto trend (`#ff725c`, 1.2px, dash `[6,3]`, opacity 0.5); light-blue tint on high-r cells
- **Axes/ticks**: row/col labels 10px at outer edges; cell X/Y ticks 8px on outer borders ONLY
- **A11y**: color (group) + optional shapes (triangle/circle/square) + hover tooltip (exact coords + `r`)

## Variants
- **Correlation Heatmap SPLOM**: lower triangle = Pearson/Spearman correlation heatmap encoding strength by shade
- **Mixed SPLOM**: upper = scatter + trend, lower = r/heatmap, diagonal = distribution
