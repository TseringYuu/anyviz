# Calendar Heatmap

## Use
- Daily values/activity (commits, traffic, sales); spot weekly cycles, seasonality, holiday spikes
- Span: 1-3 years daily data

## Data
```json
{
  "dates": ["2024-01-01", "2024-01-02", "2024-01-03", "..."],
  "values": [5, 8, 3, 12, "..."],
  "year": 2024
}
```

## Params
```json
{
  "calendar": {
    "cell_size_px": 14,
    "cell_gap_px": 2,
    "cell_corner_radius_px": 2,
    "cell_stroke_width_px": 0.5,
    "cell_stroke_color": "#E8E8E8",
    "color_scale": "viridis",
    "no_data_color": "#F5F5F5",
    "layout": "week_rows"
  }
}
```

## Rules
- **Color**: Viridis light `#F7F7F7` -> dark `#440154`; no-data `#F5F5F5`; support log scale for wide spans
- **Cell**: 14×14px, radius 2px, gap 2px, 0.5px `#E8E8E8` stroke; tooltip = date + exact value
- **Grid**: weeks left-to-right, 7 rows Mon-Sun; month label 11px left of first row; year title on top
- **Multi-year**: 1 full year default; 2-3 yrs -> stack 1 yr/row or panels
- **Dividers/notes**: optional 0.5px `#D0D0D0` vertical month dividers; annotate key dates/holidays
- **A11y**: add tier text (`Low/Medium/High`) or compact numbers in cells; NEVER color ONLY

## Variants
- **Year Overview**: stacked yearly rows for YoY compare
- **Day-Hour Heatmap**: weekday (X) × hour (Y) for intraday/workday patterns
- **Month Detail**: single-month daily grid w/ week labels + weekend highlight
