# Dendrogram

## Use
- Tree hierarchies & clustering (phylogenetic trees, org charts, file trees); horizontal/vertical/radial; optimal `20-500` nodes.

## Data
```json
{
  "name": "Corp A",
  "value": 1000,
  "children": [
    {
      "name": "Sales",
      "value": 500,
      "children": [
        { "name": "East", "value": 300 },
        { "name": "South", "value": 200 }
      ]
    },
    {
      "name": "Tech",
      "value": 400,
      "children": [
        { "name": "Backend", "value": 250 },
        { "name": "Frontend", "value": 150 }
      ]
    },
    {
      "name": "Ops",
      "value": 100
    }
  ]
}
```

## Parameters
```json
{
  "dendrogram": {
    "link_width": 1.5,
    "link_color": "#CCCCCC",
    "link_opacity": 0.6,
    "node_radius": 4.0,
    "node_stroke_width": 1.5,
    "node_stroke_color": "#FFFFFF",
    "node_opacity": 0.8,
    "leaf_color": "#4269d0",
    "internal_node_color": "#9696a0",
    "node_label_font_size": 10,
    "node_label_offset": 6,
    "layout": "horizontal",
    "vertical_spacing": 40,
    "horizontal_spacing": 80,
    "transition_duration_ms": 300
  }
}
```

## Rules
- **Nodes & links**: internal `r=4.0px` `#9696a0`; leaf `r=4.5px` `#4269d0`; `#FFFFFF` `1.5px` stroke, opacity `0.8`. Links `1.5px`, `#CCCCCC`, opacity `0.6`, Bezier or straight; cluster height = Y (vert) or X (horiz).
- **Layouts**: Horizontal (root left -> right, leaves right-aligned, Y gap `40px`); Vertical (root top -> down, leaves bottom-aligned, X gap `80px`); Radial (root center -> depth = radius).
- **Labels, hover & cuts**: `10px` `#555555`, `6px` right (horiz) or below (vert); hover highlights node + descendants, dims rest to `0.2`. Optional cut reference lines (`[4,4]`, opacity `0.5`) at key distances (e.g., `0.5`, `1.0`).
- **A11y**: internal/leaf color + circle shape redundancy; table/list view; hover shows full path.

## Variants
- **Radial Dendrogram**: centered root, even angular spacing for symmetric/high-branching trees.
- **Rectangular Tree**: nested rects emphasizing containment (filesystems, orgs).
