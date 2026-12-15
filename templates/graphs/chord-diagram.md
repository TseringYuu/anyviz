# Chord Diagram

## Use
- Bidirectional entity relations & strength (trade, cross-dept collab, citations, character networks); symmetric/near-symmetric matrices.
- Optimal: `5-20` entities (`>20` -> clutter).

## Data
```json
{
  "nodes": [
    { "id": "A", "name": "Dept A", "group": 1 },
    { "id": "B", "name": "Dept B", "group": 2 },
    { "id": "C", "name": "Dept C", "group": 2 }
  ],
  "links": [
    { "source": "A", "target": "B", "value": 45 },
    { "source": "B", "target": "A", "value": 38 },
    { "source": "B", "target": "C", "value": 28 }
  ]
}
```

## Parameters
```json
{
  "chord": {
    "arc_width_px": 25,
    "arc_fill_opacity": 0.85,
    "chord_opacity": 0.35,
    "chord_opacity_highlight": 0.7,
    "chord_opacity_deemphasis": 0.1,
    "chord_stroke_width": 0,
    "label_font_size": 10,
    "label_color": "#333333",
    "label_radius_offset": 15,
    "arc_separator_gap": 3
  }
}
```

## Rules
- **Arcs**: categorical palette by `group` (`#4269d0`, `#3ca951`, `#ff725c`, ...), opacity `0.85`; fixed `25px` width, `3px` gap; arc length ∝ total flow (in + out).
- **Chords**: inherit source arc color, opacity `0.35` (hover `0.7`, unrelated `0.1`); width ∝ `link value`; NO stroke (`stroke_width: 0`).
- **Labels**: `15px` outside arc, `10px`, `#333333`, rotated radially.
- **A11y**: color + numeric flow redundancy; tooltip/hover highlight when tapered chords blur.

## Variants
- **Directed Chord**: arrowheads/gradients for explicit bidirectional flow (imports/exports).
- **Hierarchical Chord**: 2nd-level grouping with inner/outer chord rings.
