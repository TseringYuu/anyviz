# Bubble Map

## Use
- Discrete geo values (city sales, store traffic); multi-location comparison; optimal `15-100` points.

## Data
```json
{
  "points": [
    { "id": "BJ", "name": "Beijing", "lon": 116.4, "lat": 39.9, "value": 45000, "category": "Tier 1" },
    { "id": "SH", "name": "Shanghai", "lon": 121.5, "lat": 31.2, "value": 52000, "category": "Tier 1" },
    { "id": "CS", "name": "Changsha", "lon": 112.9, "lat": 28.2, "value": 8500, "category": "Tier 2" }
  ],
  "value_range": { "min": 1000, "max": 52000 },
  "categories": ["Tier 1", "Tier 2"]
}
```

## Parameters
```json
{
  "bubble": {
    "size_scale": "sqrt",
    "min_radius_px": 6.0,
    "max_radius_px": 40.0,
    "opacity_single": 0.7,
    "opacity_multi": 0.65,
    "stroke_color": "#FFFFFF",
    "stroke_width_px": 1.5
  },
  "color": {
    "single_category": "#4269d0",
    "multi_category_palette": "categorical"
  },
  "basemap": {
    "background_color": "#F0F0F0",
    "border_color": "#D0D0D0",
    "border_width_px": 0.8
  },
  "label": {
    "show_high_value_labels": true,
    "threshold_percentile": 0.75,
    "font_size_px": 10,
    "color": "#1A1A1A"
  }
}
```

## Rules
- **Size & color**: `sqrt` scale (`area ∝ value`), `r=6.0-40.0px` (NEVER linear radius). Single `#4269d0` (`opacity: 0.7`); multi -> categorical (`#4269d0`, `#3ca951`, `#ff725c`, ..., `opacity: 0.65`).
- **Basemap & overlap**: `#F0F0F0` bg + `#D0D0D0` `0.8px` borders (low weight). Sort ascending by size, layer smaller bubbles on top so high-value bubbles stay visible.
- **Labels & a11y**: label top 25% (`threshold_percentile: 0.75`), `10px`, `8px` offset; multi-category MUST include legend + colorblind cue (shape/texture).

## Variants
- **Symbol Map**: geometric symbols (square/diamond/triangle) for categories over continuous values.
- **Graduated Symbol**: symbol type + size = 2D encoding.
- **Dot Density**: 1 dot = fixed count (e.g., `100` users) for spatial density.
