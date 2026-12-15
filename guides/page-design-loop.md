# Page Design Loop

**Use**: build purposeful, hierarchical, usable full pages (reports, monitoring wallboards, interactive explainers, data showcases). **Skip**: direct answers, plain tables, single charts, standalone print figures. Accuracy, accessibility, units, and scope NEVER yield to aesthetics.

## 1. Write 1-Sentence Reader Task

In working notes: `"[Reader] on [screen/moment/language] uses [grain, window, measures + units] to decide [one decision]; data cannot prove [boundary]."` Use smallest verified fact when uncertain; NEVER ask user to pick fonts. Define observable quality criterion (e.g. operator spots fault asset before reading log); NEVER equate render speed with human comprehension.

## 2. Sketch 2 Distinct Reading Paths, Pick 1

Skip themes first. Write 1 line per option (`first glance -> second glance -> verify/act` + which spatial relation carries data), then compare trade-offs. Options MUST differ **structurally** (anchor, comparison axis, reveal order, or action) — NOT light/dark swap, left-right flip, or font swap.

Ask directly:
- Finding **one entity** or comparing **many**? (One -> attach proof to object; many -> shared baseline, aligned small multiples, or ordered table.)
- Natural plane = time, geo, threshold, order, network, or text? NO map without geo; NO invented history from single snapshot.
- Strip borders, colors, giant numbers -> does first glance still reveal target relation? If reduced to interchangeable widgets, fix layout—NOT decoration.

Pick 1 (`Use A because...; drop B because...; cut...`). Tie -> pick one needing less explanation. Build ONE final artifact.

**Wallboards ONLY**: run [evidence coverage](monitoring-wallboard.md#evidence-coverage-before-composition) before sketching (NO default KPI wall). Compare conventional reading vs subject-structured plan via [compose before styling](monitoring-wallboard.md#compose-before-styling) (counterexamples + first-glance check); tie -> pick non-interchangeable subject structure. New wall / focal change -> run [focal composition trial](monitoring-wallboard.md#focal-composition-trial) on 2 compact prototypes (local edits retest affected read only). Draft [whole-wall sketch](monitoring-wallboard.md#direct-the-whole-wall) + execute [SVG materials pass](wallboard-svg-materials.md) (extract subject -> build & mount real assets). Ultrawide/multi-panel -> [ultrawide branch](monitoring-wallboard.md#explicit-ultrawide-or-multi-panel-walls).

## 3. Bind Visual Decisions to Data

- **Hero carries judgment, NOT wallpaper**: declare `field -> visual channel -> unit, baseline/denominator, range, missingness`. Non-data intensity/arc/texture/area/direction MUST NOT imply risk or change; categorical colors NEVER mimic quantitative scales; direct-label key comparisons.
- **One material & typographic voice with hierarchy**: justify from audience/environment/artifact. State/selection accents MUST reflect fact; optional wallboard atmosphere MUST NOT compete with readings. Dark, light, colorful, or restrained all valid; decoration MUST NOT look like extra measurement.
- **Focused interaction**: every click/filter solves one job; declare linked fields and global-vs-selected denominator; drive charts, prose, alt text, and export from ONE reconciled state. Zero interaction > fake buttons.
- **Real viewing conditions**: design for target viewport, distance, script/font glyph fallback (HTML/SVG/Canvas/export can diverge), small screens, `prefers-reduced-motion`, offline needs.

## 4. Render & Inspect Pixels (NEVER Imagine)

Build minimal real render; capture at target viewport + narrow/alternate width; **open actual PNGs**. Interactive pages: execute 1 conclusion-changing action or fault path. Verify screen-reader text, values, provenance, and rendered glyphs (CSS font list != proof). No browser -> deliver runnable build marked `unrendered / visually unverified`; NEVER fake pass.

Check thumbnail AND 1:1 full scale:
1. Where does first glance land? Answers reader task, or hits logo/ornament/unlabeled giant number?
2. Lead contrast/anomaly legible in place? Scale, missingness, provenance, scope unobstructed?
3. Swap topic labels -> page still works identically? If yes, lacks domain structure; conversely, does novelty obscure reading?
4. Narrow width, target language, long labels, fault states -> any clipping, low contrast, overlap, dead controls?

**Wallboards ONLY**: run [verify intended surface](monitoring-wallboard.md#verify-the-intended-surface) (overview silhouette -> 1:1 edges/seams/zones -> motion vs reduced-motion order -> local mark geometry + split-span counterexample).

## 5. Fix Worst Defect Only, Re-Inspect

Priority: **data/state errors -> entry judgment & reading order -> detail polish**. Log concrete observations (`"390px duplicate legend clips readout"`, NOT `"needs polish"`), fix, and re-verify under identical conditions. Max 2 visual passes (engineering/correctness fixes exempt); if clean, stop with pixel evidence; if still failing, report limitation honestly.

Keep receipt concise (do NOT bloat final deliverable with checklist prose). For handoffs/audits, use `templates/page-design-receipt.json` + `python3 scripts/check_page_design.py RECEIPT [--plan-only]` (verifies structure/evidence, NOT taste or data honesty).
- Wallboard optional receipt fields: `wallboard` (`reference_concept`, `subject_concept`, `source_relation`, `lead_mapping`, `counterfactual.{input_change,expected_change,expected_invariant}`, `resting_readout`); `wallboard_coverage` ([schema](../templates/wallboard-instrument.md#optional-machine-readable-coverage)); `wallboard_design` ([schema](../templates/wallboard-instrument.md#optional-machine-readable-wall-design)).
