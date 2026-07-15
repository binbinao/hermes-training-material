# -*- coding: utf-8 -*-
"""
生成 Demo · 周报生产线 的 Excel / PDF 素材：
  - 业绩-excel.xlsx      （本周部门业绩，含 3 处"缺失"）
  - 上周状态表.xlsx      （Skill2 对比基准）
  - 项目进度-pdf.pdf     （与 Excel 部分重叠，含 1-2 处数字/口径不一致）
中文字体：/System/Library/Fonts/STHeiti Light.ttc（subfontIndex=0）
运行：/Users/duobinji/.workbuddy/binaries/python/envs/default/bin/python _gen.py
"""
import os
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side

from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# 中文字体注册（与历史产物一致）
# ---------------------------------------------------------------------------
FONT = "CJK"
FONT_B = "CJK-Bold"


def register():
    cands = [
        ("/System/Library/Fonts/STHeiti Light.ttc", 0),
        ("/System/Library/Fonts/STHeiti Medium.ttc", 0),
        ("/System/Library/Fonts/Supplemental/Songti.ttc", 0),
    ]
    used = None
    for p, i in cands:
        if os.path.exists(p):
            try:
                pdfmetrics.registerFont(TTFont(FONT, p, subfontIndex=i))
                used = (p, i)
                break
            except Exception:
                continue
    if used is None:
        raise RuntimeError("无中文字体")
    for p, i in [("/System/Library/Fonts/STHeiti Medium.ttc", 0), (used[0], used[1])]:
        if os.path.exists(p):
            try:
                pdfmetrics.registerFont(TTFont(FONT_B, p, subfontIndex=i))
                break
            except Exception:
                continue
    else:
        pdfmetrics.registerFont(TTFont(FONT_B, used[0], subfontIndex=used[1]))
    return used


USED = register()
print(f"[info] 字体: {USED}")

# ===========================================================================
# 1) 业绩-excel.xlsx（本周）
#    部门 → 业务线 → 项目 三级；字段：负责人 / 业绩 / 进度 / 风险
#    3 处缺失：A2 风险、B2 风险、C3 业绩
# ===========================================================================
def gen_excel():
    wb = Workbook()
    ws = wb.active
    ws.title = "部门业绩周报"

    dept = "某互联网公司 · 增长与运营中心（脱敏）"
    # 列：部门 / 业务线 / 项目 / 负责人 / 业绩 / 进度 / 风险
    header = ["部门", "业务线", "项目", "负责人", "业绩", "进度", "风险"]
    data = [
        [dept, "A业务线·用户增长", "新用户激活漏斗优化", "陈墨", "78%", "85%", "渠道归因口径不统一"],
        [dept, "A业务线·用户增长", "老客召回 Push 策略", "林岚", "62%", "70%", "缺失"],
        [dept, "A业务线·用户增长", "渠道投放 ROI 看板", "赵承宇", "91%", "95%", "无"],
        [dept, "B业务线·商户运营", "商户入驻自助化", "何晓", "55%", "60%", "资质审核链路较长"],
        [dept, "B业务线·商户运营", "商户分层运营", "周敏", "88%", "90%", "缺失"],
        [dept, "B业务线·商户运营", "类目治理专项", "王沛", "73%", "80%", "低质商家申诉量上升"],
        [dept, "C业务线·内容生态", "内容社区冷启动", "苏晴", "45%", "50%", "创作者供给不足"],
        [dept, "C业务线·内容生态", "短视频带货试点", "江野", "68%", "75%", "转化率波动"],
        [dept, "C业务线·内容生态", "创作者激励中台", "罗成", "缺失", "65%", "预算未批复"],
    ]

    head_fill = PatternFill("solid", fgColor="1D4ED8")
    head_font = Font(name="STHeiti Light", bold=True, color="FFFFFF", size=11)
    miss_fill = PatternFill("solid", fgColor="FDE68A")
    thin = Side(style="thin", color="D1D5DB")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    center = Alignment(horizontal="center", vertical="center", wrap_text=True)
    left = Alignment(horizontal="left", vertical="center", wrap_text=True)

    ws.append(header)
    for c in range(1, len(header) + 1):
        cell = ws.cell(row=1, column=c)
        cell.fill = head_fill
        cell.font = head_font
        cell.alignment = center
        cell.border = border

    for r, row in enumerate(data, start=2):
        for c, val in enumerate(row, start=1):
            cell = ws.cell(row=r, column=c, value=val)
            cell.border = border
            cell.alignment = left if c in (1, 2, 3, 4, 7) else center
            cell.font = Font(name="STHeiti Light", size=10)
            if val == "缺失":
                cell.fill = miss_fill
                cell.font = Font(name="STHeiti Light", bold=True, size=10, color="B45309")

    widths = [34, 20, 22, 10, 9, 9, 24]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    ws.row_dimensions[1].height = 22
    ws.freeze_panes = "A2"

    out = os.path.join(HERE, "业绩-excel.xlsx")
    wb.save(out)
    print(f"[ok] 业绩-excel.xlsx  ({os.path.getsize(out)} bytes) 缺失: A2风险/B2风险/C3业绩")


