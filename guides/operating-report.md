# Operating reports · 经营报表引导

A decision-maker needs to know **what changed, why it happened, where risk sits, and whether every number reconciles**. This guide helps non-specialists choose the **right chart forms, accounting hygiene, and bespoke editorial layout** for their specific business data — **NOT** one fixed "house template." Two reports from different industries should feel like tailored publications from completely different design studios, sharing only data truth and craft rigor.

Verify standalone HTML reports with `scripts/publication_gate.py --mode report` to catch objective defects (overflow, text overlaps, truncated bar axes, broken layout) without constraining your creative direction.

---

## 1. Accounting truth & chart-fitness invariants (never compromise)

1. **Declare scope once**: reporting period, comparison basis (actual vs standard, QoQ, YoY, plan), currency/units, fact grain, and provenance clearly in the header/footer.
2. **Reconcile one set of facts**: sum numerators and denominators before computing ratios or weighted averages. A zero or unknown denominator yields **not available**, never `0%`. Headline figures, charts, prose, and ledger totals MUST reconcile identically.
3. **Choose the right chart for the question** (read [`guides/chart-selection.md`](chart-selection.md)):
   - *Opening → Closing bridge or factor variance*: **Zero-baseline Waterfall Bridge** (or horizontal diverging bar of signed contributions when the baseline dwarfs small steps!).
   - *Comparing 2 states/targets across 3–10 entities*: **Ranked Horizontal Dumbbell / Connected Dot Plot**, **Bullet Chart**, or **Slopegraph**.
   - *Comparing multi-period trends or mix*: **Direct-labeled Multi-Line** or **Aligned Small Multiples** (avoid misleading dual-Y-axis lines!).
   - *Two-variable efficiency / portfolio trade-off (e.g. Growth vs Margin, Cost vs Yield)*: **Clean Labeled Scatter / Quadrant Plot** with reference averages and zero label collisions.
   - *Part-to-whole composition or exact multi-column comparison*: **Stacked Horizontal Bar** or **Full-Width Tabular Ledger** with `tabular-nums` and optional inline sparkbars.
4. **Visual rhythm & anti-duplicate-chart balance**: avoid placing two visually identical chart forms on the same single-page report (for example, two horizontal blue/red diverging bar charts side-by-side or diagonally). Even when both sub-datasets show positive/negative deviations, pair complementary truthful encodings — such as a horizontal diverging bar chart paired with a vertical stem/lollipop plot, dot-range/dumbbell chart, polar/radar factor profile, or an integrated tabular ledger with inline micro-bars — so visual weight stays balanced across the page.
5. **Honest axes**: bar, column, and waterfall lengths MUST anchor at **`0`**; never truncate a bar axis to exaggerate a small percentage shift.

---

## 2. Composable layout & aesthetic menu (choose what fits the domain — NEVER clone one layout!)

Aesthetics are subjective — pick or blend the **surface aesthetic** and **page architecture** that genuinely fits the industry, audience, and data shape (avoid repeating the same cream-paper 5-KPI + 3-box skeleton on every report!):

### A. Surface & Typographic Directions (pick one or customize to brand)
1. **Swiss Institutional Fact Sheet** *(financial filings, fund quarterly memos, SaaS metrics, engineering benchmarks)*: crisp cold white (`#FFFFFF`), bold `3px` jet-black or deep-navy top band (`#0F172A` / `#1E3A8A`), geometric sans-serif throughout, ultra-crisp `0.5–1px` grid rules, ultramarine/cobalt + cool slate palette.
2. **Magazine Editorial Narrative** *(Economist / FT / annual strategy reviews)*: warm archival ivory (`#FAF8F4`), serif headlines paired with clean sans labels, subtle muted teal/terracotta or burgundy/navy inks, generous narrative prose integrated beside data.
3. **Modern Clean Product & Ops Brief** *(SaaS growth, e-commerce, marketplace, product analytics)*: cool alabaster tint (`#F6F7F9`) with crisp border-defined white zones (`#FFFFFF`), modern grotesk sans typography, single vibrant brand voice (indigo `#4F46E5`, emerald `#059669`, or slate-blue `#0284C7`) with clean neutral grays.
4. **Executive Dark-Header / Sidebar Brief** *(industrial, aerospace, venture portfolio)*: flat matte charcoal (`#111827`) compact header bar or narrow left thesis column (`<=28%` area, zero cheap gradients) paired with crisp white analytical canvas.

