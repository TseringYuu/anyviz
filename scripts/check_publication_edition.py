#!/usr/bin/env python3
"""Regression test for the immutable FY 2025 print edition; do not rewrite repo assets."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'examples/report-studio'
def digest(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def run(script, cwd):
    return subprocess.run([sys.executable, script], cwd=cwd, text=True,
                          env={**os.environ, 'PYTHONDONTWRITEBYTECODE': '1'},
                          capture_output=True, check=False)

def main():
    spec = json.loads((SOURCE / 'publication-edition.json').read_text(encoding='utf-8'))
    for name, golden in spec['artifacts_sha256'].items():
        assert digest(SOURCE / name) == golden, f'Published artifact changed: {name}'
    with tempfile.TemporaryDirectory() as d:
        root = Path(d); dst = root / 'examples/report-studio'
        shutil.copytree(SOURCE, dst, ignore=shutil.ignore_patterns('operating', '__pycache__'))
        shutil.copytree(ROOT / 'skills/anyviz/aesthetics', root / 'skills/anyviz/aesthetics')
        result = run('build.py', dst)
        assert result.returncode == 0, result.stderr
        for name in ['index.html', *(n for n in spec['artifacts_sha256'] if n.endswith('.svg'))]:
            assert digest(dst / name) == spec['artifacts_sha256'][name], f'Rebuild differs: {name}'
        # A fixed paper edition cannot inherit mutable data while retaining fact-specific prose.
        f = dst / 'data/channels.csv'
        t = f.read_text(encoding='utf-8').replace('Direct,1261200','Direct,900000').replace('Marketplace,900000','Marketplace,1261200')
        f.write_text(t, encoding='utf-8')
        old = digest(dst / 'index.html')
        bad = run('build.py',dst)
        assert bad.returncode != 0 and 'channels.csv' in (bad.stdout + bad.stderr)
        assert digest(dst / 'index.html') == old, 'Unsupported inputs overwrote the print reference.'
    print(f'Publication: {len(spec["artifacts_sha256"])} original assets identical; HTML and 6 SVGs reproduced; changed fixture blocked before output.')

if __name__ == '__main__': main()
