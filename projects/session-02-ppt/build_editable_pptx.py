"""Build editable PPTX for Hermes Agent Session 02.

Style: warm hand-drawn-inspired, consistent with session-01.
Output: hermes-session-02-editable.pptx
"""

from __future__ import annotations
from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Emu, Inches, Pt

BASE = Path(__file__).parent
OUT = BASE / "hermes-session-02-editable.pptx"

SLIDE_W = Emu(12192000)
SLIDE_H = Emu(6858000)

PAPER = RGBColor(0xFD, 0xF6, 0xE3)
INK = RGBColor(0x2B, 0x2B, 0x2B)
INK_LIGHT = RGBColor(0x55, 0x55, 0x55)
RED = RGBColor(0xE6, 0x39, 0x46)
BLUE = RGBColor(0x4A, 0x90, 0xC2)
YELLOW = RGBColor(0xFF, 0xD1, 0x66)
GREEN = RGBColor(0x5C, 0xB8, 0x5C)
ORANGE = RGBColor(0xF4, 0xA2, 0x61)
NOTE_YELLOW = RGBColor(0xFF, 0xF3, 0xA0)
NOTE_PINK = RGBColor(0xFF, 0xD1, 0xDC)
NOTE_BLUE = RGBColor(0xC8, 0xE6, 0xF5)
NOTE_GREEN = RGBColor(0xD4, 0xED, 0xDA)
CARD_BG = RGBColor(0xFF, 0xFF, 0xFF)
RED_BG = RGBColor(0xFF, 0xF5, 0xF5)
GREEN_BG = RGBColor(0xF0, 0xFA, 0xF2)
CODE_BG = RGBColor(0xFF, 0xFB, 0xED)


def add_bg(slide, color=PAPER):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    bg.fill.solid(); bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    return bg


def add_text(slide, left, top, width, height, text, *,
             size=18, bold=False, color=INK, align=PP_ALIGN.LEFT,
             anchor=MSO_ANCHOR.TOP, font="Microsoft YaHei"):
    tb = slide.shapes.add_textbox(left, top, width, height)
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = Pt(2); tf.margin_right = Pt(2)
    tf.margin_top = Pt(2); tf.margin_bottom = Pt(2)
    tf.vertical_anchor = anchor
    if isinstance(text, list):
        for i, line in enumerate(text):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.alignment = align
            run = p.add_run(); run.text = line
            run.font.size = Pt(size); run.font.bold = bold
            run.font.name = font; run.font.color.rgb = color
    else:
        p = tf.paragraphs[0]; p.alignment = align
        run = p.add_run(); run.text = text
        run.font.size = Pt(size); run.font.bold = bold
        run.font.name = font; run.font.color.rgb = color
    return tb


def add_card(slide, left, top, width, height, *,
             fill=CARD_BG, line=INK, line_w=2.0, shadow=True):
    if shadow:
        sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                    left + Inches(0.05), top + Inches(0.05),
                                    width, height)
        sh.fill.solid(); sh.fill.fore_color.rgb = INK
        sh.line.fill.background()
    rect = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    rect.fill.solid(); rect.fill.fore_color.rgb = fill
    rect.line.color.rgb = line; rect.line.width = Pt(line_w)
    return rect


def add_tag(slide, left, top, text, *, fill=YELLOW, size=10, w=1.0, h=0.3):
    tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                 left, top, Inches(w), Inches(h))
    tag.fill.solid(); tag.fill.fore_color.rgb = fill
    tag.line.color.rgb = INK; tag.line.width = Pt(1.5)
    tf = tag.text_frame
    tf.margin_left = Pt(2); tf.margin_right = Pt(2)
    tf.margin_top = Pt(0); tf.margin_bottom = Pt(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    run = p.add_run(); run.text = text
    run.font.size = Pt(size); run.font.bold = True
    run.font.name = "Microsoft YaHei"; run.font.color.rgb = INK
    return tag


def add_title(slide, text, *, top=Inches(0.45)):
    add_text(slide, Inches(0.6), top, Inches(12.5), Inches(0.85),
             text, size=32, bold=True, color=INK)
    ul = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                Inches(0.6), top + Inches(0.85),
                                Inches(2.4), Inches(0.08))
    ul.fill.solid(); ul.fill.fore_color.rgb = YELLOW
    ul.line.fill.background()
    ln = slide.shapes.add_connector(1, Inches(0.6), top + Inches(1.05),
                                     Inches(12.7), top + Inches(1.05))
    ln.line.color.rgb = BLUE; ln.line.width = Pt(1.5)


def add_page_num(slide, n, total=22):
    add_text(slide, Inches(12.2), Inches(7.05), Inches(1.0), Inches(0.3),
             f"— {n:02d} / {total} —", size=10, color=INK_LIGHT,
             align=PP_ALIGN.RIGHT)


def add_foot_chip(slide, text):
    add_text(slide, Inches(0.6), Inches(7.05), Inches(7.0), Inches(0.3),
             text, size=10, color=INK_LIGHT, align=PP_ALIGN.LEFT)


def add_sticky_note(slide, left, top, w, h, lines, *,
                    fill=NOTE_YELLOW, rot=-3, size=14):
    n = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, Inches(w), Inches(h))
    n.fill.solid(); n.fill.fore_color.rgb = fill
    n.line.color.rgb = INK; n.line.width = Pt(1.5)
    n.rotation = rot
    tf = n.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    for i, line in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER
        r = p.add_run(); r.text = line
        r.font.size = Pt(size); r.font.bold = True
        r.font.name = "Microsoft YaHei"
        r.font.color.rgb = INK


