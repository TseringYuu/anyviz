# Area Chart

## Use
- Volume trend over time; emphasize total magnitude
- Series: 1-3 (unstacked), 2-5 (stacked)

## Data
Same as `line-chart.md`.

## Params
```json
{
  "area": {
    "opacity": 0.15,
    "stacked_opacity": 0.7,
    "gradient_top_opacity": 0.3,
    "gradient_bottom_opacity": 0.0
  }
}
```

## Rules
- **Single**: fill opacity 0.15 + 2px top line
- **Stacked**: NO transparency; solid fill/layer to show structure
- **Overlapping**: max 3 series; opacity 0.1-0.15 to prevent occlusion
- **Y-axis**: MUST start at 0 when stacked; unstacked may omit 0
- **Gradient**: top-to-bottom opacity 0.3 -> 0
- **A11y**: 0.5px white stroke between stacked layers + direct layer labels; NEVER adjacent fill color ONLY

## Variants
- **Stacked Area**: cumulative total + parts; max 5 series; solid fills (`stacked_opacity` 0.65)
- **100% Stacked Area**: normalized to 100%; relative shares over time, NOT absolute totals
- **Streamgraph**: centered baseline (NOT bottom); multi-category ebb-and-flow over time
