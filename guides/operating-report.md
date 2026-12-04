# Operating reports · 经营报表

For a whole page, run the [page design loop](page-design-loop.md) before choosing a layout or visual theme. The operational data rules below still apply.

A manager needs to know **what changed, where to look, and whether the totals can be trusted**. Start with that decision, not a wall of KPIs. A lookup is still a direct answer; a handout for print is still a document. Use the smallest surface that finishes the job.

## One set of facts, several readings

1. Establish the reporting scope: calendar/fiscal period, fact grain, units and currency, cut-off, source and eligible dimensions. Name the comparison (H2 vs H1, not an unspecified “growth”). Do not call a month a real-time observation.
2. Define each metric once: numerator, denominator, aggregation, rounding for display and what a missing value means. Sum dollars and counts before computing ratios. A zero/unknown denominator produces **not available**, not 0%. A monthly rounded rate is not an exact count of returns.
3. Build one selected-period result. Drive KPI, narrative, ranks, subtitles, accessible text, visible rows and exported rows from it. Explain a view that cannot follow the filter: annual-only channels have **no H2 channel split**. Do not invent a cross-join between incompatible aggregates.
4. Difference is not size. To explain a change, rank **amount in period B minus amount in period A**; the largest current total need not be the largest contributor. Show ties; distinguish declines and offsetting changes. Contributions describe changes, not their causes.
5. Establish a reading order: decision or conclusion first; one primary view that explains it; an inspectable table with exact units and a download of that same scope. Filters that do nothing must not masquerade as active. Do not add a report builder, admin roles, or a data platform to solve one review.

## Before calling it done

Swap a leader without changing total; recompute the title, ranking, alternate text and export. Switch periods, reconcile rows to displayed totals at source precision, and reopen the CSV. Exercise an unavailable grain, absent column, zero denominator, and a negative change. Validate the final values, not just that the widgets exist. Use print/export only if it names the same period and grain. Guard publication artwork separately from an interactive operating report.

Offline reference: [FY 2025 operating review](../examples/report-studio/operating/index.html), using [original synthetic CSV files](../examples/report-studio/data/). See the operating example README for its regeneration path.
