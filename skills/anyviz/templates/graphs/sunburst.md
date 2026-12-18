# Sunburst Chart

## Use
- Multi-level nested hierarchy proportions (root center -> outward breakdown) with click drill-down.
- Optimal: `2-4` levels, `30-100` leaves.

## Data
```json
{
  "name": "Total Sales",
  "value": 500000,
  "children": [
    {
      "name": "East",
      "value": 200000,
      "children": [
        { "name": "Shanghai", "value": 120000 },
        { "name": "Zhejiang", "value": 80000 }
      ]
    },
    {
      "name": "South",
      "value": 150000,
      "children": [
        { "name": "Guangdong", "value": 100000 },
        { "name": "Fujian", "value": 50000 }
      ]
    },
    {
      "name": "North",
      "value": 150000,
      "children": [
        { "name": "Beijing", "value": 90000 },
        { "name": "Tianjin", "value": 60000 }
      ]
    }
  ]
}
```

## Parameters
```json
{
  "sunburst": {
    "inner_radius_ratio": 0.3,
    "outer_radius_ratio": 0.95,
    "center_label_font_size": 12,
    "level_label_font_size": 10,
    "level_label_color": "#FFFFFF",
    "stroke_width": 2.0,
    "stroke_color": "#FFFFFF",
    "opacity": 0.85,
    "highlight_opacity": 1.0,
    "deemphasis_opacity": 0.3,
    "transition_duration_ms": 500,
    "color_saturation_by_level": true
  }
}
```

## Rules
- **Scale & color**: inner radius `30%`, outer `95%`; angle = `value / parent_value * 360°`. Level 1 categorical (1st `#4269d0`); siblings vary lightness (`Blues` ramp); child levels drop saturation `10-15%`.
- **Stroke & labels**: `#FFFFFF` `2.0px` stroke, opacity `0.85`. Outer centered `10px` `#FFFFFF`; optional inner `8px`; center shows selected name + `%` (`12px`).
- **Interaction & a11y**: hover highlights sector + ancestor path (`1.0`), dims rest (`0.3`); click drills down, click center/Back climbs 1 level (`500ms` transition). Pattern/stripes for siblings + table toggle + labels/`%` (NEVER color-only).

## Variants
- **Icicle**: vertical hierarchy with horizontal bars (width ∝ value) emphasizing level structure.
- **Nested Ring**: concentric rings for separate categorical dimensions.
