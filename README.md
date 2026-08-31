# Hermes Agent 培训材料

腾讯内部 **Hermes Agent 四期培训**的写作、信息图、PPT 与 Slide Deck 全部源材料。

> **核心信息**：从一次性问答 → 到可复用的 AI 工作流

---

## 目录结构

| 目录 | 内容 |
|------|------|
| `slide-deck/` | 四期 Slide Deck 索引、逐页大纲、生图 Prompt 与产出 PNG/PPTX/PDF |
| `docs/` | 四期案例 / 练习的输入材料（Markdown、PDF、Excel 等，供学员实操） |
| `infographic/` | **课程介绍 PPT**（招生用 · 13 页）· `index.md` 内容源 + `lib/reveal/` 渲染库 |
| `projects/hermes-training-pptx/` | 四期授课 PPT 工程（**pptxgenjs / Node.js** 渲染）· 含 pptxgen / output |
| `projects/ai-report-mining/` | 独立项目：AI 报告挖掘（与培训主题无关，保留待迁出） |
| `frontend/` | Vite + Tailwind 的前端 PPT 渲染管线（原生 JS） |
| `scripts/` | 一次性工具脚本（PPT 备注 / PPTX 构建 / PDF 转换等） |
| `references/` | 参考资料（大体积二进制文件，由 Git LFS 管理） |

> **内容与样式分离**：`outline.md`、`infographic/index.md` 及各索引文档只描述内容与结构，不含视觉风格；视觉风格仅由渲染层（`projects/.../pptxgen/*.js` 或独立 `index.html`）决定。

---

## 四期课程结构

| 期次 | 主题 | 时长 |
|:---:|------|:---:|
| 第 1 期 | 认识 Hermes Agent & 日常信息处理 | 90 min |
| 第 2 期 | 文档生产 & 数据流程 | 90 min |
| 第 3 期 | 通过 Chat 定义你的 Skill | 90 min |
| 第 4 期 | 综合实战 & 毕业作品 | 90 min |

总投入 **6 小时**（4 课 × 90 分钟），目标每周省回 **5+ 小时**。

---

## 核心产物

- **课程介绍 PPT（招生用）**：`infographic/`
  - `index.md`：内容源（纯文字，13 页结构）
  - `lib/reveal/`：vendored reveal.js 渲染库（渲染稿按需生成）
- **四期授课 PPT 工程**：`projects/hermes-training-pptx/`
  - `pptxgen/`：pptxgenjs 渲染脚本（`style.js` 风格层 / `components.js` 组件层 / `build-session-NN.js` 渲染入口 / `sample.js` 样板验证）
  - `output/`：渲染产出 PPTX
  - `package.json`：依赖与构建脚本（`npm run build:session-01`）
- **Slide Deck 索引**：`slide-deck/`
  - `hermes-agent-training-outline-index.md`：四期逐页大纲索引
  - `hermes-agent-training-prompt-index.md`：四期逐页生图 Prompt 索引
  - `hermes-agent-training-output-manifest.md`：四期产出 PNG/PPTX 清单

---

## 工具

`projects/hermes-training-pptx/pptxgen/` 提供完整的 pptxgenjs / Node.js 渲染管线：

```bash
cd projects/hermes-training-pptx
npm install                  # 安装 pptxgenjs
npm run build:session-01     # 渲染第 1 期 → output/session-01.pptx
npm run build:sample         # 渲染 4 页样板 → output/session-01-sample.pptx
```

要换配色 / 字体：只改 `pptxgen/style.js`。新增组件：编辑 `pptxgen/components.js`。
新增一期：复制 `pptxgen/build-session-01.js` → `build-session-NN.js`，按 outline 改内容，
然后在 `package.json` 加一条 `build:session-NN` 脚本。

---

## 大文件管理（Git LFS）

所有 `.pptx` / `.pdf` / `.png` / `.jpg` / `.gif` / `.xlsx` / `.xls` 大文件由 **Git LFS** 管理（规则见 `.gitattributes`）。
克隆或拉取前请确保已安装 `git lfs`：

```bash
git lfs install
git lfs pull        # 拉取大文件真实内容
```

> 历史大文件已通过 `git lfs migrate import` 迁移；首次推送 LFS 对象与重写后的历史需 `git push --force`。

## 受众与定位

- **受众**：腾讯内部非程序员员工（运营 / 行政 / HR / PM / 客服 / 售前 / 业务分析…）
- **核心信息**：从一次性问答 → 到可复用的 AI 工作流
- **教学节奏**：每周三 19:00 - 20:30 · 共 4 课 · 当晚有回放
- **内容与样式分离**：内容大纲与索引文档不含视觉风格描述，样式由渲染层统一负责