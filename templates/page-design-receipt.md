# Optional page-design receipt

Use ONLY for whole pages needing design/evidence record (NOT simple answers / unchanged paper figures). JSON sample: illustrative, unrendered.

```sh
python3 scripts/check_page_design.py receipt.json --plan-only
python3 scripts/check_page_design.py receipt.json --root path/to/evidence
```

- `--root` defaults to receipt dir; `--plan-only` omits `evidence` & `revision`.
- Evidence (1/target viewport): `captured` -> relative PNG path + optional lowercase SHA-256, px = `CSS viewport × device scale` (nearest px, ties up), viewport-only (NEVER scrolling full-page). `not-run`/`not-verified` -> `reason` ONLY, NO screenshot/hash.
- Locale: language family + optional script/region (`en-US`, `zh-Hans-CN`, `ja-JP`).
- Recheck: `{"viewport":"desktop","status":"observed","note":"At 1440 CSS px the longest label no longer wraps over its number."}` ONLY if captured; else `not-run`/`not-verified` + note reason. Log 1 bounded change or stop reason; observed = author claim.
- CLI checks ONLY: structure, duplicate declarations, asset containment, PNG IHDR dims, final IEND, optional digest. Does NOT render/decode pixels, verify mappings, inspect screenshots, pick winner, or approve (capture may be unrelated -> inspect real artifact separately).
