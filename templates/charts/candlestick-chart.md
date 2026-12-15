# Candlestick Chart

## Use
- Financial OHLC (open/high/low/close) prices; trends, volatility, gain/loss patterns (stocks, futures, crypto)
- Points: 20-500 trading periods

## Data
```json
{
  "dates": ["2024-01-01", "2024-01-02", "2024-01-03"],
  "ohlc": [
    { "open": 100, "high": 105, "low": 98, "close": 102 },
    { "open": 102, "high": 108, "low": 100, "close": 105 },
    { "open": 105, "high": 103, "low": 99, "close": 101 }
  ],
  "volume": [1200000, 1500000, 900000]
}
```

## Params
```json
{
  "candlestick": {
    "candle_width_ratio": 0.7,
    "wick_width_px": 1.2,
    "candle_increasing_color": "#3ca951",
    "candle_decreasing_color": "#ff725c",
    "wick_color": "#333333",
    "border_width_px": 0.8,
    "volume_subplot_height_ratio": 0.25,
    "volume_opacity": 0.4
  },
  "axis": { "y_axis": { "label": "Price" } }
}
```

## Rules
- **Color convention**: Western default (up `#3ca951`, down `#ff725c`); CN markets invert (red up, green down) -> MUST be configurable + documented
- **Body/wick**: body 70% slot width, 0 radius; wick 1.2px `#333333`; `close > open` -> solid green, else solid red
- **Volume subplot**: below price panel, height ~25% main, same up/down colors (`#3ca951`/`#ff725c`), opacity 0.4
- **Y-axis/ref**: need NOT start at 0; label key levels (open, mean); mean ref line `#EE7B6F`, dash `[4,4]`, opacity 0.7
- **X-axis**: dates/times; highlight month starts + key sessions; configurable tick density
- **A11y**: solid (up) vs dashed (down) border, OR ▲ (up) / ▼ (down) inside body

## Variants
- **OHLC Bar**: vertical high-low line + left open / right close ticks; compact
- **Hollow Candle**: up = green border/hollow, down = red border/filled; lighter visual weight
- **With Bollinger Bands**: overlay 20/50/200-day MAs + std-dev bands
