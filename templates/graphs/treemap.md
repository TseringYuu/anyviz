# Treemap

## Use
- Hierarchical proportions & space allocation (disk, budget, market share, filesystems).
- Optimal: `20-100` leaves (`>200` -> paginate/filter); max `2-3` levels (deeper -> Sunburst/paginate).

## Data
```json
{
  "children": [
    {
      "name": "Cat A",
      "value": 300,
      "children": [
        { "name": "Item A1", "value": 120 },
        { "name": "Item A2", "value": 180 }
      ]
    },
    {
      "name": "Cat B",
      "value": 250,
      "children": [
        { "name": "Item B1", "value": 250 }
      ]
    }
  ]
}
```

## Parameters
```json
{
  "treemap": {
    "layout_algorithm": "squarified",
    "rect_border_color": "#FFFFFF",
    "rect_border_width": 1.5,
    "rect_fill_opacity": 0.85,
    "parent_label_font_size": 11,
    "leaf_label_font_size": 10,
    "label_color": "#FFFFFF",
    "label_color_dark_bg": "#1A1A1A",
    "label_contrast_threshold": 0.5,
    "inner_padding": 6,
    "outer_padding": 8
  }
}
```

## Rules
- **Color & borders**: level 1 categorical (`#4269d0`, `#3ca951`, `#ff725c`, ...); children vary lightness/opacity (`fill_opacity: 0.85`); `#FFFFFF` `1.5px` border; padding `6px` inner / `8px` outer.
- **Labels**: parent `11px` (`#FFFFFF` or `#1A1A1A` by contrast threshold `0.5`); leaf `10px` `name + value` (area `< 800px²` -> `%` ONLY or omit).
- **Layout & a11y**: Squarified (near-square, top-left -> bottom-right); sort descending by area; color + numeric redundancy + data table.

## Variants
- **Sunburst**: concentric rings from center (deeper/larger hierarchies).
- **Circle Packing**: nested circles per parent.
- **Icicle**: vertical stacked horizontal bands per level (sequential hierarchy).
