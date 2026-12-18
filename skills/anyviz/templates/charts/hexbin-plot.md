# Hexbin Plot

## Use
- Dense 2D scatter (10,000+ pts) without overplotting; hex color encodes clusters/hotspots/cold zones while keeping trend
- Points: 10,000-1,000,000

## Data
```json
{
  "points": [
    { "x": 3.2, "y": 8.1 },
    { "x": 4.5, "y": 9.3 },
    { "x": 3.1, "y": 8.2 }
  ],
  "bin_size": 0.5
}
```

## Params
```json
{
  "hexbin": {
    "hexagon_size_px": 8,
    "color_scale": "viridis",
    "color_scale_log": true,
    "fill_opacity": 0.85,
    "stroke_width_px": 0.5,
    "stroke_color": "#E8E8E8",
    "no_data_color": "#F5F5F5",
    "colorbar_label": "Point Density"
  }
}
```

## Rules
- **Color/log**: Viridis low `#440154` -> high `#FDE725`; log scale for wide spans; empty `#F5F5F5`
- **Hex**: size 8px (resolution-tunable), 0.5px `#E8E8E8` border; dense = deeper color, opacity 0.85
- **Binning**: auto from data range or user-set (typical 0.1-0.5 units); MUST cover all points
- **Colorbar**: right side; show range + log ticks; label 10px
- **Ref**: optional mean/median dot (`#4269d0`, r 5px) or ref line (`#EE7B6F`, dash `[4,4]`, opacity 0.7)
- **A11y**: add opacity gradient (sparse = lighter) + hover tooltip w/ exact point count

## Variants
- **Square Binning / Heatmap**: square grid for regular-grid data
- **Density Contour**: isolines + Viridis fill emphasizing density peaks
- **2D Histogram**: 3D bar height for density; requires interactive rotation
