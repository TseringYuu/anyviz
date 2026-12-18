'use strict';

const fs = require('fs');
const path = require('path');

const root = __dirname;
const skillRoot = path.join(root, 'skills/anyviz');

function readJson(relativePath) {
  const absolutePath = path.join(skillRoot, relativePath);
  return JSON.parse(fs.readFileSync(absolutePath, 'utf8'));
}

/** @type {import('./index').AnyvizPackage} */
module.exports = {
  root,
  skillRoot,
  version: require('./package.json').version,
  skillPath: path.join(skillRoot, 'SKILL.md'),
  resolve: (subpath) => {
    const direct = path.join(root, subpath);
    return fs.existsSync(direct) ? direct : path.join(skillRoot, subpath);
  },
  guides: {
    pageDesignLoop: path.join(skillRoot, 'guides/page-design-loop.md'),
    operatingReport: path.join(skillRoot, 'guides/operating-report.md'),
    monitoringWallboard: path.join(skillRoot, 'guides/monitoring-wallboard.md'),
    digitalTwin: path.join(skillRoot, 'guides/digital-twin.md'),
    wallboardSvgMaterials: path.join(skillRoot, 'guides/wallboard-svg-materials.md'),
    deliveryExamples: path.join(skillRoot, 'guides/delivery-examples.md'),
    chartSelection: path.join(skillRoot, 'guides/chart-selection.md'),
    colorGuide: path.join(skillRoot, 'guides/color-guide.md'),
    academicPublication: path.join(skillRoot, 'guides/academic-publication.md'),
    consistencyRules: path.join(skillRoot, 'guides/consistency-rules.md'),
    customizationGuide: path.join(skillRoot, 'guides/customization-guide.md'),
    legendLayout: path.join(skillRoot, 'guides/legend-layout.md'),
    accessibility: path.join(skillRoot, 'guides/accessibility.md'),
  },
  defaultTheme: () => readJson('aesthetics/default.json'),
  digitalTwinSpec: () => readJson('aesthetics/digital-twin.json'),
  themes: {
    modern: () => readJson('aesthetics/themes/modern.json'),
    analytics: () => readJson('aesthetics/themes/analytics.json'),
    dashboard: () => readJson('aesthetics/themes/dashboard.json'),
    academic: () => readJson('aesthetics/themes/academic.json'),
  },
};
