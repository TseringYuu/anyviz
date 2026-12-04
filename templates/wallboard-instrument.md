# Instrument wallboard composition

Optional short note for the monitoring branch. Fill it before choosing a chart, theme, renderer or decorative treatment. Keep it with the work, not on the screen.

| Decision | Fill from actual source |
| --- | --- |
| Audience and action | Who is watching? What must they decide in five seconds, and from how far? |
| System structure | Which actual relation can organize the lead visual? Compare a familiar read with a structure that would not transfer unchanged to another subject. |
| Dominant attention surface | Select one. Put highest-priority condition, affected object, observed time and freshness in that first glance. |
| Quantitative evidence | Define one encoding, its unit, interval, scale and comparison basis. Pick a second only if answering a distinct question. |
| Counterexample and at rest | Change one named input: what changes in the headline and mark, and what stays fixed? Which still frame and text answer work without temporal treatment? |
| Scope and interaction | Name stable object IDs, link relevant marks/detail, label selected scope, keep unfiltered totals visible and offer reset; if nothing links use simple text. |
| Failure and truth | Confirm cadence, timezone and provenance. Distinguish stale, absent, quiet and unknown. Use real supplied thresholds only; disclose any replay. |
| Reading hierarchy | Set target viewport and distance; reserve semantic color for conditions, give severity text, cut decoration before reducing type. |

For an ultrawide wall, append a short table of zone → operator question → source/measure → view → native rectangle and safe insets. Record the header/content/footer allocation separately, as well as the exact state and crop where you inspected the most crowded labels. Do not count repeated views of the same answer as coverage.

For each proposed cross-zone plot, add a local alternative and the reading that would measurably get worse if split. For every shape-sensitive mark, note renderer, expected geometry, states/viewports measured and any failed screen-space observation. Record how a viewer selects or locates evidence, compares it and gets exact values without guessing. Keep these notes out of the screen itself unless the viewer needs them.

When materials are used, record source observation, asset name, mount point/layer, scale/crop rule and same-state on/off review results. Note why each material earns its place and any unverified view. See [SVG materials](../guides/wallboard-svg-materials.md).

### Optional machine-readable coverage

