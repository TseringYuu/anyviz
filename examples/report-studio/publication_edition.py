"""Guard authored publication assets, which have a fixed composition and prose.

The adaptive operating report, not this annotated paper specimen, accepts
changed sales data. Never silently print stale findings for a changed source.
"""
import hashlib
import json


def require_edition(root):
    edition = json.loads((root / 'publication-edition.json').read_text(encoding='utf-8'))
    for name, expected in edition['input_sha256_lf'].items():
        path = root / 'data' / name
        if not path.is_file() or hashlib.sha256(path.read_bytes().replace(b'\r\n', b'\n')).hexdigest() != expected:
            raise SystemExit(
                f'Authored publication stopped: data/{name} differs from the FY 2025 edition. '
                'No publication output written. For changed data run python3 operating/build_data.py '
                'and open operating/index.html; an adapted paper needs new captions and reviewed figures.'
            )
