# hermes-agent-training - Design Spec

> Human-readable design narrative — rationale, audience, style, color, content outline.

## I. Project Information

| Item | Value |
| ---- | ----- |
| **Project Name** | hermes-agent-training |
| **Canvas Format** | PPT 16:9 (1280×720) |
| **Page Count** | 62 (6 sessions: 10 + 10 + 10 + 10 + 10 + 12) |
| **Design Style** | A) General Versatile + 腾讯学堂正式课件风（极简企业风） |
| **Target Audience** | 公司内部完全不了解 `Hermes Agent` 的非研发员工 |
| **Use Case** | 腾讯学堂六期入门实操培训 |
| **Created Date** | 2026-05-13 |

---

## II. Canvas Specification

| Property | Value |
| -------- | ----- |
| **Format** | PPT 16:9 |
| **Dimensions** | 1280×720 |
| **viewBox** | `0 0 1280 720` |
| **Margins** | 左右 64px / 上下 56px |
| **Content Area** | 1152×608 |

---

## III. Visual Theme

### Theme Style

- **Style**: A) General Versatile + 腾讯学堂正式课件风
- **Theme**: Light theme
- **Tone**: 正式、克制、清晰、可信、教学导向

### Color Scheme

| Role | HEX | Purpose |
| ---- | --- | ------- |
| **Background** | `#FFFFFF` | 页面底色 |
| **Secondary bg** | `#F4F1EB` | 卡片、章节背景（暖灰，区别于纯白） |
| **Primary** | `#1E3A5F` | 标题、章节色块、主图标 |
| **Accent** | `#C9A227` | 关键信息、节点、强调 |
| **Secondary accent** | `#3D5A80` | 次级图标、副结构 |
| **Body text** | `#2D3748` | 正文 |
| **Secondary text** | `#4A5568` | 副标题、注释 |
| **Tertiary text** | `#6B7280` | 极小注释 |
| **Border/divider** | `#E5E7EB` | 卡片描边 |
| **Success** | `#059669` | 安全 / 可辅助 |
| **Warning** | `#DC2626` | 风险 / 必须人工确认 |

---

## IV. Typography System

### Font Plan

**Typography direction**: 正式、克制、可读，主用微软雅黑/PingFang，标题加粗，无装饰字体。

| Role | Chinese | English | Fallback tail |
| ---- | ------- | ------- | ------------- |
| **Title** | `"Microsoft YaHei"`, `"PingFang SC"` | `Arial` | `sans-serif` |
| **Body** | `"Microsoft YaHei"`, `"PingFang SC"` | `Arial` | `sans-serif` |
| **Emphasis** | `SimSun` | `Georgia` | `serif` |
| **Code** | — | `Consolas`, `"Courier New"` | `monospace` |

**Per-role font stacks**:

- Title: `"Microsoft YaHei", "PingFang SC", Arial, sans-serif`
- Body: `"Microsoft YaHei", "PingFang SC", Arial, sans-serif`
- Emphasis: `Georgia, "Microsoft YaHei", serif`
- Code: `Consolas, "Courier New", monospace`

### Font Size Hierarchy

**Baseline**: Body = 22px

| Purpose | Ratio | px |
| ------- | ----- | -- |
| Cover title | ~3.0× | 64 |
| Chapter opener | ~2.2× | 48 |
| Page title | ~1.7× | 38 |
| Hero number | ~2.0× | 44 |
| Subtitle | ~1.27× | 28 |
| **Body** | 1× | 22 |
| Annotation | 0.73× | 16 |
| Footnote | 0.55× | 12 |

---

## V. Layout Principles

### Page Structure

- **Header**: 高 96px，含顶部金色色带（4px）+ 期次/页码标记
- **Content**: 高 552px，主信息区
- **Footer**: 高 72px，含安全提示带

### Layout Pattern Library (used)

| Pattern | Used For |
| ------- | -------- |
| Single column centered | 封面、章节封面、收官页 |
| Symmetric split (5:5) | 对比页（可以辅助 vs 必须确认） |
| Asymmetric split (4:6) | 概念定义 + 视觉示意 |
| Top-bottom split | 流程页、上图下注释 |
| Three/four column cards | 多步骤、多场景 |
| Center-radiating | Skill 框架、能力体系 |

