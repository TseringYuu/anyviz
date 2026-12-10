<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/wordmark-light.svg">
    <img src="assets/wordmark.svg" alt="anyviz" width="280" height="102">
  </picture>
</p>

<h1 align="center">给智能体用的数据可视化技能</h1>

<p align="center">
  一套面向编程智能体的可视化语法——覆盖 3D 态势指挥大屏、期刊级学术论文插图与高管经营数据报表。
</p>

<p align="center">
  <a href="https://github.com/TseringYuu/anyviz/releases/tag/v1.1.0"><img src="https://img.shields.io/badge/release-v1.1.0-0ea5e9?style=flat-square" alt="Release v1.1.0"></a>
  <a href="https://www.npmjs.com/package/anyviz"><img src="https://img.shields.io/npm/v/anyviz?style=flat-square&color=10b981" alt="npm version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#showcase">Showcase</a> ·
  <a href="#同模型盲测对比">同模型对比</a> ·
  <a href="#安装技能">安装</a> ·
  <a href="https://anyviz.aiware.store/">官网</a> ·
  <a href="https://anyviz.aiware.store/llms.txt">llms.txt</a> ·
  <a href="README.md" lang="en">English</a>
</p>

---

## Showcase

<p align="center">
  <a href="https://anyviz.aiware.store/examples/cyber-globe/">
    <img src="assets/demo-cyber-globe.gif" alt="全球网络安全态势 3D 大屏 — 鼠标拖拽交互实录" width="100%">
  </a>
  <br>
  <sub><strong>3D 全球安全态势大屏（16:9）</strong> — 离线高分 Canvas 3D 黑曜石点阵地球、渐细激光飞线与地表投影、45° 战术 HUD 铭牌、支持鼠标直接拖动旋转，零死空白。<a href="https://anyviz.aiware.store/examples/cyber-globe/">在线交互体验 ↗</a></sub>
</p>

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://anyviz.aiware.store/examples/academic-paper/">
        <img src="assets/showcase-academic-paper.png" alt="学术论文多面板插图" width="100%">
      </a>
      <p>
        <strong>学术论文多子图</strong> · <a href="https://anyviz.aiware.store/examples/academic-paper/">在线查看 ↗</a><br>
        <sub>期刊印刷级多面板排布：95% 置信带时序、0 锚定流域森林图、深度-年代热力阵、直接标注与黑白打印友好双编码。</sub>
      </p>
    </td>
    <td width="50%" valign="top">
      <a href="https://anyviz.aiware.store/examples/operating-review/">
        <img src="assets/showcase-data-report.png" alt="高管经营数据报表" width="100%">
      </a>
      <p>
        <strong>高管经营数据报表</strong> · <a href="https://anyviz.aiware.store/examples/operating-review/">在线查看 ↗</a><br>
        <sub>出版风 ARR 瀑布桥、区域增长哑铃图与算术全口径对账明细表，内置比例微柱与等宽排版。</sub>
      </p>
    </td>
  </tr>
</table>

<sub>以上全部案例均使用明确标注的合成数据，并在离线无头 Chrome 完成渲染验证。更多示例见 <a href="examples/README.md"><code>examples/</code></a> 与 <a href="https://anyviz.aiware.store/showreel/">官网动态演示</a>。</sub>

---

## 同模型盲测对比

<sub>完全同一模型、同一份合成数据与相同视口尺寸（左侧零 <code>anyviz</code> 规则中性盲测，右侧启用 <code>anyviz v1.1.0</code>），均在离线无头 Chrome 实测审计。</sub>

<p align="center">
  <img src="assets/before-after-wallboard.png" alt="3D 指挥大屏同模型盲测对比" width="100%">
  <br>
  <sub><strong>3D 态势指挥大屏</strong> — 盲测版本出现 5 个 KPI 标题截断、左下卡片纵向裁切 22px 与调试按钮冗余；<code>anyviz v1.1.0</code> 实现 0 截断、0 裁切、三级表面层次与通透黑曜石 3D 地球。</sub>
</p>

<p align="center">
  <img src="assets/before-after-report.png" alt="高管经营报表同模型盲测对比" width="100%">
  <br>
  <sub><strong>高管经营数据报表</strong> — 盲测版本在右侧散点图出现 3 处 SVG Y 轴文字重叠与卡片胶囊堆砌；<code>anyviz v1.1.0</code> 零重叠交付社论纸张层次、区域哑铃图与显式桥接对账总账。</sub>
</p>

<details>
  <summary><strong>学术期刊出版图</strong> — 印刷级 Nature 风格图版 vs 网页圆角 UI 卡片</summary>
  <p align="center">
    <img src="assets/before-after-academic.png" alt="学术期刊出版图同模型盲测对比" width="100%">
    <br>
    <sub>盲测版本套用了圆角网页 UI 卡片与顶部 KPI 条、纯色实线不利于灰度打印且森林图横轴截断在 0.6–1.4；<code>anyviz v1.1.0</code> 输出纯白印刷图版、实/虚线双编码与 0 锚定比例尺。</sub>
  </p>
</details>

---

## 核心能力

| 层次 | 能力说明 |
| :--- | :--- |
| **交付物分流** | 先判断该直接回答、给表格、画单图、出论文图稿、做经营报表还是做大屏（[`SKILL.md`](SKILL.md)）。 |
| **设计语法库** | **34** 种图表模板 · **4** 套主题（`modern` / `analytics` / `dashboard` / `academic`）· **6** 套顶刊物理规格预设（`Nature` / `Science` / `Cell` / `IEEE` / `Lancet` / `NeurIPS`，见 [`aesthetics/journal-presets.json`](aesthetics/journal-presets.json)）· **7** 个适配器（`D3` / `ECharts` / `Mapbox` / `Three.js` / `Plotly` / `Matplotlib` / `ggplot2`）。 |
| **大屏真机门禁（`v1.1.0`）** | 统一离线 Chrome 门禁（[`scripts/wallboard_gate.py`](scripts/wallboard_gate.py)），自动拦截卡片墙同质化、侧栏死空白、数字不等宽、重合点抖动、伪材质及 3D 假拖拽。 |
| **生产级纪律** | 离线零外网单文件交付、WCAG AA 对比度、色盲安全配色，默认全开材质与细腻动效，无调试开关杂项。 |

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