def add_chip(slide, left, top, text, *, fill=CARD_BG, size=11, w=1.5):
    c = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                               left, top, Inches(w), Inches(0.4))
    c.fill.solid(); c.fill.fore_color.rgb = fill
    c.line.color.rgb = INK; c.line.width = Pt(1.5)
    tf = c.text_frame
    tf.margin_left = Pt(2); tf.margin_right = Pt(2)
    tf.margin_top = Pt(0); tf.margin_bottom = Pt(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = True
    r.font.name = "Microsoft YaHei"; r.font.color.rgb = INK


def add_code_block(slide, left, top, width, height, lines):
    add_card(slide, left, top, width, height, fill=CODE_BG, line_w=1.0, shadow=False)
    add_text(slide, left + Inches(0.15), top + Inches(0.1),
             width - Inches(0.3), height - Inches(0.2),
             lines, size=11, color=INK, font="Consolas")


# ---------- slide builders ----------

def slide_01_cover(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    rb = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(0.6), Inches(0.6), Inches(3.0), Inches(0.45))
    rb.fill.solid(); rb.fill.fore_color.rgb = BLUE
    rb.line.color.rgb = INK; rb.line.width = Pt(1.5)
    tf = rb.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "第 2 期 · 入门 · 60 分钟"
    r.font.size = Pt(13); r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255); r.font.name = "Microsoft YaHei"

    add_text(s, Inches(0.6), Inches(1.5), Inches(11), Inches(1.4),
             "日常信息处理", size=60, bold=True)
    ul = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(2.7), Inches(2.65), Inches(4.0), Inches(0.12))
    ul.fill.solid(); ul.fill.fore_color.rgb = YELLOW; ul.line.fill.background()

    add_text(s, Inches(0.6), Inches(3.0), Inches(11), Inches(0.6),
             "把 “信息搬运工”  →  变成 “信息加工师”",
             size=22, color=INK_LIGHT)

    notes = [
        (["📄 30 页文档", "→ 1 页摘要"], NOTE_YELLOW, -3),
        (["🎙️ 会议录音", "→ 决策清单"], NOTE_PINK, 2),
        (["📚 知识库", "直接问，不再翻"], NOTE_BLUE, -2),
    ]
    for i, (lines, color, rot) in enumerate(notes):
        x = Inches(0.6 + i * 3.1); y = Inches(4.4)
        add_sticky_note(s, x, y, 2.7, 1.5, lines, fill=color, rot=rot)

    mascot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.3), Inches(0.9),
                                Inches(2.6), Inches(2.6))
    mascot.fill.solid(); mascot.fill.fore_color.rgb = CARD_BG
    mascot.line.color.rgb = INK; mascot.line.width = Pt(2.5)
    add_text(s, Inches(10.3), Inches(1.5), Inches(2.6), Inches(1.5),
             "📚", size=90, align=PP_ALIGN.CENTER)
    add_text(s, Inches(10.3), Inches(2.65), Inches(2.6), Inches(0.5),
             "S2", size=18, bold=True, align=PP_ALIGN.CENTER)

    add_page_num(s, 1)
    add_foot_chip(s, "Hermes Agent 培训营 · 第 2 期")


def slide_02_review(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "📋 上期作业回顾 · 3 份高分样本")

    samples = [
        ("学员 A · 检查标准",
         "“日期、金额必须回引原文段落；原文没说的，标'未明确'，不要替我推测。”",
         "→ 把责任分清楚了 ⭐", YELLOW),
        ("学员 B · 我的修改",
         "“AI 把'下周跟进'写成了'本周跟进'，我对照原文改回来。”",
         "→ 这就是人机协作 ⭐", NOTE_PINK),
        ("学员 C · 目标",
         "“输出要让我老板看完不用追问任何细节。”",
         "→ 质量标准前置 ⭐", NOTE_BLUE),
    ]
    for i, (tag, body, footer, fill) in enumerate(samples):
        x = Inches(0.6 + i * 4.2); y = Inches(2.0)
        add_card(s, x, y, Inches(3.95), Inches(2.7))
        add_tag(s, x + Inches(0.2), y - Inches(0.18), tag, fill=fill, w=2.0, size=10)
        add_text(s, x + Inches(0.2), y + Inches(0.4), Inches(3.6), Inches(1.5),
                 body, size=12)
        add_text(s, x + Inches(0.2), y + Inches(2.15), Inches(3.6), Inches(0.4),
                 footer, size=11, color=INK_LIGHT)

    add_card(s, Inches(0.6), Inches(5.3), Inches(12.2), Inches(1.3),
             fill=RED_BG, line=RED, shadow=False)
    add_text(s, Inches(0.85), Inches(5.45), Inches(11.7), Inches(1.0),
             ["共性问题：很多同学的【检查标准】还是太空 ——只写 “准确性高”。",
              "好的检查标准 = 动词 + 名词：标注未明确 / 回引原文 / 禁止编造。"],
             size=13, color=INK)

    add_page_num(s, 2)
    add_foot_chip(s, "模块 1 · 开场（0:00 – 0:08）")


