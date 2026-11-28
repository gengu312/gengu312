<div align="center">

<a href="https://gengu312.github.io">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="./assets/hero-light.svg" />
    <img alt="GenGu (@gengu312) — Developer · AI Agent & Full-Stack Tinkerer" src="./assets/hero-light.svg" width="100%" />
  </picture>
</a>

<br />

<a href="https://gengu312.github.io">
  <img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=14&duration=3200&pause=1400&color=FF4F17&center=true&vCenter=true&width=760&height=30&lines=01+%2F%2F+AI+Agent+Collaborators+%C2%B7+MCP+Bridges+%C2%B7+Workflow+Skills;02+%2F%2F+Full-Stack+Web+Apps+%C2%B7+Python+%2F+TypeScript+%2F+Java;03+%2F%2F+Multi-Cam+Vision+ReID+%C2%B7+RV1126B+Edge+Linux+%C2%B7+WebGL+3D;04+%2F%2F+Turning+Workflow+Pain+Points+into+Handy+Local-First+Tools" alt="Typing Subtitle" />
</a>

<p align="center">
  <a href="https://gengu312.github.io">
    <img src="https://img.shields.io/badge/PORTFOLIO-gengu312.github.io-FF4F17?style=flat-square&labelColor=101217" alt="Interactive Portfolio" />
  </a>&nbsp;
  <a href="https://gengu312.github.io/?mode=deck">
    <img src="https://img.shields.io/badge/KEYNOTE_DECK-Fullscreen_Slides-10B981?style=flat-square&labelColor=101217" alt="Fullscreen Deck Mode" />
  </a>&nbsp;
  <a href="mailto:gzh31266@gmail.com">
    <img src="https://img.shields.io/badge/CONTACT-gzh31266%40gmail.com-475569?style=flat-square&labelColor=101217" alt="Email Contact" />
  </a>&nbsp;
  <a href="https://github.com/gengu312/gengu312/blob/main/README.md">
    <img src="https://img.shields.io/badge/DOCS-English-64748B?style=flat-square&labelColor=101217" alt="English" />
  </a>&nbsp;
  <a href="https://github.com/gengu312/gengu312/blob/main/README.zh-CN.md">
    <img src="https://img.shields.io/badge/%E6%96%87%E6%A1%A3-%E7%AE%80%E4%BD%93%E4%B8%AD%E6%96%87-2563EB?style=flat-square&labelColor=101217" alt="简体中文" />
  </a>
</p>

</div>

---

### `01 // ABOUT & MANIFESTO`

日常写 **Python**、**TypeScript** 与 **Java**，折腾 AI Agent 协同工具、MCP 桥接器与全栈 Web 应用，闲暇也动手验证多摄计算机视觉、嵌入式 Linux 开发板与跨端原生小品。

```yaml
# $ whoami --spec
profile:
  name: "GenGu (@gengu312)"
  focus: ["AI Agent & MCP Tooling", "Full-Stack Web", "Edge Vision & 3D", "Everyday Utilities"]
  principles:
    - "遇到顺手能修的工作流痛点，就写个脚本、插件或小服务解决它"
    - "偏爱本地优先（Local-First）、结构干净、容易自托管的最小实现"
  interactive_portal: "https://gengu312.github.io  # 按 / 呼出交互终端，按 ⌘K 打开命令面板，按 D 切换全屏演示视图"
```

---

### `02 // SELECTED WORKS · 精选原创项目`

#### `A · AI Agent & MCP 协同`

