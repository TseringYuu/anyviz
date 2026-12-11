---
name: anyviz
description: >-
  Choose whether to visualize data at all, then produce the right answer, table, figure,
  operating report or monitoring wallboard. 依据任务与数据粒度决定是否画、画什么，并生成可核验的交付物。
---

# anyviz

`anyviz` 的四项核心原则：
1. **数据优先，选对图表**：用最恰当、最诚实的图形（或直接回答/精确表格）展现数据本身，绝不为了画图而画图、绝不靠截断轴或假指标误导读者。
2. **美学即基础设施，而非单一模板**：色彩体系、光影参考、比例尺、排印规范、色盲/灰度校验与离线地理资产都是**可自由组合的画材与积木**，供用户与 Agent 按题材发挥想象，而非一套强行量化的“统一审美模具”。
3. **场景引导面向非专业人士**：针对大屏、经营报表、学术出版与交互产品，提供清晰的避坑清单与**多元参考构图/风格菜单**，帮助非数据专业人士快速做出专业级决策表达。
4. **反同构与“去 `anyviz` 味”**：不同题材、不同数据结构、不同受众的作品，应当长出完全不同、高度定制的视觉身份与布局结构——绝不应看起来像同一套模板换了文字。

只加载所选路径需要的资源。

## 流程

### 0. 先选交付物，再决定是否画图

先从上下文推断：**谁要做什么决定？读一次、对账还是持续值守？** 核实可用的时间粒度、维度、单位、聚合口径和缺失信息。不要让用户替你选图。优先选择能完成工作的最小交付物：

| 需求 | 交付物与下一步 |
|---|---|
| 单个总数、最大项、能一句说清的事实 | **直接回答并停止**：数字、范围、单位；并列第一如实说明。不要图、主题、代码或设计说明。 |
| 需要精确逐项查数、复制、核对或对齐很多标签 | **表格**：明确行粒度、列名、单位、小计和缺失标记；不为表格附装饰图。 |
| 趋势、分布、排名差距等关系比一串数字更好读 | **单图**：进入下方选图流程，附直接标签、数据或等价表。 |
| 论文/印刷需要可引用的独立图稿 | **出版图**：先读 `guides/academic-publication.md`、`aesthetics/journal-presets.json`、`aesthetics/visual-craft.md` 与 `aesthetics/themes/academic.json`，按目标期刊规范与数据形态自由选配版式和色系，交付前用 `scripts/publication_gate.py --mode academic` 排查客观排版/重叠瑕疵并复核像素。 |
| 负责人要解释变化、切期间、对账或导出 | **经营报表**：先读 `guides/operating-report.md`、`aesthetics/visual-craft.md` 与 `aesthetics/themes/analytics.json`，依据行业气质与数据核心问题从多元版式/色系菜单中选择最适配结构并全口径勾稽，交付前用 `scripts/publication_gate.py --mode report` 排查客观瑕疵并复核像素。 |
| 值守人要远看异常，或需要在共享墙面同时阅读多维证据 | **数据大屏**：先读 `guides/monitoring-wallboard.md`；先挖掘数据真实支持的判断与维度，按题材与核心关系自主选择焦视觉、空间拓扑与配色气质，再通过 `scripts/wallboard_gate.py` 核验客观可读性与防裁切底线。 |

复杂请求可以组合，但不要把总数升级成一整页。只问会改变结论的缺失信息；能安全交付较小结果就先交付。缺明细不编造筛选，缺事件时间不声称实时，缺分母不把百分比相加。同一数据如何产生不同答案，见 `guides/delivery-examples.md`。

### 0.5 整页先做“构图—实拍—复评”，拒绝套固定模具

当交付物是一整页、交互数据产品、经营报表或数据大屏，**先读并执行 [页面设计回路](guides/page-design-loop.md)**：用同一份数据对比两种不同阅读路径的构图，说明选哪一种、舍弃什么；让主视觉真正编码数据本质，再自由选配最贴合题材的色彩、材质与排印层级。**做一次“换题材检验”**：如果把当前主题换掉、只改文字标签，版式和皮肤照样能原封不动套用，说明落入了模板思维，应重新从数据关系反推结构。实现后在目标分辨率与窄屏实拍，观察真实像素并修复影响阅读的客观硬伤。

本回路只用在页面：数值/精确表格完成即止，单张图和独立印刷图仍用既有路径。

