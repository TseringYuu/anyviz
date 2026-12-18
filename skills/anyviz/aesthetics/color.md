# Color, Opacity & Gradients

Truth: `default.json`, `visual-craft.json`, `chart-proportions.json`. Pick scale by data -> enforce **90/8/2 restraint**, **CIELAB `ΔL* >= 6.5`**, **Viénot CVD**, and **opacity/gradient rules**. Math gate: `scripts/check_aesthetics_math.py`.

## Scales

| Data | Scale | Rule |
|---|---|---|
| Categorical | `categorical` | Unordered; `<= 7` optimal, hard cap `10` |
| Sequential | `sequential` | Low->high; Viridis for precision/CVD/print |
| Diverging | `diverging` | Bidirectional around `0`/mean/target |
| Highlight | `highlight` | Target, warning, benchmark, focus |

- Pie/donut `<= 5`; high-sat `<= 3`/chart; sequential `>= 5` steps; FORBID rainbow.
- `> 10` categories: top `8–9` + "Other", single-hue luminance if hierarchical, or dual-encode dash/marker/pattern (`<= 12` max, else group/small multiples).

## Semantics & A11y

Blue=primary/stable; Green=growth/target; Red/Orange=drop/loss/alert; Gray=neutral/ref/Other; Purple=special/highlight.
- NEVER red/green or blue/yellow alone -> pair symbols/shapes/dashes/labels/patterns.
- Text `>= 4.5:1`; large text & marks `>= 3:1`; NEVER light yellow on white; NEVER blue on small text; MUST survive grayscale.

## NL Mapping

| Prompt | Change |
|---|---|
| Vibrant | Sat `×1.3`; multi-hue sequential |
| Muted | Sat `×0.7`; lightness `+10%` |
| Dark | Bg `#1A1A1A`; text `#E8E8E8`; data lightness `+15%` |
| Brand color | `categorical[0]` = brand; generate harmonious peers |
| Warm / cool | Hue `0–60°` / `180–270°` |
| Higher contrast | Adjacent hue `>= 30°` |
| Soft | Adjacent hue `<= 15°`; lower sat |
| Highlight `X` | `X` = `highlight.primary`; others `opacity 0.3` |

## Brand Expansion

Rotate hue ONLY (keep S/L steady); verify contrast & CVD: Analogous `±30°` (related/hierarchical); Complementary `180°` (opt `±90°`, opposition); Triadic `±120°` (3 equal). Example `#4269d0` -> `#F5A623`, `#A463F2`, `#6CC5B0`.

## Opacity, Shadow & Gradients (Spec: `visual-craft.md`)

| Context | Opacity | Rule |
|---|---:|---|
| Dark grid / back holo dots | `0.06–0.12` | Ultra-subtle; NEVER compete w/ data |
| Dark glass hairlines | `0.10–0.16` | FORBID `alpha = 1.0` neon borders |
| Single area / 95% CI | `0.12–0.20` | Area fade ONLY top `0.22` -> bottom `0.0` |
| Non-focus series | `0.18–0.30` | Uniform background fade |
| Scatter / Sankey ribbons | `0.45–0.75` | Dense scatter (`n > 500`) -> `0.30–0.45` |
| 3D pure-light comet tails | `pow(u, 2.8)` | Decay to 0; NO static wire tracks |

- Stack `<= 2` translucent fills; verify composited text contrast `>= 4.5:1`.
- **Gradient redline:** ONLY functional area fade, monotonic ramps, 3D sphere lighting, light-tail decay. FORBID purple-blue KPI card gradients, dark-blue banners on light reports, multi-hue bar gradients, Rainbow/Jet.
- **Shadow redline:** Academic & reports `box-shadow: none`; dark wallboards FORBID black drop shadows (recessed luminance + `inset 0 1px 0` top rim); modern web allows ultra-light dual shadow on Tooltip/Modal ONLY.

## Dark Optical Theme (90/8/2; Truth: `themes/dashboard.json`)

- Page / Chart / Well: `#030811` / `#07111E` / `#050C17`
- Text (Pri/Sec/Ter/Muted): `#E6F2FA` / `#9BB6CC` / `#7A98B0` / `#607D96`
- Grid / Glass seam: `rgba(148, 210, 245, 0.08)` / `rgba(148, 210, 245, 0.13)`
- 90% ObsidianIce: `#0A1B2E` -> `#3589B8` -> `#B8EAFF`; 8% Signal: `#4BE3FF`; 2% Alert: `#F43F5E` · `#E5A229`
- Tune via CIELAB `L*` / OKLCH + WCAG, NEVER naive HSL `Lightness +15%` (`> 3×` yellow/blue gap). Re-verify: primary `>= 7.0:1`, secondary `>= 4.5:1`, marks `>= 3.0:1`, `ΔL* >= 6.5`, Viénot CVD.
