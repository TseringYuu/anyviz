# Bar Chart

## Use
- Compare category values; rankings. Categories: 2-15

## Data
```json
{
  "categories": ["East", "South", "North", "Southwest", "Northwest"],
  "series": [
    { "name": "Q1", "values": [320, 280, 250, 180, 120] },
    { "name": "Q2", "values": [350, 290, 270, 195, 130] }
  ]
}
```

## Params
```json
{
  "bar": {
    "width_ratio": 0.7,
    "corner_radius": 0,
    "min_height": 2,
    "label_position": "outside",
    "label_offset": 4
  }
}
```

## Rules
- **Sort**: desc/asc by value EXCEPT natural order (months, age bands)
- **Orientation**: labels <6 chars -> vertical; long labels or many categories -> horizontal
- **Y baseline**: MUST start at 0 (truncation distorts ratios)
- **Color**: single `#4269d0`; multi-series follow `categorical` order
- **Value labels**: positive above bar; negative below bar
- **Neg-bar clearance**: w/ neg bars, category `y >= max(neg_label_y) + 15px`; if neg height >30px, gap from 0% baseline MUST be `>= neg_bar_height + neg_label_height(14px) + 15px`
- **Horizontal pos+neg separation**: category left-aligned at canvas edge (`x=15`); pos label outside bar right; neg label outside bar left; 3 groups MUST NOT share same `x` zone

## Variants
- **Grouped**: side-by-side series per category
- **Stacked**: total + part contributions (max 5 series)
- **100% Stacked**: normalized to 100% for relative shares
- **Lollipop**: stem + dot replaces bar body; less ink
- **Diverging Bar**: pos/neg bars extend opposite ways from 0 baseline

**Diverging label layout** (high-error):
- Vertical: pos 7px above top (`text-anchor="middle"`); neg 14px below bottom (`text-anchor="middle"`); category below 0% by `max(neg_bar_height, 20px) + 25px`
- Horizontal: category `text-anchor="start"`, `x=15` (independent of 0%); pos `bar_right + 6px` (`text-anchor="start"`); neg `bar_left - 6px` (`text-anchor="end"`) -> zero collision

```
Horizontal:
[Category]        0% |███████ Pos +15.7%
                     |    Neg -2.7% |████
```

- **FORBID**: NEVER right-align category labels left of 0% (e.g. `x=190 text-anchor="end"`) -> collides w/ neg labels (`bar_left - 6`). MUST left-align at canvas left (`x=15`).
