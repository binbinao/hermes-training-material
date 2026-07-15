# Hermes Agent 第 3 期 · 案例输入素材包（讲师速查）

配套文档：`docs/session-03-cases.md`（案例说明）
本目录用途：为第 3 期（通过 Chat 定义你的 Skill）的 1 个贯穿式 Demo + 4 个真实案例准备**真实、可直接复制或投喂给 Hermes 的输入素材**，让现场演示与课堂练习能一键跑起来。

> 本期特色：素材不是"文档/数据"，而是"投喂给某个 Skill 的原始输入 + 该 Skill 的 6 元素定义"。演示的是"把做法聊成 Skill"的全过程。

---

## 一、现场 Demo（1 个 · 6 步法把"会议纪要"定义成 Skill）

| 步骤 | 子目录 | 投喂素材 | 关键文件 |
| --- | --- | --- | --- |
| Step 1-6 | `demo-meeting-skill/` | `step1-need.txt`（需求起手）+ `step2-qa.md`（反转问/答）+ `step3-example-input.txt`（≈324 字示例片段）+ `step3-example-output.md`（参考答卷）+ `step5-real-transcript.txt`（≈841 字真实稿） | `skill-description.md`（6 元素成品）+ `prompt.md`（6 步话术）+ `操作指南.md` |

**6 步法**：① 描述需求 → ② 反问补全 → ③ 给示例 → ④ 命名+保存 → ⑤ 真实素材测试 → ⑥ 发现 bug 修（3-5 轮迭代到稳）。

---

## 二、真实业务案例（4 个 · 展示"真值多少"）

| # | 案例 | 子目录 | 核心素材 |
| --- | --- | --- | --- |
| 案例 1 | 某头部车企「8D 质量审核 Skill」 | `case1-8d/` | `8d-report.md`（埋 3 处缺失的 8D 报告）+ `skill-spec.md` + `checklist` 沉淀 + `prompt.md` |
| 案例 2 | 某头部车企「售后投诉响应 Skill」 | `case2-aftersales/` | `complaint-sample.txt`（A/B/C 3-4 段投诉）+ `sop.md`（金牌客服 SOP）+ `skill-spec.md` |
| 案例 3 | 小王（PM 助理）「周报生成 Skill」 | `case3-weekly/` | `weekly-keywords.txt`（散乱便签）+ `skill-spec.md`（五段式）+ `prompt.md` |
| 案例 4 | 研发团队「PR 评审 SOP Skill」 | `case4-pr/` | `pr-sample.md`（埋 6 类问题的 PR）+ `checklist.md`（6 维度 SOP）+ `skill-spec.md` |

**三层价值**：个人层（小王周报 30min→5min）/ 团队层（PR 评审 40min→15min、售后合格 70%→95%）/ 组织层（8D 审核 60min→5min、新人 3月→2周）。

---

## 三、脱敏与合规说明

- 所有人名为化名，公司/客户一律脱敏（"某头部车企 / 小王 / 星辰"等虚构主体）。
- 8D 报告、投诉文本、PR 描述、周报关键词中的企业与全部内容均为**虚构**，仅供教学演示。
- 演示时务必强调**红线**：负责人/截止/风险等级等字段签字前回原文核对；Skill 不替你做业务判断（如财务阈值、是否上线）。

---

## 四、素材生成说明

本期素材全部为**纯文本 / Markdown**，无需 PDF/Excel 生成脚本。直接复制 `.txt` / `.md` 内容投喂即可。
