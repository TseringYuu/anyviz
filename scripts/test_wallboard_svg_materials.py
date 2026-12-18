from html.parser import HTMLParser
from pathlib import Path
from tempfile import TemporaryDirectory
import re
import sys
import unittest
import xml.etree.ElementTree as ET

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / 'skills' / 'anyviz' / 'scripts'))

from check_wallboard_svg_materials import validate_path


EXAMPLE = REPO_ROOT / 'examples' / 'wallboard-svg-materials'


class Mounts(HTMLParser):
    def __init__(self):
        super().__init__()
        self.nodes = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if 'data-material' in a:
            self.nodes[a['data-material']] = (tag,a)


class TestMaterials(unittest.TestCase):
    def check(self, fragment, root_attrs='viewBox="0 0 100 10"', prefix=''):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'shape.svg'
            path.write_text(prefix+'<svg xmlns="http://www.w3.org/2000/svg" '+root_attrs+'>'+fragment+'</svg>', encoding='utf-8')
            validate_path(path)

    def test_local_pattern_is_allowed(self):
        self.check('<defs><pattern id="p" width="4" height="4"><path d="M1 0v1"/></pattern></defs><rect fill="url(#p)" width="100" height="10"/>')

    def test_no_active_or_remote_content(self):
        for fragment in ('<script/>','<foreignObject/>','<image href="https://example.org/x.svg"/>',
                         '<style/>','<use href="file.svg#p"/>','<rect onload="cb()"/>',
                         '<path style="stroke: red"/>','<path fill="url(https://example.org/x)"/>',
                         '<path fill="url(#missing)"/>','<path id="same"/><path id="same"/>'):
            with self.subTest(fragment=fragment), self.assertRaises((ValueError, ET.ParseError)):
                self.check(fragment)

    def test_require_finite_geometry_and_preserved_aspect(self):
        for attr in ('viewBox="0 0 -4 5"','viewBox="0 0 4 inf"','viewBox="0 0 0 4"',
                     'viewBox="0 0 4 5" preserveAspectRatio="none"'):
            with self.subTest(attr=attr), self.assertRaises(ValueError):
                self.check('<rect/>',attr)

    def test_no_extra_xml_declarations(self):
        with self.assertRaises(ValueError):
            self.check('<rect/>',prefix='<!DOCTYPE svg [<!ENTITY value "text">]>')

    def test_offline_assets_are_mounted_independently_of_the_plot(self):
        html = (EXAMPLE/'index.html').read_text(encoding='utf-8')
        parser = Mounts()
        parser.feed(html)
        self.assertEqual(set(parser.nodes), {'surface','frame','separator'})
        files = set()
        for tag, attrs in parser.nodes.values():
            self.assertEqual(tag,'i')
            self.assertEqual(attrs['aria-hidden'],'true')
            selector = re.escape(attrs['class'])
            style = re.search(r'\.'+selector+r'\{[^}]*?background-image:url\("(assets/[^"]+\.svg)"\)',html)
            self.assertIsNotNone(style)
            path = EXAMPLE/style[1]
            validate_path(path)
            files.add(path)
        self.assertEqual(files,set((EXAMPLE/'assets').glob('*.svg')))
        self.assertIn('#hide-assets:checked~.shell [data-material]{background-image:none}',html)
        self.assertIn('pointer-events:none',html)
        self.assertEqual(html.count('role="img"'),1)
        self.assertNotIn('<script',html)


if __name__ == '__main__':
    unittest.main()