def slide_03_pain(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "每天 2.6 小时，花在 “找资料读资料”")

    add_text(s, Inches(0.6), Inches(2.0), Inches(8.0), Inches(0.6),
             "8 小时工作日里，三分之一在做信息搬运。",
             size=18, bold=True)

    pills = [
        ("30 min", "早上翻昨天会议纪要找一个待办"),
        ("60 min", "上午读一份 30 页 PRD"),
        ("40 min", "下午翻知识库找一个流程"),
        ("20 min", "晚上整理今天会议的录音"),
    ]
    for i, (t, label) in enumerate(pills):
        x = Inches(0.6); y = Inches(3.0 + i * 0.65)
        add_card(s, x, y, Inches(8.0), Inches(0.5), shadow=False)
        tag = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                 x + Inches(0.15), y + Inches(0.08),
                                 Inches(1.0), Inches(0.34))
        tag.fill.solid(); tag.fill.fore_color.rgb = YELLOW
        tag.line.color.rgb = INK; tag.line.width = Pt(1.5)
        add_text(s, x + Inches(0.15), y + Inches(0.08), Inches(1.0), Inches(0.34),
                 t, size=11, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        add_text(s, x + Inches(1.3), y + Inches(0.08), Inches(6.5), Inches(0.4),
                 label, size=14)

    add_text(s, Inches(9.0), Inches(2.6), Inches(3.5), Inches(2.0),
             "2.6h", size=110, bold=True, color=RED, align=PP_ALIGN.CENTER)
    add_text(s, Inches(9.0), Inches(4.7), Inches(3.5), Inches(0.5),
             "每天 / 每个知识工作者", size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)
    add_sticky_note(s, Inches(9.5), Inches(5.4), 2.5, 1.0,
                    ["这一期", "把 2.6 小时 还给你"],
                    fill=NOTE_YELLOW, rot=2, size=14)

    add_page_num(s, 3)
    add_foot_chip(s, "模块 1 · 开场")


def slide_04_roadmap(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "这 60 分钟 · 五件事")

    items = [
        ("🗺️", "10 min", "4 类信息处理任务"),
        ("🎬", "18 min", "现场演示"),
        ("🚗", "6 min", "行业案例"),
        ("✍️", "13 min", "学员跟练"),
        ("🎁", "5 min", "答疑+作业"),
    ]
    line_y = Inches(3.1)
    ln = s.shapes.add_connector(1, Inches(1.5), line_y, Inches(11.7), line_y)
    ln.line.color.rgb = ORANGE; ln.line.width = Pt(2)

    for i, (emoji, time, label) in enumerate(items):
        cx = Inches(1.7 + i * 2.4)
        circ = s.shapes.add_shape(MSO_SHAPE.OVAL, cx, Inches(2.5),
                                  Inches(1.2), Inches(1.2))
        circ.fill.solid(); circ.fill.fore_color.rgb = CARD_BG
        circ.line.color.rgb = INK; circ.line.width = Pt(2.5)
        add_text(s, cx, Inches(2.55), Inches(1.2), Inches(1.1),
                 emoji, size=36, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        tag = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                 cx + Inches(0.05), Inches(3.85),
                                 Inches(1.1), Inches(0.35))
        tag.fill.solid(); tag.fill.fore_color.rgb = YELLOW
        tag.line.color.rgb = INK; tag.line.width = Pt(1.5)
        add_text(s, cx + Inches(0.05), Inches(3.85), Inches(1.1), Inches(0.35),
                 time, size=11, bold=True, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE)
        add_text(s, cx - Inches(0.4), Inches(4.35), Inches(2.0), Inches(0.5),
                 label, size=12, align=PP_ALIGN.CENTER)

    add_text(s, Inches(0.6), Inches(5.4), Inches(12.5), Inches(0.7),
             "一句话承诺：今天结束，你带走的不只是模板，",
             size=18, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.6), Inches(5.95), Inches(12.5), Inches(0.7),
             "还有把 信息搬运 变成 信息加工 的方法。",
             size=18, bold=True, align=PP_ALIGN.CENTER, color=RED)

    add_page_num(s, 4)
    add_foot_chip(s, "模块 1 · 开场")


def slide_05_tasks_overview(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "4 类信息处理任务 · 信息加工四象限")

    tasks = [
        ("1", "📦", "资料整理", "主题 / 结论", "待办 / 风险"),
        ("2", "📄", "长文摘要", "区分受众", "老板/同事/自己"),
        ("3", "🎙️", "会议纪要", "背景 / 决议", "待办 / 风险"),
        ("4", "📚", "知识库问答", "基于材料回答", "没找到说没找到"),
    ]
    card_w = 2.7; card_h = 2.8
    start_x = 1.0; gap = 2.95
    for i, (num, icon, title, sub1, sub2) in enumerate(tasks):
        x = Inches(start_x + i * gap); y = Inches(2.4)
        add_card(s, x, y, Inches(card_w), Inches(card_h))
        badge = s.shapes.add_shape(MSO_SHAPE.OVAL,
                                   x - Inches(0.2), y - Inches(0.2),
                                   Inches(0.6), Inches(0.6))
        badge.fill.solid(); badge.fill.fore_color.rgb = RED
        badge.line.color.rgb = INK; badge.line.width = Pt(2)
        add_text(s, x - Inches(0.2), y - Inches(0.2),
                 Inches(0.6), Inches(0.6), num, size=16, bold=True,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                 color=RGBColor(255, 255, 255))
        add_text(s, x, y + Inches(0.4), Inches(card_w), Inches(0.9),
                 icon, size=44, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.4), Inches(card_w), Inches(0.5),
                 title, size=20, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(2.0), Inches(card_w), Inches(0.4),
                 sub1, size=12, align=PP_ALIGN.CENTER, color=INK_LIGHT)
        add_text(s, x, y + Inches(2.35), Inches(card_w), Inches(0.4),
                 sub2, size=12, align=PP_ALIGN.CENTER, color=INK_LIGHT)

    add_sticky_note(s, Inches(2.5), Inches(5.85), 8.0, 0.8,
                    ["你 90% 的 “读资料” 工作  →  都在这 4 类里。"],
                    fill=NOTE_YELLOW, rot=-2, size=15)

    add_page_num(s, 5)
    add_foot_chip(s, "模块 2 · 4 类任务（0:08 – 0:18）")