### Spacing

**Universal**:

- Safe margin: 56–64px
- Content block gap: 32px
- Icon-text gap: 12px

**Card-based**:

- Card gap: 24px
- Card padding: 24px
- Card radius: 12px
- Single-row card height: 540px
- Three-column card width: 360px

---

## VI. Icon Usage Specification

### Source

- **Library**: `chunk-filled`（一致性原则：全 deck 仅用此一个风格库）
- **Brand library**: 不使用（本课件无品牌 logo 出现）
- **Usage method**: SVG `<use data-icon="chunk-filled/icon-name" .../>`

### Approved Icon Inventory

| Purpose | Icon Path |
| ------- | --------- |
| 课程目标 / 目标 | `chunk-filled/target` |
| AI / 智能体 | `chunk-filled/robot` |
| 概念 / 灵感 | `chunk-filled/sparkles` |
| 学习 / 知识 | `chunk-filled/book-open` |
| 写作 / 编辑 | `chunk-filled/pencil-square` |
| 列表 / 清单 | `chunk-filled/list` |
| 完成 / 通过 | `chunk-filled/circle-checkmark` |
| 单项勾选 | `chunk-filled/checkmark` |
| 安全 / 边界 | `chunk-filled/shield-check` |
| 学员 / 团队 | `chunk-filled/users` |
| 数据 / 柱状 | `chunk-filled/chart-bar` |
| 数据 / 趋势 | `chunk-filled/chart-line` |
| 数据 / 占比 | `chunk-filled/chart-pie` |
| 仪表 / 关注 | `chunk-filled/gauge-high` |
| 阶段 / 期次 | `chunk-filled/flag` |
| 路径 / 路线 | `chunk-filled/signpost` |
| 地图 / 总览 | `chunk-filled/map` |
| 节点 / 定位 | `chunk-filled/map-pin` |
| 推进箭头 | `chunk-filled/arrow-right` |
| 反复 / 迭代 | `chunk-filled/arrow-rotate-right` |
| 闭环 / 循环 | `chunk-filled/arrows-repeat` |
| 上升 / 提效 | `chunk-filled/arrow-trend-up` |
| 资料 / 任务 | `chunk-filled/clipboard` |
| 多文件 / 知识库 | `chunk-filled/files` |
| 新建 / 起草 | `chunk-filled/file-plus` |
| 演示 / 现场 | `chunk-filled/play` |
| 观察 / 校验 | `chunk-filled/eye` |
| 调参 / 设置 | `chunk-filled/sliders` |
| 工具 / 配置 | `chunk-filled/wrench` |
| 出发 / 进阶 | `chunk-filled/rocket` |
| 收藏 / 模板 | `chunk-filled/bookmark` |

> Executor 仅可使用以上图标，遇缺失时改用同库最相近替代。

---

## VII. Visualization Reference List

无独立数据图表页（本课程不展示真实数据）。第 4 期“数据分析与流程自动化”相关页面以**示意性结构图**呈现，不引用 `templates/charts/` 模板。

---

## VIII. Image Resource List

不使用任何 AI 图、互联网图或用户提供图。所有视觉以纯 SVG 构图（卡片、流程、图示、图标）实现。

---

## IX. Content Outline

> 共 62 页，分 6 章。每页对应已审核 outline；ppt-master 全局连续编号 P01–P62。

### Part 1: 第 1 期｜认识 Hermes Agent (P01–P10)

#### Slide P01 - 第 1 期 封面

- **Layout**: Single column centered
- **Title**: 第 1 期｜认识 `Hermes Agent`
- **Subtitle**: 听懂它是什么、能做什么、不能做什么
- **Info**: 腾讯学堂 · Hermes 入门实操训练营 · 06 期 / 第 1 期

#### Slide P02 - 为什么从“认识”开始

- **Layout**: Three column cards
- **Title**: 为什么这门课从“认识”开始
- **Content**: 任务定义 / 上下文补充 / 结果校验

#### Slide P03 - 一句话理解 Hermes Agent

