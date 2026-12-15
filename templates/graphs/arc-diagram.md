# Arc Diagram

## Use
- 1D linear network (horizontal/vertical axis + arcs = links): temporal, citation, paired relations; arc height/color = strength.
- Optimal: `20-200` nodes, `30-500` edges.

## Data
```json
{
  "nodes": [
    { "id": "1", "name": "Paper A", "year": 2020 },
    { "id": "2", "name": "Paper B", "year": 2021 },
    { "id": "3", "name": "Paper C", "year": 2022 },
    { "id": "4", "name": "Paper D", "year": 2023 }
  ],
  "links": [
    { "source": "1", "target": "2", "value": 5 },
    { "source": "1", "target": "3", "value": 8 },
    { "source": "2", "target": "4", "value": 3 }
  ]
}
```

## Parameters
```json
{
  "arc_diagram": {
    "node_radius": 4.5,
    "node_stroke_width": 2.0,
    "node_stroke_color": "#FFFFFF",
    "node_color": "#4269d0",
    "arc_width_min": 0.5,
    "arc_width_max": 3.0,
    "arc_color": "#CCCCCC",
    "arc_opacity": 0.4,
    "arc_opacity_highlight": 0.8,
    "arc_opacity_deemphasis": 0.1,
    "node_spacing": 30,
    "arc_height_ratio": 0.5,
    "label_font_size": 10,
    "label_offset": 8,
    "transition_duration_ms": 300
  }
}
```

## Rules
- **Nodes**: `30px` uniform spacing; circle `r=4.5px`, `#4269d0`, `#FFFFFF` `2.0px` stroke; sort by natural order (time) or degree.
- **Arcs**: smooth Bezier, height ∝ node distance (`<= 50%` node spacing); width maps `value` (`0.5-3.0px`); base opacity `0.4`.
- **Arc color**: source->target gradient, weight-darkened, or flat `#CCCCCC`; same source/class shares color.
- **Interaction**: hover node -> node + adjacent edges `0.8`, others `0.1`; hover arc -> endpoints + edge; click filters node links.
- **Labels & a11y**: `10px`, `8px` above (horiz) or right (vert); auto-truncate/flip long labels; bold/icon key nodes; circle + labels (NOT color-only); thicken stroke for high weight over shade alone; provide sort/cluster options.

## Variants
- **Bidirectional Arc**: nodes above/below axis; arcs connect opposite sides (bipartite / source-target).
- **Grouped Arc**: clustered by category with gaps; arcs colored by source/target group.
