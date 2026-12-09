---
name: anyviz
description: >-
  Choose whether to visualize data at all, then produce the right answer, table, figure,
  operating report or monitoring wallboard. 依据任务与数据粒度决定是否画、画什么，并生成可核验的交付物。
---

# anyviz

为读者正在做的决定选择交付物，不默认画图。只加载所选路径需要的资源。

## 流程

### 0. 先选交付物，再决定是否画图

先从上下文推断：**谁要做什么决定？读一次、对账还是持续值守？** 核实可用的时间粒度、维度、单位、聚合口径和缺失信息。不要让用户替你选图。优先选择能完成工作的最小交付物：

| 需求 | 交付物与下一步 |
|---|---|
| 单个总数、最大项、能一句说清的事实 | **直接回答并停止**：数字、范围、单位；并列第一如实说明。不要图、主题、代码或设计说明。 |
| 需要精确逐项查数、复制、核对或对齐很多标签 | **表格**：明确行粒度、列名、单位、小计和缺失标记；不为表格附装饰图。 |
| 趋势、分布、排名差距等关系比一串数字更好读 | **单图**：进入下方选图流程，附直接标签、数据或等价表。 |
| 论文/印刷需要可引用的独立图稿 | **出版图**：保留图稿路线，读 `guides/academic-publication.md`，按最终物理尺寸验收。 |
| 负责人要解释变化、切期间、对账或导出 | **经营报表**：先读 `guides/operating-report.md`；共用一组事实，再安排结论、贡献和明细。 |
| 值守人要远看异常，或需要在共享墙面同时阅读多维证据 | **数据大屏**：先读 `guides/monitoring-wallboard.md`；先尽量挖掘数据支持的指标、维度与交叉问题，再决定画什么。实时值守优先读到最高优先事件、对象、源时间与新鲜度；静态展陈标注数据范围，不假装实时。 |

复杂请求可以组合，但不要把总数升级成一整页。只问会改变结论的缺失信息；能安全交付较小结果就先交付。缺明细不编造筛选，缺事件时间不声称实时，缺分母不把百分比相加。同一数据如何产生不同答案，见 `guides/delivery-examples.md`。

### 0.5 整页先做“构图—实拍—复评”，不是直接套主题

当交付物是一整页、交互数据产品、经营报表或数据大屏，**先读并执行 [页面设计回路](guides/page-design-loop.md)**。哪怕用户只说「做得高级点」也一样：用同一数据提出两种有不同阅读路径的构图，说明选哪一种和舍弃什么；让主视觉真正编码数据，再选材质与文字层级。实现后在指定语言、桌面和窄屏实拍，观察画面、找最影响阅读的一处、限次修订并复验；拍不到就明确未验证。不要给用户交两份方案让其代选。

本回路只用在页面：数值/精确表格完成即止，单张图和独立印刷图仍用既有路径。不要为了遵循流程而制造网页、增设卡片或改造论文风格。

