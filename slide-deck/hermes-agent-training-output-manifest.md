# Hermes Agent Training PPT 输出清单

**Updated:** 2026-06-12（迁移至四期结构）
**Language:** 中文
**Total Slides Planned:** 130（4 期合计）
**内容与样式分离:** 本清单只登记产物与路径，不含视觉风格；样式由渲染层（PPTX 渲染脚本 / 独立 HTML 稿）决定。

---

## 授课课件产物

### 1. 授课幻灯片图（PNG）

| 期次 | 主题 | 页数 | PNG 目录 |
|:---:|------|:---:|---|
| 第 1 期 | 认识 Hermes Agent & 日常信息处理 | 31 | `slide-deck/hermes-agent-training-session-01/` |
| 第 2 期 | 文档生产 & 数据流程 | 31 | `slide-deck/hermes-agent-training-session-02/` |
| 第 3 期 | 通过 Chat 定义你的 Skill | 33 | `slide-deck/hermes-agent-training-session-03/` |
| 第 4 期 | 综合实战 & 毕业作品 | 35 | `slide-deck/hermes-agent-training-session-04/` |

**小计: 130 PNG**

### 2. 授课 PPT（pptxgenjs 渲染 · 可编辑）

| 期次 | 主题 | 页数 | PPTX 路径 |
|:---:|------|:---:|---|
| 第 1 期 | 认识 Hermes Agent & 日常信息处理 | 31 | `projects/hermes-training-pptx/output/session-01.pptx` |
| 第 2 期 | 文档生产 & 数据流程 | 31 | `projects/hermes-training-pptx/output/session-02.pptx` |
| 第 3 期 | 通过 Chat 定义你的 Skill | 33 | `projects/hermes-training-pptx/output/session-03.pptx` |
| 第 4 期 | 综合实战 & 毕业作品 | 35 | `projects/hermes-training-pptx/output/session-04.pptx` |

**小计: 4 PPTX**（构建：`cd projects/hermes-training-pptx && npm run build:session-NN`）

### 3. 招生 PPT（已交付）

| 文件 | 页数 | 路径 |
|---|:---:|---|
| 课程介绍 PPT（内容源） | 13 | `infographic/index.md` |
| 课程介绍 PPT（渲染稿） | 13 | `infographic/index.html` |
| 课程介绍 PPT（可转 PPTX/PDF） | 13 | 由 `infographic/index.html` 经 Playwright 截图生成 |

---

## 总计

- **招生用内容/HTML/PPTX**：13 页 × 1 套
- **授课 PNG**：130 张
- **授课 PPTX**：4 份
- **合计课件**：1 内容源 + 1 HTML + 130 PNG + 4 PPTX

---

## 配套资源

- 大纲索引: `slide-deck/hermes-agent-training-outline-index.md`
- Prompt 索引: `slide-deck/hermes-agent-training-prompt-index.md`
- PPTX 渲染脚本与组件库: `projects/hermes-training-pptx/pptxgen/`（`style.js` 风格 / `components.js` 组件 / `build-session-NN.js` 入口 / `sample.js` 样板）
- 案例数据: 直接写在 `pptxgen/build-session-NN.js` 内（与对应 outline 同步）

---

## 已知问题

1. **PPTX 渲染管线已切换为 pptxgenjs (Node.js)**：原 python-pptx 实现已删除（`projects/hermes-training-pptx/scripts/` 目录已移除）；当前唯一渲染入口是 `pptxgen/build-session-NN.js`
2. **当前已渲染：S1（4 页样板版）**；S1 完整 31 页 + S2/S3/S4 待渲染（脚本就绪，运行 `npm run build:session-NN` 即可生成）
3. **PNG 待生成**：130 张授课 PNG 仍为规划态，等待 prompts 与生图阶段

---

## 已归档内容（位于 `slide-deck/_archive/`）

| 项目 | 原因 |
|------|------|
| 六期课程大纲全部 6 份 | 已合并为四期，原文件作废 |
| 六期 prompt 索引 60+ 条 | 由四期 prompt 索引替代 |
| 六期 PNG（124 张） | 由四期 PNG（130 张）替代 |
| `projects/hermes-intro-ppt/` | 旧版 PPT 实验管道，已被 `projects/hermes-training-pptx/` 替代 |
| `projects/hermes-agent-training_ppt169_20260513/` | 旧版 SVG 授课 PPT 工程 |
| `docs/writing/`、`_docs/` | 旧版写作产物目录，未纳入当前四期工作流 |
| `infographic/hermes-agent-training/`（分析文档） | 孤儿目录，非幻灯片 |
| `hermes-session-*-editable.pptx`（根目录孤立文件） | 已并入 `projects/hermes-training-pptx/output/` |