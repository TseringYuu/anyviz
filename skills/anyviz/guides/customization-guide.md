# Natural Language Customization

Priority: explicit user values > theme > `aesthetics/default.json`. Propagate overrides to ALL charts in output.

## Styles

| Prompt | Override |
|---|---|
| Dark | Bg `#1A1A1A`; text `#E8E8E8`; palette lightness `+15%` |
| Academic/paper | Serif; grayscale-safe; minimal grid; keep borders |
| Minimal | Drop grid & decorative borders; keep axes + data |
| Business | `analytics`; reserve logo space |
| Colorful/vibrant | Multi-hue; categorical sat `+20%` |
| B&W/grayscale | Grayscale + dash/marker redundancy |
| Modern/tech | Rounded bars `4px`; light weight; restrained gradient |
| Hand-drawn | `xkcd`/`rough.js` |

## Color & Type

| Prompt | Override |
|---|---|
| Primary `X` | `categorical[0] = X`; harmonious peers |
| Warm / cool | Hue `0–60°` / `180–270°` |
| High contrast / muted | Adjacent hue `>= 30°` / sat `-20%` |
| Blue gradient | Sequential Blues |
| Green pos / red neg | Pos `#3ca951`; neg `#ff725c`; add symbols |
| Larger fonts | All tiers `×1.15` |
| Prominent title | H1 `+2px`, weight `700` |
| Serif / mono | Serif / monospace |
| CJK priority | Add `PingFang SC`, `Microsoft YaHei` fallbacks |
| Compact / spacious | Line-height & spacing `×0.85`/`×0.8` or `×1.15`/`×1.2` |

## Layout & Elements

| Prompt | Override |
|---|---|
| Mobile / square | Mobile breakpoint + aspect `1.0` / aspect `1.0` |
| Widescreen | Aspect `2.0`; font `+10%` |
| Tight / spacious | Margins `×0.75` / `×1.3` |
| Show labels | H6 `9px`; anti-overlap |
| Hide legend / grid | `legend.show=false` / `grid.show=false` |
| Thicker lines / rounded bars | `line.width ×1.5` / `bar.corner_radius=4` |
| No animation / label points | `animation=false` / point markers + data labels |

Compound prompts apply ALL mappings; conflicts resolve to more specific, newer user rule.
