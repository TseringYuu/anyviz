# Heatmap

## Use
- 2D matrix density/intensity; correlation matrices; time × category cross-tabs
- Size: 5-30 × 5-30

## Data
```json
{
  "x_labels": ["Mon", "Tue", "Wed", "Thu", "Fri"],
  "y_labels": ["0-6h", "6-12h", "12-18h", "18-24h"],
  "values": [
    [12, 18, 22, 15, 10],
    [35, 42, 48, 38, 30],
    [55, 68, 72, 60, 48],
    [28, 35, 40, 32, 25]
  ]
}
```

## Params
```json
{
  "color": { "sequential": { "name": "Blues" } },
  "annotation": { "tooltip_font_size": 11 }
}
```

## Rules
- **Palette**: default single-hue `Blues`; scientific data prefer `Viridis`
- **Grid**: 0.5px white separators between cells
- **Labels**: optional in-cell value (9px); white text on dark cells
- **Missing**: distinct neutral color (e.g. `#EEEEEE`)
- **Order**: cluster or sort rows/cols when NO natural order exists
- **A11y**: prefer `Viridis` (monotonic luminance, colorblind-safe); in-cell numbers as redundant cue (NEVER shade ONLY)

## Variants
- **Correlation Matrix**: symmetric, `diverging` palette (center `#F5F5F5` = 0), pairwise r, diagonal = 1
- **Calendar Heatmap**: date-grid variant (`calendar-heatmap.md`) for daily values over 1 yr
- **Clustered Heatmap**: row/col dendrograms + similarity reordering to expose blocks
