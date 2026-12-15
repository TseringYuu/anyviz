# Parallel Coordinates

## Use
- Compare high-dim profiles across variables; clusters & outliers
- Dims: 5-15; rows: 20-500 (>500: filter/cluster)

## Data
```json
{
  "dimensions": [
    { "name": "Revenue", "type": "number", "min": 0, "max": 100000 },
    { "name": "Market Share", "type": "number", "min": 0, "max": 100 },
    { "name": "CSAT", "type": "number", "min": 0, "max": 10 },
    { "name": "Region", "type": "category", "values": ["East", "South", "North"] }
  ],
  "records": [
    { "Revenue": 85000, "Market Share": 45, "CSAT": 8.5, "Region": "East" },
    { "Revenue": 62000, "Market Share": 32, "CSAT": 7.2, "Region": "South" }
  ]
}
```

## Params
```json
{
  "parallel_coordinates": {
    "axis_line_width": 0.8,
    "axis_color": "#CCCCCC",
    "line_width": 1.2,
    "line_opacity": 0.3,
    "line_opacity_highlight": 0.8,
    "line_opacity_deemphasis": 0.1,
    "category_color": "#4269d0",
    "axis_label_font_size": 10,
    "axis_value_font_size": 9,
    "brush_highlight_color": "#a463f2",
    "brush_highlight_opacity": 0.8
  }
}
```

## Rules
- **Normalize/axes**: scale numeric dims to 0-1 keeping original tick labels; space category values evenly w/ vertical tick text
- **Opacity**: base 0.3 prevents overplotting; hover -> highlight 0.8, others 0.1
- **Reorder**: drag-reorder axes to expose correlations/clusters; default = input order
- **Brushing**: drag-select range/category on any axis to highlight matches; support multi-axis AND brushing
- **Labels**: axis title 10px at top; numeric ticks 9px left-aligned; vertical category ticks
- **A11y**: colorblind-safe default (`#4269d0`); annotate key rows; offer data-table toggle for exact values

## Variants
- **Categorical Parallel Coordinates**: all categorical dims; colored dots/symbols replace lines
- **Parallel Sets**: aggregate lines into Sankey-style ribbons sized by count