# ===========================================================================
# 2) 上周状态表.xlsx（Skill2 对比基准，与标准表同结构）
# ===========================================================================
def gen_lastweek():
    wb = Workbook()
    ws = wb.active
    ws.title = "上周状态表"
    dept = "某互联网公司 · 增长与运营中心（脱敏）"
    header = ["部门", "业务线", "项目", "业绩", "进度"]
    data = [
        [dept, "A业务线·用户增长", "新用户激活漏斗优化", "95%", "90%"],
        [dept, "A业务线·用户增长", "老客召回 Push 策略", "60%", "72%"],
        [dept, "A业务线·用户增长", "渠道投放 ROI 看板", "70%", "92%"],
        [dept, "B业务线·商户运营", "商户入驻自助化", "50%", "84%"],
        [dept, "B业务线·商户运营", "商户分层运营", "85%", "88%"],
        [dept, "B业务线·商户运营", "类目治理专项", "70%", "78%"],
        [dept, "C业务线·内容生态", "内容社区冷启动", "68%", "55%"],
        [dept, "C业务线·内容生态", "短视频带货试点", "65%", "70%"],
        [dept, "C业务线·内容生态", "创作者激励中台", "60%", "90%"],
    ]
    head_fill = PatternFill("solid", fgColor="6B7280")
    head_font = Font(name="STHeiti Light", bold=True, color="FFFFFF", size=11)
    thin = Side(style="thin", color="D1D5DB")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    center = Alignment(horizontal="center", vertical="center")
    left = Alignment(horizontal="left", vertical="center", wrap_text=True)

    ws.append(header)
    for c in range(1, len(header) + 1):
        cell = ws.cell(row=1, column=c)
        cell.fill = head_fill
        cell.font = head_font
        cell.alignment = center
        cell.border = border
    for r, row in enumerate(data, start=2):
        for c, val in enumerate(row, start=1):
            cell = ws.cell(row=r, column=c, value=val)
            cell.border = border
            cell.alignment = left if c in (1, 2, 3) else center
            cell.font = Font(name="STHeiti Light", size=10)
    widths = [34, 20, 22, 9, 9]
    for i, w in enumerate(widths, start=1):
        ws.column_dimensions[chr(64 + i)].width = w
    ws.freeze_panes = "A2"
    out = os.path.join(HERE, "上周状态表.xlsx")
    wb.save(out)
    print(f"[ok] 上周状态表.xlsx  ({os.path.getsize(out)} bytes)")


