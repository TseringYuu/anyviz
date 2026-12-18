'use strict';

const assert = require('assert');
const fs = require('fs');
const path = require('path');

const anyviz = require('..');
const packageJson = require('../package.json');

assert.ok(anyviz.guides, 'anyviz.guides should be exposed');

const expectedGuides = {
  pageDesignLoop: 'guides/page-design-loop.md',
  operatingReport: 'guides/operating-report.md',
  monitoringWallboard: 'guides/monitoring-wallboard.md',
  digitalTwin: 'guides/digital-twin.md',
  wallboardSvgMaterials: 'guides/wallboard-svg-materials.md',
  deliveryExamples: 'guides/delivery-examples.md',
  chartSelection: 'guides/chart-selection.md',
  colorGuide: 'guides/color-guide.md',
  academicPublication: 'guides/academic-publication.md',
  consistencyRules: 'guides/consistency-rules.md',
  customizationGuide: 'guides/customization-guide.md',
  legendLayout: 'guides/legend-layout.md',
  accessibility: 'guides/accessibility.md',
};

const skillRoot = path.join(anyviz.root, 'skills/anyviz');
assert.strictEqual(anyviz.skillRoot, skillRoot, 'anyviz.skillRoot should point to skills/anyviz');
assert.strictEqual(anyviz.skillPath, path.join(skillRoot, 'SKILL.md'), 'anyviz.skillPath should resolve to skills/anyviz/SKILL.md');
assert.ok(fs.existsSync(anyviz.skillPath), 'SKILL.md should exist on disk');
assert.ok(anyviz.defaultTheme(), 'defaultTheme() should load');
assert.ok(anyviz.digitalTwinSpec(), 'digitalTwinSpec() should load');

for (const [key, relativePath] of Object.entries(expectedGuides)) {
  const expectedPath = path.join(skillRoot, relativePath);
  const exportKey = `./${relativePath}`;
  const expectedTarget = `./skills/anyviz/${relativePath}`;
  assert.strictEqual(anyviz.guides[key], expectedPath, `${key} should resolve to skills/anyviz/${relativePath}`);
  assert.ok(fs.existsSync(anyviz.guides[key]), `${key} guide should exist on disk`);
  assert.strictEqual(packageJson.exports[exportKey], expectedTarget, `${exportKey} should map to ${expectedTarget} in package.json exports`);
}

console.log('anyviz package exports verified');
