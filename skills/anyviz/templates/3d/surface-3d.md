# 3D Surface Plot

## Use
- Bivariate surface `z = f(x, y)` (simulation, response surface); optimal grid `20×20` to `100×100`.

## Data

**Mode 1: Grid (Recommended)**
```json
{
  "grid": {
    "x": [0, 1, 2, 3, 4],
    "y": [0, 1, 2, 3, 4],
    "z": [
      [1, 2, 3, 4, 5],
      [2, 4, 5, 6, 7],
      [3, 5, 7, 8, 9],
      [4, 6, 8, 10, 11],
      [5, 7, 9, 11, 13]
    ]
  },
  "x_label": "Var X",
  "y_label": "Var Y",
  "z_label": "Response Z"
}
```

**Mode 2: Scatter**
```json
{
  "points": [
    { "x": 0, "y": 0, "z": 1 },
    { "x": 1, "y": 0, "z": 2 },
    { "x": 0, "y": 1, "z": 2 }
  ]
}
```

## Parameters
```json
{
  "surface": {
    "color_palette": "Viridis",
    "wireframe_enabled": true,
    "wireframe_color": "#CCCCCC",
    "wireframe_width_px": 0.5,
    "opacity": 0.9
  },
  "light": {
    "ambient": { "intensity": 0.4 },
    "directional": {
      "intensity": 0.8,
      "elevation_deg": 45,
      "azimuth_deg": 45
    }
  },
  "camera": {
    "elevation_angle_deg": 30,
    "azimuth_angle_deg": -60,
    "z_scale_factor": 1.0
  },
  "axis": {
    "grid_color": "#E8E8E8",
    "grid_width_px": 0.5,
    "label_font_size_px": 10,
    "color": "#CCCCCC"
  }
}
```

## Rules
- **Palette & light**: `Viridis` Z min (`#440154`) -> max (`#FDE725`), colorblind-safe; ambient `0.4` + directional `0.8` (elev `45°`, azim `45°`, upper-left).
- **Wireframe & camera**: `#CCCCCC` `0.5px` grid; elev `30°`, azim `-60°`, `z_scale_factor: 1.0`; rotate/zoom/pan; static export picks max-info angle (elev `20-40°`).
- **Axes**: auto-normalize or custom range; `10px` ticks, `8px` offset.

## Variants
- **3D Contour**: top-down contours + side height bars (lower 3D cost).
- **Wireframe**: grid lines ONLY (NO fill) for geometry & singularities.
