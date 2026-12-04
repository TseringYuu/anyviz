#!/usr/bin/env python3
"""Reference contracts and deterministic behavioral tests; browser QA is separate."""
from pathlib import Path
import re
import subprocess
import sys
from html.parser import HTMLParser

root=Path(__file__).resolve().parents[1]
r=root/'examples'
for name in ['city-geo','ecommerce-retail','finance-trading']:
    h=(r/name/'index.html').read_text(encoding='utf-8')
    assert 'demo-shell.css' in h and 'demo-shell.js' in h, name
    assert re.search(r'<html[^>]*lang="en"',h), name
    assert 'integrity="sha384-Mx5lkUEQPM1pOJCwFtUICyX45KNojXbkWdYhkKUKsbv391mavbfoAmONbzkgYPzR" crossorigin="anonymous"' in h
    assert 'https://cdn.jsdelivr.net/npm/echarts@5.5.1/dist/echarts.min.js' in h
class References(HTMLParser):
    def __init__(self):
        super().__init__(); self.assets=[]; self.links=[]
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag in ('script','img','source') and a.get('src'): self.assets.append(a['src'])
        if tag=='link' and a.get('href'): self.assets.append(a['href'])
        if tag=='a' and a.get('href'): self.links.append(a['href'])
for entry in [r/'index.html',r/'report-studio/operating/index.html',r/'iot-energy/index.html']:
    parsed=References();parsed.feed(entry.read_text(encoding='utf-8'))
    for path in parsed.assets + parsed.links:
        assert not path.startswith(('//','http:','https:','javascript:')), f'Non-local asset or nav in {entry}: {path}'
        if path.startswith('#'): continue
        assert (entry.parent/path.split('#')[0]).exists(), f'Broken link in {entry}: {path}'
assert (root/'README.md').read_bytes()==(root/'README.en.md').read_bytes()
subprocess.run([sys.executable,str(root/'scripts/check_publication_edition.py')],check=True)
subprocess.run([sys.executable,str(r/'report-studio/operating/build_data.py'),'--check'],check=True)
subprocess.run(['node','--test',str(r/'report-studio/operating/model.test.cjs'),str(r/'iot-energy/replay.test.cjs')],check=True)
subprocess.run([sys.executable,str(root/'scripts/test_wallboard_art.py')],check=True)
subprocess.run([sys.executable,str(root/'scripts/test_page_design.py')],check=True)
print('Verified 3 CDN chart studies, 2 working offline references, and the unchanged paper edition.')