def slide_06_task1_organize(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "① 资料整理 · 四要素提取")

    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(2.4))
    add_tag(s, Inches(0.8), Inches(1.85), "📍 业务场景", fill=YELLOW, w=1.4)
    add_text(s, Inches(0.85), Inches(2.4), Inches(5.6), Inches(0.6),
             "项目材料、用户反馈、行业资讯堆在一起", size=15)
    add_text(s, Inches(0.85), Inches(3.0), Inches(5.6), Inches(0.5),
             "→ 要拆成结构化清单", size=13, color=INK_LIGHT)

    add_card(s, Inches(6.9), Inches(2.0), Inches(5.9), Inches(2.4),
             fill=NOTE_YELLOW)
    add_tag(s, Inches(7.1), Inches(1.85), "🎯 关键提示要点", fill=BLUE, w=1.8)
    add_text(s, Inches(7.15), Inches(2.4), Inches(5.6), Inches(0.5),
             "四要素提取：", size=15, bold=True)
    chips = [("主题", NOTE_GREEN), ("结论", NOTE_YELLOW),
             ("待办", NOTE_PINK), ("风险", RGBColor(0xFF, 0xD1, 0xD1))]
    for i, (t, fill) in enumerate(chips):
        add_chip(s, Inches(7.15 + (i % 2) * 2.7),
                 Inches(3.0 + (i // 2) * 0.55),
                 t, fill=fill, w=1.2)

    add_card(s, Inches(0.6), Inches(5.0), Inches(12.2), Inches(1.4),
             fill=RED_BG, line=RED, shadow=False)
    add_text(s, Inches(0.85), Inches(5.15), Inches(11.7), Inches(1.1),
             ["⚠️ 边界提醒：不能编造原文没说的判断。",
              "原文只列了一堆事实，你不能让 AI 自己加上 “因此应该 XX”。"],
             size=14, color=INK)

    add_page_num(s, 6)
    add_foot_chip(s, "4 类任务 · ①")


def slide_07_task2_summary(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "② 长文摘要 · 区分受众是杠杆")

    add_text(s, Inches(0.6), Inches(1.9), Inches(12.5), Inches(0.6),
             "同一份文档，三个受众，三份摘要 —— 信息加工最有杠杆的动作。",
             size=15, bold=True)

    audiences = [
        ("👔", "给老板", "只看 结论\n+ 关键决策\n+ 风险", RED_BG, RED),
        ("🤝", "给同事", "保留 细节\n方便他执行\n含时间节点", CODE_BG, ORANGE),
        ("🧑‍💻", "给自己", "纯 todo 清单\n知道接下来\n做什么", GREEN_BG, GREEN),
    ]
    for i, (icon, title, needs, fill, line) in enumerate(audiences):
        x = Inches(0.7 + i * 4.2); y = Inches(2.7)
        add_card(s, x, y, Inches(3.95), Inches(2.6), fill=fill, line=line)
        add_text(s, x, y + Inches(0.2), Inches(3.95), Inches(0.9),
                 icon, size=46, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.15), Inches(3.95), Inches(0.5),
                 title, size=20, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.7), Inches(3.95), Inches(0.9),
                 needs.split("\n"), size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_card(s, Inches(0.6), Inches(5.6), Inches(12.2), Inches(1.0),
             fill=RED_BG, line=RED, shadow=False)
    add_text(s, Inches(0.85), Inches(5.7), Inches(11.7), Inches(0.7),
             "⚠️ 边界提醒：摘要里的关键数据必须能 回溯到原文段落 ——这是反幻觉的最强约束。",
             size=14)

    add_page_num(s, 7)
    add_foot_chip(s, "4 类任务 · ②")


def slide_08_task3_minutes(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "③ 会议纪要 · 没责任人 = 没待办")

    parts = [
        ("①", "背景", "主题\n参会方", CARD_BG, INK),
        ("②", "关键决议", "✅ 拍了什么板", GREEN_BG, GREEN),
        ("③", "待办", "任务/责任人/截止", NOTE_YELLOW, ORANGE),
        ("④", "风险", "⚠️ 待确认事项", RED_BG, RED),
    ]
    for i, (num, title, sub, fill, line) in enumerate(parts):
        x = Inches(0.7 + i * 3.05); y = Inches(2.0)
        add_card(s, x, y, Inches(2.85), Inches(2.0), fill=fill, line=line)
        add_tag(s, x + Inches(0.15), y - Inches(0.18), num, fill=YELLOW,
                w=0.5, size=12)
        add_text(s, x, y + Inches(0.5), Inches(2.85), Inches(0.6),
                 title, size=18, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.15), Inches(2.85), Inches(0.7),
                 sub.split("\n"), size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_sticky_note(s, Inches(2.5), Inches(4.5), 8.0, 0.9,
                    ["重点强调：没有责任人的待办，就不是待办。"],
                    fill=NOTE_PINK, rot=2, size=16)

    add_card(s, Inches(0.6), Inches(5.7), Inches(12.2), Inches(1.0),
             fill=RED_BG, line=RED, shadow=False)
    add_text(s, Inches(0.85), Inches(5.8), Inches(11.7), Inches(0.7),
             "⚠️ 边界提醒：缺失的信息标 “待确认”，绝对不能让 AI 替你猜责任人。",
             size=14)

    add_page_num(s, 8)
    add_foot_chip(s, "4 类任务 · ③")


def slide_09_task4_qa(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "④ 知识库问答 · 两句话破幻觉")

    add_text(s, Inches(0.6), Inches(1.9), Inches(12.5), Inches(0.6),
             "场景：你不想再翻员工手册、SOP、产品文档 —— 你想 直接问。",
             size=15)

    add_card(s, Inches(0.6), Inches(2.7), Inches(5.9), Inches(2.6),
             fill=NOTE_BLUE)
    add_tag(s, Inches(0.8), Inches(2.55), "第一句话 · 让它老实", fill=BLUE, w=2.4)
    add_text(s, Inches(0.85), Inches(3.1), Inches(5.6), Inches(1.5),
             ["“基于以下资料回答，",
              "每个结论后面带上引用段落”"],
             size=15, bold=True)
    add_text(s, Inches(0.85), Inches(4.7), Inches(5.6), Inches(0.4),
             "→ 不能瞎编", size=13, color=INK_LIGHT)

    add_card(s, Inches(6.9), Inches(2.7), Inches(5.9), Inches(2.6),
             fill=NOTE_PINK)
    add_tag(s, Inches(7.1), Inches(2.55), "第二句话 · 让它认怂", fill=RED, w=2.4)
    add_text(s, Inches(7.15), Inches(3.1), Inches(5.6), Inches(1.5),
             ["“如果资料里没找到答案，",
              "请说'未找到相关信息'”"],
             size=15, bold=True)
    add_text(s, Inches(7.15), Inches(4.7), Inches(5.6), Inches(0.4),
             "→ 宁可承认不知道", size=13, color=INK_LIGHT)

    add_sticky_note(s, Inches(1.5), Inches(5.7), 10.0, 0.9,
                    ["没找到答案时，让 AI 说 “未找到” —— 比让它给个差不多的答案要 安全得多。"],
                    fill=NOTE_YELLOW, rot=-2, size=14)

    add_page_num(s, 9)
    add_foot_chip(s, "4 类任务 · ④")


def slide_10_universal_skeleton(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "4 类任务 · 通用提示词骨架")

    add_text(s, Inches(0.6), Inches(1.85), Inches(12.5), Inches(0.5),
             "这就是第 1 期 5 要素的 “信息处理特化版” —— 你已经会用了，只是换了个壳。",
             size=14)

    add_code_block(s, Inches(0.6), Inches(2.5), Inches(12.2), Inches(3.7),
                   ["【目标】把 [信息类型] 变成 [输出类型]",
                    "",
                    "【输入】（粘贴材料）",
                    "",
                    "【关注重点】XXX 主题 / 给 YYY 受众",
                    "",
                    "【输出格式】结构化清单 / 表格 / 摘要",
                    "",
                    "【边界】",
                    "- 原文未明确的，标 “待确认”，不要编造",
                    "- 涉及金额/日期/人名，回引原文段落",
                    "- 没找到答案，请说 “未找到相关信息”"])

    add_sticky_note(s, Inches(3.5), Inches(6.4), 6.0, 0.7,
                    ["📸 截图保存 —— 复制粘贴就能用"],
                    fill=NOTE_PINK, rot=2, size=14)

    add_page_num(s, 10)
    add_foot_chip(s, "4 类任务 · 通用骨架")


def slide_11_demo_intro(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "现场演示 · 30 页 → 1 页 → 3 个受众")

    add_text(s, Inches(0.6), Inches(1.85), Inches(12.5), Inches(0.6),
             "30 页脱敏 PRD —— 把它变成 1 页摘要，再变成 3 个受众的不同版本。",
             size=15)

    rounds = [
        ("R1 · 4 min", "模糊摘要", "“帮我总结一下”\n→ 看输出问题", RED_BG, RED),
        ("R2 · 8 min", "结构化摘要", "通用骨架填入\n→ 看对比", GREEN_BG, GREEN),
        ("R3 · 4 min", "多受众版本", "任务接力\n→ 老板/同事/自己", NOTE_YELLOW, ORANGE),
        ("R4 · 2 min", "提炼模板", "受众分层\n通用方法", NOTE_BLUE, BLUE),
    ]
    for i, (tag, title, sub, fill, line) in enumerate(rounds):
        x = Inches(0.6 + i * 3.1); y = Inches(2.7)
        add_card(s, x, y, Inches(2.95), Inches(3.0), fill=fill, line=line)
        add_tag(s, x + Inches(0.2), y - Inches(0.18), tag, fill=line,
                w=1.6, size=10)
        add_text(s, x, y + Inches(0.5), Inches(2.95), Inches(0.6),
                 title, size=17, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.4), Inches(2.95), Inches(1.2),
                 sub.split("\n"), size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_page_num(s, 11)
    add_foot_chip(s, "模块 3 · 现场演示（0:18 – 0:36）")


def slide_12_demo_round1(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "Round 1 · “帮我总结一下这份文档”")

    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(3.4),
             fill=RED_BG, line=RED)
    add_text(s, Inches(0.85), Inches(2.15), Inches(5.6), Inches(0.5),
             "📝 我说的话", size=16, bold=True)
    add_code_block(s, Inches(0.85), Inches(2.75), Inches(5.4), Inches(2.4),
                   ["[ 粘贴 30 页 PRD ]",
                    "",
                    "帮我总结一下这份文档。"])

    add_card(s, Inches(6.9), Inches(2.0), Inches(5.9), Inches(3.4),
             fill=RED_BG, line=RED)
    add_text(s, Inches(7.15), Inches(2.15), Inches(5.6), Inches(0.5),
             "🤖 输出问题", size=16, bold=True)
    problems = [
        "重点偏：背景占了一大半，决策只一句",
        "长度不可控：800 字 —— 给老板太长，给同事太短",
        "关键决策丢：原文 P12 没拎出来",
        "没引用页码：哪句话来自哪页，无法核对",
    ]
    for i, p in enumerate(problems):
        add_text(s, Inches(7.15), Inches(2.85 + i * 0.55), Inches(5.6), Inches(0.5),
                 "× " + p, size=12)

    add_sticky_note(s, Inches(2.0), Inches(5.8), 9.5, 0.9,
                    ["模糊提问 = 让 AI 给 “中位数理解”，永远不是你最想要的版本。"],
                    fill=NOTE_PINK, rot=2, size=14)

    add_page_num(s, 12)
    add_foot_chip(s, "演示 · Round 1（0:18 – 0:22）")


