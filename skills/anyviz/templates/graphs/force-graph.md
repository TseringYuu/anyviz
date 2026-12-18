# Force-Directed Graph

## Use
- Non-hierarchical interconnected networks (social, citations, knowledge graphs, co-occurrence).
- Optimal: `20-500` nodes (`>500` -> filter/cluster).

## Data
```json
{
  "nodes": [
    { "id": "1", "name": "Node A", "group": 1, "value": 25 },
    { "id": "2", "name": "Node B", "group": 2, "value": 15 },
    { "id": "3", "name": "Node C", "group": 1, "value": 20 }
  ],
  "links": [
    { "source": "1", "target": "2", "value": 5 },
    { "source": "1", "target": "3", "value": 8 }
  ]
}
```

## Parameters
```json
{
  "force_graph": {
    "node_size_range": [6, 24],
    "node_stroke_width": 2.0,
    "node_stroke_color": "#FFFFFF",
    "link_width_px": 0.8,
    "link_color": "#CCCCCC",
    "link_opacity": 0.5,
    "link_opacity_highlight": 0.8,
    "link_opacity_deemphasis": 0.2,
    "hover_highlight_opacity": 0.9,
    "force_link_distance": 60,
    "force_charge_strength": -300,
    "label_font_size": 10,
    "label_color": "#555555",
    "label_offset": 8
  }
}
```

## Rules
- **Nodes**: diameter `6-24px` by `value` (no `value` -> `8-18px` by degree); categorical color by `group` (`#4269d0`, `#3ca951`, ...); `#FFFFFF` `2.0px` stroke.
- **Links & physics**: `#CCCCCC` `0.8px` opacity `0.5` (hover connected `0.8`, others `0.2`); `link_distance: 60px`, `charge_strength: -300` (stronger repulsion for more nodes).
- **Interaction & a11y**: drag nodes, zoom/pan, hover highlights neighbors + edges; labels `10px` `#555555` `8px` offset; color + label redundancy; bold stroke/icon on high-degree hubs.

## Variants
- **Arc Diagram**: linear nodes + circular arcs (unidirectional chains / temporal).
- **Adjacency Matrix**: pairwise link-strength grid (dense networks / exact comparison).
- **Radial Layout**: concentric radiation around central hub.
