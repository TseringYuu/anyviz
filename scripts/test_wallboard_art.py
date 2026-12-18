"""Run from any directory: python3 scripts/test_wallboard_art.py."""
import json
from pathlib import Path
import sys
import tempfile
import unittest

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_ROOT = REPO_ROOT / 'skills' / 'anyviz'
sys.path.insert(0, str(SKILL_ROOT / 'scripts'))

from wallboard_art import DEFAULT, css_variables, resolve


class WallboardArt(unittest.TestCase):
    def mutate(self, editing):
        theme = json.loads(DEFAULT.read_text(encoding='utf-8'))
        editing(theme['wallboard_art'])
        with tempfile.TemporaryDirectory() as directory:
            alternate = Path(directory) / 'theme.json'
            alternate.write_text(json.dumps(theme), encoding='utf-8')
            return css_variables(alternate)

    def test_reusable_profile_and_generated_energy_asset(self):
        self.assertEqual(resolve()['name'], 'umbra')
        energy = REPO_ROOT / 'examples/iot-energy'
        self.assertEqual((energy / 'wallboard-tokens.css').read_text(), css_variables())
        self.assertLess((energy / 'index.html').read_text().index('wallboard-tokens.css'),
                        (energy / 'index.html').read_text().index('screen.css'))
        self.assertIn('var(--av-bg)', (energy / 'screen.css').read_text())

    def test_token_mutation_changes_generated_styles(self):
        changed = self.mutate(lambda x: x['tokens'].update(bg='#161322'))
        self.assertIn('--av-bg: #161322;', changed)
        self.assertNotEqual(changed, css_variables())

    def test_low_contrast_and_css_injection_fail(self):
        with self.assertRaisesRegex(ValueError, 'contrast'):
            self.mutate(lambda x: x['tokens'].update(critical='#282638'))
        with self.assertRaisesRegex(ValueError, 'font stack'):
            self.mutate(lambda x: x['tokens'].update({'font-body': 'serif; color:red'}))

    def test_composition_and_routing(self):
        with self.assertRaisesRegex(ValueError, 'attention'):
            self.mutate(lambda x: x['composition'].update(attention_surfaces=2))
        routing = (SKILL_ROOT / 'SKILL.md').read_text()
        before_theme, theme_and_later = routing.split('### 2.', 1)
        for token in ('monitoring-wallboard.md', 'conventional reading', 'system evidence', 'counterexample', 'reduced-motion'):
            self.assertIn(token, before_theme)
        theme_row, = (row for row in theme_and_later.splitlines() if row.startswith('| Monitoring wallboard'))
        self.assertIn('`dashboard`', theme_row)
        self.assertNotIn('umbra', theme_row)
        guide = (SKILL_ROOT / 'guides/monitoring-wallboard.md').read_text()
        self.assertIn('wallboard-instrument.md', guide)
        self.assertIn('source-backed relation', guide)
        self.assertIn('reduced-motion frame', guide)


if __name__ == '__main__':
    unittest.main()
