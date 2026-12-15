# Slope Chart

## Use
- Rank/value change between 2 time points or conditions (start vs end, A vs B); gains, drops, rank crossings
- Items: 5-20 categories

## Data
```json
{
  "categories": ["Product A", "Product B", "Product C", "Product D"],
  "start": [120, 85, 95, 110],
  "end": [140, 88, 75, 125],
  "start_label": "2024",
  "end_label": "2025"
}
```

## Params
```json
{
  "slope": {
    "line_width_px": 2.2,
    "increasing_color": "#3ca951",
    "decreasing_color": "#ff725c",
    "neutral_color": "#9696a0",
    "point_radius_px": 4.5,
    "point_stroke_width_px": 2.0,
    "point_stroke_color": "#FFFFFF",
    "label_offset_px": 8
  }
}
```

## Rules
- **Trend colors**: gain `#3ca951`, drop `#ff725c`, flat `#9696a0`; pair w/ labels/redundant cues
- **End labels**: left = category + start value; right = end value; 10px; adjust vertical offset to avoid overlap
- **Sort/crossings**: left sorted desc by start value (top-down); slope & crossings show rank swaps
- **Density opacity**: 15+ items -> base 0.6, highlighted 1.0
- **Ref line**: optional horizontal 0-growth or mean (`#EE7B6F`, dash `[4,4]`, opacity 0.7)
- **A11y**: stroke weight/style (thick solid = gain, thin dashed = drop) + color + numeric labels

## Variants
- **Bump Chart**: >=3 time points for long-term rank trajectories
- **Wide Slope**: wider horizontal gap flattens slopes to expose subtle deltas
- **Grouped Slope**: multi-group slopes via color or panels