- **Layout**: Asymmetric split (4:6)
- **Title**: 一句话理解 `Hermes Agent`
- **Content**: 通过对话理解任务 → 结合上下文 → 协助完成工作

#### Slide P04 - 5 个基础概念

- **Layout**: Three column cards (2 行)
- **Title**: 5 个基础概念先听懂
- **Content**: Agent / Chat / Skill / 上下文 / 校验

#### Slide P05 - 能与不能

- **Layout**: Symmetric split (5:5)
- **Title**: 它能帮你什么？不能替你什么？
- **Content**: 可辅助 vs 必须人工确认

#### Slide P06 - 现场演示

- **Layout**: Top-bottom split
- **Title**: 现场演示：把一段资料变成行动清单
- **Content**: 输入 → Hermes → 摘要/待办/风险/待确认

#### Slide P07 - 持续澄清

- **Layout**: Top-bottom split
- **Title**: 好结果来自持续澄清
- **Content**: 三轮迭代示例

#### Slide P08 - 基础任务提示模板

- **Layout**: Single column centered (大模板卡)
- **Title**: 基础任务提示模板
- **Content**: 目标 / 背景 / 输入 / 输出 / 检查

#### Slide P09 - 跟练与作业

- **Layout**: Three column cards
- **Title**: 本期跟练与作业
- **Content**: 课堂跟练 / 课后作业 / 提交内容

#### Slide P10 - 第 1 期 收官

- **Layout**: Single column centered
- **Title**: 先会定义任务，再让 Hermes 帮你做事
- **Content**: 带走 / 记住 / 下一期

### Part 2: 第 2 期｜日常信息处理 (P11–P20)

#### Slide P11 - 第 2 期 封面

- 标题：第 2 期｜日常信息处理
- 副标题：把杂乱信息变成结构化结果

#### Slide P12 - 为什么难处理

- 4 张痛点卡：会议长 / 资料散 / 反馈杂 / 知识库慢

#### Slide P13 - 4 步工作流

- 流程：提供材料 → 说明目标 → 约束格式 → 回到原文

#### Slide P14 - 四类任务

- 2×2 矩阵：资料整理 / 长文摘要 / 会议纪要 / 知识库问答

#### Slide P15 - 提示词 5 要素

- 对比：模糊提示 vs 结构化提示

#### Slide P16 - 现场演示

- 同材料三版输出对比，质量逐步提升

#### Slide P17 - 推荐输出格式

- 表格示意：背景 / 决议 / 待办 / 风险 / 待确认

#### Slide P18 - 必须人工核验

- 4 张警示卡：事实 / 责任 / 口径 / 缺口

#### Slide P19 - 跟练与作业

- 课堂跟练 + 提交模板

#### Slide P20 - 第 2 期 收官

- 收官金句 + 下一期预告

### Part 3: 第 3 期｜文档与内容生产 (P21–P30)

#### Slide P21 - 第 3 期 封面

- 标题：第 3 期｜文档与内容生产
- 副标题：从目标澄清到初稿生成

#### Slide P22 - AI 写作不是把工作交出去

- 双角色协作图：人 / Hermes

#### Slide P23 - 内容生产 5 步法

- 流程：澄清目标 → 受众 → 结构 → 初稿 → 校验

#### Slide P24 - 三类工作场景

- 文档写作 / 需求分析 / 话术生成

#### Slide P25 - 先生成大纲

- 文档结构层级：标题 → 章节 → 要点 → 初稿

#### Slide P26 - 现场演示

- 通知 + FAQ 三阶段示意

#### Slide P27 - 4 道质量检查

- 事实 / 结构 / 语气 / 风险

#### Slide P28 - 内容生产提示模板

- 单卡模板：角色 / 目标 / 受众 / 结构 / 检查

#### Slide P29 - 跟练与作业

- 课堂产出三件套

#### Slide P30 - 第 3 期 收官

- 收官金句 + 下一期预告

### Part 4: 第 4 期｜数据分析与流程自动化 (P31–P40)

#### Slide P31 - 第 4 期 封面

- 标题：第 4 期｜数据分析与流程自动化

#### Slide P32 - 边界先行

- 5:5 对比：可辅助分析 vs 必须人工决策

#### Slide P33 - 提数据问题前 4 问