def slide_13_demo_round2_prompt(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "Round 2 · 结构化摘要提示")

    add_code_block(s, Inches(0.6), Inches(1.9), Inches(12.2), Inches(5.0),
                   ["【目标】生成可发给老板的 1 页执行摘要",
                    "",
                    "【输入】（粘贴 30 页 PRD）",
                    "",
                    "【关注重点】",
                    "- 业务目标 + 关键决策",
                    "- 人力/预算需求",
                    "- 已识别风险",
                    "",
                    "【输出格式】",
                    "1. 一句话总结（30 字以内）",
                    "2. 业务目标（3-5 条）",
                    "3. 关键决策与依据（决策 → 依据原文 P5）",
                    "4. 人力/预算需求（表格）",
                    "5. 风险与待确认（带 ⚠️）",
                    "",
                    "【边界】",
                    "- 引用具体数字必须回引原文页码",
                    "- 我没明确问的，不要展开",
                    "- 篇幅不超过 1 页"])

    add_page_num(s, 13)
    add_foot_chip(s, "演示 · Round 2（0:22 – 0:30）")


def slide_14_demo_round2_compare(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "Round 2 · 输出对比")

    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(3.4),
             fill=RED_BG, line=RED)
    add_text(s, Inches(0.85), Inches(2.15), Inches(5.6), Inches(0.5),
             "❌ Round 1 输出", size=18, bold=True)
    bad_items = ["背景占大半，结论只一句", "800 字 · 长度不可控",
                 "关键决策丢失", "没有引用", "风险埋在段落里"]
    for i, t in enumerate(bad_items):
        add_text(s, Inches(1.0), Inches(2.8 + i * 0.45), Inches(5.4), Inches(0.4),
                 "× " + t, size=13)

    add_card(s, Inches(6.9), Inches(2.0), Inches(5.9), Inches(3.4),
             fill=GREEN_BG, line=GREEN)
    add_text(s, Inches(7.15), Inches(2.15), Inches(5.6), Inches(0.5),
             "✅ Round 2 输出", size=18, bold=True)
    good_items = ["“一句话总结”在最上面",
                  "关键决策每条带 P5 / P12 页码",
                  "篇幅控制在 1 页",
                  "风险单独一栏 ⚠️",
                  "人力/预算用表格化呈现"]
    for i, t in enumerate(good_items):
        add_text(s, Inches(7.3), Inches(2.8 + i * 0.45), Inches(5.4), Inches(0.4),
                 "✓ " + t, size=13)

    add_sticky_note(s, Inches(2.0), Inches(5.8), 9.5, 0.9,
                    ["同一份 30 页文档，输出从 “800 字散文” 变成 “1 页执行摘要”。"],
                    fill=NOTE_YELLOW, rot=-2, size=14)

    add_page_num(s, 14)
    add_foot_chip(s, "演示 · Round 2 对比")


