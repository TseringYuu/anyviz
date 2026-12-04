# Same data, different work

Use these examples as decisions, not a list of words to match. Infer the requested destination in the user's language. Start from the [synthetic FY 2025 working data](../examples/report-studio/data/); none of it comes from real customers.

| Actual question | Appropriate response |
|---|---|
| “What was annual revenue?” | One answer: **$3,003,000 (FY 2025)**. The user did not ask for a chart. |
| “What were the exact monthly values so I can reconcile them?” | A 12-row month / USD table; give the matching CSV. A line chart alone cannot answer this. |
| “How did the year unfold?” | A labeled monthly revenue line, $184k in January to $336k in December; no dashboard needed. |
| “How far ahead is the largest channel?” | Ranked, zero-based horizontal bars when the spread matters; a one-line answer when only the name is needed. Compute ordering and ties from the input. |
| “Which region sold the most in H2? Which added the most vs H1?” | North leads H2 sales at $540k. West leads incremental dollars at +$130k, North +$129k. These are different measures. Aggregate facts do not establish a cause. |
| “Prepare this for the operating review; I need the H2 reconciliation.” | A scoped report with definition, contributions, rows and export. H2 USD $1,734,000. Annual-only channel facts cannot be filtered to H2. |
| “What's happening right now? We need five-minute warnings.” | This monthly file cannot answer. Offer a dated snapshot; request timestamped observations and the threshold. Use the separate synthetic monitor solely as a labeled replay. |
| “I need one figure for a two-column paper.” | Produce a publication figure at the requested physical size, with meaningful units, caption, source and redundant encodings. Do not expand it into a web report. |

Reference outputs are hand-authored, deterministic examples. They are not recordings of model generations or evidence that every agent follows the skill.