- 趋势 / 维度 / 异常 / 输出形式

#### Slide P34 - 推荐输出 5 段

- 总体结论 / 主要发现 / 异常点 / 可能原因 / 后续建议

#### Slide P35 - 流程自动化前先拆解

- 触发 → 输入 → 步骤 → 输出 → 人工确认

#### Slide P36 - 演示 A：表格 → 行动建议

- 表格转洞察示意

#### Slide P37 - 演示 B：周报标准化

- 流程拆解 + 人工确认门

#### Slide P38 - 个人效率助手设计

- 4 字段蓝图卡

#### Slide P39 - 跟练与作业

- 数据解读 / 流程优化清单

#### Slide P40 - 第 4 期 收官

- 收官金句 + 下一期预告（沉淀 Skill）

### Part 5: 第 5 期｜通过 Chat 定义 Skill (P41–P50)

#### Slide P41 - 第 5 期 封面

- 标题：第 5 期｜通过 `Chat` 定义自己的 `Skill`

#### Slide P42 - 为什么需要 Skill

- 散乱提示 vs 可复用 Skill 库 对比

#### Slide P43 - Skill = 可复用任务说明书

- 6 字段说明书示意：场景/输入/步骤/输出/标准/边界

#### Slide P44 - 6 要素框架

- Center-radiating：核心 + 6 个块

#### Slide P45 - 示例：会议纪要 Skill

- 4 列卡：输入/步骤/输出/边界

#### Slide P46 - Chat 定义 Skill 的过程

- 4 轮迭代时间线

#### Slide P47 - 好 Skill 的标准

- 评估表：明确/稳定/可复用/可检查

#### Slide P48 - Skill 初稿模板

- 7 字段填写卡

#### Slide P49 - 跟练与作业

- 5 个候选场景

#### Slide P50 - 第 5 期 收官

- 收官金句 + 下一期预告（综合实战）

### Part 6: 第 6 期｜综合实战与最佳实践 (P51–P62)

#### Slide P51 - 第 6 期 封面

- 标题：第 6 期｜综合实战与最佳实践

#### Slide P52 - 前 5 期回顾

- 5 段进度条：会用 → 会沉淀

#### Slide P53 - Hermes 使用闭环

- 6 节点循环：识别/描述/上下文/约束/校验/沉淀

#### Slide P54 - 适合任务

- 4 项绿色判定卡

#### Slide P55 - 不适合任务

- 4 项红色边界卡

#### Slide P56 - 综合实战选题

- 5 张项目卡

#### Slide P57 - 结课产出

- 4 张交付物 → 1 个组合包

#### Slide P58 - 6 条最佳实践

- 3×2 卡片，金色编号

#### Slide P59 - 4 类风险边界

- 2×2 红色边界卡

#### Slide P60 - 评估方式

- 4 行评分表

#### Slide P61 - 内部校准清单

- 5 行清单：产品/Skill/能力范围/合规/课程模板

#### Slide P62 - 收官页

- 收官金句：从一次性问答 → 可复用 AI 工作流

---

## X. Speaker Notes Requirements

每页一份讲者笔记，存于 `notes/`：

- 文件名与 SVG 同名（如 `P01_session-01-cover.md`）
- 内容含开场口播、关键讲述点、过渡话术、风险提醒
- 全部最终汇总为 `notes/total.md`，由 `total_md_split.py` 切分

---

## XI. Technical Constraints Reminder

### SVG 生成必须遵守

1. viewBox: `0 0 1280 720`
2. 背景使用 `<rect>`
3. 文本换行使用 `<tspan>`，禁止 `<foreignObject>`
4. 透明度使用 `fill-opacity` / `stroke-opacity`，禁止 `rgba()`
5. 禁用：`mask`、`<style>`、`class`、`foreignObject`、`textPath`、`<animate*>`、`script`
6. 文本中字符使用原始 Unicode（`—` `–` `→` `·` `©`），禁止 HTML 实体
7. `clipPath` 仅可用于 `<image>`

### PPT 兼容规则

- 禁止 `<g opacity="...">`
- 仅使用 inline 属性，不写 `<style>` / `class`
- 字体栈必须以预装字体收尾
