#!/usr/bin/env python3
import subprocess, json

COL = 5  # F column, 0-based
F = [
    # row_index, text
    (1, "腾讯学堂"),
    (2, "综合实战 & 毕业作品 · 第 4 期：把 3 期能力，串成你自己的工作流"),
    (3, "Hermes Agent 零基础系列课（第 4 期）"),
    (4, "前三期学会了“用”——信息处理、文档数据、定义 Skill。这期升级到“串”——把能力组合成工作流、守住边界、交一份毕业作品，让你真正“出师”。全程不写代码，1 个综合 Demo（4 个 Skill 串联的周报生产线）+ 6 个真实案例 + 3 选 1 毕业作品路径，带你从“会用”升级为“会沉淀、能交付”。"),
    (5, "1、理清用法闭环：提需求—给材料—校验产出—沉淀 Skill，掌握用 / 校 / 沉 / 守四字心法\n"
        "2、划清能力边界：区分该交给 AI 与必须自己来的任务，守住数据敏感与决策权两条红线\n"
        "3、综合 Demo：用 4 个 Skill 串联，把每周一份部门周报做成生产线（抓数据→异动归因→周报生成→自检校验）\n"
        "4、看真实案例：某车企集团把 AI 用法做成组织级基础设施，内部角色小王从自己用到把工作流交给同事\n"
        "5、交毕业作品：三选一（个人效率工作流 / 团队 SOP Skill / 部门 mini-应用），通过评审拿到毕业凭证"),
    (6, "1、能独立把多个 Skill 串成一条可复用的多步骤工作流，把重复活交给自动化\n"
        "2、带走一套可填的毕业作品模板与验收清单，课后两周内即可交付作品\n"
        "3、建立“会沉淀”的自动化思维：反复用的流程写成 Skill，再加治理，越用越好用\n"
        "4、拿到 Hermes Agent 课程毕业凭证，具备把经验转化为团队 / 组织资产的能力"),
    (7, "duobinji(纪多斌) - 腾讯云智慧出行"),
    (8, "默认工卡照"),
    (9, "Q-learning 在线直播"),
]

values = [{"row": r, "col": COL, "value_type": "STRING", "string_value": t} for r, t in F]
payload = json.dumps({"sheet_id": "000001", "file_id": "minpiwkbqsd", "values": values}, ensure_ascii=False)

script = "/Applications/WorkBuddy.app/Contents/Resources/app.asar.unpacked/resources/builtin-skills/tencent-local-office-edit/edsdk.py"
out = subprocess.run(
    ["python3", script, "call", "sheet_set_range_value", "--json", payload],
    capture_output=True, text=True
)
print("RC:", out.returncode)
print("STDOUT:", out.stdout[:2000])
print("STDERR:", out.stderr[:2000])
