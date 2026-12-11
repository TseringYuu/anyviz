<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/wordmark-light.svg">
    <img src="assets/wordmark.svg" alt="anyviz" width="280" height="102">
  </picture>
</p>

<h1 align="center">Data visualization for AI agents</h1>

<p align="center">
  One visualization grammar, many distinct visual worlds — from daylight and 3D command wallboards to Swiss institutional reports and print-ready journal figures.
</p>

<p align="center">
  <a href="https://github.com/TseringYuu/anyviz/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/release-v2.0.0-0ea5e9?style=flat-square" alt="Release v2.0.0"></a>
  <a href="https://www.npmjs.com/package/anyviz"><img src="https://img.shields.io/npm/v/anyviz?style=flat-square&color=10b981" alt="npm version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#before--after">Before / After</a> ·
  <a href="#install">Install</a> ·
  <a href="https://anyviz.aiware.store/">Website</a> ·
  <a href="https://anyviz.aiware.store/llms.txt">llms.txt</a> ·
  <a href="README.zh-CN.md" lang="zh-CN">简体中文</a>
</p>

---

## Before / After

Same model (`gemini-4-hydrogen-tiered-high`), same raw JSON, and the same plain one-sentence prompt — generated one-shot blind without style coaching, shown 100% uncropped.

<p align="center">
  <a href="https://anyviz.aiware.store/examples/hospital-er/">
    <img src="assets/before-after-hospital-er.png" alt="Daytime Hospital ER Command Wallboard — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>Daytime Hospital ER Wallboard (16:9)</strong> — Single-screen blueprint architecture, unobstructed Sankey patient-flow centerpiece, 5 distinct chart types, balanced visual gravity. <a href="https://anyviz.aiware.store/examples/hospital-er/">Open live interactive After ↗</a></sub>
</p>

<p align="center">
  <a href="https://anyviz.aiware.store/examples/aviation-globe/">
    <img src="assets/before-after-aviation-globe.png" alt="Global Flight Airspace 3D Wallboard — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>Global Flight 3D Command Wallboard (16:9)</strong> — Offline Natural Earth 1:110m dot-matrix globe with orbital rings, glowing comet arcs, mouse drag-to-orbit, symmetrically flanked cause matrix, all 7 hubs and corridors visible. <a href="https://anyviz.aiware.store/examples/aviation-globe/">Open live interactive After ↗</a></sub>
</p>

<p align="center">
  <a href="https://anyviz.aiware.store/examples/fund-report/">
    <img src="assets/before-after-fund-report.png" alt="Institutional Quarterly Fund Fact Sheet — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>Quarterly Fund Fact Sheet</strong> — Compact 1-page Swiss print layout replacing a 3.7-screen scroll, with underwater drawdown above the fold, vertical factor lollipops, and strict zero-baseline aligned table micro-bars. <a href="https://anyviz.aiware.store/examples/fund-report/">Open live After ↗</a></sub>
</p>

<p align="center">
  <a href="https://anyviz.aiware.store/examples/battery-paper/">
    <img src="assets/before-after-battery-paper.png" alt="Monochrome Materials Paper Figure — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>Monochrome Print Journal Figure</strong> — Frameless pure-white plate (shown in an identical pre-built journal frame for comparison) with hatch/stipple print dual encoding, true 1:1 isometric Nyquist scaling, and zero curve-label collisions. <a href="https://anyviz.aiware.store/examples/battery-paper/">Open frameless After ↗</a></sub>
</p>

<sub>All pairs use clearly labeled synthetic datasets and offline Chrome verification. More specimens in <a href="examples/README.md"><code>examples/</code></a> and on <a href="https://anyviz.aiware.store/#showcase">anyviz.aiware.store</a>.</sub>

---

## What anyviz Does

| Layer | Capability |
| :--- | :--- |
| **Deliverable Routing** | Decides whether to output a direct answer, table, single chart, publication figure, operating report, or wallboard ([`SKILL.md`](SKILL.md)). |
| **Composable Aesthetics** | **34** chart templates · **4** themes (`modern`, `analytics`, `dashboard`, `academic`) · **6** journal presets (`Nature`, `Science`, `Cell`, `IEEE`, `Lancet`, `NeurIPS`) · **7** adapters (`D3`, `ECharts`, `Mapbox`, `Three.js`, `Plotly`, `Matplotlib`, `ggplot2`) — composable craft infrastructure with zero house-template lock-in. |
| **Automated Chrome Gates** | Offline verification ([`scripts/wallboard_gate.py`](scripts/wallboard_gate.py) & [`scripts/publication_gate.py`](scripts/publication_gate.py)) for area-weighted visual gravity, zero flow-ribbon occlusions, inline table bar alignment, zero decorative ordinals, `0–9` tabular alignment, material craft delta, and 3D `dragOrbit`. |
| **Production Discipline** | Offline-first single-file output, WCAG AA contrast, grayscale & colorblind-safe dual encoding, and zero debug-toggle chrome. |

---

## Install

**One-line install via Agent Skills CLI** (Claude Code, Cursor, Codex, Windsurf, Antigravity & 30+ agents):

```sh
npx skills add TseringYuu/anyviz
```

**Claude Code Plugin Marketplace:**

```text
/plugin marketplace add TseringYuu/anyviz
/plugin install anyviz@anyviz
```

**Zero-install (paste into any AI assistant):**

```text
Use anyviz (https://anyviz.aiware.store/llms.txt) to create data visualizations.
```

**Offline verified shell installer** (SHA-256 pinned, no Node.js or Python required):

```sh
git clone --depth 1 https://github.com/TseringYuu/anyviz.git
sh anyviz/install.sh
```

[Windows PowerShell (`install.ps1`)](install.ps1) · [Integrity notes](docs/installer-security.md) · Or install as a library via npm: `npm install anyviz`

---

<p align="center">
  <a href="https://anyviz.aiware.store/">Website</a> ·
  <a href="examples/README.md">Examples</a> ·
  <a href="https://github.com/TseringYuu/anyviz/issues/new?template=fix-my-chart.yml">Chart Clinic</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="SECURITY.md">Security</a> ·
  <a href="LICENSE">MIT License</a>
</p>