**大屏引导（数据主体 C 位 + 自主光影与装饰工艺 + 反模板化）：**
1. **数据主体识别与 C 位锚定（核心第一步）**：先完成[证据覆盖检查](guides/monitoring-wallboard.md#evidence-coverage-before-composition)与**删减检验**，用同一份系统证据对比常规读法与题材化主构图。**在画任何布局前，先从原始数据中提炼出唯一核心「数据主体」并推上视觉 C 位**（例如：全球航线/海运 → 空间地球或大尺度航路图；区域电网 → 巨幅鸭子曲线/实时潮流与母线拓扑；医院急诊 → 患者分诊→留观→住院床位的实时瓶颈流图；算力集群 → 多机房/机柜热力拓扑；交易风控 → 核心行情波形与深度盘口）——给 C 位主体最突出的视觉面积、最高图形表现力与第一眼主读数，其余辅助数据围绕 C 位形成主次层次，**严禁**让 4 个同级图表平分秋色或等宽三栏卡片墙。
2. **自主创作高工艺题材化装饰、光影与材质**（读 `guides/monitoring-wallboard.md`、`guides/wallboard-svg-materials.md`、`aesthetics/chart-proportions.json`、`aesthetics/visual-craft.md`）：
   - **拒绝扁平素色 CSS 盒子，主动营造大屏级建筑装饰与仪器质感**：大屏必须具备一眼可见的原创 inline SVG 建筑化装饰系统（不限于 2px 小角标！）——依据题材自由设计**雕塑感切角/双轨页眉结构冠、精密面板卡尺角框与发光微倒角棱、面向 C 位主体的定向光学聚光/雷达刻环/大气景深、题材化背景工程网格或建筑蓝图刻度标尺、HUD 折线标靶与节点微流光**，完成[标题、材质与内距小样](guides/wallboard-svg-materials.md#craft-study-before-full-build)并原创实装[SVG 素材](guides/wallboard-svg-materials.md)，使开关材质时的像素视觉变化显著可感（推荐 `>= 4%`）；
   - **空间拓扑与色系自由分化**：按数据主体选最匹配的布局（宽幅主时序波形、系统拓扑/流向主干、非对称双核分屏、白昼高对比控制墙，或仅在真实全球经纬度流向时启用 3D 地球 `templates/3d/globe-3d.md` + `assets/geo/world-land-110m.json`）；`90/8/2` 只是克制比例原理，色相完全按题材自由定制；
   - **严禁用粗彩色 `border-left` 左边框色条敷衍模块层级**：支撑区与 C 位区应通过空间尺度、开放无框/精密切角仪表框切换、表面微明度阶、排印与原创 SVG 装饰分化角色，绝不靠给面板随机贴一条厚左边框来凑差异。
3. **视觉重心平衡、零无意义序号、流向防遮挡、图型均衡与实拍复核**：
   - **严禁给大屏各模块标题贴无意义装饰序号**：同时可见的大屏不是幻灯片目录，禁止使用 `01 / 02 / 03`、`1. / 2.`、`SEC-01` 等顺序编号装饰模块标题（`wallboard_gate.py` 的 `decorativeOrdinals` 自动拦截）；
   - **严控面积加权「视觉重心」（Visual Gravity，见 `aesthetics/visual-craft.md` §4）**：细文字无法抵消实心色块的视觉质量！热力图/矩阵须采用「左精简标签 + 居中色块矩阵 + 右行合计/占比列」对称挟持（或顶标全宽矩阵）避免左轻右沉；散点图按数据跨度裁轴避免挤死一角；圆环图例补齐对重条（由 `wallboard_gate.py` 的面积加权 `visualGravity` 核验 `gx ∈ [0.38, 0.62]` 且左右外侧 25% 不出现单边饥饿 `>= 2.5×`）；
   - **桑基/流向图防遮挡纪律**：阶段卡片之间预留充足空白通道（`>= 76px`），流向带 `<g>` 必须绘制在节点卡片底层且使用贴边闭合填充带而非粗 `stroke-width` 盖压卡片，数值徽章完整居于净通道内（由 `svgFlowOcclusion` 自动拦截）；
   - **同屏视觉均衡（避免重复同图型）**：同一大屏内尽量避免并排或同墙放置两份视觉形态完全相同的图表（由 `duplicateChartTypes` 核验）；
   - **杜绝单面板内部空洞**：单面板内部严禁出现 `>= 56px` 死空洞（由 `innerPanelVoid` 自动拦截）；表格内联微条必须共享严格零基线（`leftSpread <= 2px`）；
   - 让图表自然比例反推网格；重合坐标严禁抖动挪点；数字保持 `tabular-nums` 等宽；单文件离线交付保留零外网 CSP；交付前运行 `scripts/wallboard_gate.py`（含 `visualGravity`、`decorativeOrdinals`、`svgFlowOcclusion`、`innerPanelVoid`、`duplicateChartTypes`、空数据/零分母/窄屏/静止帧反例与客观 fit/比例/chrome 检查）并打开 PNG 逐像素复核。

**经营报表引导（多元出版范式 + 图型互补 + 勾稽与对齐底线）：**
- 读 `guides/operating-report.md`、`aesthetics/visual-craft.md` 与 `aesthetics/themes/analytics.json`：按行业与阅读目的自由选择版式（**瑞士冷白机构简报**、**杂志左右双栏叙事简报**、**65/35 非对称诊断页**、**单页方差总账**等）与配色底面（冷白 `#FFFFFF`、暖纸 `#FAF8F4`、极浅灰 `#F6F7F9`、克制炭黑页眉或品牌主色），**绝不把所有报表都做成同一套模具**。
- **同页图型均衡与微条严格对齐**：单页报表内的多个子图应采用视觉互补的表达形式；表格内联微条（如权重/贡献条）必须使用固定宽度轨道 + 固定宽度右对齐等宽数字双槽，确保整列微条起点严格共线（`leftSpread <= 2px`，由 `publication_gate.py` 自动拦截）。
- 客观底线：全页算术勾稽、柱/条/瀑布图强制零基线、无装饰渐变/阴影卡片墙/工具按钮杂音、紧凑单页无溢出、零文字重叠；交付前用 `scripts/publication_gate.py --mode report` 核验并查看 `native.png`。

**学术出版图引导（纯白无框独立投稿图稿 + 彩色/灰白双路线 + 印刷底线）：**
- 读 `guides/academic-publication.md`、`aesthetics/journal-presets.json`、`aesthetics/visual-craft.md` 与 `aesthetics/themes/academic.json`：按目标期刊（*Nature* / *Science* / *Cell* / *IEEE* / *Lancet* / *NeurIPS*）拉开字体、子图标签与视觉身份；同时支持**低饱和彩色科学图版**与**纯灰白便于黑白打印的期刊论文模式（黑/炭灰/中灰/浅灰 + 实/虚/点线 + 斜线/点阵填充纹理 + 实/空心几何标记）**；按子图数量与数据几何自由选配版式，**绝不千篇一律套单一模具**。
- **纯白无框独立图稿原则（Frameless Submission-Ready Plate）**：学术论文图默认输出**纯白 `#FFFFFF` 无外框、可直接插入 LaTeX / Word 稿件的独立多子图图版**（仅包含图题/子图面板/图例/统计注释/简明图注；**严禁**外层灰色 PDF 桌面背景、**严禁**伪造的论文摘要与双栏假正文、**严禁**外纸阴影框或网页工具按钮）。若用于对外案例演示，应在外部用预先准备好的统一「期刊纸面相框」包裹成品图，而不让提示词现编假论文页面。
- 客观底线：全画布纯白 `#FFFFFF` 无框、无网页导出/筛选工具按钮、无图内商业 KPI 卡片、零文字重叠与零撞线、单图视觉重心均衡、诚实坐标锚点（正速率锚 `0`、比值锚 `1.0`）、多曲线具备黑白打印可区分的线型/标记双编码；交付前用 `scripts/publication_gate.py --mode academic` 核验并查看 `native.png`。

### 1. 分析（仅对仍需要图形的路径）

- 数据：变量数量、数值/类别/时间/地理/层次类型、规模、分布、缺失、异常。
- 意图：比较、分布、关系、组成、趋势、地理、层次、流程。

### 2. 选图与主题

1. 读 `guides/chart-selection.md`；单图不足时用组合图或多视图。
2. 读对应模板：`templates/charts/`、`maps/`、`graphs/`、`3d/`。新增或修改模板遵循 `templates/TEMPLATE-SPEC.md`。
3. 按场景加载主题：

| 场景 | 主题 |
|---|---|
| 经营报告、PPT、商业汇报、报告中的图 | `analytics` |
| 值守大屏（已完成主画面取舍） | `dashboard` 提供状态语义和基础可读性；表现语言由任务决定，不由主题规定 |
| 论文、期刊、学位论文、印刷 | `academic` |
| 网页、交互产品、社交媒体、通用 | `modern` |

场景模糊且缺失信息会改变交付物时询问；仅是风格选择时，根据读者与数据作决定。主题是所选页面的共同基础，不是不可更改的页面布局。

### 3. 应用美学

- 先读权威配置 `aesthetics/default.json`、`aesthetics/visual-craft.md`（统一光影、透明度、阴影、渐变控制、数据美学、色盲/灰度数学门槛与克制红线）、`aesthetics/chart-proportions.json`（黄金分割长宽比与 90/8/2 预算）与所选 `aesthetics/themes/*.json`。
- 按需读：色彩 `aesthetics/color.md`、排版 `aesthetics/typography.md`、布局 `aesthetics/layout.md`。
- 色板选择读 `guides/color-guide.md`；自然语言定制读 `guides/customization-guide.md`。
- 用户明确值覆盖主题；主题覆盖默认值。覆盖项传递到同一输出全部图表。
- 独立图稿保持完整画布居中题名、图例安全带与导出检查。**整页的主标题服从实际阅读顺序**；不要把未标注的数字、居中页头、等宽卡片或固定色板当作高级感。图表的题名与页面题名是两件事。

### 4. 选技术栈

| 环境/条件 | 选择 | 适配器 |
|---|---|---|
| Web 已装 ECharts；或要求快速开箱 | ECharts | `adapters/web/echarts.md` |
| Web 已装 Mapbox；地理交互 | Mapbox | `adapters/web/mapbox.md` |
| Web 已装 Three.js；3D | Three.js | `adapters/web/three.md` |
| Web 无已知依赖；高定制 | D3.js | `adapters/web/d3.md` |
| Python 交互/Jupyter | Plotly | `adapters/python/plotly.md` |
| Python 论文/出版 | Matplotlib | `adapters/python/matplotlib.md` |
| R/统计 | ggplot2 | `adapters/r/ggplot2.md` |

地理优先 Mapbox（Web）或 Plotly Mapbox（Python）；3D 优先 Three.js 或 Plotly 3D。先检查项目依赖，不凭空引入库。

#### HTML 大屏硬约束

- `init` 前根容器必须可见、非零，并有明确 `width` 与 `height`/`min-height`；`flex: 1` 不算显式高度。
- 地图使用本地注册资产或已验证降级，不只依赖远程脚本。
- 密集标签启用 `hideOverlap`、截断、抽稀或重排。
- 若任务确实需要卡片，相关部件的间距、边框、交互保持一致；横向记录、整幅图版或直接标注可以完全不使用卡片。

### 5. 校验

整页另完成设计回路的实拍复评；无法运行时写明什么没有测到，不能用 DOM/静态检查冒充看过像素。

多图表读 `guides/consistency-rules.md`：统一字体角色、实体颜色、间距、线点样式、数值格式、标注、图表语义、交互。图例 ≥4 项用 2×N 网格；细则见 `guides/legend-layout.md`。

论文/印刷报告图稿另读 `guides/academic-publication.md`：检查题注、来源、图例间距、时间轴节点、导出居中。

全部输出读 `guides/accessibility.md`：

- 文本/背景对比度 ≥4.5:1；大字与数据元素 ≥3:1。
- 关键区分至少两种编码；红绿语义加 ▲▼/＋−，或改蓝橙。
- 提供 alt text（类型、趋势、数据出口）；复杂图附表或 CSV。
- 交互支持键盘、可见焦点、≥44px 触摸目标、非 hover 信息入口、`prefers-reduced-motion`。

可选运行 `scripts/theme_validator.py` 校验输出 JSON。

## 输出契约

- 直接回答或表格不要求主题和代码；到达目标即停止。包含时间范围、单位和会影响判断的限制。
- 单图/图稿给出图和简短的选择依据；需要可复现时交付数据转换、代码和导出。未核验的生成或印刷效果，不称为已经核验。
- 经营报表给出可操作的报告、同口径明细出口和对账证据；大屏简述保留了哪些有效判断、哪些关键角度被延后或无法核实，以及实际看过的整墙、原尺寸和静止态（未验证则明示）。实时/回放大屏另给最后有效时间和断流/恢复验证；静态大屏给覆盖窗口和来源限制。两者都不是换一个主题。
- 为多视图列出真正核验过的共同口径、交互范围和例外。使用样例或合成数据时，在最终产物内写明。

## 资源

- 整页的生成与复评：[页面设计回路](guides/page-design-loop.md)；可选凭据样例 `templates/page-design-receipt.json`。

- 图表选择：`guides/chart-selection.md`
- 美学：`aesthetics/visual-craft.{md,json}`、`aesthetics/chart-proportions.json`、`aesthetics/default.json`、`aesthetics/journal-presets.json`、`aesthetics/themes/*.json`、`aesthetics/*.md`
- 定制与校验：`guides/color-guide.md`、`guides/customization-guide.md`、`guides/consistency-rules.md`、`guides/legend-layout.md`、`guides/academic-publication.md`、`guides/accessibility.md`
- 34 个模板：`templates/charts/` 20、`maps/` 3、`graphs/` 8、`3d/` 3
- 适配器：`adapters/web/`、`adapters/python/`、`adapters/r/`
