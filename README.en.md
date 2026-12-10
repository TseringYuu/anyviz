<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/wordmark-light.svg">
    <img src="assets/wordmark.svg" alt="anyviz" width="280" height="102">
  </picture>
</p>

<h1 align="center">Data visualization for AI agents</h1>

<p align="center">
  One visualization grammar for coding agents — from 3D command wallboards to journal-grade figures and executive reports.
</p>

<p align="center">
  <a href="https://github.com/TseringYuu/anyviz/releases/tag/v1.1.0"><img src="https://img.shields.io/badge/release-v1.1.0-0ea5e9?style=flat-square" alt="Release v1.1.0"></a>
  <a href="https://www.npmjs.com/package/anyviz"><img src="https://img.shields.io/npm/v/anyviz?style=flat-square&color=10b981" alt="npm version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#showcase">Showcase</a> ·
  <a href="#before-vs-after">Before vs After</a> ·
  <a href="#install">Install</a> ·
  <a href="https://anyviz.aiware.store/">Website</a> ·
  <a href="https://anyviz.aiware.store/llms.txt">llms.txt</a> ·
  <a href="README.zh-CN.md" lang="zh-CN">简体中文</a>
</p>

---

## Showcase

<p align="center">
  <a href="https://anyviz.aiware.store/examples/cyber-globe/">
    <img src="assets/demo-cyber-globe.gif" alt="Global Cyber Threat Posture 3D Command Wallboard — real mouse drag-to-orbit demo" width="100%">
  </a>
  <br>
  <sub><strong>3D Command Wallboard (16:9)</strong> — Offline Canvas 3D obsidian dot-matrix globe, tapered laser arcs, 45° tactical HUD callouts, direct mouse drag-to-orbit, zero dead voids. <a href="https://anyviz.aiware.store/examples/cyber-globe/">Open live interactive demo ↗</a></sub>
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://anyviz.aiware.store/examples/academic-paper/">
        <img src="assets/showcase-academic-paper.png" alt="Academic Publication Multi-Panel Figure" width="100%">
      </a>
      <p>
        <strong>Academic Publication Figure</strong> · <a href="https://anyviz.aiware.store/examples/academic-paper/">Live ↗</a><br>
        <sub>Journal-grade multi-panel plate with 95% CI ribbons, 0-anchored forest plot, depth-decade heatmap, direct labels, and grayscale-safe dual encoding.</sub>
      </p>
    </td>
    <td width="50%" valign="top">
      <a href="https://anyviz.aiware.store/examples/operating-review/">
        <img src="assets/showcase-data-report.png" alt="Executive Financial Operating Report" width="100%">
      </a>
      <p>
        <strong>Executive Data Report</strong> · <a href="https://anyviz.aiware.store/examples/operating-review/">Live ↗</a><br>
        <sub>Editorial ARR waterfall bridge, regional growth dumbbell, and arithmetically reconciled tabular ledger with aligned sparkbars.</sub>
      </p>
    </td>
  </tr>
</table>

<sub>All showcases use clearly labeled synthetic data and are verified offline in headless Chrome. More specimens in <a href="examples/README.md"><code>examples/</code></a> and the <a href="https://anyviz.aiware.store/showreel/">browser showreel</a>.</sub>

---

## Before vs After

<sub>Paired same-model blind baseline (zero <code>anyviz</code> rules, identical synthetic dataset &amp; viewport) audited offline in headless Chrome.</sub>

<p align="center">
  <img src="assets/before-after-wallboard.png" alt="3D Command Wallboard Before vs After — same model blind baseline vs anyviz v1.1.0" width="100%">
  <br>
  <sub><strong>3D Command Wallboard</strong> — Blind baseline truncates 5 KPI titles, clips the bottom-left card by 22px, and adds debug toggles; <code>anyviz v1.1.0</code> ships 0 truncations, 0 clipping, 3-tier surface hierarchy, and a clean obsidian 3D globe.</sub>
</p>

<p align="center">
  <img src="assets/before-after-report.png" alt="Executive Operating Report Before vs After — same model blind baseline vs anyviz v1.1.0" width="100%">
  <br>
  <sub><strong>Executive Operating Report</strong> — Blind baseline produces 3 SVG Y-axis text overlaps and SaaS card/pill clutter; <code>anyviz v1.1.0</code> eliminates every overlap with editorial hierarchy, a regional dumbbell, and an explicit bridge formula.</sub>
</p>

<details>
  <summary><strong>Academic Publication Figure</strong> — Print-ready Nature-style plate vs rounded web UI cards</summary>
  <p align="center">
    <img src="assets/before-after-academic.png" alt="Academic Publication Figure Before vs After — same model blind baseline vs anyviz v1.1.0" width="100%">
    <br>
    <sub>Blind baseline wraps panels in rounded web UI cards with a KPI strip, relies on hue-only solid curves, and truncates the forest x-axis (0.6–1.4); <code>anyviz v1.1.0</code> outputs a bare print plate with solid/dashed grayscale-safe encoding and a 0-anchored axis.</sub>
  </p>
</details>

---

## What anyviz Does

| Layer | Capability |
| :--- | :--- |
| **Deliverable Routing** | Decides whether to output a direct answer, table, single chart, publication figure, operating report, or wallboard ([`SKILL.md`](SKILL.md)). |
| **Design Grammar** | **34** chart templates · **4** themes (`modern`, `analytics`, `dashboard`, `academic`) · **6** journal presets (`Nature`, `Science`, `Cell`, `IEEE`, `Lancet`, `NeurIPS` in [`aesthetics/journal-presets.json`](aesthetics/journal-presets.json)) · **7** adapters (`D3`, `ECharts`, `Mapbox`, `Three.js`, `Plotly`, `Matplotlib`, `ggplot2`). |
| **Wallboard Gate (`v1.1.0`)** | Automated Chrome verification ([`scripts/wallboard_gate.py`](scripts/wallboard_gate.py)) for surface hierarchy, vertical density, `0–9` tabular widths, zero-jitter coincident marks, headless material delta, and 3D `dragOrbit`. |
| **Production Discipline** | Offline-first single-file output, WCAG AA contrast, colorblind-safe palettes, and zero debug-toggle chrome. |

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
