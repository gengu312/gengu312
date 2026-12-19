[English](./README.md) · [简体中文](./README.zh-CN.md)

# Ziheng Guo · Ethan

常驻**中国·宁波**的 AI Agent 工程与一线落地实践者（FDE，`@gengu312`）。

专注制造与外贸等真实业务场景的 AI Agent 一线落地，长期实践确定性 Harness 护栏、代码级 Fail-Closed 审批边界与本地优先（Local-First）工具开发，致力于把 AI 系统稳妥推进到真实交付中。

目前在 [NOXDI](https://www.noxdi.ai/) 从事企业 AI Agent / FDE 工程；如有企业合作需求，欢迎联系，我可以帮忙引荐团队。

### 工程方向

- **企业一线 AI Agent 落地（FDE 模式）**：面向大/中/小企业真实业务流程，覆盖现场业务诊断、PoC 验证、系统集成与上线交付。
- **确定性 Harness 与工程护栏**：将高频算术与刚性业务规则下沉为 0-Token 确定性脚本，为高危写回建立代码级 Fail-Closed 两段式门禁，配合分层独立验收与硬 2 轮熔断机制。
- **Local-First 工具与开源**：构建零锁定的纯 Markdown 个人上下文体系、确定性 CLI 与端侧原生工具。欢迎围绕 Agent 工程与开源作品做技术交流。

### 核心公开仓库

| 仓库 | 定位与解决的问题 | 技术栈 |
| :--- | :--- | :--- |
| [**`l2-verifier`**](https://github.com/gengu312/l2-verifier) | 分层独立验收 Agent Skill（L1 确定性机验优先 + L2 干净上下文独立审查/浏览器探索式测试 + 仅 P0/P1 阻断与硬 2 轮熔断） | `Agent Skill` `Harness` `QA` |
| [**`lifeos-starter`**](https://github.com/gengu312/lifeos-starter) | 纯本地 Markdown、零平台锁定的个人上下文操作系统（Personal Context OS），配半小时冷启动工作流 | `Markdown` `Python` `Local-First` |
| [**`stashzero`**](https://github.com/gengu312/stashzero) | 跨平台收藏夹 Inbox Zero 确定性 CLI 与 Agent Skill：内置 10 类平台连接器、人工复核、强校验门禁与 Obsidian / Markdown / Notion 入库 | `Python` `CLI` `Agent Skill` |
| [**`workflow-replay-skills`**](https://github.com/gengu312/workflow-replay-skills) | 离线 Agent Skills：从操作录屏回放生成回归测试用例，从带时间戳逐字稿生成可追溯的交互式会议决策图 | `Python` `HTML` `Agent Skill` |
| [**`deepseek-live-caption`**](https://github.com/gengu312/deepseek-live-caption) | macOS 原生实时双语会议字幕与 Markdown 逐字稿工具：CoreAudio 系统直采 + Apple Silicon 本地 MLX ASR，支持共享屏幕隐身 | `Swift` `Python` `CoreAudio` `MLX` |

### 近期工程笔记

- [**《从本地优先到云端常驻：把 AI Agent 放进制造与外贸一线的 3 条 Harness 铁律》**](https://gengu312.github.io/notes/three-harness-rules/?lang=zh) — Grok Bot Meetup Ningbo 现场分享整理版（2026-12-20）。

### 联系方式

- **个人主页**：[gengu312.github.io](https://gengu312.github.io)
- **X**：[@gengu_312](https://x.com/gengu_312)
- **Email**：[gzh31266@gmail.com](mailto:gzh31266@gmail.com)