For an auditable [evidence coverage review](../guides/monitoring-wallboard.md#evidence-coverage-before-composition), add a `wallboard_coverage` object to the [page design receipt](page-design-receipt.json). Keep it in working evidence; the viewer need not see the whole investigation.

| Array | Entry fields |
|---|---|
| `sources` | `id`, `provenance`, `grain`, `window`, `limits` |
| `inventory` | `id`, `source` (source ID), `role` (e.g. dimension, measure or both), `definition` (including units or population when relevant) |
| `judgments` | `id`, `question`, `fields` (inventory IDs), `scope`, `basis` (calculation, denominator or comparison), `limit`, `disposition`, `reason`. Use `lead`, `support`, `deferred`, `redundant` (add `covered_by`: retained judgment ID) or `unsupported` (add `missing`: evidence needed). Unsupported candidates may reference the partial inputs that exist. |
| `links` | `from`, `to` (distinct retained judgment IDs), `keys` (source-field IDs cited on both sides), `effect`, `invariant`. Fixed scopes and roll-up links are as valid as interactions. Use an empty array if there are none; if multiple judgments are retained, add top-level `no_links_reason` inside `wallboard_coverage`. |
| `field_omissions` | `field` (inventory ID), `reason` for every inventoried field not used by retained judgments. It may be empty. A field used in a computation is covered even if it isn't displayed separately. |

Run `python3 scripts/check_page_design.py RECEIPT --plan-only`. It checks IDs, scopes as recorded, links and omissions for structural completeness, not whether the input inventory is exhaustive, the math is correct or two judgments are equivalent. Use actual data and rendered counterexamples for those checks. This does not require a certain number of visible metrics, templates or layouts.

### Optional machine-readable wall design

The [whole-wall direction and rendered review](../guides/monitoring-wallboard.md#direct-the-whole-wall) are distinct from coverage. To keep a reproducible plan and review, optionally add `wallboard_design` to the page design receipt:

| Field | Describe |
|---|---|
| `native_viewport`, `reading_conditions` | Declared viewport ID, intended distance/scale and what must be read from there. |
| `direction`, `focal_zone` | A subject-specific composition idea and the ID of its focus. |
| `system` | `rhythm`, `typography`, `materials`, `color_roles` working together across the wall. |
| `zones` | A list of `id`, `job`, `space` (screen budget, constraints or intentional gap), `encoding` and `reason`. A plan may use one zone or many; “no marks in this gap” is valid. |
| `treatments` | A list of salient visual treatments, including motion if any: `purpose` (`data`, `transition` or `atmosphere`), `design`, `at_rest`, `reduced_motion`. Use `mapping` only for purpose `data`; it must exactly name a mapping field from the top-level receipt. An empty list is valid. |
| `critique` | Omit at planning time. For a completed review record `status: observed` with native-view capture in `evidence`, plus actual notes on `silhouette`, `native_read` (space, corners, seams if applicable), `coherence` (jobs, visual grammar and forms), `resting` (incl. change/reduced motion where applicable), and `decision` (what you changed and rechecked, or why you stopped). Otherwise use `status: not-run` or `not-verified` and `reason` without observation notes. |

Use the existing `check_page_design.py` command. The checker links a claimed observation to a declared native capture; it cannot judge its aesthetic quality, scope of human inspection, or legibility on a physical wall. The basic receipt and older wall plans remain valid without this optional object.

### Optional trial record and acceptance mode

Use the [focal trial](../guides/monitoring-wallboard.md#focal-composition-trial) in the work itself. To keep a checkable record, add a `wallboard_trial` object to the existing page receipt:

- `mode`: `composition` for new work or changed focal behavior, or `targeted` for a local fix. Both record `thesis: {task, relation, first_view, proof}` and `checks` below. A targeted fix adds `unchanged` describing why the existing focal path still applies and omits `comparison`; one existing concept is enough.
- For `composition`, `comparison: {viewport, snapshot, prototypes}` uses one declared viewport and one fixture. List at least two different existing concept IDs including the chosen one; each prototype records `concept`, `mechanism` and `observed` (what the trial showed, not just a preferred skin). For approval, include different `path` and `sha256` PNGs at that viewport. Leave those fields out in a draft that has not rendered.
- `checks.silhouette: {status, observed}` records the chosen, rendered wall with headings/ornament de-emphasized. `checks.evidence_path: {status, mode, step, observed, invariant}` uses `selection`, `event` or `static`. Optional `checks.edge_cases: {status, cases, observed}` records rendered negative/edge checks (`coincident` marks, `empty`/`zero_denom`, `long_numerals`, `tight_bottom_inset`). Report `pass`, `fail` or `unverified` and the concrete observation or missing evidence. Use the existing `revision` to record the failure and the observed repeat after a fix.
- New compositions add `craft`: `crop_size` is the shared two-element PNG pixel size; `titles` lists existing design zone IDs (`zone`) with their `silhouette` and actual display/numeral `glyphs`. Include the focal and one distinct support role when present; a genuinely single-role slice gives a `solo_reason`. Record `material` (why intended or quieter depth wins), `insets` (the observed bottom/side room, including stress/fallback/focus as applicable), `copy` (what moved or stayed and why), and `status` (`pass`, `fail` or `unverified`). For acceptance include `captures: {intended, stripped}`, each with PNG `path` and `sha256`, showing the same slice with/without the depth decision. Keep captures in working evidence only.
- Run `python3 scripts/check_page_design.py RECEIPT --wallboard-acceptance` to reject missing captures, unobserved checks, or an unverified revision. It requires an observed native critique from `wallboard_design`. Existing receipts and `--plan-only` remain usable. This is an evidence bookkeeping check, not a beauty metric or authorization to publish. Pixels still have to be inspected.

If reusing the existing instrument tokens **after** choosing the composition, generate `wallboard-tokens.css` rather than copying a palette:

```sh
python3 scripts/wallboard_art.py --output wallboard-tokens.css
python3 scripts/wallboard_art.py --check --output wallboard-tokens.css
```

Link the file before component CSS. Use e.g. `var(--av-bg)`, `var(--av-fg)`, `var(--av-warning)` and `var(--av-font-mono)`. The resolver checks supported token values, baseline contrast and token drift, not whether the chosen composition works. Check the finished states and target viewport separately.
