<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/wordmark-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/wordmark-light.svg">
    <img src="assets/wordmark.svg" alt="anyviz" width="280" height="102">
  </picture>
</p>

<h1 align="center">给编程智能体用的数据可视化技能</h1>

<p align="center">
  <strong>一套可视化语法，生成多种视觉世界——从暗色 3D 态势指挥大屏到出版级经营报表。</strong>
</p>

<p align="center">
  <a href="https://github.com/TseringYuu/anyviz/releases/tag/v1.1.0"><img src="https://img.shields.io/badge/release-v1.1.0-0ea5e9?style=flat-square" alt="Release v1.1.0"></a>
  <a href="https://www.npmjs.com/package/anyviz"><img src="https://img.shields.io/npm/v/anyviz?style=flat-square&color=10b981" alt="npm version"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-64748b?style=flat-square" alt="MIT License"></a>
</p>

<p align="center">
  <a href="#showcase-精选案例">Showcase</a> ·
  <a href="#工作机制">工作机制</a> ·
  <a href="#安装技能">安装</a> ·
  <a href="https://anyviz.aiware.store/">官网</a> ·
  <a href="https://anyviz.aiware.store/llms.txt">llms.txt</a> ·
  <a href="README.md" lang="en">English</a>
</p>

<br>

把数据、想回答的问题和阅读对象告诉编程智能体即可。**AnyViz** 会先判断这件事值不值得画图；需要画时，自动完成交付物分流、建筑级版式构图、光学材质工艺、多技术栈代码生成以及离线真机浏览器验收。

---

## Showcase 精选案例

### 旗舰 3D 全球安全态势大屏 · `16:9`（`1920×1080`）

<p align="center">
  <img src="assets/showcase-cyber-globe.png" alt="全球网络安全态势大屏 — 黑曜石 3D 点阵地球、渐细激光飞线与 45° 战术 HUD 铭牌" width="100%">
</p>

<p align="center">
  <sub>
    <strong>全球网络安全态势总览</strong> — 离线高分 Canvas 3D 黑曜石点阵地球（4,721 斐波那契陆地采样点）、渐细激光大圆轨迹与地表投影、3D 切平面透视冲击涟漪、45° 折线战术 HUD 铭牌、支持鼠标直接拖动旋转，左右侧栏零死空白。
  </sub>
</p>

### 一套语法，多套视觉世界

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/showcase-usage-spectrum.png" alt="多端流量与缓存复用分析大屏（16:9）" width="100%">
      <p>
        <strong>多端流量与缓存复用分析大屏（16:9）</strong><br>
        <sub>非对称抬升主判定舞台、无框细线账本脊柱、凹陷 7×24 活跃槽、原创等宽倒角数字字体与零抖动重合坐标核验。</sub>
      </p>
    </td>
    <td width="50%" valign="top">
      <a href="examples/report-studio/operating/">
        <img src="assets/showcase-operating-report.png" alt="Commerce Ledger 经营分析报表（浅色编辑风）" width="100%">
      </a>
      <p>
        <strong><a href="examples/report-studio/operating/">经营分析报表（浅色出版风）</a></strong><br>
        <sub>共享同一事实模型的 FY/H1/H2 期间切换、算术对账核验与同口径 CSV 导出。</sub>
      </p>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="examples/iot-energy/">
        <img src="assets/showcase-iot-energy.png" alt="Energy Watch 变电站值守回放屏" width="100%">
      </a>
      <p>
        <strong><a href="examples/iot-energy/">变电站值守监控屏（离线回放）</a></strong><br>
        <sub>基于快照时间戳的事件登记簿，严格区分新鲜、过期与缺失态，零外部 CDN 依赖。</sub>
      </p>
    </td>
    <td width="50%" valign="top">
      <a href="https://anyviz.aiware.store/showreel/">
        <img src="assets/anyviz-showreel-montage.gif" alt="AnyViz 五场景动态展示预览" width="100%">
      </a>
      <p>
        <strong><a href="https://anyviz.aiware.store/showreel/">▶ 五场景动态展示短片（22 秒）</a></strong><br>
        <sub>覆盖金融交易、零售运营、地理态势、学术出版与指挥大屏的浏览器交互回放。</sub>
      </p>
    </td>
  </tr>
</table>

### 原生超宽多屏指挥墙 · `48:9`（`5760×1080`）

<p align="center">
  <img src="assets/showcase-ultrawide-48x9.png" alt="48:9 超宽港口与冷链运营态势大屏" width="100%">
</p>

