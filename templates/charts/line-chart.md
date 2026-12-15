# Line Chart

## Use
- Trends over time/ordered dim; compare multi-series trajectories. Series: 1-5

## Data
```json
{
  "x": ["2024-01", "2024-02", "2024-03"],
  "series": [
    { "name": "Product A", "values": [120, 135, 148] },
    { "name": "Product B", "values": [80, 92, 105] }
  ]
}
```

## Params
```json
{
  "stroke": { "line_width": 2.0, "cap": "round", "join": "round" },
  "point": { "line_data_point": { "radius": 3.0, "opacity": 1.0 } },
  "axis": {
    "x_axis": { "tick_rotation": 0 },
    "y_axis": { "include_zero": false }
  }
}
```

## Rules
- **Y baseline**: range far from 0 (e.g. 120-150) need NOT start at 0; MUST annotate non-zero start
- **Markers**: >=8 pts -> hide by default (cut noise); show on sparse series
- **Color**: `categorical` order; 1st series `#4269d0`
- **Labels**: <=3 series -> direct end labels; >3 -> legend
- **Missing data**: bridge gap endpoints w/ dashed line
- **Legend bounds**: w/ `transform="translate(x,y)"`, MUST check last item text end `x <= viewBox_width - 10px`; >=3 items -> center (`start_x = (viewBox_width - legend_total_width) / 2`) (`guides/legend-layout.md` Rules 1 & 4)
- **Dual Y-axis legend**: MUST label axis per series (e.g. `"Retail Sales (Left)"`); right-axis line SHOULD use dashed/dotted stroke

## Variants
- **Line + Area**: translucent fill under curve (opacity 0.15) for volume feel
- **Small Multiples**: >5 series -> 1 line/panel sharing X-axis
- **Slope Chart**: 2 time points ONLY for rank/value shifts
