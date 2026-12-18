# Report Studio

**A complete document, not a chart floating on a blank canvas.** Six SVG charts in a three-page commerce report, with consistent type, units, captions, colors and explicit analytical limits.

[Open the live report](https://anyviz.aiware.store/examples/report-studio/) · [Download the PDF](report.pdf) · [Read the brief](PROMPT.md)

![The first page of the report](preview.png)

## Two delivery modes

- [**Operating review**](operating/index.html): offline FY/H1/H2 ledger with an exact weighted AOV, the selected monthly series, two explicitly different regional rankings, and a CSV that reconciles to the selected table. Annual-only channel totals are never reused as half-year facts.
- [**Publication edition**](index.html): the original fixed-fixture, three-page print-oriented story. Its six SVGs, page layout, PDF and Word deliverables remain unchanged. Do not reuse its authored baseline narrative with other inputs; use the operating review to test new numbers.

### Run the operating review

Open `operating/index.html` directly in a current browser. Keep its sibling CSS and JavaScript files together. No network, install or server is needed to inspect or export this example.

From the repository root:

```sh
python3 examples/report-studio/operating/build_data.py --check
node --test examples/report-studio/operating/model.test.cjs
```

After editing the authoritative CSVs under `data/`, run the same Python command without `--check` to regenerate the offline `data.js`. A single computed period view supplies the visible KPI, prose, SVG/accessibility description, rows and CSV. The region facet must reconcile exactly to monthly totals by half, and the channel facet to FY. A failed dimension stays unavailable rather than showing a blended or estimated result. Missing or invalid monthly records prevent the ledger and export. A zero order denominator produces “Unavailable” and a blank CSV AOV, not zero or infinity. Rounded return-rate observations do not support an aggregate return rate.

For optional Chromium-level verification, with Python Playwright and Chromium already installed:

```sh
python3 examples/report-studio/operating/browser.test.py --screenshots /tmp/anyviz-report-review
```

### Reproduce the publication edition

From the repository root, with Python 3 (standard library only):

```sh
python3 examples/report-studio/build.py
python3 -m http.server 8080
```

Open `http://localhost:8080/examples/report-studio/`. Choose **Print report**, select A4, enable background graphics, and turn off browser headers/footers. The committed PDF was exported with headless Chrome; a PDF exporter is not needed to rebuild the HTML and SVGs.

For a reproducible PDF export, install the optional `pypdf` package in your Python environment, then run:

```sh
python3 examples/report-studio/export_pdf.py
```

The exporter uses installed Chrome on macOS, or `google-chrome` on Linux. Set `CHROME_BIN` for another executable path. It renders each page separately and merges them to avoid browser pagination differences. It fails if any report page overflows. `pypdf` and Chrome are only needed for this optional PDF export, not for the HTML/SVG build.

## What's real, and what's illustrative?

All business data is **synthetic**. This is a deterministic, authored reference implementation following anyviz rules, not a recorded model benchmark, customer case study or proof of one-prompt generation. No baseline or improvement percentage is claimed. The example brief is a reusable prompt, not a fabricated generation transcript.

The generator reads the repository's actual Analytics theme. It follows [academic publication](../../skills/anyviz/guides/academic-publication.md), [legend layout](../../skills/anyviz/guides/legend-layout.md) and [chart selection](../../skills/anyviz/guides/chart-selection.md) guidance. Adaptations include a dark-blue editorial text color, direct labels and paired horizontal bars.

## Data contract

- `data/monthly.csv`: 12 synthetic months in FY 2025. Revenue is USD; orders are counts; gross margin, return rate and on-time rates are percentages. On-time rate is retained as an unused source field, not silently visualized.
- `data/channels.csv`: annual revenue by channel.
- `data/regions.csv`: regional revenue for H1 and H2.
- `build.py`: loads the CSVs, checks channel/regional reconciliation, computes annual orders and revenue, H2 growth and monthly average order value, then writes HTML and six standalone SVGs.

Revenue totals **$3,003,000** and orders total **34,790**. H2 revenue is **36.6%** greater than H1. Percent changes and channel shares are rounded. AOV = monthly revenue / monthly orders. The gross-margin 40% reference is illustrative, not an actual target.

## Publication decisions

| Question | Chart | Guardrail |
|---|---|---|
| How does revenue change? | Line with visible points | Truncated axis explicitly disclosed |
| How much per order? | Separate line chart | No dual axis or causal claim |
| Which channel is largest? | Ranked horizontal bars | Zero baseline; values and shares labeled |
| How do periods compare? | Paired horizontal bars | Identical baseline; period labels |
| How does margin change? | Line + dashed reference | Reference and truncated axis disclosed |
| How do returns change? | Line | Zero baseline; no implied causality |

The report keeps one caption and one source strategy. Every SVG has an accessible title, and the HTML images have descriptive alternatives. The PDF is three A4 pages with vector chart graphics. It is a visual export, not claimed as a fully tagged accessible PDF; use HTML and CSV for accessible data access.

## Verification

Rebuild with `python3 build.py`; inspect all three PDF pages after modifying layout. Check 390px and desktop widths, six loaded chart images, no horizontal page overflow, and totals reconciled by assertions. This sample does not require a CDN, network request, API key or charting-library installation to render.

## Editable Word edition

[Download the Word report](report.docx). Headings, narrative, captions and page layout are editable Word content. The six charts are embedded high-resolution PNGs, **not native editable Word charts**. This preserved edition and its authored prose belong to one identified input fixture. Use the operating review for changed data. SVG originals remain available for vector reuse.

With `python-docx` installed:

```sh
python3 examples/report-studio/export_docx.py
```

This uses the committed `charts/png/` images. To refresh the same baseline edition, run `build.py`, refresh its images with the optional `export_chart_png.cjs` helper (requires Playwright and Chrome), then regenerate Word. Publishing a new fixture as a different edition requires reauthoring captions, reviewing the narrative and rebaselining the proof; bypassing the fixture check is not a supported update:

```sh
node examples/report-studio/export_chart_png.cjs
python3 examples/report-studio/export_docx.py
```

The Word edition is designed for three A4 pages and was rendered with LibreOffice for visual checks. Word versions and font substitutions may slightly change pagination. It retains the same six figures and disclosures as the HTML/PDF edition, with prose adapted to editable document flow.
