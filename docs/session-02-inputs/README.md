# Hermes Agent 第 2 期 · 案例输入素材包（讲师速查）

配套文档：`docs/session-02-cases.md`（案例说明）
本目录用途：为第 2 期每个 Demo / 案例准备**真实、可直接复制或投喂给 Hermes 的输入素材**，让现场演示与课堂练习能一键跑起来。

> 使用方式：演示前打开对应子目录，`input-*` / `.xlsx` / `.pdf` 是投喂给 Hermes 的原始素材，`prompt.md` 是可直接复制的四要素 Prompt，`expected-output.md` / README 里的"预期输出"是讲师对照用的参考答案。

---

## 一、现场 Demo（演示"怎么做"）

| # | 案例 | 子目录 | 投喂素材 | Prompt | 参考输出 |
| --- | --- | --- | --- | --- | --- |
| Demo 1 | 从零写工作周报 | `demo1-weekly/` | `input-keywords.txt`（散乱周报便签） | `prompt.md` | `expected-output.md` |
| Demo 2 | 想法变 15 页 PPT 大纲 | `demo2-ppt/` | `input-idea.txt`（口语化想法） | `prompt.md` | `expected-output.md`（真写满 15 页） |
| Demo 3 | 群聊变正式通知 | `demo3-notice/` | `input-chat.txt`（22 条系统下线群讨论） | `prompt.md` | `expected-output.md`（正式邮件版+群公告版） |
| Demo 4 | 多源 Excel 合并清洗 | `demo4-excel-merge/` | `dept-A/B/C-progress.xlsx`（3 份格式不一） | 见 `README.md` | 见 `README.md` |
| Demo 5 | 跨 PDF 提取对比 | `demo5-pdf-compare/` | `competitor-A/B-whitepaper.pdf` + `our-product-brief.md` | `prompt.md` | 见 `README.md`（对比矩阵） |

**Demo 4 的三份 Excel 差异点（这是演示核心）**：
- `dept-A`：标准列名（项目号/项目/负责同学/完成度/风险点），进度=**百分比数字**。
- `dept-B`：列名换说法 + **顺序打乱** + 顶部 **2 处合并单元格**分组表头 + 风险列**留空 3 处**。
- `dept-C`：列名**中英混排**（ProjectID/Owner/Status/Risk），进度用**文字**（进行中/已完成/延期，口径不一致），负责人**缺 2 行**。
- 三表共享编号（如 P-1001、P-1005）可按"项目编号"合并，也各有独有项目。

---

## 二、真实业务案例（展示"真值多少"）

| # | 案例 | 子目录 | 核心素材 |
| --- | --- | --- | --- |
| 案例 1 | 车企周报生产线 | `case1-weekly-line/` | `pm-01~05-keywords.txt`（5 位 PM 风格迥异的关键词）+ `unified-template.md`（统一模板=Skill 雏形） |
| 案例 2 | 竞品情报自动化 | `case2-competitor/` | `vendor-list.md`（12 家厂商）+ `raw-materials.md`（口径混乱的原始参数）+ `prompt.md` |
| 案例 3 | 售前多源方案整合 | `case3-presales/` | `doc-compute/network/security.md`（3 份风格各异技术文档）+ `customer-background.md`（客户背景卡）+ `prompt.md` |

**案例 1 的 5 位 PM 风格刻意不同**（体现"格式五花八门"痛点）：横杠列点 / 一大段话 / 中英夹杂 / 纯短语 / 编号完整句。
**案例 2 的口径混乱点**：Gbps 与 MB/s 混用、年费与月费混报、RMB 与 USD 混币种、ms 与"秒"混用。
**案例 3 的费用设计**：三份方案费用可加总落进客户预算区间，方便演示"报价"环节。

---

## 三、脱敏与合规说明

- 所有人名为化名，公司/客户一律脱敏（"某客户 / A 公司 / 星辰消费金融"等虚构主体）。
- 白皮书中的友商（云翼智答、智汇通）与全部参数均为**虚构**，仅供教学演示，不代表任何真实产品。
- 演示时务必强调**数据处理三条红线**：不下统计结论、关键数值回原文核对、敏感数据先脱敏。

---

## 四、素材生成脚本（可重跑）

- `_gen_excel.py`：生成 Demo 4 的三份 Excel（openpyxl）。
- `_gen_pdf.py`：生成 Demo 5 的两份中文白皮书 PDF（reportlab，中文字体 STHeiti Light）。

运行：`/Users/duobinji/.workbuddy/binaries/python/envs/default/bin/python docs/session-02-inputs/_gen_excel.py`
