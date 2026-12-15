# Matplotlib Adapter

## Use
Python/Jupyter, academic publication, high DPI, exact style control.

## Mapping

### Global Style
```python
import matplotlib.pyplot as plt
import matplotlib as mpl

# Palettes
CATEGORICAL_10 = [
    '#4269d0', '#3ca951', '#ff725c', '#a463f2', '#efb118',
    '#6cc5b0', '#9696a0', '#f5a623', '#ca5bb8', '#ff8ab7'
]

SEQUENTIAL_BLUES = [
    '#F7FBFF', '#DEEBF7', '#C6DBEF', '#9ECAE1', '#6BAED6',
    '#4292C6', '#2171B5', '#08519C', '#08306B'
]

# Global rcParams
mpl.rcParams.update({
    # Typography
    'font.family': 'sans-serif',
    'font.sans-serif': ['Helvetica Neue', 'Helvetica', 'Arial',
                        'PingFang SC', 'Microsoft YaHei', 'sans-serif'],
    'font.size': 10,                    # h4 default

    # Canvas
    'figure.facecolor': '#FFFFFF',
    'axes.facecolor': '#FFFFFF',
    'axes.edgecolor': '#333333',        # axis color
    'axes.linewidth': 1.0,              # axis width
    'axes.grid': True,
    'grid.color': '#E0E0E0',
    'grid.linewidth': 0.5,
    'grid.linestyle': (0, (2, 2)),      # dash [2,2]

    # Ticks
    'xtick.labelsize': 10,              # h4
    'ytick.labelsize': 10,
    'xtick.color': '#666666',
    'ytick.color': '#666666',
    'xtick.major.width': 1.0,
    'ytick.major.width': 1.0,

    # Legend
    'legend.fontsize': 10,             # h5
    'legend.frameon': True,
    'legend.edgecolor': '#D0D0D0',
    'legend.framealpha': 0.9,

    # Lines
    'lines.linewidth': 2.0,
    'lines.solid_capstyle': 'round',
    'lines.solid_joinstyle': 'round',
    'lines.markersize': 4,             # point radius (diam=8, Matplotlib pts)

    # Save
    'savefig.dpi': 150,
    'savefig.bbox': 'tight',
    'savefig.pad_inches': 0.18,

    # LaTeX (optional, academic)
    # 'text.usetex': True,
})
```

### Line
```python
fig, ax = plt.subplots(figsize=(12.8, 8))  # 800x500 @ 100dpi -> 8x5 in

# Effective width = 12.8 - margin_left - margin_right; keep 1.6:1 plot ratio
fig, ax = plt.subplots(figsize=(10, 6.25))

# Spacing
fig.subplots_adjust(
    top=0.86,      # title + legend
    right=0.96,
    bottom=0.12,   # axis labels
    left=0.10
)

for i, series in enumerate(data):
    ax.plot(x, y,
            color=CATEGORICAL_10[i],
            linewidth=2.0,
            marker='o',
            markersize=4,
            markerfacecolor=CATEGORICAL_10[i],
            markeredgewidth=0)

# Title: center on full figure, NOT axes
ax.set_title('')
fig.text(0.5, 0.965, 'Chart Title',
         ha='center', va='top',
         fontsize=16, fontweight=600, color='#1A1A1A')

# Axis labels
ax.set_xlabel('X Axis', fontsize=11, color='#333333', labelpad=6)
ax.set_ylabel('Y Axis', fontsize=11, color='#333333', labelpad=6)

# Grid
ax.grid(True, color='#E0E0E0', linewidth=0.5, linestyle=(0, (2, 2)))
ax.set_axisbelow(True)  # behind data

# Legend
ax.legend(
    fontsize=10,
    loc='upper center',
    bbox_to_anchor=(0.5, 1.12),
    ncol=3,
    frameon=True,
    edgecolor='#D0D0D0',
    framealpha=0.9,
    borderaxespad=0.0,
    columnspacing=2.0
)

# Drop top/right spines (Tufte)
ax.spines['top'].set_visible(False)
ax.spines['right'].set_visible(False)
```

### Post-Export Recenter
`bbox_inches='tight'` can cause asymmetric bounds; pad publication/paper/report exports:

```python
from pathlib import Path
from PIL import Image


def recenter_visual_content(path: str | Path, threshold: int = 245) -> None:
    image = Image.open(path).convert('RGB')
    width, height = image.size
    pixels = image.load()

    xs, ys = [], []
    for y in range(height):
        for x in range(width):
            r, g, b = pixels[x, y]
            if min(r, g, b) < threshold:
                xs.append(x)
                ys.append(y)

    if not xs:
        image.save(path)
        return

    left, right = min(xs), max(xs)
    top, bottom = min(ys), max(ys)
    crop = image.crop((left, top, right + 1, bottom + 1))

    margin_x = max(left, width - right - 1)
    margin_y = max(top, height - bottom - 1)
    canvas = Image.new(
        'RGB',
        (right - left + 1 + margin_x * 2, bottom - top + 1 + margin_y * 2),
        'white'
    )
    canvas.paste(crop, (margin_x, margin_y))
    canvas.save(path)


fig.savefig(output_path, dpi=220, bbox_inches='tight', pad_inches=0.18)
recenter_visual_content(output_path)
```

### Timeline Node Anti-Distortion
Wide/flat timelines MUST NOT use `Circle(..., transform=ax.transAxes)`; use `scatter` or equal aspect:

```python
ax.scatter([x], [0.5], s=220, color='#333333',
           transform=ax.transAxes, zorder=3)
```

### Bar
```python
bars = ax.bar(categories, values,
              color=CATEGORICAL_10[0],
              width=0.7,
              edgecolor='white',
              linewidth=0.5)

# Data labels
for bar in bars:
    height = bar.get_height()
    ax.text(bar.get_x() + bar.get_width() / 2., height + 4,
            f'{height:.1f}',
            ha='center', va='bottom',
            fontsize=9, color='#888888')  # h6
```

### Scatter
```python
ax.scatter(x, y,
           s=50,              # pi*r^2 -> (4px)^2*pi ~= 50 pts^2
           c=CATEGORICAL_10[0],
           alpha=0.8,
           edgecolors='white',
           linewidth=0.5)
```

## Defaults
- Screen `100 DPI`; save `150 DPI` (raise for pub).
- Raster: PNG; Vector: PDF/SVG.
- Detect CJK font or accept override; load palette from `aesthetics/default.json`.
