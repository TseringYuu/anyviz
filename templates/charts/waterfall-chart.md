# Waterfall Chart

## Use
- Step-by-step bridge from opening to closing value; financial breakdown (revenue/costs/profit); cumulative pos/neg deltas
- Steps: 4-12

## Data
```json
{
  "categories": ["Opening", "Revenue", "Costs", "Taxes", "Closing"],
  "values": [1000, 800, -300, -150, 1350],
  "is_total": [true, false, false, false, true]
}
```

## Params
```json
{
  "waterfall": {
    "bar_width_ratio": 0.6,
    "bar_corner_radius_px": 5,
    "connector_line_width_px": 1.0,
    "connector_line_color": "#CCCCCC",
    "connector_line_dash": [2, 2],
    "increase_color": "#3ca951",
    "decrease_color": "#ff725c",
    "total_color": "#4269d0",
    "neutral_color": "#9696a0",
    "bar_fill_opacity": 0.85,
    "label_offset_px": 6
  }
}
```

## Rules
- **Color**: gain `#3ca951`, loss `#ff725c`, start/total `#4269d0`, intermediate/neutral `#9696a0`; opacity 0.85
- **Anchors**: 1st (start) & last (total) bars MUST use `#4269d0`; intermediate bars by sign
- **Connectors**: dashed gray (`#CCCCCC`, 1.0px, `[2,2]`) linking running cumulative heights
- **Labels**: absolute above bar; ±delta beside change bars; final on total; offset 6px above top
- **A11y**: NEVER color ONLY for +/-; MUST add ↑/↓ arrows or explicit sign labels
- **Baseline**: anchor steps to cumulative running total; NEVER ambiguous detached floating bars

## Variants
- **Stacked Waterfall**: split each step into stacked sub-components (e.g. direct/indirect/other costs)
- **Horizontal Waterfall**: horizontal bars for long labels or mobile
- **Diverging Waterfall**: extend up (gain) & down (loss) from center baseline
