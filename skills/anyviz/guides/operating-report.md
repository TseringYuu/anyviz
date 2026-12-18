# Operating Reports

Answer: what changed, why, where risk sits, exact reconciliation. Match chart forms, accounting hygiene, and editorial architecture to domain — NEVER one fixed "house template."

Gate: `scripts/publication_gate.py --mode report` (objective defects ONLY; leaves creative direction free).

## 1. Accounting Truth & Chart Fitness (Hard Rules)

1. **Declare scope once:** period, basis (actual vs standard, QoQ, YoY, plan), currency/units, fact grain, provenance.
2. **Single reconciled fact set:** sum numerators & denominators BEFORE ratios/weighted avgs. Zero/unknown denominator -> **not available**, NEVER `0%`. Headlines, charts, prose, ledger totals MUST match identically.
3. **Chart fitness** ([`guides/chart-selection.md`](chart-selection.md)):
   - Opening -> Closing bridge / variance -> **Zero-baseline Waterfall** (or horizontal diverging bar if baseline dwarfs steps).
   - 2 states/targets across 3–10 entities -> **Ranked Horizontal Dumbbell / Connected Dot**, **Bullet**, or **Slopegraph**.
   - Multi-period trends/mix -> **Direct-labeled Multi-Line** or **Aligned Small Multiples** (AVOID dual-Y axes).
   - 2-var trade-off (Growth vs Margin, Cost vs Yield) -> **Labeled Scatter / Quadrant** + ref averages, zero label collisions.
   - Part-to-whole / exact multi-col -> **Stacked Horizontal Bar** or **Full-Width Tabular Ledger** (`tabular-nums`, opt inline sparkbars).
4. **Anti-duplicate-chart balance:** NEVER place 2 visually identical chart forms on same 1-page report (e.g. two horizontal blue/red diverging bars). Pair complementary encodings (diverging bar + vertical stem/lollipop, dumbbell, polar/radar factor profile, or ledger w/ micro-bars).
5. **Honest axes:** bar, column, waterfall MUST anchor at **`0`**; NEVER truncate bar axes.

## 2. Composable Aesthetic & Layout Menu (NEVER Clone One Layout)

Avoid repeating same cream-paper 5-KPI + 3-box skeleton. Pick/blend surface + skeleton to fit domain:

### A. Surface & Type
1. **Swiss Institutional Fact Sheet** (filings, fund memos, SaaS, benchmarks): `#FFFFFF`, `3px` `#0F172A`/`#1E3A8A` top band, geometric sans, `0.5–1px` rules, ultramarine/cobalt + cool slate.
2. **Magazine Editorial** (Economist/FT/annual reviews): warm ivory `#FAF8F4`, serif headlines + sans labels, muted teal/terracotta or burgundy/navy, narrative prose beside data.
3. **Modern Product & Ops Brief** (SaaS, e-commerce, marketplace, analytics): `#F6F7F9` + crisp-bordered `#FFFFFF` zones, grotesk sans, single accent (`#4F46E5` indigo / `#059669` emerald / `#0284C7` slate-blue) + neutral grays.
4. **Executive Dark-Header / Sidebar Brief** (industrial, aerospace, venture): flat matte charcoal `#111827` header or narrow left thesis (`<= 28%` area, ZERO gradients) + `#FFFFFF` canvas.

### B. Architectures
1. **Left-Thesis / Right-Canvas:** left `~32–36%` (headline, stacked KPIs, 3-bullet diagnosis, risks) | right `~64–68%` (1 hero visual over summary table).
2. **Hero-Top + Split-Bottom:** top `~52%` (header + inline masthead KPIs, NO separate KPI card row + full-width or 70/30 visual) | bottom `~48%` (dense ledger + side diagnostic/breakdown).
3. **Two-Panel Asymmetric:** `~65%` primary driver + `~35%` contrasting view above single-line reconciled table.
4. **Multi-Factor Variance Brief:** bridge + entity breakdown + multi-quarter trend; natural proportions (`aesthetics/chart-proportions.json`), NOT forced equal thirds.

## 3. Craft Hygiene

- Compact printable fit: `1440×900`, `scrollHeight <= 980px`, zero horizontal overflow (unless scrollable requested).
- Zero SaaS clutter: `box-shadow: none`, zero decorative multi-stop CSS gradients, zero unrequested `Print / Export PDF` buttons.
- Clean table rows (no ugly wrapping), `tabular-nums`, contrast & CVD (`aesthetics/visual-craft.md`).
- **Inline table micro-bar zero-baseline:** NEVER auto-sized bar beside variable-width digits in `justify-content: flex-end`. ALWAYS fixed-width 2-slot grid/flex track (e.g. `64px` bar track starting at exact `0` baseline, `leftSpread <= 2px`, + fixed-width right-aligned `tabular-nums` slot — enforced by `publication_gate.py`).

## 4. Verification Gate

Run offline Chrome checks & inspect `<qa_dir>/native.png`:

```sh
python3 scripts/publication_gate.py --mode report --html <path/to/report.html> --out-dir <qa_dir>
```

Checks: zero runtime/network errors, viewport fit, zero overlaps/clipping, zero truncated bar/waterfall axes, zero gradient/shadow/button clutter.

Offline reference: [FY 2025 operating review](../examples/report-studio/operating/index.html).
