# Optional page-design receipt

Use this only when a whole page benefits from a design/evidence record. Simple answers and unchanged paper figures need no receipt. The JSON example is illustrative and intentionally unrendered.

```sh
python3 scripts/check_page_design.py receipt.json --plan-only
python3 scripts/check_page_design.py receipt.json --root path/to/evidence
```

The root defaults to the directory containing the receipt. Plan-only can omit both `evidence` and `revision`. Otherwise declare one evidence status per target viewport. `captured` needs a relative PNG path and supports optional lowercase SHA-256; dimensions use CSS viewport × declared device scale, rounded to the nearest pixel (ties up). Use a viewport-only screenshot, not a scrolling full-page capture. `not-run` and `not-verified` need a reason and no screenshot/hash claim. Locale uses supported language families with an optional script/region (e.g. `en-US`, `zh-Hans-CN`, `ja-JP`).

A recheck can be `{"viewport":"desktop","status":"observed","note":"At 1440 CSS px the longest label no longer wraps over its number."}` if that viewport has a capture; otherwise use `not-run` or `not-verified` with an explanation in the note. Record one bounded change or a specific stop reason. An observed recheck is still an author's statement.

The CLI checks structure, duplicate declarations, asset containment, IHDR dimensions, final IEND marker and optional digest; it neither renders nor decodes screenshot pixels. It does not evaluate the truth of data mappings, visually verify screenshot contents, tell whether a concept wins, or confer approval. A captured image can be unrelated to the claimed page. Check the real artifact separately.
