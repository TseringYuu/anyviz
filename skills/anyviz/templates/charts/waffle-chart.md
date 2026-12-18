# Waffle Chart

## Use
- Part-to-whole shares (1 cell = 1%); higher visual accuracy than pie (squares beat angles)
- Categories: 2-5; total = 100

## Data
```json
{
  "categories": ["Product A", "Product B", "Product C", "Product D"],
  "values": [35, 25, 20, 20],
  "total": 100
}
```

## Params
```json
{
  "waffle": {
    "rows": 10,
    "cols": 10,
    "cell_size_px": 16,
    "cell_gap_px": 2,
    "cell_corner_radius_px": 2,
    "cell_stroke_width_px": 1.0,
    "cell_stroke_color": "#FFFFFF"
  }
}
```

## Rules
- **Grid**: 10×10 (100 cells, 1 cell = 1%); MUST normalize if sum != 100
- **Fill order**: default left-to-right, top-to-bottom row-wise; optional bottom-to-top
- **Color**: `categorical` order: 1st `#4269d0`, 2nd `#3ca951`, 3rd `#ff725c`, 4th `#a463f2`
- **Cell**: 16px, gap 2px, radius 2px, 1.0px `#FFFFFF` stroke
- **Labels**: % in legend (9px) OR category + % right of grid
- **A11y**: add textures (hatching/grid density) OR block index numbers; NEVER color ONLY

## Variants
- **Pictogram Waffle**: icons (person, house) replace squares
- **Stacked Waffle**: vertically stacked grids (1 row/block per group, color = subcategory)
- **Hexagon / Circle Waffle**: hexes or circles replace squares for softer look
