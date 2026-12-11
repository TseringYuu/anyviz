<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/wordmark-light.svg">
    <img src="assets/wordmark.svg" alt="anyviz" width="280" height="102">
  </picture>
</p>

<h1 align="center">给智能体用的数据可视化技能</h1>

<p align="center">
  一套可自由组合的可视化语法与美学基础设施——从日间/暗色 3D 指挥大屏，到瑞士机构级数据报表与黑白印刷学术论文图，拒绝单一模板味。
</p>

<p align="center">
  <a href="https://github.com/TseringYuu/anyviz/releases/tag/v2.0.0"><img src="https://img.shields.io/badge/release-v2.0.0-0ea5e9?style=flat-square" alt="Release v2.0.0"></a>
  <a href="https://www.npmjs.com/package/anyviz"><img src="https://img.shields.io/npm/v/anyviz?style=flat-square&color=10b981" alt="npm version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#before--after">Before / After</a> ·
  <a href="#安装技能">安装</a> ·
  <a href="https://anyviz.aiware.store/">官网</a> ·
  <a href="https://anyviz.aiware.store/llms.txt">llms.txt</a> ·
  <a href="README.md" lang="en">English</a>
</p>

---

## Before / After

相同模型（`gemini-4-hydrogen-tiered-high`）、相同原始 JSON、相同一句日常提示词——单次双盲生成，无任何风格技巧引导，全部 100% 完整无裁切展示。

<p align="center">
  <a href="https://anyviz.aiware.store/examples/hospital-er/">
    <img src="assets/before-after-hospital-er.png" alt="日间医院急诊调度大屏 — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>日间医院急诊调度大屏（16:9）</strong> — 单屏建筑蓝图风格、无遮挡患者流向桑基主视觉、5 种互补图型与均衡视觉重心。<a href="https://anyviz.aiware.store/examples/hospital-er/">在线交互体验 After ↗</a></sub>
</p>

<p align="center">
  <a href="https://anyviz.aiware.store/examples/aviation-globe/">
    <img src="assets/before-after-aviation-globe.png" alt="全球航线 3D 态势大屏 — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>全球航线 3D 指挥大屏（16:9）</strong> — 离线 Natural Earth 1:110m 点阵地球、轨道刻环与彗尾流光、鼠标直接拖拽旋转、对称挟持归因矩阵，全部 7 大枢纽与 7 条航路完整呈现。<a href="https://anyviz.aiware.store/examples/aviation-globe/">在线交互体验 After ↗</a></sub>
</p>

<p align="center">
  <a href="https://anyviz.aiware.store/examples/fund-report/">
    <img src="assets/before-after-fund-report.png" alt="量化基金季度机构简报 — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>量化基金季度简报</strong> — 将 3.7 屏滚动网页提炼为完整单页瑞士印刷排版，净值与水下回撤直出首屏，纵向因子棒棒糖避开重复条图，表格微条严格零基线共线对齐。<a href="https://anyviz.aiware.store/examples/fund-report/">在线查看 After ↗</a></sub>
</p>

<p align="center">
  <a href="https://anyviz.aiware.store/examples/battery-paper/">
    <img src="assets/before-after-battery-paper.png" alt="黑白印刷材料论文插图 — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>黑白印刷学术论文图</strong> — 纯白无框独立投稿图稿（装入相同预制期刊纸面相框以统一视觉对比），采用斜线/点阵/标记印刷双编码、真实 1:1 等比例 Nyquist 坐标与零曲线撞字。<a href="https://anyviz.aiware.store/examples/battery-paper/">查看无框原图 After ↗</a></sub>
</p>

<sub>以上全部案例均使用明确标注的合成数据，并经过离线无头 Chrome 自动化验证。更多示例见 <a href="examples/README.md"><code>examples/</code></a> 与 <a href="https://anyviz.aiware.store/#showcase">官网对比展示</a>。</sub>

---

## 核心能力

| 层次 | 能力说明 |
| :--- | :--- |
| **交付物分流** | 先判断该直接回答、给表格、画单图、出论文图稿、做经营报表还是做大屏（[`SKILL.md`](SKILL.md)）。 |
| **可组合美学基建** | **34** 种图表模板 · **4** 套主题（`modern` / `analytics` / `dashboard` / `academic`）· **6** 套顶刊物理规格预设（`Nature` / `Science` / `Cell` / `IEEE` / `Lancet` / `NeurIPS`）· **7** 个适配器（`D3` / `ECharts` / `Mapbox` / `Three.js` / `Plotly` / `Matplotlib` / `ggplot2`），自由组合无模板锁死。 |
| **自动化 Chrome 门禁** | 离线校验（[`scripts/wallboard_gate.py`](scripts/wallboard_gate.py) 与 [`scripts/publication_gate.py`](scripts/publication_gate.py)），自动拦截面积视觉重心偏斜、桑基流带遮挡、表格微条基线抖动、无意义装饰序号、数字不等宽及 3D 假拖拽。 |
| **生产级纪律** | 离线零外网单文件交付、WCAG AA 对比度、黑白/色盲双编码安全，无调试开关杂项。 |

---

## 安装技能

**一行命令安装（兼容 Claude Code / Cursor / Codex / Windsurf / Antigravity 等 30+ 智能体）：**

```sh
npx skills add TseringYuu/anyviz
```

**Claude Code 原生插件市场：**

```text
/plugin marketplace add TseringYuu/anyviz
/plugin install anyviz@anyviz
```

**零安装（直接粘贴给任意 AI 助手）：**

```text
使用 anyviz「https://anyviz.aiware.store/llms.txt」创建数据可视化图表
```

**离线校验脚本安装**（SHA-256 锁定，无需 Node.js 或 Python）：

```sh
git clone --depth 1 https://github.com/TseringYuu/anyviz.git
sh anyviz/install.sh
```

[Windows PowerShell (`install.ps1`)](install.ps1) · [安装与校验说明](docs/installer-security.md) · 或作为规范包安装：`npm install anyviz`

---

<p align="center">
  <a href="https://anyviz.aiware.store/">官网</a> ·
  <a href="examples/README.md">示例库</a> ·
  <a href="https://github.com/TseringYuu/anyviz/issues/new?template=fix-my-chart.yml">AI 丑图诊所</a> ·
  <a href="CHANGELOG.md">更新日志</a> ·
  <a href="CONTRIBUTING.md">参与贡献</a> ·
  <a href="SECURITY.md">安全策略</a> ·
  <a href="LICENSE">MIT 许可</a>
</p>
