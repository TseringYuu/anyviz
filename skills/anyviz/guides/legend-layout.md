# Legend Layout

## Bounds & Clearance

MUST stay inside `viewBox` with `10px` right margin:
- `itemWidth = marker 22px + gap 8px + chars * fontSize * 0.6 + itemGap 20px`
- `legendWidth = sum(itemWidth)`; centered `x = (viewBoxWidth - legendWidth) / 2`; verify `x + legendWidth <= viewBoxWidth - 10`.
- Top legend owns dedicated band (NEVER float over plot). Gaps: title->legend `>= 16px`; legend->plot `>= 20px` (`>= 24px` publication); legend->axis/data labels `>= 16px`; legend->footnote `>= 15px`. Reserve via top margin or smaller plot — NEVER negative margin.
- Collisions (radar bottom labels, negative bar labels, horiz bar categories, line endpoints) -> reposition, wrap, split sides, or trim direct labels.

## Multi-Item & Academic Grayscale

- `N >= 4`: `2 × ceil(N/2)` grid, `22px` row gap; wrap BEFORE compressing plot; full-canvas horizontal center.
- Grayscale series MUST dual-encode dash (legend matches lines): 1 `#333333` solid; 2 `#666666` `5,3`; 3 `#999999` `3,2`; 4 `#BBBBBB` `1,2`; `5+` cycle dash + lower opacity (prefer small multiples).

## Centering Formula

```javascript
const legendWidth = items.reduce((sum, item, i) => {
  return sum + item.markerWidth + item.textWidth + (i < items.length - 1 ? itemGap : 0);
}, 0);

const legendX = (viewBoxWidth - legendWidth) / 2;
```
