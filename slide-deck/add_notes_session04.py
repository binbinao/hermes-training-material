#!/usr/bin/env python3
"""Batch-add speaker notes to session-04 pptx (35 slides) from outline.md 讲者要点."""
import subprocess, json, sys

FILE_ID = "sid_msiil4kv_g9ftl8j9"
EDSDK = "/Applications/WorkBuddy.app/Contents/Resources/app.asar.unpacked/resources/plugins/workbuddy-builtin/skills/tencent-local-office-edit/edsdk.py"

NOTES = [
 "30 秒开场。问一句：\"过去三周，谁动手做过自己的 Skill？\"——用举手画面起锚，把这一期的\"出师\"基调立起来。",
 "1.5 分钟。用阶梯图建立\"我已经走到第 4 阶\"的成就感，而不是又一节新课。",
 "1.5 分钟。让学员先看到自己的进步，再讲为什么还需要这一期——动机在前、内容在后。",
 "2 分钟共情。点名一两个坑，让大家承认\"这就是我\"，自然引出本期目标。",
 "2.5 分钟。把今天 90 分钟的\"路线图\"抛出来，让学员清楚自己接下来在哪个阶段。",
 "2.5 分钟。这是本期最核心的一页，建议学员截图。强调闭环的\"沉淀\"环节——这一步是 S3、S4 的全部价值所在。",
 "2.5 分钟。这张表和 S1 页 10 的\"能用 vs 必须复核\"是配套的——S1 那张管\"对内/对外\"，这张管\"该不该上手\"。",
 "2 分钟。用反例帮学员把\"敏感\"这条边界感受得更具体。",
 "2 分钟。和 S1 页 13、S2 页 21 的合规边界呼应，作为本期的\"复合提醒\"。",
 "2 分钟。这一页是本期 takeaway 候选，要讲得慢一点、念一遍。",
 "1 分钟收束概念段，引出综合 Demo。",
 "2 分钟开场。用一张架构图把整条流水线先勾出来，让学员先看到全景再看零件。",
 "3 分钟。重点演示\"统一口径\"的能力——这是手工最痛的环节。",
 "3 分钟。强调\"猜测方向 vs 结论\"的边界——这是数据型 Skill 最容易踩坑的地方。",
 "3 分钟。呼应 S2 页 11 的周报 Demo——同样是周报，这次不是从零写，是从前两个 Skill 的产出\"自动续接\"。",
 "3 分钟。这一颗螺丝对应\"用法闭环\"的\"校\"——是整个工作流能不能放心用的关键。",
 "5 分钟，含现场操作。这是本期\"高潮\"——前 6 页的概念在这一页全部落地。",
 "2 分钟收束 Demo 段，自然引出案例区。",
 "3 分钟。规模数据让学员体感\"这件事真发生过且能跑通\"，不是 PPT 故事。",
 "3 分钟。这页对学员来说是\"组织视角\"的开眼——从\"我自己用\"扩展到\"整个公司都在用\"是什么样。",
 "3 分钟。用数据和共识转变两条线把案例收住。",
 "3 分钟。用熟悉角色把综合 Demo 落地到具体人，让学员感到\"小王做得到，我也能\"。",
 "3 分钟。这页把\"个人提效 → 团队提效\"的桥架起来，为毕业作品的\"团队 SOP Skill\"路径埋伏笔。",
 "1 分钟收束案例段，引出毕业作品。",
 "2 分钟。先把三条路并列摆出来，让学员有选择空间，再分页讲细节。",
 "3 分钟。给出 4 个参考方向是为了让\"我没思路\"的学员能直接抄一条切入。",
 "3 分钟。强调\"同事用过一次\"——这一条把 B 路径和 A 路径区分开。",
 "3 分钟。这条路径最重，但对希望走系统化产品方向的同学最有价值。",
 "3 分钟。这一页学员一定会拍照，建议留足时间念一遍每条标准。（待确认：评审委员名单、社群提交工具、毕业凭证形式）",
 "3 分钟。把整门课最重要的实操经验压成一页，便于学员收藏。",
 "3 分钟。把\"课后 3 个月\"也讲清楚——社群是这门课的\"售后\"。（待确认：反馈表平台、社群形态、毕业凭证设计与发放流程）",
 "5 分钟。这是 4 期里最后一次集中答疑，留足时间。",
 "0.5 分钟。给学员\"全程通关\"的成就感，不要让这一刻太快滑过。",
 "1.5 分钟。这是整门课的\"压轴\"，慢一点、念一遍、留一拍静默。",
 "0.5 分钟道别。",
]

def call(tool, payload):
    out = subprocess.run(["python3", EDSDK, "call", tool, "--json", json.dumps(payload, ensure_ascii=False)],
                         capture_output=True, text=True)
    return out.returncode, out.stdout.strip(), out.stderr.strip()

ok, fallback, failed = 0, 0, []
for i, text in enumerate(NOTES):
    rc, so, se = call("slide_add_notes", {"file_id": FILE_ID, "page_index": i, "text": text})
    if rc == 0 and "error" not in so.lower():
        ok += 1
        print(f"page {i+1}: add_notes OK")
    else:
        # fallback: notes page may already exist -> overwrite text
        rc2, so2, se2 = call("slide_set_notes_text", {"file_id": FILE_ID, "page_index": i, "text": text})
        if rc2 == 0 and "error" not in so2.lower():
            fallback += 1
            print(f"page {i+1}: set_notes_text OK (fallback)")
        else:
            failed.append((i+1, (so+se)[:200], (so2+se2)[:200]))
            print(f"page {i+1}: FAILED  add:{(so+se)[:120]}  set:{(so2+se2)[:120]}")

print(f"\n=== summary: add_ok={ok}, fallback_ok={fallback}, failed={len(failed)} ===")
if failed:
    for p, a, b in failed:
        print("FAILED page", p, a, b)
    sys.exit(1)
