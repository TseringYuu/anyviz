#!/usr/bin/env python3
"""Compile the three authoritative checked-in CSV files into an offline script."""
import argparse
import csv
import json
from pathlib import Path

here = Path(__file__).resolve().parent
spec = {
    'monthly': ('month', 'revenue_usd', 'orders'),
    'regions': ('region', 'h1_revenue_usd', 'h2_revenue_usd'),
    'channels': ('channel', 'revenue_usd'),
}

def compile_data(source):
    tables = {}
    for name, (dimension, *metrics) in spec.items():
        with (source / f'{name}.csv').open(encoding='utf-8-sig', newline='') as f:
            reader = csv.DictReader(f)
            if not all(k in (reader.fieldnames or []) for k in (dimension, *metrics)):
                raise ValueError(f'{name}.csv missing a required column')
            tables[name] = [
                {dimension: r[dimension].strip(), **{k: int(r[k]) for k in metrics}}
                for r in reader
            ]
    return '/* Generated from ../data/*.csv by build_data.py. */\n' + (
        'globalThis.anyvizReportData = ' + json.dumps(
            {'year': 2025, **tables}, ensure_ascii=True, separators=(',', ':')
        ) + ';\n'
    )

if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source', type=Path, default=here.parent / 'data')
    parser.add_argument('--output', type=Path, default=here / 'data.js')
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    result = compile_data(args.source)
    if args.check:
        if not args.output.exists() or args.output.read_text(encoding='utf8') != result:
            parser.exit(1, 'data.js differs from its source CSVs; run build_data.py.\n')
    else:
        args.output.write_text(result, encoding='utf8')
