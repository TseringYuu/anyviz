# Small Multiples

## Use
- Compare same metric across categories/regions/periods on unified axes; parallel line/bar/scatter vs single cluttered chart; individual patterns + group trends
- Panels: 4-16

## Data
```json
{
  "panels": [
    { "name": "Region A", "x": ["2024-01", "2024-02", "2024-03"], "values": [120, 135, 148] },
    { "name": "Region B", "x": ["2024-01", "2024-02", "2024-03"], "values": [80, 92, 105] }
  ],
  "chart_type": "line"
}
```

## Params
```json
{
  "multiples": {
    "cols": 3,
    "gap_px": 28,
    "shared_x_axis": true,
    "shared_y_axis": true,
    "y_axis_label_frequency": "first_and_last"
  },
  "panel": {
    "title_font_size_px": 11,
    "title_weight": 400,
    "background_color": "#FFFFFF",
    "border_color": "#D0D0D0",
    "border_width_px": 0.5
  }
}
```

## Rules
- **Grid**: 4-9 panels -> 3 cols; 10+ -> 4 cols; gap 28px; overall aspect ratio 1.6
- **Shared axes**: ALL panels MUST share identical X & Y ranges/ticks; show Y labels on left & right edge panels ONLY (hide interior)
- **Title**: 11px, weight 400, centered 10px above panel (category or index)
- **Color**: `#4269d0` across panels; `categorical` ONLY when panels represent distinct groups (e.g. departments)
- **Border**: optional 0.5px `#D0D0D0`; `#FFFFFF` background
- **A11y**: self-readable panels without color overload; encode hierarchy via `#4269d0` saturation tiers

## Variants
- **Trend Panels**: trend line + raw points per panel
- **Map Multiples**: identical base map/panel w/ heat/choropleth fill
- **Mixed Multiples**: mixed chart types (bar + line + scatter) aligned in one grid
