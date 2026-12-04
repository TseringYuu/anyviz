#!/usr/bin/env python3
"""Optional Chromium smoke: actual UI, offline file links, accessibility and download."""
import argparse
import csv
import os
import shutil
import tempfile
from pathlib import Path

from playwright.sync_api import sync_playwright

root = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--chromium', default=os.getenv('CHROMIUM_BIN') or shutil.which('chromium'))
parser.add_argument('--screenshots', type=Path)
args = parser.parse_args()
if args.screenshots:
    args.screenshots.mkdir(parents=True, exist_ok=True)

with sync_playwright() as driver:
    browser = driver.chromium.launch(**({'executable_path': args.chromium} if args.chromium else {}))
    ctx = browser.new_context(viewport={'width': 1440, 'height': 1000}, offline=True,
                              reduced_motion='reduce', accept_downloads=True)
    page = ctx.new_page()
    errors, requests = [], []
    page.on('pageerror', lambda err: errors.append(str(err)))
    page.on('request', lambda req: requests.append(req.url))
    page.goto((root / 'index.html').as_uri())
    assert page.locator('#revenue').inner_text() == '$3,003,000'
    assert page.locator('#aov').inner_text() == '$86.32'
    assert page.locator('#ledger-rows tr').count() == 12
    assert page.get_by_role('img', name='Full year 2025 monthly revenue', exact=False).count() == 1
    assert 'Direct' in page.locator('#channel-rank li').first.inner_text()
    if args.screenshots:
        page.screenshot(path=args.screenshots / 'operating-fy-desktop.png')

    page.get_by_role('radio', name='Full year').focus()
    page.keyboard.press('ArrowRight')
    assert page.get_by_role('radio', name='H1', exact=False).is_checked()
    assert page.locator('#revenue').inner_text() == '$1,269,000'
    page.keyboard.press('ArrowRight')
    assert page.get_by_role('radio', name='H2', exact=False).is_checked()
    assert page.locator('#revenue').inner_text() == '$1,734,000'
    assert page.locator('#aov').inner_text() == '$89.01'
    assert page.locator('#ledger-rows tr').count() == 6
    assert page.locator('#ledger-rows th').first.inner_text() == 'Jul'
    assert page.locator('#ledger-rows th').last.inner_text() == 'Dec'
    assert 'Jul $249,000' in page.locator('#trend-svg-desc').text_content()
    assert 'Jan' not in page.locator('#trend-svg-desc').text_content()
    assert 'North ($540,000)' in page.locator('#region-claim').inner_text()
    assert 'West (+$130,000)' in page.locator('#delta-claim').inner_text()
    assert 'annual only' in page.locator('#channel-claim').inner_text()
    assert page.locator('#channel-rank li').count() == 0
    assert 'Second half 2025: revenue $1,734,000' in page.get_by_role('status').inner_text()
    with page.expect_download() as download:
        page.get_by_role('link', name='Download selected CSV').click()
    assert download.value.suggested_filename == 'anyviz-commerce-2025-h2.csv'
    with Path(download.value.path()).open(newline='') as f:
        rows = list(csv.DictReader(f))
    table_data = [row.locator('td').all_text_contents() for row in page.locator('#ledger-rows tr').all()]
    assert len(rows) == len(table_data) + 1
    for row, values in zip(rows[:-1], table_data):
        assert row['period'] == 'H2'
        assert values[0] == '$' + format(int(row['revenue_usd']), ',')
        assert values[1] == format(int(row['orders']), ',')
        assert values[2] == '$' + row['weighted_aov_usd']
    assert rows[-1] == {'period':'H2','month':'TOTAL','revenue_usd':'1734000','orders':'19480','weighted_aov_usd':'89.01'}
    assert sum(int(row['revenue_usd']) for row in rows[:-1]) == int(rows[-1]['revenue_usd'])
    for w in [1440, 390, 320]:
        page.set_viewport_size({'width': w, 'height': 900})
        page.wait_for_function('document.querySelector("#trend-chart svg").viewBox.baseVal.width === Math.max(240, document.querySelector("#trend-chart").clientWidth)')
        assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
        if args.screenshots and w in [1440,390]:
            page.screenshot(path=args.screenshots / f'operating-h2-{w}.png', full_page=True)
    page.emulate_media(media='print')
    assert page.locator('#snapshot-period').is_visible()
    assert 'Second half 2025 / Jul–Dec 2025' in page.locator('#snapshot-period').inner_text()
    assert not page.locator('.control-strip').is_visible()
    page.emulate_media(media='screen')
    assert not errors, errors
    assert not any(x.startswith(('http://', 'https://')) for x in requests), requests

    # Make a disposable offline fixture with swapped channel rank and amended ledger periods.
    with tempfile.TemporaryDirectory() as temp:
        probe = Path(temp)
        for file in ['index.html', 'ledger.css', 'ledger.js', 'data.js', 'model.js']:
            shutil.copy(root / file, probe / file)
        fixture = probe / 'data.js'
        fixture.write_text(fixture.read_text() + """
const channels = globalThis.anyvizReportData.channels;
[channels[0].revenue_usd, channels[1].revenue_usd] = [channels[1].revenue_usd, channels[0].revenue_usd];
""")
        page.goto((probe / 'index.html').as_uri())
        page.get_by_role('radio', name='Full year').check()
        assert 'Marketplace ($1,261,200, 42.0%' in page.locator('#channel-claim').inner_text()
        assert 'Marketplace' in page.get_by_role('list', name='Full-year channel revenue', exact=False).get_by_role('listitem').first.inner_text()
        fixture.write_text(fixture.read_text() + 'globalThis.anyvizReportData.monthly.pop();\n')
        page.reload()
        assert 'monthly ledger is incomplete' in page.get_by_role('alert').inner_text()
        assert not page.locator('#report').is_visible()
        assert page.locator('#csv-link').get_attribute('href') is None
    Browser = browser.version
    browser.close()
    print(f'Chromium {Browser}: offline render, keyboard period selection, a11y, DOM/CSV reconciliation, reassignment and missing-data failure passed.')
