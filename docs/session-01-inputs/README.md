# Hermes Agent 第 1 期 · 案例输入素材包（讲师速查）

配套文档：`docs/session-01-cases.md`（案例说明）
本目录用途：为第 1 期（认识 Hermes Agent · 日常信息处理）每个 Demo / 案例准备**真实、可直接复制或投喂给 Hermes 的输入素材**，让现场演示与课堂练习能一键跑起来。

> 使用方式：演示前打开对应子目录，`input-*` / `.txt` / `.pdf` 是投喂给 Hermes 的原始素材，`prompt.md` 是可直接复制的四要素 Prompt，`expected-output.md` / README 里的"预期输出"是讲师对照用的参考答案，`操作指南.md` 是 8 段式讲师/学员操作手册。

---

## 一、现场 Demo（演示"怎么做"）

| # | 案例 | 子目录 | 投喂素材 | Prompt | 参考输出 |
| --- | --- | --- | --- | --- | --- |
| Demo 1 | 需求变可执行清单 | `demo1-todo/` | `input-request.txt`（口语化多任务需求） | `prompt.md` | `expected-output.md` |
| Demo 2 | 30 页 PRD 提炼成 1 页 | `demo2-prd-summary/` | `sample-prd.pdf`（8 页 PRD，含可追问的功能 3 技术依赖） | `prompt.md` | `expected-output.md` |
| Demo 3 | 会议录音转写→纪要 | `demo3-meeting-notes/` | `transcript.txt`（27 行 ASR 口语转写） | `prompt.md` | `expected-output.md` |
| Demo 4 | 知识库问答 | `demo4-kb-qa/` | `kb-chunks.md`（4 段制度原文）+ `questions.md`（4 问） | `prompt.md` | `expected-output.md` |

**Demo 2 的 PRD 设计点**：8 页多页 PDF，含 5+ 个功能点，其中"功能 3"特意写清技术依赖（Kafka / Drools / Redis），方便讲师现场演示"跳到对应页码追问第 3 个功能依赖了哪些组件"。
**Demo 3 的转写设计点**：模拟真实 ASR 输出——无标点、口语 filler（"嗯/那个"）、说话人用 `Speaker1/2/3 -` 标注，含讨论/决议/分歧/待办，演示"录音→标准纪要"的提纯能力。
**Demo 4 的知识库设计点**：4 段原文分散（政策/流程/额度/例外），问题口语化且有歧义（如"能报多少"需综合多段），演示"引用来源 + 未找到出处不硬编"。

---

## 二、真实业务案例（展示"真值多少"）

| # | 案例 | 子目录 | 核心素材 |
| --- | --- | --- | --- |
| 案例 1 | 某头部车企「助理 Skill」 | `case1-assistant-skill/` | `input-trigger.txt`（企微群触发对话）+ `workflow.md`（4 系统串联说明）+ `prompt.md` |
| 案例 2 | 某车企售后手册原子化 | `case2-manual/` | `manual-chunks.md`（5 段维修手册）+ `repair-cases.md`（4 个报修场景）+ `prompt.md` |
| 案例 3 | 架构师 5 份 PDF 对比 | `case3-architect/` | `product-A~E.pdf`（5 份技术架构简介）+ `prompt.md` |
| 案例 4 | PM 友商公告聚合 | `case4-pm/` | `announcements.md`（14 段脱敏友商公告）+ `prompt.md` |

**案例 1 的"一句话触发"设计**：群聊里一句"下午 3 点开会…"即触发自动建会议/文档/邮件/待办，体现 S1 会用 → 自动化 Skill 的升华（Before/After ≈ 20min→15s）。
**案例 2 的红线**：涉及安全/质量的步骤必须核对原手册（断电挂牌、放电 ≥5min、两人监护）。Before/After = 1h→5min。
**案例 3 的口径差异**：5 份产品简介的核心能力/技术架构/适用场景口径略有不同，演示"一次投喂 5 份 PDF、对照成一张表"。Before/After = 半天→10min。
**案例 4 的"易漏信号"设计**：公告里混有看似无关的"开源/资质/人事"动作为重点信号，演示批量阅读不遗漏。Before/After = 1 天→30min。

---

## 三、脱敏与合规说明

- 所有人名为化名，公司/客户一律脱敏（"某车企 / 星辰 CRM / 星桥充电桩"等虚构主体）。
- 白皮书 PDF、维修手册、友商公告中的企业与全部参数均为**虚构**，仅供教学演示，不代表任何真实产品。
- 演示时务必强调**红线**：关键数字签字前回原文核对、手册没写的不硬编、涉及安全/质量的步骤必须核对原文档。

---

## 四、素材生成脚本（可重跑）

- `_gen_pdf.py`：生成 Demo 2 的 `sample-prd.pdf` 与案例 3 的 `product-A~E.pdf`（reportlab，中文字体 STHeiti Light）。

运行：`/Users/duobinji/.workbuddy/binaries/python/envs/default/bin/python docs/session-01-inputs/_gen_pdf.py`