# ===========================================================================
# 3) 项目进度-pdf.pdf（与 Excel 部分重叠，含不一致）
#    - A1 进度 PDF=92% vs Excel=85%（数字差，Skill4 可发现）
#    - A1 风险 PDF="口径已对齐" vs Excel="口径不统一"（口径矛盾）
#    - C1 风险 PDF="供给已显著改善/充足" vs Excel="供给不足"（口径矛盾）
# ===========================================================================
def gen_pdf():
    styles = getSampleStyleSheet()
    ACCENT = colors.HexColor("#C2410C")
    ACCENT2 = colors.HexColor("#1D4ED8")
    INK = colors.HexColor("#1F2933")
    GREY = colors.HexColor("#6B7280")
    LIGHT = colors.HexColor("#F3F4F6")

    def S(name, **kw):
        base = dict(fontName=FONT, textColor=INK, leading=16, fontSize=10.5)
        base.update(kw)
        return ParagraphStyle(name, **base)

    st_title = S("t", fontName=FONT_B, fontSize=21, leading=26, textColor=ACCENT,
                 alignment=TA_CENTER, spaceAfter=3)
    st_sub = S("s", fontSize=11, leading=15, textColor=GREY, alignment=TA_CENTER, spaceAfter=2)
    st_meta = S("m", fontSize=8.5, leading=12, textColor=GREY, alignment=TA_CENTER)
    st_h1 = S("h1", fontName=FONT_B, fontSize=13.5, leading=19, textColor=ACCENT2,
              spaceBefore=12, spaceAfter=4)
    st_body = S("b", fontSize=10.5, leading=17, alignment=TA_JUSTIFY, spaceAfter=4)
    st_cell = S("c", fontSize=9.5, leading=13)
    st_cellh = S("ch", fontName=FONT_B, fontSize=9.5, leading=13, textColor=colors.white)

    def make_table(d, cw, header=True):
        t = Table(d, colWidths=cw, hAlign="LEFT")
        ts = [
            ("FONTNAME", (0, 0), (-1, -1), FONT),
            ("FONTSIZE", (0, 0), (-1, -1), 9.5),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#D1D5DB")),
            ("ROWBACKGROUNDS", (0, 1 if header else 0), (-1, -1),
             [colors.white, LIGHT]),
        ]
        if header:
            ts += [("BACKGROUND", (0, 0), (-1, 0), ACCENT2),
                   ("FONTNAME", (0, 0), (-1, 0), FONT_B),
                   ("TEXTCOLOR", (0, 0), (-1, 0), colors.white)]
        t.setStyle(TableStyle(ts))
        return t

    def hr():
        return HRFlowable(width="100%", thickness=1, color=ACCENT,
                          spaceBefore=6, spaceAfter=6)

    f = []
    f.append(Paragraph("项目进度同步 · 第 28 周", st_title))
    f.append(Paragraph("增长与运营中心 · 项目进度周报", st_sub))
    f.append(Paragraph("内部资料（已脱敏）　|　2026-07-10", st_meta))
    f.append(hr())

    f.append(Paragraph("一、本周重点进度", st_h1))
    prog = [
        ["项目", "进度", "本周进展与风险"],
        ["新用户激活漏斗优化", "92%", "完成激活漏斗三段埋点改造，较上周明显推进；"
         "渠道归因口径已对齐，预计下周可全量。"],
        ["渠道投放 ROI 看板", "95%", "看板上线，新增 3 个渠道回传，数据完整。"],
        ["商户入驻自助化", "60%", "自助入驻流程灰度 30%；资质审核链路仍较长，平均 2.5 天。"],
        ["内容社区冷启动", "50%", "冷启动策略迭代；创作者供给已显著改善，本周新增创作者 120 名，供给充足。"],
        ["创作者激励中台", "65%", "中台基础模块完成；预算未批复，待财务确认。"],
    ]
    f.append(make_table(prog, [42 * mm, 16 * mm, 92 * mm]))
    f.append(Spacer(1, 4))
    f.append(Paragraph(
        "说明：以上进度为各项目负责人周中同步口径，部分项目以周中状态计，"
        "与周末业绩汇总口径存在时间差，最终以业绩周报为准。", st_meta))

    f.append(Paragraph("二、风险与待办", st_h1))
    risk = [
        ["事项", "负责人", "风险 / 待办"],
        ["类目治理专项", "王沛", "低质商家申诉量上升，需运营 + 算法协同处理。"],
        ["短视频带货试点", "江野", "转化率波动，建议增加 A/B 实验定位主因。"],
        ["老客召回 Push 策略", "林岚", "本周重点推新版策略，待效果回收后决定是否全量。"],
    ]
    f.append(make_table(risk, [42 * mm, 20 * mm, 88 * mm]))

    f.append(Paragraph("三、下周计划要点", st_h1))
    for b in [
        "激活漏斗归因口径全量切换（陈默跟进）。",
        "商户入驻自助化灰度扩至 60%，压缩审核时长。",
        "内容社区创作者激励方案评审。",
    ]:
        f.append(Paragraph(f"•&nbsp;&nbsp;{b}", st_body))

    f.append(Spacer(1, 6))
    f.append(Paragraph(
        "本文为项目侧进度同步，与业绩周报同口径优先以业绩系统为准；"
        "如两处数字不一致，以业绩周报为定稿基准。", st_meta))

    out = os.path.join(HERE, "项目进度-pdf.pdf")
    doc = SimpleDocTemplate(
        out, pagesize=A4,
        leftMargin=20 * mm, rightMargin=20 * mm,
        topMargin=18 * mm, bottomMargin=20 * mm,
        title="项目进度同步 · 第28周", author="增长与运营中心",
    )

    def footer(canvas, d):
        canvas.saveState()
        canvas.setFont(FONT, 8)
        canvas.setFillColor(GREY)
        canvas.drawString(20 * mm, 12 * mm, "项目进度周报（脱敏）")
        canvas.drawRightString(A4[0] - 20 * mm, 12 * mm, f"第 {d.page} 页")
        canvas.setStrokeColor(colors.HexColor("#E5E7EB"))
        canvas.line(20 * mm, 15 * mm, A4[0] - 20 * mm, 15 * mm)
        canvas.restoreState()

    doc.build(f, onFirstPage=footer, onLaterPages=footer)
    print(f"[ok] 项目进度-pdf.pdf  ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    gen_excel()
    gen_lastweek()
    gen_pdf()
    print("[done] Demo 素材 Excel/PDF 生成完毕。")