def slide_15_demo_round3_audience(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "Round 3 · 任务接力 · 多受众版本")

    add_text(s, Inches(0.6), Inches(1.85), Inches(12.5), Inches(0.5),
             "基于 Round 2 的执行摘要，让 Hermes 再生成两个版本 ——", size=14)

    versions = [
        ("👔", "v1 · 给老板", "1 页执行摘要",
         ["一句话总结", "关键决策 + 页码", "风险 ⚠️"], "用于：拍板",
         RED_BG, RED),
        ("🤝", "v2 · 给同事", "500 字 · 含细节",
         ["背景 + 工作范围", "配合方", "时间节点"], "用于：执行",
         CODE_BG, ORANGE),
        ("🧑‍💻", "v3 · 给自己", "纯 todo 清单",
         ["任务 / 截止", "前置输入", "Markdown 格式"], "用于：跟踪",
         GREEN_BG, GREEN),
    ]
    for i, (icon, title, fmt, items, usage, fill, line) in enumerate(versions):
        x = Inches(0.7 + i * 4.2); y = Inches(2.5)
        add_card(s, x, y, Inches(3.95), Inches(3.5), fill=fill, line=line)
        add_text(s, x, y + Inches(0.2), Inches(3.95), Inches(0.7),
                 icon, size=36, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.0), Inches(3.95), Inches(0.5),
                 title, size=18, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x + Inches(0.3), y + Inches(1.55), Inches(3.4), Inches(0.4),
                 fmt, size=13, bold=True)
        for j, it in enumerate(items):
            add_text(s, x + Inches(0.4), y + Inches(2.0 + j * 0.35),
                     Inches(3.3), Inches(0.4),
                     "✓ " + it, size=12, color=INK)
        add_text(s, x + Inches(0.3), y + Inches(3.1), Inches(3.4), Inches(0.4),
                 usage, size=12, color=INK_LIGHT)

    add_sticky_note(s, Inches(2.5), Inches(6.2), 8.0, 0.7,
                    ["一次读完，三次复用 —— 这是信息加工最有杠杆的工作流。"],
                    fill=NOTE_PINK, rot=2, size=13)

    add_page_num(s, 15)
    add_foot_chip(s, "演示 · Round 3 多受众")


def slide_16_demo_round4_template(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "🎁 你的核心礼物 · 受众分层模板")

    add_code_block(s, Inches(0.6), Inches(2.0), Inches(12.2), Inches(4.5),
                   ["第一步：先问 “给谁看？”",
                    "    → 给老板（要判断）",
                    "    → 给同事（要行动）",
                    "    → 给自己（要跟踪）",
                    "",
                    "第二步：再问 “看完要做什么？”",
                    "    → 拍板 / 执行 / 跟进",
                    "",
                    "第三步：反推 格式",
                    "    → 拍板 = 结论 + 风险",
                    "    → 执行 = 步骤 + 时间",
                    "    → 跟进 = todo + 截止"])

    add_text(s, Inches(0.6), Inches(6.6), Inches(12.5), Inches(0.5),
             "这套思路用在所有信息处理任务上都成立 · 📸 截图保存。",
             size=14, bold=True, align=PP_ALIGN.CENTER, color=INK_LIGHT)

    add_page_num(s, 16)
    add_foot_chip(s, "演示 · Round 4 提炼")


