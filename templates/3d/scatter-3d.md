# 3D Scatter Plot

## Use
- 3 continuous variables + cluster analysis (color = 4th dim: categorical or continuous); optimal `100-5,000` points.

## Data
```json
{
  "points": [
    { "x": 2.5, "y": 3.1, "z": 4.2, "category": "A", "size": 10 },
    { "x": 3.2, "y": 2.8, "z": 5.1, "category": "B", "size": 12 },
    { "x": 1.9, "y": 4.5, "z": 3.8, "category": "A", "size": 9 }
  ],
  "x_label": "Feature 1",
  "y_label": "Feature 2",
  "z_label": "Feature 3",
  "category_list": ["A", "B", "C"]
}
```

## Parameters
```json
{
  "point": {
    "shape": "sphere",
    "radius_px": 4.5,
    "opacity": 0.75,
    "stroke_width_px": 1.5,
    "stroke_color": "#FFFFFF"
  },
  "color": {
    "by_category": "categorical",
    "by_continuous": "Viridis"
  },
  "projection": {
    "enabled": true,
    "shadow_opacity": 0.2,
    "planes": ["xy", "xz", "yz"]
  },
  "camera": {
    "type": "perspective",
    "elevation_angle_deg": 30,
    "azimuth_angle_deg": -60,
    "fov_deg": 45
  },
  "axis": {
    "color": "#CCCCCC",
    "width_px": 0.8,
    "label_font_size_px": 10
  }
}
```

## Rules
- **Points & color**: sphere `r=4.5px`, opacity `0.75`, `#FFFFFF` `1.5px` stroke; categorical -> categorical palette (1st `#4269d0`), continuous -> `Viridis` (colorblind-safe).
- **Depth & camera**: optional `xy`/`xz`/`yz` shadow projections (`opacity: 0.2`); default elevation `30°`, azimuth `-60°`, `fov 45°`, interactive rotate/zoom.
- **Axes & perf**: gray `0.5px` lines (`axis.width_px: 0.8`), `10px` camera-facing ticks; `>2,000` points -> cluster or sample.

## Variants
- **3D Bubble**: point size = 5th dim (with color -> 6 variables).
- **Projected Scatter**: single-plane (`xy`) projection + height cues.