**大屏分支（四阶段强制门禁，禁止跳过直接套卡片模板）：**
1. **证据与删减蓝图**：先完成[证据覆盖检查](guides/monitoring-wallboard.md#evidence-coverage-before-composition)与**删减检验**（删去不损判断的模块不留），写出可证伪的主视觉判断，并用同一份系统证据快照对比常规读法与题材化主构图。按观看距离、目标画布（如 `16:9` 或 `48:9`）与最大内容反推空间预算，**严禁**等宽三栏卡片墙、多个横贯整墙的堆叠条带或无差别克隆 `.panel-box` 矩形框。
2. **建筑级表面语法、紧凑排布与旗舰级光学主视觉**：同一张大屏必须建立**至少 3 种可辨识的视觉表面层级**（如静默基底场、高光/构架承载的主焦点仪器舞台、无框细线账本或凹陷数据槽），不得把所有支撑区都包在相同的 `1px` 边框盒子与同质 `左 h2 + 右 badge` 标头里。**严禁大屏侧栏/容器内部出现大块死空白**（禁止用 `justify-content: space-between` 或拉空 `1fr` 轨道制造 `>44px` 空洞；多余纵向空间必须回投给数据密度并过 `inspectWallboardDensity` 门禁）。**主视觉与空间标注的旗舰级工艺标准**：当题材或用户明确需要 3D 地球、空间拓扑、流向弧线等核心仪器时，**严禁**简笔画平面 SVG、**严禁**全盘乳白青雾肥皂泡球体、**严禁**粗糊均匀霓虹面条线、**严禁**普通四边黑框居中地名标签；应以离线高分 `<canvas>`（2D/WebGL）叠加精密矢量 HUD，做出深邃黑曜石球体与定向轨道边缘光（仅 `2–4px` 锐利菲涅耳大气边，球心保持深沉）、克制细腻的高密微点阵陆地、**渐细激光丝飞线**（由细渐亮 + 彗尾流光 + 球面投影弧线体现 3D 高度 + 透视椭圆地表涟漪与微光柱），以及 **45° 折线激光引出 + 非对称战术 HUD 地名铭牌**（左色条 + 代码/中文名与等宽数值双层排版）。**材质与细腻动效默认全开**（自动响应系统 `prefers-reduced-motion`、悬停暂停旋转便于点击），**不要在正式大屏页头堆砌“材质：开/关”“动态：开/静止”等调试开关**；门禁通过无头 `materialsOffClass`（如 `qa-no-materials`）自动验证材质开关像素差值与零布局抖动。**3D 场景大屏（地球、空间拓扑、3D 地形等）必须支持鼠标直接拖动旋转**（`pointerdown/move/up` + `setPointerCapture` + `grab/grabbing` 光标 + 平滑惯性阻尼 + 纬度夹角限制 + 拖动/点击阈值分离，并辅以键盘方向键旋转），且通过 `wallboard_gate.py` 的 `dragOrbit` 真机拖拽校验。全墙实现前完成[标题、材质与内距小样](guides/wallboard-svg-materials.md#craft-study-before-full-build)并原创实装[SVG 素材](guides/wallboard-svg-materials.md)。
3. **数据真实性与离线工艺实现**：重合坐标严禁抖动挪点，须原位叠环/标计数并提供鼠标与键盘双通道独立选中；简体中文（`zh-CN`）要求主标题、焦点标题、支撑标题剪影分化，数字须有可见字形/字距设计与实测 `0–9` 等宽；墙面不写页码、生成过程、重复时间窗口、重复精确 KPI 或笼统免责声明；单文件模板保留单一 `@@DATA@@` 占位与零外网 CSP。
4. **统一浏览器门禁与逐像素复审**：交付前等字体稳定，运行 `scripts/wallboard_gate.py`（全套探针 `inspectSvgGeometry`、`inspectOrnamentLanes`、`inspectWallboardFit`、`inspectWallboardTypography`、`inspectWallboardHierarchy`、`inspectWallboardDensity`、`inspectCoincidentMarks` + `materials-on/off` 像素差值 + 空数据/零分母/窄屏/静止帧反例），并**亲自打开全部 PNG 截图逐像素复核**；任何结构同质化、大块死空白、简笔画主视觉、伪材质、裁切、压线或重叠均为阻断项，修完复测归零后方可交付。无法实拍时只交审阅稿，不称最终或已验收。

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

- 先读权威配置 `aesthetics/default.json` 与所选 `aesthetics/themes/*.json`。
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
- 美学：`aesthetics/default.json`、`aesthetics/journal-presets.json`、`aesthetics/themes/*.json`、`aesthetics/*.md`
- 定制与校验：`guides/color-guide.md`、`guides/customization-guide.md`、`guides/consistency-rules.md`、`guides/legend-layout.md`、`guides/academic-publication.md`、`guides/accessibility.md`
- 34 个模板：`templates/charts/` 20、`maps/` 3、`graphs/` 8、`3d/` 3
- 适配器：`adapters/web/`、`adapters/python/`、`adapters/r/`