### B. Structural Architectures (let the data's focal story pick the skeleton!)
1. **Left-Thesis / Right-Canvas Asymmetric Split (Magazine / Consulting Style)**:
   - Left `~32–36%` column: bold decision headline, vertical stacked KPI callouts, concise 3-bullet executive diagnosis, and key risks.
   - Right `~64–68%` column: 1 dominant hero analytical visualization (e.g., portfolio quadrant scatter, 8-quarter small-multiples grid, or waterfall bridge) stacked cleanly over a compact reconciled summary table.
2. **Hero-Top + Split-Bottom Institutional Sheet (Swiss Fact-Sheet Style)**:
   - Top `~52%`: crisp institutional header + 1 large full-width or 70/30 primary visual + inline KPIs integrated into the masthead (no separate KPI card row!).
   - Bottom `~48%`: full-width high-density financial/operational ledger paired with a side diagnostic chart or regional breakdown.
3. **Two-Panel Asymmetric Diagnostic (65/35 + Ledger)**:
   - Ideal when 1 primary driver story needs deep space (`~65%` width) alongside 1 contrasting comparison (`~35%` width) above a single-line reconciled table.
4. **Single-Page Multi-Factor Variance Brief**:
   - Use when the data specifically centers on an additive variance bridge + entity breakdown + multi-quarter trend; size panels to their natural proportions (`aesthetics/chart-proportions.json`), NOT forced equal thirds.

---

## 3. Craft hygiene (objective anti-slop guardrails)

- Keep standalone executive briefs compact and printable (`1440×900`, `scrollHeight <= 980px`, zero horizontal overflow) unless a multi-page scrollable dashboard was explicitly requested.
- Avoid generic SaaS admin clutter on static briefs: zero heavy drop-shadow KPI card walls (`box-shadow: none`), zero decorative multi-stop CSS background gradients, zero unrequested `Print / Export PDF` toolbar buttons.
- Ensure every table row fits cleanly without ugly line-wrapping, all numerals use `tabular-nums`, and contrast/colorblind readability holds (`aesthetics/visual-craft.md`).
- **Inline table micro-bar zero-baseline alignment**: whenever a table column displays inline mini-bars beside numeric values (e.g., weight `%` or contribution `bps`), NEVER place an auto-sized bar next to variable-width digits inside `justify-content: flex-end` (which makes bar left edges zig-zag between `+112 bps` and `+84 bps`!). Always use a **fixed-width 2-slot grid/flex track** (e.g., fixed `64px` bar track where every row's bar starts at the exact same `0` baseline `leftSpread <= 2px`, paired with a fixed-width right-aligned `tabular-nums` value slot — enforced automatically by `publication_gate.py`).

---

## 4. Verification gate

Run offline Chrome checks before handoff and visually inspect `<qa_dir>/native.png`:

```sh
python3 scripts/publication_gate.py --mode report --html <path/to/report.html> --out-dir <qa_dir>
```

The gate checks only objective craft & data integrity: zero runtime/network errors, viewport fit, zero text overlaps or clipping, zero truncated bar/waterfall axes, and zero decorative gradient / drop-shadow / button clutter. It intentionally leaves your layout architecture, typography, and color identity free to fit the subject.

Offline interactive multi-period reference: [FY 2025 operating review](../examples/report-studio/operating/index.html).