<p align="center">
  <sub>
    <strong>港口闸口与冷链运营态势</strong> — 针对三联 1080p 拼接墙原生构图（非 16:9 强行拉宽）：左侧闸口吞吐与桑基疏运流向、居中泊位瓶颈与冷链观测、右侧 48 格堆场占用矩阵与陈旧传感虚线标注。
  </sub>
</p>

> 以上全部案例均使用明确标注的合成/模拟数据，并在离线无头 Chrome 中完成像素与几何验收。

---

## 工作机制

### 1. 先选最小交付物，不默认画图

AnyViz 不会把一个数字硬升级成整页大屏（详见 [`SKILL.md`](SKILL.md) 与 [`guides/delivery-examples.md`](guides/delivery-examples.md)）：

| 读者需求 | 交付物与执行路径 |
| :--- | :--- |
| 单个总数、极值或一句能说清的事实 | **直接回答** — 数字、单位、口径，说完即止 |
| 精确查数、复制、逐项核对 | **结构化表格** — 粒度、列名、单位、小计与缺失标记 |
| 趋势、分布或排名差距 | **单张图表** — 直接标注 + 数据表等价出口 |
| 学术论文、学位论文或装订 PDF/Word 图稿 | **出版级图稿** — [`guides/academic-publication.md`](guides/academic-publication.md) |
| 期间对比、拆因解释与同口径导出 | **经营报表** — [`guides/operating-report.md`](guides/operating-report.md) |
| 共享大屏值守或多维态势研判 | **数据大屏** — [`guides/monitoring-wallboard.md`](guides/monitoring-wallboard.md) |

### 2. 大屏四阶段门禁与统一 Chrome 验收（`v1.1.0`）

所有大屏遵循 [`guides/page-design-loop.md`](guides/page-design-loop.md)、[`guides/wallboard-svg-materials.md`](guides/wallboard-svg-materials.md) 并通过统一离线门禁 [`scripts/wallboard_gate.py`](scripts/wallboard_gate.py)：

- **反同质卡片墙层级检测**（`inspectWallboardHierarchy`）— 强制主焦点面积支配与至少 3 种视觉表面层级，杜绝千篇一律的 `1px` 矩形卡片墙。
- **反大块死空白密度检测**（`inspectWallboardDensity`）— 自动捕获侧栏/容器内 `>44px` 空洞与低填充列（`fillRatio < 0.78`）。
- **字阶分化与 `0–9` 等宽实测**（`inspectWallboardTypography`）— 验证主次标题剪影分化与真实渲染数字等宽差（`<= 0.6px`）。
- **重合坐标零抖动核验**（`inspectCoincidentMarks`）— 严禁挪点造假，校验原位叠环及鼠标/键盘双通道独立选中。
- **无头材质像素差值 & 3D 鼠标拖拽校验**（`materialsOffClass`、`dragOrbit`）— 正式大屏默认全开材质与细腻动效（无调试开关杂项），自动校验材质质变、零布局位移与 3D 地球真机鼠标拖动旋转。

### 3. 内置能力一览

| 图表模板 | 预设主题 | 技术栈适配器 | 验收标准 |
| :--- | :--- | :--- | :--- |
| **34 种**（统计、地图、关系、3D） | **4 套**（`modern` / `analytics` / `dashboard` / `academic`） | **7 个**（`D3` / `ECharts` / `Mapbox` / `Three.js` / `Plotly` / `Matplotlib` / `ggplot2`） | 离线优先 · WCAG AA · `npm run validate` |

---

## 安装技能

### 方式一 · 零安装提示词（任意 AI 助手）

```text
使用 anyviz「https://anyviz.aiware.store/llms.txt」创建数据可视化图表
```

### 方式二 · 安装为持久化 Agent Skill（macOS / Linux / Windows）

无需 Node.js 或 Python，克隆仓库并运行带 SHA-256 校验的原生安装脚本：

```sh
git clone --depth 1 https://github.com/TseringYuu/anyviz.git
sh anyviz/install.sh
```

安装后重启智能体即可生效。[Windows PowerShell (`install.ps1`)](install.ps1) · [安装与校验说明](docs/installer-security.md)

### 方式三 · npm 包

```sh
npm install anyviz
```

---

<p align="center">
  <a href="https://anyviz.aiware.store/">官网</a> ·
  <a href="examples/README.md">示例库</a> ·
  <a href="CHANGELOG.md">更新日志</a> ·
  <a href="CONTRIBUTING.md">参与贡献</a> ·
  <a href="SECURITY.md">安全策略</a> ·
  <a href="LICENSE">MIT 许可</a>
</p>
