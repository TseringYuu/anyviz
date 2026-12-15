# Multi-Chart Consistency

Define shared tokens BEFORE generating; audit AFTER. Defaults: `aesthetics/default.json`.

## Shared Tokens

| Token | Rule |
|---|---|
| Type | Role parity: H1 16/600, H2 13/400, H3 11/400, H4/H5 10/400, H6 9/400 |
| Titles | Canvas-centered; aligned baseline across row |
| Entity color | Pre-build `entity: color` map; reuse across charts |
| Spacing | Identical margins, card padding, gaps, aspect logic, title/legend clearance |
| Marks | Same role -> same stroke width, dash, marker, opacity |
| Numbers | Identical units, decimals, `%`, dates, thousands separators |
| Annotations | Same font, color, leaders, highlight & tooltip |
| Interaction | Same delay, motion, filter, zoom, highlight, disabled feedback |

Legend clearance: title->legend `>= 16px`; legend->plot `>= 20px` (`>= 24px` publication). Tight-crop exports MUST pad asymmetric whitespace back to optical center.

## Chart Semantics

Same data role -> same chart type. Mix ONLY when role/unit/intent differs AND title/note explains why (`<= 2–3` primary types/report). Allowed: bar revenue + line margin; bar monthly + area cumulative. FORBID switching chart type for decoration.

## Interaction

- Tooltip: unified style/format/delay; reachable via hover, focus, OR click.
- Highlight: single focus policy; unified non-focus opacity.
- Click/filter/drill: uniform clickable feedback; document linkage. Zoom: parity across same type (state if unsupported).
- Motion: unified duration; respect `prefers-reduced-motion`.
- Keyboard/touch: Tab/Enter/arrows; focus `>= 2px`; touch `>= 44×44px`.

## Conflict Priority & Audit

Priority: 1. Explicit user requirement -> 2. Chart-type hard constraint -> 3. Theme -> 4. `aesthetics/default.json`.
Audit: verify all shared tokens, chart-type justification, optical export centering, AND run `guides/accessibility.md` independently.
