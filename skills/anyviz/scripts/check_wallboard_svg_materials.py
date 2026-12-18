#!/usr/bin/env python3
"""Check the restricted profile for locally authored static ornament SVGs."""
import argparse
import math
from pathlib import Path
import re
import xml.etree.ElementTree as ET

NS = '{http://www.w3.org/2000/svg}'
NAME = r'[A-Za-z_][A-Za-z0-9_.-]*'
TAGS = frozenset('svg g defs path rect circle ellipse line polyline polygon pattern linearGradient radialGradient stop clipPath mask use'.split())
ATTR = frozenset('id viewBox preserveAspectRatio href x y x1 x2 y1 y2 cx cy fx fy r rx ry width height d points transform opacity fill fill-rule fill-opacity stroke stroke-width stroke-opacity stroke-dasharray stroke-linecap stroke-linejoin vector-effect patternUnits patternContentUnits patternTransform gradientUnits gradientTransform offset stop-color stop-opacity clip-path clip-rule clipPathUnits mask maskUnits maskContentUnits'.split())
PAINT_SERVER = re.compile(r'url\(\s*#(' + NAME + r')\s*\)')
ASPECT = re.compile(r'(?:xMin|xMid|xMax)(?:YMin|YMid|YMax)(?:\s+(?:meet|slice))?')


def validate_path(path):
    with Path(path).open('rb') as source:
        content = source.read(65537)
    if len(content) > 65536:
        raise ValueError('exceeds the static ornament byte budget')
    content = content.decode('utf-8-sig')
    if re.search(r'<\s*!\s*(?:DOCTYPE|ENTITY)|<\?\s*(?!xml\s)[\w-]', content, re.I):
        raise ValueError('declarations or processing instructions are not allowed')
    root = ET.fromstring(content)
    if root.tag != NS + 'svg':
        raise ValueError('expected an SVG root with the standard namespace')
    try:
        dims = [float(t) for t in re.split(r'[,\s]+', root.attrib.get('viewBox', '').strip())]
    except ValueError:
        dims = []
    if len(dims) != 4 or not all(map(math.isfinite, dims)) or min(dims[2:]) <= 0:
        raise ValueError('viewBox needs a finite positive width and height')
    ids, references = set(), set()
    for element in root.iter():
        tag = element.tag[len(NS):] if element.tag.startswith(NS) else element.tag
        if element.tag != NS+tag or tag not in TAGS or (tag == 'svg' and element is not root):
            raise ValueError(f'unsupported element: {element.tag}')
        if (element.text or '').strip() or (element.tail or '').strip():
            raise ValueError('keep report labels and data text out of ornament assets')
        for raw_key, value in element.attrib.items():
            key = 'href' if raw_key == '{http://www.w3.org/1999/xlink}href' else raw_key
            if key not in ATTR:
                raise ValueError(f'unsupported attribute: {raw_key}')
            if key == 'id':
                if not re.fullmatch(NAME, value) or value in ids:
                    raise ValueError('invalid or duplicate id')
                ids.add(value)
            elif key == 'href':
                if not re.fullmatch(r'#'+NAME, value):
                    raise ValueError('href must reference a local fragment')
                references.add(value[1:])
            elif key == 'preserveAspectRatio':
                if not ASPECT.fullmatch(value):
                    raise ValueError('ornaments must preserve aspect; crop, tile or anchor instead')
            elif re.search(r'url\s*\(', value, re.I):
                reference = PAINT_SERVER.fullmatch(value.strip())
                if key not in {'fill','stroke','clip-path','mask'} or not reference:
                    raise ValueError('expected only a local paint or geometry fragment')
                references.add(reference[1])
    if references - ids:
        raise ValueError('unresolved local fragments: '+', '.join(sorted(references-ids)))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('files', nargs='+', type=Path)
    args = parser.parse_args()
    for path in args.files:
        try:
            validate_path(path)
        except (OSError, ValueError, ET.ParseError) as error:
            parser.exit(1, f'{path}: {error}\n')
    print(f'Checked {len(args.files)} static wallboard SVGs.')


if __name__ == '__main__':
    main()
