#!/usr/bin/env python3
"""Build just the offline specimens. No installer, dev tools or repository metadata."""
import argparse
import hashlib
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
EX = ROOT / 'examples'
FILES = (
    'index.html',
    'report-studio/operating/index.html', 'report-studio/operating/data.js',
    'report-studio/operating/model.js', 'report-studio/operating/ledger.js',
    'report-studio/operating/ledger.css',
    'iot-energy/index.html', 'iot-energy/fixture.js', 'iot-energy/replay.js',
    'iot-energy/screen.js', 'iot-energy/screen.css', 'iot-energy/wallboard-tokens.css',
    'report-studio/index.html', 'report-studio/report.pdf','report-studio/report.docx',
    'report-studio/data/monthly.csv', 'report-studio/data/regions.csv', 'report-studio/data/channels.csv',
    *(f'report-studio/charts/{n}.svg' for n in ('channels','margin','order-value','regions','returns','revenue')),
)
START = '''anyviz • 本地验收 / Offline review
解压整份 ZIP，用浏览器打开 index.html。不用安装任何东西，也不需要联网。
Extract the entire ZIP, then open index.html in a browser. No npm, account or server.

1. Open the ledger and select H2. Confirm USD 1,734,000 across the KPI, 6 ledger rows
   and the downloaded CSV. North is largest in H2; West contributes the most to the increase.
   Choose Full year to inspect annual channels. We cannot honestly break them down by month.
2. Open Energy watch. A synthetic critical incident and its timestamp should be visible
   before any interaction. Click Source stale, then Signal returns. Compare the incident,
   active count, last accepted reading and freshness. No actual facility is connected.
3. The original 3-page paper edition is included separately, with its PDF and Word file.
   Its data-specific prose and artwork are fixed. It is not a filtered export of the ledger.
4. The interactive report's Download selected CSV works without a network. It writes
   only the file you request. JavaScript must be enabled for the two interactive specimens.
   Some file-preview apps do not run JavaScript; open the extracted file in a web browser.
All data is synthetic. Nothing is sent or installed. External references in the paper
edition are optional. Build scripts, rules, tests and release notes are in the separate source kit.
'''
PAPER = '''# Publication edition — FY 2025

This is the original, fixed three-page paper edition. The six committed SVGs, CSVs,
PDF and Word document are present in this offline folder; only the HTML/SVGs are
rebuilt by the original Python generator. The static PDF/Word are not filtered
exports. Use ../index.html to return to the reading room or operating/index.html
for the adaptive ledger. Look in the separate source kit for reproducible checks.
'''
def put(archive, name, value):
    entry=ZipInfo(name,date_time=(2025,1,1,0,0,0));entry.create_system=3
    entry.external_attr=0o100644 << 16;entry.compress_type=ZIP_DEFLATED
    archive.writestr(entry,value,compress_type=ZIP_DEFLATED,compresslevel=9)
def build(destination):
    blobs={name:(EX / name).read_bytes() for name in FILES}
    blobs.update({'START-HERE.txt':START.encode('utf-8'), 'LICENSE.txt':(ROOT/'LICENSE').read_bytes(),'report-studio/README.md':PAPER.encode('utf-8')})
    checksums=''.join(f'{hashlib.sha256(b).hexdigest()}  {k}\n' for k,b in sorted(blobs.items()))
    blobs['SHA256SUMS.txt']=checksums.encode('utf-8');destination.parent.mkdir(parents=True,exist_ok=True)
    with ZipFile(destination,'w') as archive:
        for k,b in sorted(blobs.items()):put(archive,k,b)
    with ZipFile(destination) as archive:
        assert archive.testzip() is None
        assert set(archive.namelist())==set(blobs)
        assert all(archive.read(k)==b for k,b in blobs.items())
    print(f'{len(blobs)} allowlisted offline files, {destination.stat().st_size:,} bytes, SHA256 {hashlib.sha256(destination.read_bytes()).hexdigest()}')
if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('destination',type=Path,help='target .zip file, preferably outside the repository')
    args=p.parse_args()
    if args.destination.suffix.lower()!='.zip':p.error('Expected a .zip destination')
    build(args.destination)
