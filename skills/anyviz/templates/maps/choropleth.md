# Choropleth Map

## Use
- Region-aggregated values (GDP, population density) showing spatial patterns; optimal `10-200` regions.

## Data
```json
{
  "geo_type": "china_province",
  "regions": [
    { "id": "110000", "name": "Beijing", "value": 41000 },
    { "id": "310000", "name": "Shanghai", "value": 43000 },
    { "id": "120000", "name": "Tianjin", "value": 18000 }
  ]
}
```

## Parameters
```json
{
  "color": {
    "sequential_palette": "Blues",
    "diverging_palette": "diverging"
  },
  "geo": {
    "region_border": { "color": "#FFFFFF", "width_px": 0.5 },
    "missing_data_color": "#EEEEEE",
    "projection": "Albers"
  },
  "legend": {
    "position": "bottom",
    "type": "continuous_bar",
    "label_count": 3
  }
}
```

## Rules
- **Palette**: positive -> `Blues` (`#F7FBFF` -> `#08306B`) or `Viridis`; signed -> `diverging` (`#8C510A`, midpoint `#F5F5F5` at `0`, `#01665E`); colorblind -> prefer `Viridis` over `Blues`.
- **Projection**: China -> `Albers` equal-area (`25°N` / `47°N`) or `Mercator`; World -> `Robinson` or `Natural Earth` (avoid polar inflation); strict equal-area -> `Lambert Azimuthal Equal Area`.
- **Borders & legend**: `#FFFFFF` or `#D0D0D0` (`0.5px`, contrast `>= 4.5:1` vs bg). Continuous bar bottom/right: min/median/max + unit & range (`9px`, `#666666`).
- **Missing & hover**: missing `#EEEEEE` (lightness delta `>= 20` vs min tone); disabled/disputed dashed `#CCCCCC` `[3,3]`, labeled `No Data`. Hover: border `2.0px`, tooltip (name, value, rank).

## Variants
- **Cartogram**: nonlinear area scaling for extreme skew (e.g., population).
- **Bivariate Choropleth**: hue × saturation `3×3`/`4×4` color matrix + key legend.
- **Hexbin Choropleth**: equal-size hexagons for uneven density or jagged coastlines.
