# Color Decisions

Hex values: `aesthetics/default.json`; rules below govern scale choice.

| Scale | When | Rule |
|---|---|---|
| Categorical | Unordered | 2–7 optimal; 8–10 caution; >10 merge/facet |
| Sequential | Low -> high | Single-hue standard; Viridis for precision/CVD/print |
| Diverging | Around 0/mean/target | Neutral MUST lock to midpoint |

Prohibitions: NEVER red-green or blue-yellow alone; FORBID rainbow; high-sat `<= 3`/chart; NEVER light yellow on white; NEVER blue on small text.

Semantics: blue=primary/stable; green=growth/target; red=drop/alert; orange=warning; gray=neutral/Other; purple=special/highlight.

Ground & contrast: light `#FFFFFF` + `#E8E8E8` grid; dark `#1A1A1A` + `#333333` grid; body `>= 4.5:1`, large/data `>= 3:1`.
