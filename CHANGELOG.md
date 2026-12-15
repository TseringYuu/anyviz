# Changelog

All notable changes to anyviz are documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

本变更日志遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式与
[语义化版本](https://semver.org/lang/zh-CN/) 规范。

## [Unreleased]

## [2.1.0] - 2026-12-15

### Added 新增

- **Full 3D Digital Twin specification & cross-engine adapters**: Added `guides/digital-twin.md`, `aesthetics/digital-twin.json` (5 sculpted PBR lighting presets + 3 perceptually uniform ramps), 4 metric scale templates (`templates/twin/{equipment-assembly,facility-interior,campus-industrial,city-corridor}.md`), and 6 cross-engine adapters (`adapters/twin/{three-r3f,cesium,babylon,unreal,unity,blender}.md`) plus an explicit **3D model capability advisory** (external GLB/BIM mounting or 2.5D isometric SVG fallback when model 3D capability is limited).
  新增完整 3D 数字孪生规范与跨引擎适配体系（`guides/digital-twin.md`、`aesthetics/digital-twin.json` 5 套雕塑光比 PBR 配方、L1–L4 四级尺度模板、6 套跨引擎适配器及 3D 模型能力前置提示与外部 GLB/2.5D 降级路径）。
- **Universal 3D physics, topology, diegetic & lighting laws**: Established domain-agnostic hard rules for Diegetic Data-First telemetry (full-span `>= 65%` bay inlays, volumetric glass fill curtains, matte-clay Gaussian thermal contours), static facility GLB vs dynamic telemetry-driven `InstancedMesh` cargo separation, `Box3` zero-interpenetration/zero-floating physics, end-to-end physical flow topology continuity (`<= 0.15m`, `checkTopology()`), unlabeled silhouette recognizability, single-anchor non-duplication (`registerDiegeticBinding()`), sculpted key-to-fill lighting (`environmentIntensity <= 0.35`, `keyToFillRatio >= 2.4`), and a mandatory 5-point pre-delivery visual & physical self-audit.
  建立零领域特判的通用 3D 物理与柔和数据律：场景内生柔和数据融合、纯设施 GLB 与动态遥测货物分离、`Box3` 零穿模/零悬空、端到端物理流接口连通（`<= 0.15m`）、无标签轮廓可辨识、一指标一空间落点去重、雕塑光比 PBR 门禁与交付前 5 项像素级自审闭环。
- **Automated Digital Twin headless Chrome gate (`scripts/twin_gate.py`)**: Added offline verification and 12/12 unit tests (`scripts/test_twin_gate.py`, wired into `npm run validate:twin`) checking GLB loading, `0` collisions/floating/out-of-ground, `0` disconnected flow junctions, `0` duplicated diegetic bindings, sculpted key-to-fill optics, unobstructed 3D viewport, 5 view modes, bidirectional telemetry selection, deterministic `SIMULATED SCENARIO` honesty, and `prefers-reduced-motion`.
  新增数字孪生离线 Chrome 交付门禁 `scripts/twin_gate.py` 与 12 项单元测试（接入 `npm run validate:twin`）。

### Changed 变更

- **100% English Caveman-compressed skill tree (-49.1% Markdown prompt tokens)**: Translated and Caveman-compressed all 81 runtime skill files (`SKILL.md`, `guides/`, `aesthetics/`, `adapters/`, `templates/`) to concise, zero-fluff English with `0` remaining CJK characters while preserving 100% of core rules, numeric thresholds, code blocks, anchors, and negative constraints; verified with zero-coaching live blind runs across both 2D wallboards and 3D digital twins.
  将全部 81 份技能与规范文件统一为精炼全英文 Caveman 格式（Markdown 提示词 token 减少 49.1%、0 中文残留、核心规范零丢失），并通过 2D 电网大屏与 3D 物流数字孪生双盲实测零回退验证。
- **README & Showcase upgrade**: Added the Same-GLB Automated Logistics & Fulfillment Hub 3D Digital Twin Before/After comparison (`assets/before-after-logistics-twin.png`) and updated capability tables across `README.md`, `README.en.md`, and `README.zh-CN.md` (38 templates, 13 adapters, 4 2D themes + 5 3D PBR presets).
  README 与官网新增智慧物流分拣中心同模 3D 数字孪生 Before/After 实测对比及完整数字孪生能力说明。

## [2.0.0] - 2026-12-11

### Added 新增

- **Composable visual craft & aesthetic completeness standard**: Added `aesthetics/visual-craft.{md,json}`, `aesthetics/chart-proportions.json`, `scripts/check_aesthetics_math.py`, and offline `assets/geo/world-land-110m.json` (Natural Earth 1:110m Public Domain coastlines) covering lighting models, opacity ladders, shadow/gradient hygiene, golden-ratio chart proportions, WCAG/grayscale/Viénot colorblind mathematical verification, and **Visual Gravity & Optical Balance (视觉重心与构图平衡)**.
  新增可组合美学基础设施与完整度标准（光影模型、透明度阶梯、阴影/渐变卫生、黄金分割比例尺、WCAG/灰度/色盲数学核验、离线 Natural Earth 1:110m 地理资产与「视觉重心与构图平衡」指南）。
- **Unified publication & report Chrome gate (`scripts/publication_gate.py`)**: Added offline headless-Chrome verification for operating reports (`--mode report`) and frameless academic figures (`--mode academic`) verifying zero text overlaps, zero curve-text collisions, honest zero/1.0 axes, grayscale-safe dashed dual encoding, pure white frameless `#FFFFFF` plates, and **strict inline table micro-bar zero-baseline alignment** (`alignment.misalignedInlineTableBars`).
  新增面向经营报表与纯白无框学术论文图的离线 Chrome 交付门禁 `scripts/publication_gate.py`，自动拦截文字重叠、曲线撞字、截断基线、假论文框及表格内联微条零基线抖动。
- **Wallboard gate upgrades (`scripts/wallboard_gate.py`)**: Added zero-dependency Canvas pixel-level **area-weighted `visualGravity`** (catching panel centroid tilt and `L25/R25` outer-quarter starvation), **`svgFlowAndAlignment`** (catching Sankey/flow ribbon-over-card occlusions, stage-border badge collisions, SVG text overlaps, and misaligned table micro-bars), **`decorativeOrdinals`** (rejecting meaningless `01/02/03` slide numbers on live wallboards), **`innerPanelVoid`**, and **`duplicateChartTypes`** (anti-duplicate chart forms).
  升级大屏门禁 `scripts/wallboard_gate.py`，新增面积加权像素级视觉重心探针（`visualGravity`）、桑基流带遮挡与微条对齐检查（`svgFlowAndAlignment`）、无意义装饰序号拦截（`decorativeOrdinals`）、单面板内部空洞检测（`innerPanelVoid`）及同屏重复图型检查。

### Changed 变更

- **Zero house-template lock-in ("去 anyviz 味")**: Refactored `SKILL.md`, `guides/monitoring-wallboard.md`, `guides/operating-report.md`, `guides/academic-publication.md`, and `templates/3d/globe-3d.md` around composable aesthetic infrastructure, C-position data-subject anchoring, 4-layer domain-native wallboard architectural ornamentation, pure frameless academic plates (for external framing or direct LaTeX/Word insertion), and strict bans on thick colored `border-left` accent hacks.
  重构核心技能与三大场景指南，确立「数据优先选对图、美学即基础设施、面向非专家的场景菜单、反同构去模板味」四项原则，支持 C 位数据主体提炼、4 层题材化大屏装饰与纯白无框学术图稿。
- **README & blind Before/After showcase**: Replaced legacy showcase media with four one-shot blind, 100%-uncropped Before/After comparisons on identical model and everyday prompts (`hospital-er`, `aviation-globe`, `fund-report`, `battery-paper`).
  README 与官网同步替换为 4 组同模型极简提示词、100% 无裁切的精选 Before/After 实测对比。

### Removed 移除

- Cleaned up 10 legacy unreferenced promo/showcase media files (`assets/anyviz-showreel*`, `assets/demo*.gif`, `assets/showcase*.{png,gif}`) and obsolete `scripts/make_demo_gif.py`, trimming over 15 MB from the repository.
  清理 10 份不再使用的旧版 GIF/MP4/PNG 宣传素材与废弃脚本，精简仓库体积超 15 MB。

## [1.1.0] - 2026-12-04

### Added 新增

- **Page design loop & deliverable routing**: Added `guides/page-design-loop.md`, `guides/delivery-examples.md`, `guides/operating-report.md`, and `templates/page-design-receipt.{json,md}` to route tasks to the minimal fitting deliverable (direct answer, table, chart, publication figure, operating report, or wallboard) before styling.
  新增页面设计回路与交付物分流体系（含经营报表与设计凭据规范），先定最小交付物，再走构图—实拍—复评回路。
- **Monitoring & analytical wallboard specification + SVG material system**: Added `guides/monitoring-wallboard.md`, `guides/wallboard-svg-materials.md`, `templates/wallboard-instrument.md`, `premium-ui.json`, and offline reference specimens (`examples/iot-energy/`, `examples/report-studio/operating/`, `examples/wallboard-svg-materials/`).
  新增值守与分析大屏规范、原创静态 SVG 材质系统与多套离线参考样例。
- **Unified real-browser wallboard gate & DOM probes**: Added `scripts/wallboard_gate.py`, `scripts/check_svg_geometry.mjs` (`inspectSvgGeometry`, `inspectOrnamentLanes`, `inspectWallboardFit`, `inspectWallboardTypography`, `inspectWallboardHierarchy`, `inspectWallboardDensity`, `inspectCoincidentMarks`), `scripts/check_wallboard_svg_materials.py`, `scripts/check_page_design.py`, `scripts/wallboard_art.py`, and full unit tests under `npm run validate:page-design`.
  新增统一真机浏览器门禁 `scripts/wallboard_gate.py` 与全套 DOM/像素探针，覆盖反同质卡片墙层级、反大块死空白密度、排版字阶与 0–9 等宽、重合坐标零抖动、无头材质开关像素差值（`materialsOffClass`）及 3D 场景真机鼠标拖拽旋转（`dragOrbit`）。

### Changed 变更

- Upgraded `SKILL.md` wallboard workflow to an enforceable four-stage protocol: evidence & deletion test, architectural surface hierarchy with flagship dark-optics craft & direct 3D mouse drag-to-orbit, zero debug-toggle chrome (materials & kinetic motion enabled by default), and mandatory real-browser pixel verification.
  将 `SKILL.md` 大屏分支升级为四阶段强制门禁，确立旗舰级 3D 光学主视觉、零死空白紧凑排布、正式页面零调试开关与 3D 鼠标直接拖动旋转标准。

## [1.0.3] - 2026-08-06

### Added 新增

- Native shell installers for macOS, Linux, and Windows install the complete anyviz Agent
  Skill into the shared Agent Skills directory and every detected agent-specific skill root,
  without requiring Node.js or Python.
  新增 macOS、Linux 与 Windows 原生安装脚本，无需 Node.js 或 Python，即可把完整 anyviz
  Agent Skill 安装到通用目录与检测到的各 Agent 独立目录。
- Installer regression coverage verifies initial installation, supporting resources,
  agent detection, and idempotent updates.
  新增安装器回归测试，覆盖首次安装、配套资源、Agent 检测与幂等更新。

### Changed 变更

- All 53 runtime prompt files were compressed while preserving chart-selection behavior,
  hard constraints, accessibility rules, adapter code, and template data contracts.
  精简全部 53 个运行时提示文件，保留选图行为、硬约束、无障碍规则、适配器代码与模板数据契约。
- The main skill now uses progressive disclosure, and all 34 chart templates share shorter,
  consistent section names for faster scanning and lower context usage.
  主技能改用渐进式加载；34 个图表模板统一短章节名，降低上下文占用并提升检索效率。

## [1.0.2] - 2026-07-08

### Added 新增

- `guides/academic-publication.md` — publication rules for academic papers, university
  research projects, bound Word/PDF documents, captions, source notes, legend clearance,
  visual centering after export, and timeline marker aspect preservation.
  新增学术论文与研究报告图表规则，覆盖题注、资料来源、装订文档、导出后视觉居中、图例安全距离与时间轴节点防变形。
- `aesthetics/default.json` now defines canvas-anchored title alignment, legend clearance
  safe areas, export visual-centering policy, and default embedded-source policy.
  默认美学规范新增画布级标题居中、图例安全区、导出视觉居中与图内资料来源策略。
- `aesthetics/themes/academic.json` now includes a `publication` section for formal
  research-report and thesis contexts.
  Academic 主题新增 `publication` 区块，面向高校研究项目、论文、研究报告与装订文档。
- Package entry points now expose core guide paths through `anyviz.guides.*`, with matching
  npm export-map entries for all core guides.
  npm 入口新增 `anyviz.guides.*`，并在 export map 中公开全部核心指南路径。
- `scripts/check_package_exports.js` validates that published guide APIs resolve to files
  present in the package.
  新增包导出校验脚本，确保指南 API 与实际文件一致。

### Changed 变更

- Matplotlib, D3, ECharts, and ggplot2 adapters now document canvas-level titles, dedicated
  legend bands, safer legend-to-plot spacing, and publication-friendly export behavior.
  各技术栈适配指南统一补充画布级标题、图例安全带、图例与绘图区间距、出版型导出规则。
- README, README.en, SKILL, layout, consistency, and legend guides now include explicit
  references to chart centering, title centering, legend clearance, and academic publication
  behavior.
  主文档、工作流入口与相关指南补充图表居中、标题居中、图例间距与论文出版场景规则。
- `npm run validate` now runs both theme validation and package-export validation.
  主验证命令同时覆盖主题规范与包入口导出一致性。

### Fixed 修复

- Theme validation now rejects charts that disable export visual centering, use axis-centered
  titles where canvas-centered titles are required, or place legends too close to titles,
  axes, data labels, or plot areas.
  主题校验器现在会拦截导出视觉居中关闭、标题以坐标轴而非画布居中、图例与标题/轴/标签/绘图区过近等问题。
- Academic source-note rules now prevent duplicate source notes inside chart images when
  the document layer already renders captions and source paragraphs.
  学术场景下避免图像内部与文档层重复绘制资料来源说明。
- Timeline guidance now avoids aspect distortion caused by axis-transform circles, favoring
  scatter/symbol markers that preserve circular geometry.
  时间轴规则避免使用易被拉伸的坐标轴变换圆形，优先采用保持圆形比例的 scatter/symbol 节点。

## [1.0.1] - 2026-06-17

### Added 新增

- `guides/legend-layout.md` — legend positioning rules covering viewBox bounds checking,
  label collision avoidance, 2×N grid layout for ≥4 items, horizontal centering, and
  academic theme line-style differentiation. Based on real-world layout bugs encountered
  in multi-chart document generation.
  图例布局规则：viewBox 边界检查、标签避让、4 项以上 2×N 网格、水平居中、学术主题线型冗余。
  基于多图表文档生成中遇到的实际布局 bug 总结。
- `aesthetics/themes/academic.json` — added `line_style_differentiation` section defining
  stroke-dasharray mapping for series 0-4+ (solid / long-dash / short-dash / dotted / cycle).
  Academic 主题新增线型差异化配置，定义系列 0-4+ 的 stroke-dasharray 映射。
- `templates/charts/bar-chart.md` — added design points 6-7 (negative bar label clearance,
  horizontal diverging bar label separation) and expanded Diverging Bar variant with
  concrete layout diagrams and common-error callouts.
  柱状图模板新增负值标签避让规则和横向双向条形图标签分侧规则。
- `templates/charts/radar-chart.md` — added design points 7-8 (legend vs dimension label
  avoidance, academic theme multi-entity line-style differentiation).
  雷达图模板新增图例与维度标签避让规则和学术主题多实体线型区分规则。
- `templates/charts/line-chart.md` — added design points 6-7 (legend bounds checking,
  dual-axis legend annotation).
  折线图模板新增图例边界检查和双轴图例标注规则。

## [1.0.0] - 2026-05-28

### Added 新增

- Initial public release. 初始公开发布。
- **Chart template library: 34 templates** / 图表模板库 34 种:
  - `charts/` (20): bar, line, scatter, area, pie/donut, histogram, box plot, heatmap,
    radar, waterfall, density, waffle, dot, slope, small multiples, calendar heatmap,
    candlestick, hexbin, parallel coordinates, scatter matrix
    （柱状、折线、散点、面积、饼/环、直方图、箱线、热力、雷达、瀑布、密度、华夫、点图、
    坡度、小倍数、日历热力、烛台、六边形分箱、平行坐标、矩阵散点）
  - `maps/` (3): choropleth, bubble map, flow map（面量图、气泡地图、流向地图）
  - `graphs/` (8): sankey, chord, force-directed, treemap, sunburst, dendrogram,
    arc diagram, alluvial（桑基、和弦、力导向、树图、旭日、树形、弧形、冲积）
  - `3d/` (3): globe, scatter 3D, surface（3D 地球、3D 散点、曲面）
- `templates/TEMPLATE-SPEC.md` — unified five-section template specification.
  统一五段式模板规范。
- Four built-in themes: `modern`, `analytics`, `dashboard`, `academic`.
  四套内置主题。
- Five-stage visualization pipeline: analysis → aesthetics → adaptation → consistency → accessibility.
  五阶段可视化流水线。
- Multi-stack adapters: D3.js, ECharts, Mapbox, Three.js (web); Plotly, Matplotlib (Python);
  ggplot2 (R). 多技术栈适配器。
- Authoritative aesthetic spec in `aesthetics/default.json` plus `color.md`, `typography.md`,
  `layout.md`. 权威美学规范。
- Decision guides: `chart-selection.md`, `color-guide.md`, `consistency-rules.md`,
  `customization-guide.md`, `accessibility.md`. 决策、定制与无障碍指南。
- `scripts/theme_validator.py` for automated theme-consistency validation.
  主题一致性校验脚本。
- Open-source community files: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md`, `SECURITY.md`,
  GitHub issue/PR templates, and CI workflow. 开源社区配套与 CI。
- SVG brand assets: `assets/banner.svg`, `assets/wordmark.svg`.
  纯 SVG 品牌视觉资产。
- npm package entry (`package.json`, `index.js`). npm 程序化入口。

### Changed 变更

- All templates completed to the five-section structure.
  所有模板补齐五段式结构。
- Aesthetic guides expanded: palette generation, dark themes, number typography, label de-overlap,
  multi-chart grid layout, responsive design, interaction consistency.
  审美指南扩充：色板生成、深色主题、数字排版、标签防重叠、多图布局、响应式、交互一致性。
- `examples/` restructured into runnable `.html` files with per-scenario READMEs.
  示例重构为可运行 HTML + 场景 README。
- `README.md` / `README.en.md` rewritten with SVG banner and corrected figures.
  README 重写，更新横幅与事实数据。

### Fixed 修复

- `scripts/theme_validator.py`: per-chart validation for top-level `charts` arrays;
  default-palette prefixes no longer flagged as customizations.
  修复多图表校验漏检；默认色板前缀不再误报为定制。

### Removed 移除

- Legacy raster logo and pre-rendered promo media, replaced by SVG assets.
  移除旧位图 logo 与预渲染宣传素材。

[Unreleased]: https://github.com/TseringYuu/anyviz/compare/v2.0.0...HEAD
[2.0.0]: https://github.com/TseringYuu/anyviz/compare/v1.1.0...v2.0.0
[1.1.0]: https://github.com/TseringYuu/anyviz/compare/v1.0.3...v1.1.0
[1.0.3]: https://github.com/TseringYuu/anyviz/compare/v1.0.2...v1.0.3
[1.0.2]: https://github.com/TseringYuu/anyviz/compare/v1.0.1...v1.0.2
[1.0.1]: https://github.com/TseringYuu/anyviz/compare/v1.0.0...v1.0.1
[1.0.0]: https://github.com/TseringYuu/anyviz/releases/tag/v1.0.0
