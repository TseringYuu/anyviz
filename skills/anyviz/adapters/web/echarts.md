# ECharts Adapter

> ONLY if project already uses ECharts or user wants out-of-box charts; Web default -> D3.js.

## Use
Existing ECharts, rapid dev, `< 100k` pts, built-in zoom/hover/legend.

## Mapping

### Colors
```javascript
// Categorical palette
const colorPalette = ['#4269d0', '#3ca951', '#ff725c', '#a463f2', '#efb118',
                       '#6cc5b0', '#9696a0', '#f5a623', '#ca5bb8', '#ff8ab7'];

// ECharts option
option = {
  color: colorPalette,
  // ...
};
```

### Typography
```javascript
const typography = {
  title: {
    left: 'center',
    top: 12,
    textAlign: 'center',
    textStyle: {
      fontSize: 16,        // h1
      fontWeight: 600,     // h1 weight
      color: '#1A1A1A',   // text.primary
      fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang SC', 'Microsoft YaHei', sans-serif"
    },
    subtextStyle: {
      fontSize: 13,        // h2
      fontWeight: 400,
      color: '#555555'     // text.secondary
    }
  },
  legend: {
    top: 44,
    left: 'center',
    orient: 'horizontal',
    textStyle: {
      fontSize: 10,        // h5
      fontWeight: 400,
      color: '#555555'
    }
  },
  xAxis: {
    nameTextStyle: {
      fontSize: 11,        // h3
      color: '#333333'
    },
    axisLabel: {
      fontSize: 10,        // h4
      color: '#666666'
    }
  },
  yAxis: {
    nameTextStyle: { fontSize: 11, color: '#333333' },
    axisLabel: { fontSize: 10, color: '#666666' }
  }
};
```

### Spacing
```javascript
const spacing = {
  grid: {
    top: 96,      // title + legend band + legend-to-plot gap
    right: 36,
    bottom: 56,
    left: 56,
    containLabel: true
  }
};
```
Top legend owns band; `grid.top` reserves title + legend; plot gap `>= 20px` (`>= 24px` pub).

### Lines
```javascript
// Line series
series: [{
  type: 'line',
  lineStyle: { width: 2, cap: 'round', join: 'round' },
  symbol: 'circle',
  symbolSize: 4,           // line_data_point radius * 2
  itemStyle: { borderWidth: 0 }
}]

// Grid
xAxis: {
  splitLine: {
    show: true,
    lineStyle: {
      color: '#E0E0E0',
      width: 0.5,
      type: 'dashed'       // dash [2,2] -> dashed
    }
  }
}
```

## Init Template
```javascript
// MUST set default font & palette before use
const chart = echarts.init(container, null, {
  renderer: 'canvas'
});

const baseOption = {
  color: colorPalette,
  textStyle: {
    fontFamily: "'Helvetica Neue', Helvetica, Arial, 'PingFang SC', 'Microsoft YaHei', sans-serif"
  },
  backgroundColor: '#FFFFFF',
  animation: true,
  animationDuration: 800,
  animationEasing: 'cubicOut',
  tooltip: {
    backgroundColor: '#FFFFFF',
    borderColor: '#D0D0D0',
    textStyle: { fontSize: 11, color: '#1A1A1A' },
    extraCssText: 'box-shadow: 0 2px 8px rgba(0,0,0,0.1); border-radius: 4px;'
  }
};
```

## Defaults
- Anim: `800ms` `cubicOut`; off in reduced motion.
- Tooltip: white bg + shadow; MUST support keyboard/click.
- Legend: top horizontal; hide toolbox EXCEPT `saveAsImage`.
- `> 50` pts -> enable `dataZoom`.

## NOT Suitable
- `> 100k` pts smooth interaction -> WebGL/downsample.
- Pixel control -> D3.js; 3D globe -> Three.js.
