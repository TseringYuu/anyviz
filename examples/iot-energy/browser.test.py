#!/usr/bin/env python3
"""Optional Chromium success, stale, recovery and no-data verification on file://."""
import argparse
import os
import shutil
import time
from pathlib import Path
from playwright.sync_api import sync_playwright
import json
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument('--chromium', default=os.getenv('CHROMIUM_BIN') or shutil.which('chromium'))
parser.add_argument('--screenshots', type=Path, help='Optional directory for verification PNGs')
args = parser.parse_args()
source = Path(__file__).resolve().with_name('index.html').as_uri()
def capture(page, name, **kwargs):
    if args.screenshots:
        args.screenshots.mkdir(parents=True, exist_ok=True)
        page.screenshot(path=args.screenshots / name, **kwargs)
with sync_playwright() as p:
    b = p.chromium.launch(**({'executable_path': args.chromium} if args.chromium else {}))
    page = b.new_page(viewport={'width':1920,'height':1080}, reduced_motion='reduce', offline=True)
    errors, external = [], []
    page.on('pageerror',lambda error: errors.append(str(error)))
    page.on('request',lambda req: external.append(req.url) if req.url.startswith(('http:', 'https:')) else None)
    began = time.monotonic()
    page.goto(source)
    page.wait_for_function("document.querySelector('#incident-severity').textContent === 'critical'", timeout=5000)
    ready_ms = (time.monotonic() - began) * 1000
    assert ready_ms < 5000, 'Console not ready within five seconds'
    get = lambda id: page.locator('#'+id).inner_text()
    bounds = {}
    for selector in ['#incident-severity','#incident-title','#incident-asset','#source-time','#fresh-label']:
        assert page.locator(selector).is_visible()
        box = page.locator(selector).bounding_box()
        assert box and box['width'] > 0 and box['height'] > 0
        assert 0 <= box['x'] <= box['x'] + box['width'] <= 1920
        assert 0 <= box['y'] <= box['y'] + box['height'] <= 1080
        bounds[selector] = box
    assert get('incident-severity').lower() == 'critical'
    assert get('source-time') == '14:00:20 UTC'
    assert 'TX-07' in get('incident-asset')
    assert get('play') == 'Play replay'
    capture(page,'energy-wall-1920.png')
    assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
    page.get_by_role('button',name='Next step').click()
    assert get('clock') == '14:00:30 UTC' and 'Duplicate ignored' in get('fresh-details')
    page.get_by_role('button',name='Next step').click()
    assert get('clock') == '14:00:40 UTC' and 'Older observation ignored' in get('fresh-details')
    page.get_by_role('button',name='Next step').click()
    assert get('fresh-label') == 'Source stale' and get('source-age') == '30 s'
    assert get('alert-count') == '2' and get('incident-severity').lower() == 'last known critical'
    assert get('source-time') == '14:00:20 UTC'
    capture(page,'energy-stale-1920.png')
    page.get_by_role('button',name='Next step').click()
    assert get('fresh-label') == 'Fresh · recovered' and get('alert-count') == '1'
    assert get('source-time') == '14:01:00 UTC'
    capture(page, 'energy-recovered-1920.png')
    page.get_by_role('button',name='All clear').click()
    assert get('alert-count') == '0'
    page.get_by_role('button',name='Rewind').click()
    assert get('fresh-label') == 'No data' and get('alert-count') == '—'
    page.get_by_role('combobox',name='Speed').select_option('5')
    play = page.get_by_role('button',name='Play replay')
    play.focus()
    page.keyboard.press('Enter')
    page.wait_for_function("document.querySelector('#clock').textContent !== '14:00:00 UTC'")
    page.get_by_role('button',name='Pause replay').click()
    timestamp = get('clock')
    page.wait_for_timeout(360)
    assert get('clock') == timestamp
    page.set_viewport_size({'width':390,'height':844})
    page.goto(source)
    assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
    capture(page,'energy-wall-390.png',full_page=True)
    page.set_viewport_size({'width':320,'height':760})
    assert page.evaluate('document.documentElement.scrollWidth === innerWidth')
    print(json.dumps({'initial_ready_ms':round(ready_ms,1),'bounds':bounds,'page_errors':errors,'external_requests':external},indent=2))
    assert not errors and not external
    b.close()
