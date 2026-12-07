<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/wordmark-light.svg">
    <img src="assets/wordmark.svg" alt="anyviz" width="280" height="102">
  </picture>
</p>

<h1 align="center">Data visualization for coding agents</h1>

<p align="center">
  <strong>One visualization grammar. Many visual worlds — from dark 3D command wallboards to print-grade editorial reports.</strong>
</p>

<p align="center">
  <a href="https://github.com/TseringYuu/anyviz/releases/tag/v1.1.0"><img src="https://img.shields.io/badge/release-v1.1.0-0ea5e9?style=flat-square" alt="Release v1.1.0"></a>
  <a href="https://www.npmjs.com/package/anyviz"><img src="https://img.shields.io/npm/v/anyviz?style=flat-square&color=10b981" alt="npm version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#showcase">Showcase</a> ·
  <a href="#how-it-works">How It Works</a> ·
  <a href="#install">Install</a> ·
  <a href="https://anyviz.aiware.store/">Website</a> ·
  <a href="https://anyviz.aiware.store/llms.txt">llms.txt</a> ·
  <a href="README.zh-CN.md" lang="zh-CN">简体中文</a>
</p>

<br>

Give your coding agent the data, the question, and the audience. **AnyViz** decides whether a chart is needed at all — and when it is, guides the agent through deliverable routing, architectural layout, optical craft, multi-stack rendering, and real-browser verification.

---

## Showcase

### Flagship 3D Command Wallboard · `16:9` (`1920×1080`)

<p align="center">
  <img src="assets/showcase-cyber-globe.png" alt="Global Cybersecurity Posture Wallboard — obsidian 3D dot-matrix globe with tapered laser flight arcs and 45-degree HUD callouts" width="100%">
</p>

<p align="center">
  <sub>
    <strong>Global Cybersecurity Posture</strong> — Offline high-DPI Canvas 3D obsidian dot-matrix globe (4,721 Fibonacci landmass points) with tapered laser trajectories, ground-projection depth shadows, 3D surface-tangent impact ripples, 45° tactical HUD callouts, direct mouse drag-to-orbit, and zero dead vertical voids.
  </sub>
</p>

### One Grammar, Many Visual Worlds

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/showcase-usage-spectrum.png" alt="Multi-Client Analytical Telemetry Wallboard (16:9)" width="100%">
      <p>
        <strong>Analytical Telemetry Wallboard (16:9)</strong><br>
        <sub>Asymmetric elevated focal stage, open hairline ledger spine, recessed 7×24 activity trough, custom tabular numeral font, and zero-jitter coincident coordinate inspection.</sub>
      </p>
    </td>
    <td width="50%" valign="top">
      <a href="examples/report-studio/operating/">
        <img src="assets/showcase-operating-report.png" alt="Commerce Ledger Executive Operating Report (Light Editorial)" width="100%">
      </a>
      <p>
        <strong><a href="examples/report-studio/operating/">Commerce Operating Report (Editorial)</a></strong><br>
        <sub>Light print-inspired ledger with shared-truth FY/H1/H2 switching, arithmetic reconciliation, and matching CSV export.</sub>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/iot-energy/">
        <img src="assets/showcase-iot-energy.png" alt="Energy Watch Substation Monitoring Replay" width="100%">
      </a>
      <p>
        <strong><a href="examples/iot-energy/">Energy Watch Monitor (Offline Replay)</a></strong><br>
        <sub>Snapshot-driven incident register with explicit freshness/stale states, threshold markers, and zero CDN dependencies.</sub>
      </p>
    </td>
    <td width="50%" valign="top">
      <a href="https://anyviz.aiware.store/showreel/">
        <img src="assets/anyviz-showreel-montage.gif" alt="Animated AnyViz five-scene showreel preview" width="100%">
      </a>
      <p>
        <strong><a href="https://anyviz.aiware.store/showreel/">▶ Five-Scene Motion Showreel (22s)</a></strong><br>
        <sub>Interactive browser playback across finance, retail, geospatial, academic, and command-center visual worlds.</sub>
      </p>
    </td>
  </tr>
</table>

### Native Ultrawide Multi-Screen Wallboard · `48:9` (`5760×1080`)

<p align="center">
  <img src="assets/showcase-ultrawide-48x9.png" alt="48:9 Ultrawide Maritime Port Operations Wallboard" width="100%">
