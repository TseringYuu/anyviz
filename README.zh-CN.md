<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/wordmark-light.svg">
    <img src="assets/wordmark.svg" alt="anyviz" width="280" height="102">
  </picture>
</p>

<h1 align="center">给智能体用的数据可视化技能</h1>

<p align="center">
  一套可自由组合的可视化语法与美学基础设施——从 3D 数字孪生与日间/暗色指挥大屏，到瑞士机构级数据报表与黑白印刷学术论文图，拒绝单一模板味。
</p>

<p align="center">
  <a href="https://github.com/TseringYuu/anyviz/releases/tag/v2.1.0"><img src="https://img.shields.io/badge/release-v2.1.0-0ea5e9?style=flat-square" alt="Release v2.1.0"></a>
  <a href="https://www.npmjs.com/package/anyviz"><img src="https://img.shields.io/npm/v/anyviz?style=flat-square&color=10b981" alt="npm version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#before--after">Before / After</a> ·
  <a href="#核心能力">核心能力</a> ·
  <a href="#安装技能">安装</a> ·
  <a href="https://anyviz.aiware.store/">官网</a> ·
  <a href="https://anyviz.aiware.store/llms.txt">llms.txt</a> ·
  <a href="README.md" lang="en">English</a>
</p>

---

## Before / After

相同模型（`gemini-4-hydrogen-tiered-high`）、相同原始 JSON（数字孪生案例挂载同一份纯静态 `.glb` 建筑与设备事实模型）、相同一句日常提示词——单次双盲生成，无风格技巧引导，全部 100% 完整无裁切展示。

<p align="center">
  <a href="https://anyviz.aiware.store/examples/logistics-twin/">
    <img src="assets/before-after-logistics-twin.png" alt="智慧物流分拣中心 3D 数字孪生 — Before vs After anyviz" width="100%">
  </a>
  <br>
  <sub><strong>智慧物流分拣中心 3D 数字孪生（L2 · 纯设施同模 GLB）</strong> — 基于同一份无写死货物的 `.glb` 设施模型，以遥测驱动全动态托盘与分拣流，实现 `3.3:1` 雕塑屋架阴影、`13/13` 物理接口全连通、0 穿模、一指标一空间落点柔和数据融合（立库玻璃水位幕墙、分拣环地坪表盘、月台进度条）、CAD 素模热力云图与堵包级联推演。<a href="https://anyviz.aiware.store/examples/logistics-twin/">在线 3D 交互体验 After ↗</a></sub>
</p>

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
| **交付物分流** | 先判断最小诚实形态：直接回答、精确表格、单图、学术论文图稿、经营报表、监控大屏或 **3D 数字孪生**（[`skills/anyviz/SKILL.md`](skills/anyviz/SKILL.md)）。 |
| **可组合美学基建** | **38** 种模板（20 统计图 · 8 关系图 · 3 地图 · 3 三维图 · **4 套 L1–L4 数字孪生尺度模板**）· **4** 套 2D 主题 + **5** 套 3D PBR 光影配方 · **6** 套顶刊规格预设（`Nature` / `Science` / `Cell` / `IEEE` / `Lancet` / `NeurIPS`）· **13** 个渲染适配器（`D3` / `ECharts` / `Mapbox` / `Three.js/R3F` / `CesiumJS` / `Babylon.js` / `UE5` / `Unity` / `Blender` / `Plotly` / `Matplotlib` / `ggplot2`），拒绝模板锁死。 |
| **3D 数字孪生能力** | 坚持「第一要务仍是数据可视化」的柔和数据融合（地坪弧/月台全跨度进度条/立库玻璃水位幕墙/CAD 素模热力云图）、纯设施 GLB 与动态遥测货物分离、`Box3` 零穿模/零悬空、端到端物理流接口连通（`<= 0.15m`）、雕塑光比 PBR（`>= 2.4:1`）、一指标一空间落点去重、确定性故障级联推演，并内置 **3D 模型能力前置提醒**（3D 能力较弱时平滑降级外部 GLB 挂载或 2.5D 等轴测平面孪生）。 |
| **自动化 Chrome 门禁** | 通过 [`wallboard_gate.py`](skills/anyviz/scripts/wallboard_gate.py)、[`publication_gate.py`](skills/anyviz/scripts/publication_gate.py) 与 [`twin_gate.py`](skills/anyviz/scripts/twin_gate.py) 离线拦截：3D 穿模/悬空/接口断头/指标重复挂载/白箱 IBL 冲灰、面积视觉重心偏斜、桑基流带遮挡、表格微条错位、无意义装饰序号及 3D 假拖拽。 |
| **精炼英文技能与生产纪律** | 全英文 Caveman 高密度压缩技能树（Markdown 提示词 token 精简 ~49%、核心规范零丢失）、离线零外网单文件交付、WCAG AA 对比度与黑白/色盲双编码安全。 |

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

## 社区与友链

- [LINUX DO](https://linux.do) — 新一代综合社区，讨论、分享、共建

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