def slide_17_industry_case(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "🚗 行业实战 · 某车企售后手册原子化")

    add_card(s, Inches(0.6), Inches(2.0), Inches(5.7), Inches(3.5),
             fill=RED_BG, line=RED)
    add_text(s, Inches(0.85), Inches(2.15), Inches(5.4), Inches(0.5),
             "🔧 以前 · 1 小时翻手册", size=16, bold=True)
    before_steps = [
        "售后手册 几千份，每年还在增",
        "遇故障：在几千份里翻",
        "查目录 → 翻章节 → 对故障码",
        "找处置流程 …",
    ]
    for i, t in enumerate(before_steps):
        add_text(s, Inches(1.0), Inches(2.75 + i * 0.45), Inches(5.2), Inches(0.4),
                 "• " + t, size=12)
    add_text(s, Inches(0.85), Inches(4.7), Inches(5.4), Inches(0.7),
             "平均一次 1 小时 · 车主在车间干等",
             size=12, bold=True, color=RED)

    add_text(s, Inches(6.3), Inches(3.5), Inches(0.4), Inches(0.7),
             "→", size=36, color=ORANGE, bold=True, align=PP_ALIGN.CENTER)

    add_card(s, Inches(6.7), Inches(2.0), Inches(6.0), Inches(3.5),
             fill=GREEN_BG, line=GREEN)
    add_text(s, Inches(6.95), Inches(2.15), Inches(5.7), Inches(0.5),
             "💡 现在 · 5 分钟问 Hermes", size=16, bold=True)

    bubble = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                Inches(6.95), Inches(2.7),
                                Inches(5.5), Inches(0.9))
    bubble.fill.solid(); bubble.fill.fore_color.rgb = NOTE_GREEN
    bubble.line.color.rgb = INK; bubble.line.width = Pt(1.5)
    add_text(s, Inches(7.05), Inches(2.75), Inches(5.3), Inches(0.85),
             ["💬 企微一句话：",
              "“某车型 X 故障码，处置流程是什么？”"],
             size=11, bold=True)

    after_steps = [
        "处置步骤（带操作图）",
        "注意事项",
        "引用了哪份手册哪一页",
    ]
    for i, t in enumerate(after_steps):
        add_text(s, Inches(7.0), Inches(3.75 + i * 0.4), Inches(5.5), Inches(0.4),
                 "✓ " + t, size=11)
    add_text(s, Inches(6.95), Inches(4.95), Inches(5.7), Inches(0.5),
             "1 小时 → 5 分钟 · 准确率 100%",
             size=12, bold=True, color=GREEN)

    chips = [
        ("Skill · 手册原子化", NOTE_GREEN),
        ("上下文 · 车型+故障码", NOTE_BLUE),
        ("校验 · 引用页码", NOTE_PINK),
        ("Agent · 检索整合", NOTE_YELLOW),
        ("Chat · 企微一句话", RGBColor(0xFF, 0xD9, 0xB3)),
    ]
    for i, (t, fill) in enumerate(chips):
        add_chip(s, Inches(0.7 + i * 2.5), Inches(5.7), t, fill=fill, size=10, w=2.4)

    add_text(s, Inches(0.6), Inches(6.4), Inches(12.5), Inches(0.5),
             "→ 你不需要会原子化，只需说 “基于这份资料回答，没找到就说没找到”。",
             size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_page_num(s, 17)
    add_foot_chip(s, "模块 4 · 行业案例（0:36 – 0:42）")


def slide_18_practice(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "✍️ 学员跟练 · 3 选 1")

    options = [
        ("A", "会议记录 → 纪要", "出 “背景 / 决议 /\n待办（含责任人+截止）/ 风险”", CARD_BG),
        ("B", "长文档 → 老板版摘要", "5+ 页文档 → 1 页执行摘要\n用今天演示的模板", NOTE_YELLOW),
        ("C", "客户反馈 → 分类+待办", "提取主题 / 合并相似\n列出行动项", NOTE_PINK),
    ]
    for i, (letter, title, sub, fill) in enumerate(options):
        x = Inches(0.7 + i * 4.2); y = Inches(2.4)
        add_card(s, x, y, Inches(3.95), Inches(2.6), fill=fill)
        circ = s.shapes.add_shape(MSO_SHAPE.OVAL,
                                  x + Inches(0.2), y - Inches(0.3),
                                  Inches(0.7), Inches(0.7))
        circ.fill.solid(); circ.fill.fore_color.rgb = YELLOW
        circ.line.color.rgb = INK; circ.line.width = Pt(2)
        add_text(s, x + Inches(0.2), y - Inches(0.3),
                 Inches(0.7), Inches(0.7), letter, size=20, bold=True,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        add_text(s, x + Inches(0.3), y + Inches(0.6), Inches(3.5), Inches(0.6),
                 title, size=16, bold=True)
        add_text(s, x + Inches(0.3), y + Inches(1.4), Inches(3.5), Inches(1.0),
                 sub.split("\n"), size=12, color=INK_LIGHT)

    add_sticky_note(s, Inches(0.6), Inches(5.6), 12.2, 1.3,
                    ["三个提醒：",
                     "① 用你自己手头真实的一份材料（脱敏）  ② 一定写【边界】",
                     "③ 9 分钟跑出来就行，不追求完美"],
                    fill=NOTE_YELLOW, rot=-2, size=12)

    add_page_num(s, 18)
    add_foot_chip(s, "模块 5 · 学员跟练（0:42 – 0:55）")


def slide_19_qa(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "答疑 · 两个高频问题")

    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(4.0))
    add_tag(s, Inches(0.8), Inches(1.85), "Q1", fill=NOTE_BLUE, w=0.7)
    add_text(s, Inches(0.85), Inches(2.4), Inches(5.6), Inches(0.6),
             "材料太长喂不进去？", size=18, bold=True)
    q1_items = [
        "分段喂：50 页拆 5 段，分别摘要再合并",
        "先压缩再细化：先粗摘要，再追问关心部分",
        "用大上下文窗口模型：长文档优选大窗口",
    ]
    for i, t in enumerate(q1_items):
        add_text(s, Inches(1.0), Inches(3.2 + i * 0.7), Inches(5.4), Inches(0.6),
                 "✓ " + t, size=13)

    add_card(s, Inches(6.9), Inches(2.0), Inches(5.9), Inches(4.0),
             fill=NOTE_PINK)
    add_tag(s, Inches(7.1), Inches(1.85), "Q2", fill=RED, w=0.7)
    add_text(s, Inches(7.15), Inches(2.4), Inches(5.6), Inches(0.6),
             "怎么让 AI 不 “自由发挥”？", size=18, bold=True)
    add_text(s, Inches(7.15), Inches(3.1), Inches(5.6), Inches(0.5),
             "一句话搞定 ⤵", size=14, bold=True, color=RED)
    add_code_block(s, Inches(7.15), Inches(3.7), Inches(5.4), Inches(1.4),
                   ["【边界】基于以下材料回答，",
                    "没找到就说 “未找到相关信息”。"])
    add_text(s, Inches(7.15), Inches(5.3), Inches(5.6), Inches(0.5),
             "→ 这一句能解决 80% 幻觉", size=12, color=INK_LIGHT)

    add_page_num(s, 19)
    add_foot_chip(s, "模块 6 · 答疑收尾（0:55 – 1:00）")


def slide_20_homework(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "📋 课后作业 · 提交 5 部分")

    add_text(s, Inches(0.6), Inches(1.9), Inches(12.5), Inches(0.5),
             "选你工作里 真实的一份信息处理任务，跑通一次 ——", size=14)

    items = [
        ("①", "原始材料", "脱敏后", YELLOW, INK),
        ("②", "5 要素提示", "含【边界】", NOTE_BLUE, INK),
        ("③", "Hermes 输出 v1", "第一版结果", NOTE_PINK, INK),
    ]
    for i, (num, title, sub, tag_fill, line_color) in enumerate(items):
        x = Inches(0.7 + i * 4.2); y = Inches(2.7)
        add_card(s, x, y, Inches(3.95), Inches(1.7), line=line_color)
        add_tag(s, x + Inches(0.2), y - Inches(0.18), num, fill=tag_fill,
                w=0.7, size=14)
        add_text(s, x, y + Inches(0.45), Inches(3.95), Inches(0.6),
                 title, size=16, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.05), Inches(3.95), Inches(0.5),
                 sub, size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_card(s, Inches(0.7), Inches(4.6), Inches(6.05), Inches(1.8),
             fill=NOTE_YELLOW, line=ORANGE)
    add_tag(s, Inches(0.9), Inches(4.42), "④ ⭐ 本周新增", fill=ORANGE, w=2.0)
    add_text(s, Inches(0.95), Inches(4.95), Inches(5.7), Inches(0.5),
             "多受众版本", size=16, bold=True)
    add_text(s, Inches(0.95), Inches(5.5), Inches(5.7), Inches(0.8),
             ["再生成 2 个不同受众的版本",
              "（老板/同事/自己 任选 2 个）"],
             size=12, color=INK_LIGHT)

    add_card(s, Inches(7.0), Inches(4.6), Inches(5.85), Inches(1.8),
             fill=RGBColor(0xFF, 0xF5, 0xE6), line=RED)
    add_tag(s, Inches(7.2), Inches(4.42), "⑤", fill=RED, w=0.5, size=14)
    add_text(s, Inches(7.25), Inches(4.95), Inches(5.5), Inches(0.5),
             "你的修改", size=16, bold=True)
    add_text(s, Inches(7.25), Inches(5.5), Inches(5.5), Inches(0.6),
             "改了什么 · 为什么改",
             size=12, color=INK_LIGHT)

    add_sticky_note(s, Inches(2.5), Inches(6.55), 8.0, 0.6,
                    ["第 4 项是这周重点 —— 检验你是不是真把 “受众分层” 用起来了。"],
                    fill=NOTE_YELLOW, rot=2, size=12)

    add_page_num(s, 20)
    add_foot_chip(s, "模块 6 · 课后作业")


def slide_21_progress(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "两期下来 · 你学到了什么")

    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(3.6),
             fill=NOTE_BLUE)
    add_tag(s, Inches(0.8), Inches(1.85), "第 1 期 · 学到", fill=BLUE, w=2.0)
    s1_items = [
        "5 个核心概念（Agent/Chat/Skill/上下文/校验）",
        "5 要素基础任务提示模板",
        "“AI 给初稿，人来拍板” 的红线",
    ]
    for i, t in enumerate(s1_items):
        add_text(s, Inches(0.95), Inches(2.5 + i * 0.7), Inches(5.5), Inches(0.6),
                 "✓ " + t, size=14)

    add_card(s, Inches(6.9), Inches(2.0), Inches(5.9), Inches(3.6),
             fill=NOTE_GREEN)
    add_tag(s, Inches(7.1), Inches(1.85), "第 2 期 · 学到", fill=GREEN, w=2.0)
    s2_items = [
        "4 类信息处理任务",
        "受众分层模板（老板/同事/自己）",
        "“基于材料回答 / 没找到说没找到” 破幻觉",
    ]
    for i, t in enumerate(s2_items):
        add_text(s, Inches(7.25), Inches(2.5 + i * 0.7), Inches(5.5), Inches(0.6),
                 "✓ " + t, size=14)

    add_text(s, Inches(0.6), Inches(6.0), Inches(12.5), Inches(0.7),
             "两期合起来 → 你已经能处理 60% 以上的 “信息处理类” 工作。",
             size=22, bold=True, align=PP_ALIGN.CENTER, color=RED)

    add_page_num(s, 21)
    add_foot_chip(s, "收尾 · 进度回顾")


