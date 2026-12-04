# Commerce ledger

Open [index.html](index.html) in a browser; keep the four sibling runtime assets next to it. No server, package installation, CDN or account is needed. All business data is simulated calendar FY 2025.

Choose FY/H1/H2. Inspect the period revenue, order count and weighted AOV; a monthly trend; regional size versus change; exact rows; and a CSV of the same selection (including a clearly labeled total). Channels are annual-only and are withheld for half-year selections. This fixture does not contain exact returned-order counts, so it does not compute a period return rate. Regional changes always compare both halves; they are labeled separately and do not establish causation.

The three authoritative files are in [../data/](../data/). This bounded example accepts 12 unique Jan–Dec rows, whole nonnegative USD and order counts. It computes ratios once from summed inputs, rounding the display to cents. It is not a generic uploader, FX converter, live agent, or fiscal-calendar engine. `data.js` is an offline serialization, not a second manually maintained dataset.

From this directory:

```sh
python3 build_data.py --check    # verify the shipped serialization
python3 build_data.py            # rebuild after editing your copy of the CSVs
node --test model.test.cjs       # no external dependencies
```

For optional browser QA use `browser.test.py --chromium PATH --screenshots DIR` with Python Playwright and an installed Chromium; browser testing is not required to view the ledger. The original [publication edition](../index.html) is separate: its text, SVGs, PDF and Word are authored for a fixed FY 2025 fixture. Choose the operating report when values change. See [the reading room](../../index.html) for a separate operational monitoring reference.
