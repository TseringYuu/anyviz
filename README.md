<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/wordmark-light.svg">
    <img src="assets/wordmark.svg" alt="anyviz" width="280" height="102">
  </picture>
</p>

<h1 align="center">Data visualization for AI agents</h1>

<p align="center">
  One visualization grammar, many distinct visual worlds — from 3D digital twins and command wallboards to Swiss institutional reports and print-ready journal figures.
</p>

<p align="center">
  <a href="https://github.com/TseringYuu/anyviz/releases/tag/v2.1.0"><img src="https://img.shields.io/badge/release-v2.1.0-0ea5e9?style=flat-square" alt="Release v2.1.0"></a>
  <a href="https://www.npmjs.com/package/anyviz"><img src="https://img.shields.io/npm/v/anyviz?style=flat-square&color=10b981" alt="npm version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#before--after">Before / After</a> ·
  <a href="#what-anyviz-does">Capabilities</a> ·
  <a href="#install">Install</a> ·
  <a href="https://anyviz.aiware.store/">Website</a> ·
  <a href="https://anyviz.aiware.store/llms.txt">llms.txt</a> ·
  <a href="README.zh-CN.md" lang="zh-CN">简体中文</a>
</p>

---

## Before / After

Same model (`gemini-4-hydrogen-tiered-high`), same raw JSON (and identical static `.glb` facility model for the 3D twin), and the same plain one-sentence prompt — generated blind without style coaching, shown 100% uncropped.

<p align="center">
  <a href="https://anyviz.aiware.store/examples/logistics-twin/">
    <img src="assets/before-after-logistics-twin.png" alt="Automated Logistics & Fulfillment Center 3D Digital Twin — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>Automated Logistics Hub 3D Digital Twin (L2 · Same Static GLB)</strong> — Identical cargo-free `.glb` architecture with data-driven dynamic pallets/parcels, 3.3:1 sculpted roof-truss shadows, 13/13 connected flow junctions, 0 collisions, single-anchor diegetic gauges (AS/RS glass curtains, sorter floor ring, dock bays), clay thermal mode, and deterministic fault cascade. <a href="https://anyviz.aiware.store/examples/logistics-twin/">Open live 3D After ↗</a></sub>
</p>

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
| **Deliverable Routing** | Routes each task to the minimal honest artifact: direct answer, table, single chart, publication figure, operating report, monitoring wallboard, or **3D digital twin** ([`skills/anyviz/SKILL.md`](skills/anyviz/SKILL.md)). |
| **Composable Aesthetics** | **38** templates (20 charts · 8 graphs · 3 maps · 3 3D · **4 digital-twin scales L1–L4**) · **4** 2D themes + **5** 3D PBR lighting presets · **6** journal presets (`Nature`, `Science`, `Cell`, `IEEE`, `Lancet`, `NeurIPS`) · **13** adapters (`D3`, `ECharts`, `Mapbox`, `Three.js/R3F`, `CesiumJS`, `Babylon.js`, `UE5`, `Unity`, `Blender`, `Plotly`, `Matplotlib`, `ggplot2`) — zero house-template lock-in. |
| **3D Digital Twin** | Diegetic Data-First telemetry woven onto physical geometry (floor arcs, full-span bay bars, volumetric glass fill curtains, matte-clay thermal contours), static GLB + dynamic data-driven `InstancedMesh` cargo, zero-interpenetration `Box3` physics, end-to-end physical flow continuity (`<= 0.15m`), sculpted key-to-fill PBR lighting (`>= 2.4:1`), single-anchor non-duplication, deterministic what-if cascades, and built-in **3D model capability advisory** (external GLB mount / 2.5D isometric fallback for weaker 3D models). |
| **Automated Chrome Gates** | Offline verification via [`wallboard_gate.py`](skills/anyviz/scripts/wallboard_gate.py), [`publication_gate.py`](skills/anyviz/scripts/publication_gate.py), and [`twin_gate.py`](skills/anyviz/scripts/twin_gate.py): `0` 3D collisions/floating/disconnected junctions/duplicated gauges, sculpted key-to-fill optics, visual gravity balance, zero flow-ribbon occlusions, aligned table micro-bars, zero decorative ordinals, and 3D `dragOrbit`. |
| **Token-Efficient English Skill** | 100% English, Caveman-compressed skill tree (~49% fewer Markdown prompt tokens with zero rule loss), offline-first single-file output, WCAG AA contrast, and grayscale/colorblind-safe dual encoding. |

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

## Community

- [LINUX DO](https://linux.do) — A community for discussion, sharing, and collaboration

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