def slide_22_closing(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)

    rb = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(5.2), Inches(0.7), Inches(3.0), Inches(0.45))
    rb.fill.solid(); rb.fill.fore_color.rgb = GREEN
    rb.line.color.rgb = INK; rb.line.width = Pt(1.5)
    tf = rb.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "下周三 同一时间 见"
    r.font.size = Pt(13); r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255); r.font.name = "Microsoft YaHei"

    add_text(s, Inches(0.6), Inches(1.5), Inches(12.5), Inches(0.9),
             "第 3 期 · 文档与内容生产",
             size=44, bold=True, align=PP_ALIGN.CENTER)
    ul = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(7.0), Inches(2.32), Inches(3.5), Inches(0.1))
    ul.fill.solid(); ul.fill.fore_color.rgb = YELLOW; ul.line.fill.background()

    add_text(s, Inches(0.6), Inches(2.6), Inches(12.5), Inches(0.5),
             "把 “写不出” 变成 “改一改”",
             size=18, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    notes = [
        (["📋 方案大纲", "从 0 到 1"], NOTE_YELLOW, -3),
        (["💬 客服话术", "批量生成"], NOTE_PINK, 2),
        (["📝 公众号草稿", "需求梳理"], NOTE_BLUE, -2),
    ]
    for i, (lines, color, rot) in enumerate(notes):
        add_sticky_note(s, Inches(1.6 + i * 3.5), Inches(3.4),
                        2.8, 1.2, lines, fill=color, rot=rot, size=14)

    add_text(s, Inches(0.6), Inches(5.0), Inches(12.5), Inches(0.5),
             "第 1 期：AI 把时间还给你",
             size=18, color=INK_LIGHT, align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.6), Inches(5.4), Inches(12.5), Inches(0.5),
             "第 2 期：把信息搬运还给你",
             size=18, color=INK_LIGHT, align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.6), Inches(5.85), Inches(12.5), Inches(0.7),
             "第 3 期：把 “写” 的负担还给你。",
             size=24, bold=True, align=PP_ALIGN.CENTER, color=RED)

    cta = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                             Inches(4.7), Inches(6.6), Inches(4.0), Inches(0.55))
    cta.fill.solid(); cta.fill.fore_color.rgb = RED
    cta.line.color.rgb = INK; cta.line.width = Pt(2.5)
    tf = cta.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "下周三见 · 第 3 期等你"
    r.font.size = Pt(15); r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255); r.font.name = "Microsoft YaHei"

    add_page_num(s, 22)
    add_foot_chip(s, "Hermes Agent 培训营 · 第 2 期 · 完")


def build():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    slide_01_cover(prs)
    slide_02_review(prs)
    slide_03_pain(prs)
    slide_04_roadmap(prs)
    slide_05_tasks_overview(prs)
    slide_06_task1_organize(prs)
    slide_07_task2_summary(prs)
    slide_08_task3_minutes(prs)
    slide_09_task4_qa(prs)
    slide_10_universal_skeleton(prs)
    slide_11_demo_intro(prs)
    slide_12_demo_round1(prs)
    slide_13_demo_round2_prompt(prs)
    slide_14_demo_round2_compare(prs)
    slide_15_demo_round3_audience(prs)
    slide_16_demo_round4_template(prs)
    slide_17_industry_case(prs)
    slide_18_practice(prs)
    slide_19_qa(prs)
    slide_20_homework(prs)
    slide_21_progress(prs)
    slide_22_closing(prs)

    prs.save(str(OUT))
    print(f"[ok] saved -> {OUT}  ({OUT.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    build()
