# Dot Plot (Cleveland Plot)

## Use
- Precise comparison across unordered categories; bar alternative emphasizing value over area (esp. ranges crossing 0); rank shifts / 2-point compare (dumbbell)
- Categories: 5-30

## Data
```json
{
  "categories": ["City A", "City B", "City C", "City D"],
  "values": [42, 38, 55, 31],
  "sort_order": "descending"
}
```

## Params
```json
{
  "dot": {
    "point_radius_px": 4.5,
    "point_opacity": 0.8,
    "point_stroke_width_px": 2.0,
    "point_stroke_color": "#FFFFFF",
    "connector_line_width_px": 1.2,
    "connector_line_color": "#CCCCCC"
  },
  "axis": {
    "x_axis": { "include_zero": false },
    "y_axis": { "label_alignment": "right" }
  }
}
```

## Rules
- **Sort/connector**: desc by value; left-align category names; 1.2px `#CCCCCC` connector from label right to dot
- **Dot**: r 4.5px, opacity 0.8, 2.0px `#FFFFFF` stroke; fill `#4269d0` or `categorical` by group/stage
- **X baseline**: non-negative need NOT include 0, but MUST add ref lines for origin & key benchmarks (e.g. mean)
- **Labels**: exact value (10px) right of dot, or on hover
- **Highlight**: focus `#a463f2`, comparison `#ff725c`, rest `#4269d0`
- **A11y**: pos/neg groups use solid (pos) vs dashed (neg) lines + marker shapes (up/down triangle); NEVER color ONLY

## Variants
- **Dumbbell Plot**: 2 time points/options joined by segment + end dots; connector `#3ca951` (gain) / `#ff725c` (loss)
- **Error Dot Plot**: center dot + CI error range (vertical ticks)
- **Lollipop Plot**: stem + end dot replacing bar; clean ranked display
