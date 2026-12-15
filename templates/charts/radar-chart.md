# Radar Chart

## Use
- Multi-dim (3-10) comparison; entity profiles, balance, multi-attribute scoring
- Dims: 3-8; entities: 2-5

## Data
```json
{
  "dimensions": ["Speed", "Accuracy", "Coverage", "Stability", "Usability"],
  "entities": [
    { "name": "Option A", "values": [85, 72, 90, 78, 88] },
    { "name": "Option B", "values": [70, 88, 75, 92, 80] }
  ]
}
```

## Params
```json
{
  "radar": {
    "grid_circle_width_px": 0.5,
    "grid_circle_color": "#E8E8E8",
    "grid_circle_opacity": 0.6,
    "axis_line_width_px": 0.8,
    "axis_line_color": "#CCCCCC",
    "data_line_width_px": 2.2,
    "data_line_opacity": 1.0,
    "fill_opacity": 0.15,
    "point_radius_px": 4.5,
    "point_opacity": 0.75,
    "point_stroke_width_px": 2.0,
    "point_stroke_color": "#FFFFFF"
  }
}
```

## Rules
- **Dims/scale**: 3-10 dims (>10 -> parallel coordinates); ALL dims MUST share identical scale (recommend 0-100), normalize heterogeneous units first
- **Grid rings**: every 20-25% (0/25/50/75/100%), 0.5px `#E8E8E8`, opacity 0.6
- **Entity fill**: <=2 entities -> `categorical` primary + fill (opacity 0.15); >2 -> `categorical` outlines ONLY, NO fill
- **Vertices**: entity `categorical` color at intersections (r 4.5px, 2.0px `#FFFFFF` stroke, opacity 0.75)
- **Axis labels**: outside spoke tips, 11px, sufficient radial gap to prevent overlap
- **A11y**: NEVER color/opacity ONLY; pair legend dash styles (solid/dashed) or vertex shapes (circle/square/diamond)
- **Legend vs dim-label clearance**: bottom legend MUST clear bottom dim label `y`:
  - `bottom_dim_label_y = center_y + R + 22px` (`R` = radius)
  - `legend_start_y >= bottom_dim_label_y + 22px`
  - >=4 items -> 2×N grid (`guides/legend-layout.md` Rule 3), row gap 22px
  - Center legend horizontally (`guides/legend-layout.md` Rule 4)
- **Academic grayscale dashes**: grayscale alone insufficient -> MUST add dashes: 1st solid, 2nd long `(5,3)`, 3rd short `(3,2)`, 4th dot `(1,2)`; legend swatches MUST match `dasharray`

## Variants
- **Filled Radar**: solid background + low-opacity (0.08-0.12) contours; single-entity deep dive
- **Polar Bar**: radial bars (dim = angle, val = radius); clearer absolute value comparison
- **Faceted Radar**: matrix of 3-5 dim sub-radars sharing layout