</p>

<p align="center">
  <sub>
    <strong>Maritime Port & Cold-Chain Operations</strong> — Architected natively for three joined 1080p displays (never stretched from 16:9): gate throughput & Sankey corridor flows (left), berth bottleneck & cold-chain focal plane (center), and 48-block yard occupancy matrix with stale-sensor borders (right).
  </sub>
</p>

> All showcases use clearly labeled synthetic or simulated data and are verified offline in headless Chrome.

---

## How It Works

### 1. Choose the smallest fitting deliverable first

AnyViz never forces a chart or dashboard when a simpler answer serves the decision better ([`SKILL.md`](SKILL.md), [`guides/delivery-examples.md`](guides/delivery-examples.md)):

| Reader need | Deliverable & route |
| :--- | :--- |
| Single total, maximum, or one-sentence fact | **Direct answer** — number, unit, scope, and stop |
| Exact lookup, copying, or multi-column reconciliation | **Structured table** — grain, units, subtotals, missing markers |
| Trend, distribution, or ranking gap | **Single chart** — direct labels + data/table equivalent |
| Paper, thesis, or bound PDF/Word figure | **Publication figure** — [`guides/academic-publication.md`](guides/academic-publication.md) |
| Period comparison, drivers, and reconciled export | **Operating report** — [`guides/operating-report.md`](guides/operating-report.md) |
| Shared large-format monitoring or analytical surface | **Wallboard** — [`guides/monitoring-wallboard.md`](guides/monitoring-wallboard.md) |

### 2. Four-stage wallboard protocol & automated Chrome gate (`v1.1.0`)

Every wallboard goes through [`guides/page-design-loop.md`](guides/page-design-loop.md), [`guides/wallboard-svg-materials.md`](guides/wallboard-svg-materials.md), and the unified offline Chrome delivery gate [`scripts/wallboard_gate.py`](scripts/wallboard_gate.py):

- **Anti-card-wall surface hierarchy** (`inspectWallboardHierarchy`) — enforces focal dominance and differentiated surface layers instead of cloned `1px` card grids.
- **Anti-dead-void vertical density** (`inspectWallboardDensity`) — catches `>44px` internal/edge black holes and underfilled columns (`fillRatio < 0.78`).
- **Typography & tabular numeral proof** (`inspectWallboardTypography`) — checks role hierarchy and actual rendered `0–9` advance consistency (`<= 0.6px`).
- **Coincident-mark honesty** (`inspectCoincidentMarks`) — forbids coordinate jittering; verifies stacked rings plus mouse & keyboard peer selection.
- **Headless material delta & 3D orbit checks** (`materialsOffClass`, `dragOrbit`) — verifies perceptible visual craft with zero layout shift and real mouse drag-to-orbit on 3D scenes, with no debug toggle buttons cluttering the header.

### 3. Built-in coverage at a glance

| Templates | Themes | Adapters | Verification |
| :--- | :--- | :--- | :--- |
| **34** (`charts`, `maps`, `graphs`, `3d`) | **4** (`modern`, `analytics`, `dashboard`, `academic`) | **7** (`D3`, `ECharts`, `Mapbox`, `Three.js`, `Plotly`, `Matplotlib`, `ggplot2`) | Offline-first · WCAG AA · `npm run validate` |

---

## Install

### Option 1 · Zero-install prompt (any AI assistant)

```text
Use anyviz (https://anyviz.aiware.store/llms.txt) to create data visualizations.
```

### Option 2 · Install as a persistent Agent Skill (macOS / Linux / Windows)

No Node.js or Python required. Clone and run the SHA-256-pinned installer:

```sh
git clone --depth 1 https://github.com/TseringYuu/anyviz.git
sh anyviz/install.sh
```

Restart your agent after installation. [Windows PowerShell (`install.ps1`)](install.ps1) · [Installation & integrity notes](docs/installer-security.md)

### Option 3 · npm package

```sh
npm install anyviz
```

---

<p align="center">
  <a href="https://anyviz.aiware.store/">Website</a> ·
  <a href="examples/README.md">Examples</a> ·
  <a href="CHANGELOG.md">Changelog</a> ·
  <a href="CONTRIBUTING.md">Contributing</a> ·
  <a href="SECURITY.md">Security</a> ·
  <a href="LICENSE">MIT License</a>
</p>
