# Same Data, Different Work

Decision rules, NOT keyword matching; match user language. Data: [synthetic FY 2025 working data](../examples/report-studio/data/) (non-real).

| Question | Output |
|---|---|
| "Annual revenue?" | Single answer: **$3,003,000 (FY 2025)**. NO chart. |
| "Exact monthly values to reconcile?" | 12-row month/USD table + CSV. Line alone CANNOT answer. |
| "How did the year unfold?" | Labeled monthly line (`$184k` Jan -> `$336k` Dec); NO dashboard. |
| "How far ahead is largest channel?" | Ranked zero-based horizontal bars if spread matters; 1-line answer if name ONLY. Compute rank & ties from input. |
| "Top H2 region? Biggest H2 vs H1 gain?" | North H2 (`$540k`); West gain (`+$130k`, North `+$129k`). Distinct metrics; aggregates DO NOT prove causation. |
| "Operating review + H2 reconciliation." | Scoped report: definitions, contributions, rows, export. H2 USD `$1,734,000`. Annual-only channel facts CANNOT filter to H2. |
| "What's happening now? 5-min warnings." | Monthly file CANNOT answer. Offer dated snapshot; request timestamped feed + threshold. Synthetic monitor = labeled replay ONLY. |
| "One figure for two-column paper." | Publication figure at physical size w/ units, caption, source, redundant encodings. DO NOT expand to web report. |

Reference outputs = hand-authored deterministic specimens, NOT model recordings or proof every agent follows skill.
