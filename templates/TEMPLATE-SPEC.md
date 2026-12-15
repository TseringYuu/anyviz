# Template Spec

Each `templates/` file answers: when to use, data schema, chart-specific params, executable rules, variants.

## Structure

````markdown
# Chart Name
## Use
- Questions, scale/category limits
## Data
```json
{ ...minimal valid input... }
```
## Params
```json
{ ...chart-specific params only... }
```
## Rules
- **Name**: executable rule w/ exact numbers
## Variants
- **Name**: purpose + delta vs base
````

Fixed section order; MUST NOT reorder.

## Hard Constraints

1. Hardcode params matching `aesthetics/default.json`; NEVER invent hex.
2. Palette by data type: `categorical`, `sequential`, `diverging`, `highlight` (`aesthetics/color.md`).
3. Minimal runnable sample. Standard keys: series `series/name/values`; graph `nodes/links/source/target/value`; geo `regions/id/name/value`.
4. Rules MUST be executable (exact hex/px/opacity/thresholds); NO vague prose ("harmonious colors").
5. NEVER distinguish key items by color ONLY; specify shape, stroke, label, or pattern (`guides/accessibility.md`).
6. Variants = param tweaks/extensions ONLY; standalone charts MUST get own template + `guides/chart-selection.md` entry.

## Baseline Reference

| Element | Spec |
|---|---|
| Colors | primary `#4269d0`; gain `#3ca951`; loss/contrast `#ff725c`; neutral `#9696a0`; highlight `#a463f2`; stroke `#FFFFFF` |
| Line | 2.2px; monotone; round cap |
| Scatter pt | r 4.5px; #FFFFFF stroke 2px; op 0.75 |
| Line pt | r 3.5px; op 1 |
| Highlight pt | r 6px; stroke 2.5px #333333 |
| Outlier | r 4.5px; ×; op 0.6 |
| Bar | radius 5px; width ratio 0.65 |
| Area | single op 0.12; stacked 0.65 |
| Grid | 0.5px #E8E8E8 [2,2]; Y-axis ONLY |
| Axis | 0.8px #CCCCCC |
| Ref line | 1px #EE7B6F [4,4]; op 0.7 |
| Trend line | 1.5px #EE7B6F [6,3]; op 0.6 |

Type scale: H1 16/600; H2 13/400; H3 11/400; H4/H5 10/400; H6 9/400.
