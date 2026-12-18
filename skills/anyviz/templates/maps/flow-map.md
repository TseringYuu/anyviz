# Flow Map

## Use
- Origin-destination flow volumes (migration, trade, logistics); optimal `10-100` flows.

## Data
```json
{
  "flows": [
    {
      "from": { "id": "110000", "name": "Beijing", "lon": 116.4, "lat": 39.9 },
      "to": { "id": "310000", "name": "Shanghai", "lon": 121.5, "lat": 31.2 },
      "value": 2500
    },
    {
      "from": { "id": "110000", "name": "Beijing", "lon": 116.4, "lat": 39.9 },
      "to": { "id": "440100", "name": "Guangzhou", "lon": 113.3, "lat": 23.1 },
      "value": 1800
    }
  ],
  "total_flow": 12000
}
```

## Parameters
```json
{
  "flow_line": {
    "base_width_px": 2.0,
    "max_width_px": 12.0,
    "color": "#4269d0",
    "opacity": 0.6,
    "curve_type": "quadratic_bezier"
  },
  "flow_arrow": {
    "enabled": true,
    "arrow_size_px": 6.0,
    "threshold_width_px": 3.0
  },
  "location_node": {
    "radius_px": 5.0,
    "fill_color": "#4269d0",
    "stroke_color": "#FFFFFF",
    "stroke_width_px": 1.5
  },
  "filter": {
    "min_percentage": 0.05
  }
}
```

## Rules
- **Lines**: `sqrt` width $width = base + (value / maxValue)^{0.5} \times (max - base)$ (`2.0-12.0px`); `#4269d0` (`opacity: 0.6`, multi-origin -> categorical); quadratic Bezier $height = distance \times 0.15$.
- **Arrows, labels & filter**: `6.0px` destination arrow ONLY when `width > 3.0px`; label cities `> 1.5 × median` (`10px`); hide flows `< 5%` (`min_percentage: 0.05`) of `total_flow`.

## Variants
- **Arc Flow**: pure arcs without node circles.
- **Animated Flow**: moving flow strokes/particles; length = volume.
