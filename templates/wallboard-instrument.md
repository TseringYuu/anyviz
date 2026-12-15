# Instrument wallboard composition

Optional monitoring note. Fill BEFORE chart/theme/renderer/decoration; keep off-screen in working files.

| Decision | Fill from actual source |
| --- | --- |
| Audience & action | Watcher? 5s decision & distance? |
| System structure | Lead visual relation? Compare familiar read vs subject-specific structure (NOT transferable unchanged). |
| Dominant attention surface | ONE surface: top condition, affected object, observed time, freshness at glance. |
| Quantitative evidence | 1 encoding: unit, interval, scale, comparison basis. 2nd ONLY for distinct question. |
| Counterexample & at rest | Vary 1 named input -> headline/mark delta vs invariant? Still frame + text usable sans motion? |
| Scope & interaction | Stable object IDs; link marks/detail; label scope; keep unfiltered totals + reset; unlinked -> plain text. |
| Failure & truth | Cadence, timezone, provenance; distinguish stale/absent/quiet/unknown; real thresholds ONLY; disclose replay. |
| Reading hierarchy | Viewport & distance; semantic color ONLY for conditions + severity text; cut ornament BEFORE type. |

- **Ultrawide**: `zone -> question -> source/measure -> view -> native rect & safe insets`; header/content/footer split; state/crop of densest labels. NEVER count duplicate views as coverage.
- **Cross-zone & marks**: cross-zone -> local alt + reading degraded if split. Shape-sensitive mark -> renderer, expected geometry, measured states/viewports, failed screen-space checks. Note how viewer selects/locates/compares exact values sans guessing. Keep off-screen unless needed.
- **Materials**: source observation, asset, mount/layer, scale/crop rule, same-state on/off review, why earned, unverified views ([SVG materials](../guides/wallboard-svg-materials.md)).

### Optional machine-readable coverage

[Evidence coverage review](../guides/monitoring-wallboard.md#evidence-coverage-before-composition): add `wallboard_coverage` to [page design receipt](page-design-receipt.json) (working evidence ONLY).

| Array | Entry fields |
|---|---|
| `sources` | `id`, `provenance`, `grain`, `window`, `limits` |
| `inventory` | `id`, `source`, `role` (dim/measure/both), `definition` (units/population) |
| `judgments` | `id`, `question`, `fields` (inventory IDs), `scope`, `basis` (calc/denom/comp), `limit`, `disposition`, `reason`. Values: `lead`, `support`, `deferred`, `redundant` (+`covered_by`), `unsupported` (+`missing`; may cite partial inputs). |
| `links` | `from`, `to` (distinct retained), `keys` (shared source-field IDs), `effect`, `invariant`. Fixed scopes/roll-ups valid; `[]` ok (`>1` retained + `[]` -> top-level `no_links_reason` in `wallboard_coverage`). |
| `field_omissions` | `field` (inventory ID), `reason` for unused fields (`[]` ok; calc-only = covered). |

`python3 scripts/check_page_design.py RECEIPT --plan-only`: structural check ONLY (IDs, scopes, links, omissions) — NOT exhaustiveness, math, or equivalence (verify via real data + rendered counterexamples). NO mandated metric/template/layout counts.

### Optional machine-readable wall design

[Whole-wall direction & review](../guides/monitoring-wallboard.md#direct-the-whole-wall) (distinct from coverage): optional `wallboard_design` on receipt:

| Field | Describe |
|---|---|
| `native_viewport`, `reading_conditions` | Viewport ID, distance/scale, must-read content. |
| `direction`, `focal_zone` | Subject composition idea + focus zone ID. |
| `system` | Coordinated `rhythm`, `typography`, `materials`, `color_roles`. |
| `zones` | `id`, `job`, `space` (budget/constraints/gap), `encoding`, `reason`. `>=1` zone; `"no marks in this gap"` valid. |
| `treatments` | `purpose` (`data`/`transition`/`atmosphere`), `design`, `at_rest`, `reduced_motion`. `mapping` ONLY for `data` (MUST match top-level mapping). `[]` valid. |
| `critique` | Omit at plan time. Reviewed -> `status: observed`, native capture in `evidence`, notes: `silhouette`, `native_read` (space/corners/seams), `coherence` (jobs/grammar/forms), `resting` (change/reduced motion), `decision` (change+recheck or stop). Else `status: not-run`/`not-verified` + `reason`, NO observation notes. |

Same `check_page_design.py`: links observation to native capture ONLY — NOT aesthetics, inspection scope, or wall legibility. Basic receipts/older plans valid without it.

### Optional trial record and acceptance mode

[Focal trial](../guides/monitoring-wallboard.md#focal-composition-trial) -> `wallboard_trial` on receipt:

- `mode`: `composition` (new/changed focal) | `targeted` (local fix). Both: `thesis: {task, relation, first_view, proof}` + `checks`. `targeted` adds `unchanged` (why focal holds), omits `comparison`; 1 concept suffices.
- `composition` -> `comparison: {viewport, snapshot, prototypes}` (1 viewport, 1 fixture, `>=2` distinct concept IDs incl. chosen). Prototype: `concept`, `mechanism`, `observed` (trial proof, NOT skin). Approval needs distinct PNG `path` + `sha256` at viewport (omit in unrendered draft).
- `checks`: `checks.silhouette: {status, observed}` (headings/ornament dimmed); `checks.evidence_path: {status, mode, step, observed, invariant}` (`selection`|`event`|`static`); optional `checks.edge_cases: {status, cases, observed}` (`coincident`, `empty`/`zero_denom`, `long_numerals`, `tight_bottom_inset`). `status`: `pass`|`fail`|`unverified` + observation/missing. Log fail & post-fix recheck in `revision`.
- New compositions add `craft`: `crop_size` (2-elem px); `titles` (`zone`, `silhouette`, display/numeral `glyphs`; focal + 1 support role, else `solo_reason`); `material` (why intended/quieter depth wins); `insets` (bottom/side room incl. stress/fallback/focus); `copy` (moved/kept + why); `status` (`pass`|`fail`|`unverified`). Acceptance needs `captures: {intended, stripped}` (PNG `path` + `sha256`, same slice with/without depth, working evidence ONLY).
- `python3 scripts/check_page_design.py RECEIPT --wallboard-acceptance`: rejects missing captures, unobserved checks, unverified revisions; needs `wallboard_design` observed native critique. Existing receipts & `--plan-only` stay valid. Bookkeeping ONLY — NOT beauty/publish approval; MUST inspect pixels.

Reusing tokens **after** choosing composition -> generate `wallboard-tokens.css` (NEVER copy palette):

```sh
python3 scripts/wallboard_art.py --output wallboard-tokens.css
python3 scripts/wallboard_art.py --check --output wallboard-tokens.css
```

Link BEFORE component CSS (`var(--av-bg)`, `var(--av-fg)`, `var(--av-warning)`, `var(--av-font-mono)`). Checks values, contrast & drift ONLY — NOT composition; verify states & viewport separately.
