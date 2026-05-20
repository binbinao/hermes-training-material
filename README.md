# Hermes Agent 培训材料

腾讯内部 Hermes Agent 六期培训的写作、信息图、PPT 与 Slide Deck 全部源材料。

## 目录结构

| 目录 | 内容 |
|------|------|
| `docs/writing/` | 培训文章写作全流程产物（brief → plan → draft → review → final） |
| `_docs/` | 项目文档与往来邮件 |
| `infographic/hermes-agent-training/` | 六期路径信息图（source / analysis / structured-content / prompts / png） |
| `projects/hermes-intro-ppt/` | 课程介绍 PPT（HTML + 转换后的 PPTX） |
| `projects/hermes-agent-training_ppt169_20260513/` | SVG 版授课 PPT 工程 |
| `slide-deck/` | 三套风格 × 6 期幻灯片源材料（PNG / PDF / prompts / outline） |

## 核心产物

- **课程介绍 PPT**：`projects/hermes-intro-ppt/hermes-intro.pptx`（12 页 · 16:9 · 招生用）
- **培训终稿**：`docs/writing/2026-05-11-hermes-agent-training-final.md`
- **六期信息图**：`infographic/hermes-agent-training/infographic.png`

## 工具

- `projects/hermes-intro-ppt/build_pptx.py` —— Reveal.js HTML 转 PPTX 脚本（Playwright + python-pptx）

依赖：

```bash
python -m venv .venv
source .venv/bin/activate
pip install playwright python-pptx pillow
playwright install chromium
```

## 受众与定位

- 受众：腾讯内部非程序员员工
- 视觉风格：手绘教育风（hand-drawn-edu）/ Sketch Notes / 商务标准三套并存
- 核心信息：从一次性问答 → 到可复用的 AI 工作流