| 仓库 | 解决的问题与定位 | 技术栈 |
| :--- | :--- | :--- |
| [**`uu-bridge`**](https://github.com/gengu312/uu-bridge) | 面向网易 UU 远程的纯本地浏览器控制桥接与 MCP Server，支持人机协同模式下随时接管与释放控制权 | `JavaScript` `MCP Server` `Browser Bridge` |
| [**`uu-mac-paste`**](https://github.com/gengu312/uu-mac-paste) | 基于 AutoHotkey v2 的轻量按键重映射，修好 Windows 远控 macOS 会话时的跨端粘贴别扭体验 | `AutoHotkey v2` `Cross-OS` |
| [**`openchamber-cpa-quota`**](https://github.com/gengu312/openchamber-cpa-quota) | 对接兼容配额接口的本地 Agent 扩展，直观查看配额水位并提供带保护确认的会话重置流程 | `JavaScript` `Agent Extension` |
| [**`openclaw-quickconfig`**](https://github.com/gengu312/openclaw-quickconfig) | OpenClaw 本地模型配置可视化切换管理面板（配套轻量状态页 [`openclaw-status-dashboard`](https://github.com/gengu312/openclaw-status-dashboard)） | `JavaScript` `TypeScript` `Web UI` |
| [**`buy-research`**](https://github.com/gengu312/buy-research) | 中文买前调研 Agent Skill：核对真实规格参数、对比到手价，辅助判断“现在买还是等等看” | `Agent Skill` `Decision Workflow` |
| [**`wheel-radar`**](https://github.com/gengu312/wheel-radar) | 面向独立开发者与办公人群的 AI 工具选型雷达，找趁手工具前避免重复造轮子 | `Next.js` `TypeScript` `AI SDK` |

#### `B · 多摄视觉、板端与 3D 交互`

| 仓库 | 解决的问题与定位 | 技术栈 |
| :--- | :--- | :--- |
| [**`cross-cam-reid`**](https://github.com/gengu312/cross-cam-reid) | 双物理摄像头跨区域、跨视角目标重识别与轨迹关联最小验证原型 | `Python` `OpenCV` `YOLO + ReID` |
| [**`rv1126b-edge-labs`**](https://github.com/gengu312/rv1126b-edge-labs) | 正点原子 ATK-DLRV1126B 开发板环境配置、交叉编译与板端 Linux / NPU 实验记录 | `C++` `ARM Linux` `RV1126B` |
| [**`knowledge-cloud-3d`**](https://github.com/gengu312/knowledge-cloud-3d) | 将知识条目与问答引用关系放进三维空间，实现知识点云漫游与溯源高亮交互演示 | `React` `TypeScript` `WebGL` |
| [**`vision-hud`**](https://github.com/gengu312/vision-hud) | 第一视角 AI 智能眼镜抬头显示（HUD）视觉排版与轻量交互概念验证 | `React` `TypeScript` `Interactive UI` |

#### `C · 原生应用与日常小工具`

| 仓库 | 解决的问题与定位 | 技术栈 |
| :--- | :--- | :--- |
| [**`heart-stars-journal`**](https://github.com/gengu312/heart-stars-journal) | **心辰手记** · 基于 HarmonyOS Next 开发的治愈系情绪记录与自我探索原生应用 | `HarmonyOS Next` `ArkTS` |
| [**`health-helper`**](https://github.com/gengu312/health-helper) | 个人健康指标日常追踪与体检报告 OCR 识别移动端应用 | `React Native` `TypeScript` |
| [**`shed-pet-care`**](https://github.com/gengu312/shed-pet-care) | 自托管的个人与家庭宠物照护计划、日常喂养记录及体重趋势追踪工具 | `Next.js` `SQLite` `Self-Hosted` |
| [**`idea-plugin-chencontrast`**](https://github.com/gengu312/idea-plugin-chencontrast) | IntelliJ IDEA 中英文对照阅读与编码辅助插件 | `Kotlin` `Java` `IntelliJ Platform` |
| [**`personal-tools-web`**](https://github.com/gengu312/personal-tools-web) | 结构干净、开箱即用的个人在线实用小工具合集站点 | `React` `TypeScript` `Vite` |

<details>
<summary><code>MORE // 展开更多早期与周边实验归档（10 个公开仓库）</code></summary>
<br />

- [**`lottery-draw`**](https://github.com/gengu312/lottery-draw) — Spring Boot + Vue 前后端分离多商户抽奖系统
- [**`doudian-merchant-web`**](https://github.com/gengu312/doudian-merchant-web) — Vue 3 + TypeScript + Vite 商户管理后台前端
- [**`win-desktop-tools`**](https://github.com/gengu312/win-desktop-tools) — C# Windows 屏幕旋转与桌面效率小工具集
- [**`excel-tools`**](https://github.com/gengu312/excel-tools) — Python Excel 重复空格检测与模板自动化填充脚本
- [**`mcu51-pulse-meter`**](https://github.com/gengu312/mcu51-pulse-meter) — 51 单片机脉搏心率计设计（C 源码 + Proteus 仿真 + PCB）
- [**`community-ai-class`**](https://github.com/gengu312/community-ai-class) — 少儿计算机与 AI 启蒙离线互动动画课件
- [**`campus-stray-animals`**](https://github.com/gengu312/campus-stray-animals) — 微信小程序 + Spring Boot 校园流浪动物关爱与领养平台
- [**`poverty-alleviation-manager`**](https://github.com/gengu312/poverty-alleviation-manager) — Spring Boot 3 + Vue 3 扶贫管理信息系统
- [**`yunjiaocai-auto-scroll`**](https://github.com/gengu312/yunjiaocai-auto-scroll) — Python Windows 云教材自动滚屏辅助桌面工具
- [**`snake-game`**](https://github.com/gengu312/snake-game) — 原生 HTML/CSS/JS 网页版贪吃蛇小游戏

</details>

---

### `03 // TECH STACK · 技术栈与工具箱`

<div align="center">

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=py,ts,js,java,nodejs,fastapi,spring,postgres,mysql,docker&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=py,ts,js,java,nodejs,fastapi,spring,postgres,mysql,docker&theme=light" />
    <img alt="Agent, Backend & Infra Stack" src="https://skillicons.dev/icons?i=py,ts,js,java,nodejs,fastapi,spring,postgres,mysql,docker&theme=light" height="44" />
  </picture>
</p>

<p>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://skillicons.dev/icons?i=astro,react,nextjs,vue,tailwind,threejs,cpp,linux,git&theme=dark" />
    <source media="(prefers-color-scheme: light)" srcset="https://skillicons.dev/icons?i=astro,react,nextjs,vue,tailwind,threejs,cpp,linux,git&theme=light" />
    <img alt="Frontend, 3D & Edge Stack" src="https://skillicons.dev/icons?i=astro,react,nextjs,vue,tailwind,threejs,cpp,linux,git&theme=light" height="44" />
  </picture>
</p>

<sub><code>EXTENDED // MCP (Model Context Protocol) · HarmonyOS Next (ArkTS) · React Native · OpenCV / YOLO+ReID · ARM Linux (RV1126B) · AutoHotkey v2</code></sub>

</div>

---

### `04 // TELEMETRY & ACTIVITY · 动态足迹`

<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="./assets/telemetry-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="./assets/telemetry-light.svg" />
  <img alt="GitHub Telemetry & Codebase Language Mix" src="./assets/telemetry-light.svg" width="100%" />
</picture>

<br /><br />

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gengu312/gengu312/output/github-snake-dark.svg" />
  <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/gengu312/gengu312/output/github-snake.svg" />
  <img alt="GitHub Contribution Snake" src="https://raw.githubusercontent.com/gengu312/gengu312/output/github-snake.svg" width="100%" />
</picture>

</div>

<details>
<summary><code>3D TOPOGRAPHY // 展开等距立体贡献地形图（每日自动构建）</code></summary>
<br />
<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/gengu312/gengu312/output-3d/profile-night-green.svg" />
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/gengu312/gengu312/output-3d/profile-green.svg" />
    <img alt="3D Isometric Contribution Calendar" src="https://raw.githubusercontent.com/gengu312/gengu312/output-3d/profile-green.svg" width="92%" />
  </picture>
</div>
</details>

---

<div align="center">
  <sub>
    <b>GenGu (@gengu312)</b> · Built with Editorial Geek order &amp; curiosity ·
    <a href="https://gengu312.github.io">Interactive Site</a> ·
    <a href="https://gengu312.github.io/?mode=deck">Deck View</a> ·
    <a href="https://github.com/gengu312/gengu312/blob/main/README.md">English</a> ·
    <a href="mailto:gzh31266@gmail.com">Email</a>
  </sub>
</div>
