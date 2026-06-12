"""Build a fully editable PPTX for Hermes Agent Session 01.

Uses python-pptx native shapes so every text and box can be edited directly
in PowerPoint / WPS / Keynote.

Style: warm hand-drawn-inspired palette, consistent with hermes-intro deck.

Output: hermes-session-01-editable.pptx
"""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Emu, Inches, Pt

BASE = Path(__file__).parent
OUT = BASE / "hermes-session-01-editable.pptx"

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


# ---------- helpers ----------

def add_bg(slide, color=PAPER):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, SLIDE_W, SLIDE_H)
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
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
            run = p.add_run()
            run.text = line
            run.font.size = Pt(size)
            run.font.bold = bold
            run.font.name = font
            run.font.color.rgb = color
    else:
        p = tf.paragraphs[0]
        p.alignment = align
        run = p.add_run()
        run.text = text
        run.font.size = Pt(size)
        run.font.bold = bold
        run.font.name = font
        run.font.color.rgb = color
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
    tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(w), Inches(h))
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


def add_sticky_note(slide, left, top, w, h, lines, *, fill=NOTE_YELLOW, rot=-3, size=14):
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
    c = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, Inches(w), Inches(0.4))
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
    r = p.add_run(); r.text = "第 1 期 · 入门 · 60 分钟"
    r.font.size = Pt(13); r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255); r.font.name = "Microsoft YaHei"

    add_text(s, Inches(0.6), Inches(1.5), Inches(11), Inches(1.4),
             "认识 Hermes Agent", size=60, bold=True)
    ul = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(2.7), Inches(2.65), Inches(5.5), Inches(0.12))
    ul.fill.solid(); ul.fill.fore_color.rgb = YELLOW; ul.line.fill.background()

    add_text(s, Inches(0.6), Inches(3.0), Inches(11), Inches(0.6),
             "它是什么 · 能做什么 · 不能做什么",
             size=22, color=INK_LIGHT)

    notes = [
        (["5 个核心概念", "一次讲透"], NOTE_YELLOW, -3),
        (["1 个现场演示", "把 “乱糟糟” 变 “可执行”"], NOTE_PINK, 2),
        (["1 份模板", "带回去就能用"], NOTE_BLUE, -2),
    ]
    for i, (lines, color, rot) in enumerate(notes):
        x = Inches(0.6 + i * 3.1)
        y = Inches(4.4)
        add_sticky_note(s, x, y, 2.7, 1.5, lines, fill=color, rot=rot)

    mascot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.3), Inches(0.9),
                                Inches(2.6), Inches(2.6))
    mascot.fill.solid(); mascot.fill.fore_color.rgb = CARD_BG
    mascot.line.color.rgb = INK; mascot.line.width = Pt(2.5)
    add_text(s, Inches(10.3), Inches(1.5), Inches(2.6), Inches(1.5),
             "🤖", size=90, align=PP_ALIGN.CENTER)
    add_text(s, Inches(10.3), Inches(2.65), Inches(2.6), Inches(0.5),
             "Hermes", size=18, bold=True, align=PP_ALIGN.CENTER, color=INK)

    add_page_num(s, 1)
    add_foot_chip(s, "Hermes Agent 培训营 · 第 1 期")


# ---------- main ----------

def slide_02_poll(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "开场互动 · 扫码投票")

    add_text(s, Inches(0.6), Inches(1.8), Inches(8.5), Inches(0.6),
             "过去一周，你 重复 做最多次的工作是？",
             size=24, bold=True)

    options = [
        ("A", "整理资料、写纪要"),
        ("B", "改文档、写周报"),
        ("C", "抠表格、做数据"),
        ("D", "回复邮件、对齐进度"),
    ]
    for i, (k, t) in enumerate(options):
        y = Inches(2.6 + i * 0.7)
        circle = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.7), y,
                                    Inches(0.5), Inches(0.5))
        circle.fill.solid(); circle.fill.fore_color.rgb = YELLOW
        circle.line.color.rgb = INK; circle.line.width = Pt(1.5)
        add_text(s, Inches(0.7), y, Inches(0.5), Inches(0.5),
                 k, size=16, bold=True, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE)
        add_text(s, Inches(1.4), y + Inches(0.05), Inches(7), Inches(0.4),
                 t, size=18)

    add_sticky_note(s, Inches(0.7), Inches(5.9), 8.0, 0.9,
                    ["这四件事 下周就能让 Hermes 帮你一大半。"],
                    fill=NOTE_YELLOW, rot=2, size=16)

    qr = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(10.3), Inches(2.4), Inches(2.4), Inches(2.4))
    qr.fill.solid(); qr.fill.fore_color.rgb = CARD_BG
    qr.line.color.rgb = INK; qr.line.width = Pt(2)
    add_text(s, Inches(10.3), Inches(2.4), Inches(2.4), Inches(2.4),
             "投票 QR", size=20, bold=True, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, color=INK_LIGHT)
    add_text(s, Inches(10.3), Inches(5.0), Inches(2.4), Inches(0.6),
             "扫码 30 秒回答", size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)
    add_text(s, Inches(10.3), Inches(5.35), Inches(2.4), Inches(0.5),
             "结果实时投屏", size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_page_num(s, 2)
    add_foot_chip(s, "模块 1 · 开场（0:00 – 0:08）")


def slide_03_speaker(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "关于讲师 · 先自我曝光")

    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(2.2))
    add_tag(s, Inches(0.8), Inches(1.85), "📍 我是谁", fill=YELLOW)
    add_text(s, Inches(0.85), Inches(2.4), Inches(5.6), Inches(0.6),
             "[讲师姓名] · [岗位]", size=22, bold=True)
    add_text(s, Inches(0.85), Inches(3.05), Inches(5.6), Inches(1.2),
             ["不是算法工程师，不会训模型，",
              "跟你们一样是公司里的一个普通同事。"],
             size=14, color=INK_LIGHT)

    add_card(s, Inches(6.8), Inches(2.0), Inches(5.9), Inches(2.2))
    add_tag(s, Inches(7.0), Inches(1.85), "🛌 我能给你什么", fill=NOTE_PINK, w=1.5)
    add_text(s, Inches(7.05), Inches(2.4), Inches(5.6), Inches(0.6),
             "多睡一小时。", size=24, bold=True, color=RED)
    add_text(s, Inches(7.05), Inches(3.05), Inches(5.6), Inches(1.2),
             ["以前周三晚上还在写周报，现在 9 点关电脑。",
              "这是 Hermes 给我最直接的回报。"],
             size=14, color=INK_LIGHT)

    add_text(s, Inches(0.6), Inches(4.7), Inches(12.5), Inches(0.5),
             "这一期的承诺很朴素 →",
             size=20, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.6), Inches(5.3), Inches(12.5), Inches(0.7),
             "不教 代码，不教 Prompt 玄学",
             size=24, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.6), Inches(5.95), Inches(12.5), Inches(0.7),
             "只教一件事：把工作交给 AI，并对结果负责。",
             size=24, bold=True, align=PP_ALIGN.CENTER, color=RED)

    add_page_num(s, 3)
    add_foot_chip(s, "模块 1 · 开场")


def slide_04_roadmap(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "这 60 分钟 · 五件事")

    items = [
        ("🧩", "10 min", "5 个核心概念"),
        ("🎬", "18 min", "现场演示"),
        ("🚗", "6 min", "行业案例"),
        ("✍️", "13 min", "学员跟练"),
        ("🎁", "5 min", "答疑+作业"),
    ]
    n = len(items)
    line_y = Inches(3.1)
    ln = s.shapes.add_connector(1, Inches(1.5), line_y, Inches(11.7), line_y)
    ln.line.color.rgb = ORANGE; ln.line.width = Pt(2)

    for i, (emoji, time, label) in enumerate(items):
        cx = Inches(1.7 + i * 2.4)
        # circle
        circ = s.shapes.add_shape(MSO_SHAPE.OVAL, cx, Inches(2.5),
                                  Inches(1.2), Inches(1.2))
        circ.fill.solid(); circ.fill.fore_color.rgb = CARD_BG
        circ.line.color.rgb = INK; circ.line.width = Pt(2.5)
        add_text(s, cx, Inches(2.55), Inches(1.2), Inches(1.1),
                 emoji, size=36, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        # time tag
        tag = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                 cx + Inches(0.05), Inches(3.85),
                                 Inches(1.1), Inches(0.35))
        tag.fill.solid(); tag.fill.fore_color.rgb = YELLOW
        tag.line.color.rgb = INK; tag.line.width = Pt(1.5)
        add_text(s, cx + Inches(0.05), Inches(3.85), Inches(1.1), Inches(0.35),
                 time, size=11, bold=True, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE)
        # label
        add_text(s, cx - Inches(0.3), Inches(4.35), Inches(1.8), Inches(0.5),
                 label, size=13, align=PP_ALIGN.CENTER)

    notes = [
        (["看见 → 听懂"], NOTE_YELLOW, -3),
        (["动手 → 跑通"], NOTE_GREEN, 2),
        (["带走 → 模板"], NOTE_PINK, -2),
    ]
    for i, (lines, color, rot) in enumerate(notes):
        add_sticky_note(s, Inches(2.0 + i * 3.5), Inches(5.4),
                        2.4, 1.0, lines, fill=color, rot=rot, size=16)

    add_page_num(s, 4)
    add_foot_chip(s, "模块 1 · 开场")


def slide_05_concepts_overview(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "5 个核心概念 · 今天最重要的 5 个词")

    concepts = [
        ("1", "🤖", "Agent", "能做事的", "AI 实习生"),
        ("2", "💬", "Chat", "你跟它说话的", "对话框"),
        ("3", "🛠️", "Skill", "可复用的", "任务说明书"),
        ("4", "📥", "上下文", "5 要素", "前情提要"),
        ("5", "✅", "校验", "你拍板", "不甩锅"),
    ]
    card_w = 2.3; card_h = 2.7
    start_x = 0.7; gap = 2.5
    for i, (num, icon, title, sub1, sub2) in enumerate(concepts):
        x = Inches(start_x + i * gap)
        y = Inches(2.3)
        add_card(s, x, y, Inches(card_w), Inches(card_h))
        # number badge
        badge = s.shapes.add_shape(MSO_SHAPE.OVAL,
                                    x - Inches(0.2), y - Inches(0.2),
                                    Inches(0.6), Inches(0.6))
        badge.fill.solid(); badge.fill.fore_color.rgb = RED
        badge.line.color.rgb = INK; badge.line.width = Pt(2)
        add_text(s, x - Inches(0.2), y - Inches(0.2),
                 Inches(0.6), Inches(0.6), num, size=16, bold=True,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                 color=RGBColor(255, 255, 255))
        # icon
        add_text(s, x, y + Inches(0.4), Inches(card_w), Inches(0.9),
                 icon, size=44, align=PP_ALIGN.CENTER)
        # title
        add_text(s, x, y + Inches(1.4), Inches(card_w), Inches(0.5),
                 title, size=20, bold=True, align=PP_ALIGN.CENTER)
        # sub
        add_text(s, x, y + Inches(1.95), Inches(card_w), Inches(0.4),
                 sub1, size=12, align=PP_ALIGN.CENTER, color=INK_LIGHT)
        add_text(s, x, y + Inches(2.3), Inches(card_w), Inches(0.4),
                 sub2, size=12, align=PP_ALIGN.CENTER, color=INK_LIGHT)

    add_sticky_note(s, Inches(3.5), Inches(5.7), 6.0, 0.9,
                    ["听懂这 5 个词，今天这堂课你已经赚到了。"],
                    fill=NOTE_BLUE, rot=-2, size=16)

    add_page_num(s, 5)
    add_foot_chip(s, "模块 2 · 5 个核心概念（0:08 – 0:18）")


def slide_06_concept_agent(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "① Agent · 能 “做事” 的 AI 实习生")

    # left: bad
    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(3.2),
             fill=RED_BG, line=RED)
    add_text(s, Inches(0.85), Inches(2.15), Inches(5.6), Inches(0.5),
             "普通聊天工具", size=18, bold=True)
    bullets_bad = [
        "你问 “怎么写周报？”",
        "它给你一段范文",
        "它在 回答你",
    ]
    for i, t in enumerate(bullets_bad):
        add_text(s, Inches(1.0), Inches(2.85 + i * 0.7), Inches(5.4), Inches(0.5),
                 "× " + t, size=15, color=INK)

    # vs
    add_text(s, Inches(6.5), Inches(3.3), Inches(0.4), Inches(0.6),
             "vs", size=20, bold=True, color=ORANGE, align=PP_ALIGN.CENTER)

    # right: good
    add_card(s, Inches(6.9), Inches(2.0), Inches(5.9), Inches(3.2),
             fill=GREEN_BG, line=GREEN)
    add_text(s, Inches(7.15), Inches(2.15), Inches(5.6), Inches(0.5),
             "Agent", size=18, bold=True, color=GREEN)
    bullets_good = [
        "你说 “把这周纪要写好，发给项目组”",
        "它真的去 写出来、发出去",
        "它在 帮你做事",
    ]
    for i, t in enumerate(bullets_good):
        add_text(s, Inches(7.3), Inches(2.85 + i * 0.7), Inches(5.4), Inches(0.5),
                 "✓ " + t, size=15, color=INK)

    add_sticky_note(s, Inches(2.0), Inches(5.6), 9.5, 0.9,
                    ["一句话记住：回答 vs 做事 —— 这就是 Agent 跟普通聊天工具的本质区别。"],
                    fill=NOTE_YELLOW, rot=2, size=15)

    add_page_num(s, 6)
    add_foot_chip(s, "5 概念 · ①")


def slide_07_concept_chat(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "② Chat · 用中文说人话就行")

    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(3.0))
    add_tag(s, Inches(0.8), Inches(1.85), "📍 在哪里", fill=NOTE_BLUE)
    add_text(s, Inches(0.85), Inches(2.4), Inches(5.6), Inches(0.6),
             "企业微信里 · 浏览器里 · 工作 IM 里", size=15)
    add_text(s, Inches(0.85), Inches(2.95), Inches(5.6), Inches(0.6),
             "都能找到。", size=15)
    add_text(s, Inches(0.85), Inches(3.85), Inches(5.6), Inches(1.0),
             ["不用学命令、不用背指令。",
              "用中文说人话就行。"], size=14, color=INK_LIGHT)

    add_card(s, Inches(6.9), Inches(2.0), Inches(5.9), Inches(3.0))
    add_tag(s, Inches(7.1), Inches(1.85), "⚠️ 注意", fill=NOTE_PINK)
    add_text(s, Inches(7.15), Inches(2.4), Inches(5.6), Inches(0.6),
             "Chat 不是搜索框。", size=18, bold=True)
    add_text(s, Inches(7.15), Inches(3.1), Inches(5.6), Inches(0.5),
             "× 搜索框：输关键词，返回十条链接", size=13, color=INK_LIGHT)
    add_text(s, Inches(7.15), Inches(3.65), Inches(5.6), Inches(0.5),
             "✓ Chat：交代任务，它帮你干完", size=13, color=INK)

    add_text(s, Inches(0.6), Inches(5.5), Inches(12.5), Inches(0.6),
             "把它当一个 新来的实习生 —— 你要交代清楚。",
             size=22, bold=True, align=PP_ALIGN.CENTER)

    add_page_num(s, 7)
    add_foot_chip(s, "5 概念 · ②")


def slide_08_concept_skill(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "③ Skill · 这六期培训的灵魂")

    add_text(s, Inches(0.6), Inches(1.85), Inches(12.5), Inches(0.6),
             "Skill 就是你写给实习生的 任务说明书。",
             size=22, bold=True)

    add_card(s, Inches(0.6), Inches(2.7), Inches(5.9), Inches(2.6))
    add_tag(s, Inches(0.8), Inches(2.55), "🌅 第一次", fill=YELLOW)
    add_text(s, Inches(0.85), Inches(3.0), Inches(5.6), Inches(0.5),
             "你跟实习生交代一遍：", size=14)
    items_first = ["✓ 怎么取数", "✓ 怎么排版", "✓ 要写哪几栏", "✓ 提交给谁"]
    for i, t in enumerate(items_first):
        add_text(s, Inches(1.0), Inches(3.55 + i * 0.4), Inches(5.4), Inches(0.4),
                 t, size=13)

    add_card(s, Inches(6.9), Inches(2.7), Inches(5.9), Inches(2.6),
             fill=GREEN_BG, line=GREEN)
    add_tag(s, Inches(7.1), Inches(2.55), "🔁 第二次", fill=NOTE_GREEN)
    add_text(s, Inches(7.15), Inches(3.0), Inches(5.6), Inches(0.5),
             "还需要重说吗？", size=14)
    add_text(s, Inches(7.15), Inches(3.6), Inches(5.6), Inches(0.7),
             "不用。", size=32, bold=True, color=GREEN)
    add_text(s, Inches(7.15), Inches(4.4), Inches(5.6), Inches(0.8),
             ["你只要喊一声 “跑周报 Skill”，",
              "它就按这套方法来一遍。"],
             size=12, color=INK_LIGHT)

    add_sticky_note(s, Inches(1.5), Inches(5.6), 10.0, 0.9,
                    ["好用的 AI，不是一次问得好 —— 而是把好用的方法沉淀下来反复用。"],
                    fill=NOTE_PINK, rot=2, size=15)
    add_text(s, Inches(0.6), Inches(6.55), Inches(12.5), Inches(0.4),
             "→ 第 5 期我们整节课教你做自己的 Skill",
             size=11, color=INK_LIGHT, align=PP_ALIGN.RIGHT)

    add_page_num(s, 8)
    add_foot_chip(s, "5 概念 · ③")


def slide_09_concept_context(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "④ 上下文 · 5 要素前情提要")

    add_text(s, Inches(0.6), Inches(1.85), Inches(12.5), Inches(0.9),
             ["新来的实习生最怕你说 “帮我整理一下” —— 整理什么？给谁看？多详细？啥时候要？",
              "Hermes 也一样。它越知道前因后果，越能帮你。"],
             size=14, color=INK)

    elements = [
        ("1", "🎯", "目标", "你想要什么", NOTE_YELLOW),
        ("2", "🗂️", "背景", "来龙去脉", NOTE_BLUE),
        ("3", "📦", "输入", "材料 / 数据", NOTE_PINK),
        ("4", "📋", "输出格式", "结构化要求", NOTE_GREEN),
        ("5", "🔍", "检查标准", "禁止编造", RGBColor(0xFF, 0xD9, 0xB3)),
    ]
    card_w = 2.3; gap = 2.5
    for i, (num, icon, title, sub, fill) in enumerate(elements):
        x = Inches(0.7 + i * gap); y = Inches(3.2)
        add_card(s, x, y, Inches(card_w), Inches(2.4), fill=fill)
        badge = s.shapes.add_shape(MSO_SHAPE.OVAL,
                                    x - Inches(0.2), y - Inches(0.2),
                                    Inches(0.55), Inches(0.55))
        badge.fill.solid(); badge.fill.fore_color.rgb = BLUE
        badge.line.color.rgb = INK; badge.line.width = Pt(2)
        add_text(s, x - Inches(0.2), y - Inches(0.2),
                 Inches(0.55), Inches(0.55), num, size=14, bold=True,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                 color=RGBColor(255, 255, 255))
        add_text(s, x, y + Inches(0.3), Inches(card_w), Inches(0.7),
                 icon, size=32, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.1), Inches(card_w), Inches(0.5),
                 title, size=15, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.65), Inches(card_w), Inches(0.5),
                 sub, size=11, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_sticky_note(s, Inches(1.0), Inches(6.0), 11.0, 0.7,
                    ["一会儿演示完，这 5 个要素会变成你今天带走的核心礼物 —— 基础任务提示模板。"],
                    fill=NOTE_YELLOW, rot=-2, size=14)

    add_page_num(s, 9)
    add_foot_chip(s, "5 概念 · ④")


def slide_10_concept_check(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "⑤ 校验 · 责任主语是你")

    add_text(s, Inches(0.6), Inches(1.85), Inches(12.5), Inches(0.7),
             "校验是 你的责任，不是 Hermes 的能力。",
             size=24, bold=True, color=RED)

    boundaries = [
        ("事实错", "数字、人名、日期", "可能写错"),
        ("格式错", "你要表格", "它给你段落"),
        ("边界错", "不该写的写出来", "不该说的说出来"),
    ]
    card_w = 4.0
    for i, (title, l1, l2) in enumerate(boundaries):
        x = Inches(0.7 + i * 4.2); y = Inches(2.8)
        add_card(s, x, y, Inches(card_w), Inches(2.0), fill=RED_BG, line=RED)
        # red x badge
        badge = s.shapes.add_shape(MSO_SHAPE.OVAL,
                                    x - Inches(0.2), y - Inches(0.2),
                                    Inches(0.55), Inches(0.55))
        badge.fill.solid(); badge.fill.fore_color.rgb = RED
        badge.line.color.rgb = INK; badge.line.width = Pt(2)
        add_text(s, x - Inches(0.2), y - Inches(0.2),
                 Inches(0.55), Inches(0.55), "!", size=18, bold=True,
                 align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE,
                 color=RGBColor(255, 255, 255))
        add_text(s, x + Inches(0.3), y + Inches(0.25), Inches(card_w - 0.6), Inches(0.6),
                 title, size=18, bold=True)
        add_text(s, x + Inches(0.3), y + Inches(1.0), Inches(card_w - 0.6), Inches(0.5),
                 l1, size=13, color=INK_LIGHT)
        add_text(s, x + Inches(0.3), y + Inches(1.4), Inches(card_w - 0.6), Inches(0.5),
                 l2, size=13, color=INK_LIGHT)

    notes = [
        (["这三种错", "是任何 AI 都有的问题"], NOTE_YELLOW, -3),
        (["能用、敢用", "但不能甩锅给 AI"], NOTE_PINK, 2),
        (["涉及事实/数据/对外", "必须人工复核"], NOTE_GREEN, -2),
    ]
    for i, (lines, color, rot) in enumerate(notes):
        add_sticky_note(s, Inches(0.7 + i * 4.2), Inches(5.3),
                        4.0, 1.2, lines, fill=color, rot=rot, size=14)

    add_page_num(s, 10)
    add_foot_chip(s, "5 概念 · ⑤ · 贯穿六期的红线")


def slide_11_concepts_link(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "5 个词串成一句话")

    # first row: 你 → Chat → 上下文
    chips_row1 = [
        ("你", NOTE_BLUE, 1.0),
        ("Chat", NOTE_YELLOW, 1.2),
        ("上下文", NOTE_PINK, 1.5),
    ]
    add_text(s, Inches(0.6), Inches(2.6), Inches(2.0), Inches(0.5),
             "通过", size=20, color=INK_LIGHT, align=PP_ALIGN.RIGHT)
    add_chip(s, Inches(2.7), Inches(2.6), "你", fill=NOTE_BLUE, size=16, w=1.3)
    add_text(s, Inches(4.1), Inches(2.6), Inches(1.6), Inches(0.5),
             "通过", size=20, align=PP_ALIGN.CENTER, color=INK_LIGHT)
    add_chip(s, Inches(5.7), Inches(2.6), "Chat", fill=NOTE_YELLOW, size=16, w=1.4)
    add_text(s, Inches(7.2), Inches(2.6), Inches(0.8), Inches(0.5),
             "把", size=20, align=PP_ALIGN.CENTER, color=INK_LIGHT)
    add_chip(s, Inches(8.0), Inches(2.6), "上下文", fill=NOTE_PINK, size=16, w=1.6)
    add_text(s, Inches(9.7), Inches(2.6), Inches(2.5), Inches(0.5),
             "交给 →", size=20, align=PP_ALIGN.LEFT, color=INK_LIGHT)

    # second row: Agent → 按 Skill → 输出
    add_text(s, Inches(0.6), Inches(3.6), Inches(2.0), Inches(0.5),
             "→", size=24, align=PP_ALIGN.RIGHT, color=ORANGE)
    add_chip(s, Inches(2.7), Inches(3.6), "Agent", fill=NOTE_GREEN, size=16, w=1.5)
    add_text(s, Inches(4.3), Inches(3.6), Inches(0.8), Inches(0.5),
             "按", size=20, align=PP_ALIGN.CENTER, color=INK_LIGHT)
    add_chip(s, Inches(5.1), Inches(3.6), "Skill", fill=RGBColor(0xFF, 0xD9, 0xB3),
             size=16, w=1.4)
    add_text(s, Inches(6.6), Inches(3.6), Inches(3.0), Inches(0.5),
             "处理后给你输出，", size=18, align=PP_ALIGN.CENTER, color=INK_LIGHT)

    # third row: 你负责 校验
    add_text(s, Inches(0.6), Inches(4.6), Inches(5.0), Inches(0.5),
             "你负责", size=22, align=PP_ALIGN.RIGHT, color=INK_LIGHT, bold=True)
    add_chip(s, Inches(5.8), Inches(4.6), "校验", fill=RGBColor(0xFF, 0xD1, 0xD1),
             size=18, w=1.5)
    add_text(s, Inches(7.4), Inches(4.6), Inches(2.0), Inches(0.5),
             "。", size=22, align=PP_ALIGN.LEFT, color=INK_LIGHT, bold=True)

    add_sticky_note(s, Inches(2.5), Inches(5.7), 8.0, 0.9,
                    ["记不住没关系 —— 等下演示完，你就懂了。"],
                    fill=NOTE_YELLOW, rot=2, size=16)

    add_page_num(s, 11)
    add_foot_chip(s, "5 概念 · 总结")


def slide_12_demo_intro(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "现场演示 · 把 “乱糟糟” 变 “可执行”")

    add_text(s, Inches(0.6), Inches(1.85), Inches(12.5), Inches(1.0),
             ["手上一段 800 字真实项目周会记录（脱敏版），",
              "我们用 同一段材料 · 同一个 Hermes，演示两轮对比 —— 看输出差距有多大。"],
             size=15, color=INK)

    # round 1
    add_card(s, Inches(0.6), Inches(3.3), Inches(5.9), Inches(2.4),
             fill=RED_BG, line=RED)
    add_tag(s, Inches(0.8), Inches(3.15), "Round 1 · 5 min", fill=RED, size=11, w=1.8)
    add_text(s, Inches(0.85), Inches(3.55), Inches(5.6), Inches(0.5),
             "模糊提问", size=20, bold=True)
    add_text(s, Inches(0.85), Inches(4.05), Inches(5.6), Inches(0.4),
             "大部分人的方式：", size=12, color=INK_LIGHT)
    add_text(s, Inches(0.85), Inches(4.45), Inches(5.6), Inches(0.6),
             "“帮我总结一下”", size=22, bold=True)
    add_text(s, Inches(0.85), Inches(5.15), Inches(5.6), Inches(0.4),
             "→ 看输出会有什么问题", size=12, color=INK_LIGHT)

    # round 2
    add_card(s, Inches(6.9), Inches(3.3), Inches(5.9), Inches(2.4),
             fill=GREEN_BG, line=GREEN)
    add_tag(s, Inches(7.1), Inches(3.15), "Round 2 · 10 min", fill=GREEN, size=11, w=2.0)
    add_text(s, Inches(7.15), Inches(3.55), Inches(5.6), Inches(0.5),
             "5 要素提问", size=20, bold=True)
    add_text(s, Inches(7.15), Inches(4.05), Inches(5.6), Inches(0.4),
             "用刚学的方法：", size=12, color=INK_LIGHT)
    add_text(s, Inches(7.15), Inches(4.45), Inches(5.6), Inches(0.6),
             "目标 / 背景 / 输入 / 格式 / 检查", size=18, bold=True)
    add_text(s, Inches(7.15), Inches(5.15), Inches(5.6), Inches(0.4),
             "→ 看输出有多稳", size=12, color=INK_LIGHT)

    add_sticky_note(s, Inches(2.5), Inches(6.0), 8.0, 0.7,
                    ["Round 3（3 min）：把过程沉淀成你带走的模板。"],
                    fill=NOTE_BLUE, rot=-2, size=14)

    add_page_num(s, 12)
    add_foot_chip(s, "模块 3 · 现场演示（0:18 – 0:36）")


def slide_13_demo_round1(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "Round 1 · “帮我总结一下”")

    # left: input
    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(3.4),
             fill=RED_BG, line=RED)
    add_text(s, Inches(0.85), Inches(2.15), Inches(5.6), Inches(0.5),
             "📝 我说的话", size=16, bold=True)
    add_code_block(s, Inches(0.85), Inches(2.75), Inches(5.4), Inches(2.4),
                   ["[ 粘贴 800 字会议记录 ]", "", "帮我总结一下。"])

    # right: output
    add_card(s, Inches(6.9), Inches(2.0), Inches(5.9), Inches(3.4),
             fill=RED_BG, line=RED)
    add_text(s, Inches(7.15), Inches(2.15), Inches(5.6), Inches(0.5),
             "🤖 它给的", size=16, bold=True)
    problems = [
        "重点偏：把次要讨论也写进了摘要",
        "没待办：会上明明定了几个动作项",
        "没责任人 / 没截止：就算列了也不知道挂给谁",
        "风险信息丢：被它当成 “普通讨论” 埋掉",
    ]
    for i, p in enumerate(problems):
        add_text(s, Inches(7.15), Inches(2.85 + i * 0.55), Inches(5.6), Inches(0.5),
                 "× " + p, size=12, color=INK)

    add_sticky_note(s, Inches(2.0), Inches(5.8), 9.5, 0.9,
                    ["模糊提问的代价 —— AI 不知道你要什么，只能给你 “中位数理解”。"],
                    fill=NOTE_PINK, rot=2, size=14)

    add_page_num(s, 13)
    add_foot_chip(s, "演示 · Round 1（0:18 – 0:23）")


def slide_14_demo_round2(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "Round 2 · 5 要素提示")

    add_code_block(s, Inches(0.6), Inches(1.9), Inches(12.2), Inches(5.0),
                   ["【目标】",
                    "把这段会议记录整理成项目组可用的纪要",
                    "",
                    "【背景】",
                    "[项目名] 周会，参会方：产品、研发、运营。",
                    "本周关键议题是 [主题]。",
                    "",
                    "【输入】",
                    "（粘贴会议记录原文）",
                    "",
                    "【输出格式】",
                    "1. 会议背景（2-3 句）",
                    "2. 关键决议（带 ✅ 标记）",
                    "3. 待办事项（表格：负责人 / 任务 / 截止时间）",
                    "4. 风险与待确认（带 ⚠️ 标记）",
                    "",
                    "【检查标准】",
                    "- 原文未明确的内容，标注 “原文未明确”，禁止编造",
                    "- 涉及金额、日期、人名，回引原文段落",
                    "- 待办若无负责人，标注 “待指定”"])

    add_page_num(s, 14)
    add_foot_chip(s, "演示 · Round 2（0:23 – 0:33）")


def slide_15_demo_compare(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "输出对比 · 5 要素的力量")

    # bad
    add_card(s, Inches(0.6), Inches(2.0), Inches(5.9), Inches(3.6),
             fill=RED_BG, line=RED)
    add_text(s, Inches(0.85), Inches(2.15), Inches(5.6), Inches(0.5),
             "❌ Round 1 输出", size=18, bold=True)
    bad_items = [
        "重点偏 —— 主次不分",
        "没有待办",
        "没有责任人 / 截止时间",
        "风险信息丢失",
        "原文没说的也 “自信编造”",
    ]
    for i, t in enumerate(bad_items):
        add_text(s, Inches(1.0), Inches(2.8 + i * 0.45), Inches(5.4), Inches(0.4),
                 "× " + t, size=13)
    add_text(s, Inches(0.85), Inches(5.15), Inches(5.6), Inches(0.4),
             "→ 你还要花 20 分钟 修改", size=13, color=INK_LIGHT)

    # good
    add_card(s, Inches(6.9), Inches(2.0), Inches(5.9), Inches(3.6),
             fill=GREEN_BG, line=GREEN)
    add_text(s, Inches(7.15), Inches(2.15), Inches(5.6), Inches(0.5),
             "✅ Round 2 输出", size=18, bold=True)
    good_items = [
        "重点准",
        "待办拎出来 + 责任人 + 截止时间",
        "风险单独标 ⚠️",
        "原文没说的标 “原文未明确”",
        "金额 / 人名都回引原文段落",
    ]
    for i, t in enumerate(good_items):
        add_text(s, Inches(7.3), Inches(2.8 + i * 0.45), Inches(5.4), Inches(0.4),
                 "✓ " + t, size=13)
    add_text(s, Inches(7.15), Inches(5.15), Inches(5.6), Inches(0.4),
             "→ 改 2 分钟 就能直接发", size=13, color=INK_LIGHT)

    add_sticky_note(s, Inches(2.0), Inches(5.95), 9.5, 0.9,
                    ["同一段材料、同一个 Hermes —— 差别只是怎么交代任务。"],
                    fill=NOTE_YELLOW, rot=-2, size=15)

    add_page_num(s, 15)
    add_foot_chip(s, "演示 · 对比")


def slide_16_demo_relay(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "再走一步 · 任务接力")

    add_text(s, Inches(0.6), Inches(1.85), Inches(12.5), Inches(0.5),
             "同一个对话里，我让 Hermes 把刚才那份纪要继续往前走 ——",
             size=14)

    add_code_block(s, Inches(0.6), Inches(2.45), Inches(12.2), Inches(1.7),
                   ["基于上面的纪要，以 “我” 的视角写一份周报初稿。",
                    "要求：",
                    "- 200 字以内",
                    "- 三段：本周进展 / 风险 / 下周计划",
                    "- 语气：日常工作汇报（不要正式公文风）"])

    # flow boxes
    boxes = [
        ("📥 输入", "800 字", "会议记录", CARD_BG, INK),
        ("📋 产出 1", "结构化", "会议纪要", GREEN_BG, GREEN),
        ("✍️ 产出 2", "200 字", "周报初稿", GREEN_BG, GREEN),
    ]
    for i, (title, l1, l2, fill, line) in enumerate(boxes):
        x = Inches(0.6 + i * 4.4); y = Inches(4.7)
        add_card(s, x, y, Inches(3.6), Inches(1.6), fill=fill, line=line)
        add_text(s, x, y + Inches(0.15), Inches(3.6), Inches(0.5),
                 title, size=14, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(0.7), Inches(3.6), Inches(0.4),
                 l1, size=13, align=PP_ALIGN.CENTER, color=INK_LIGHT)
        add_text(s, x, y + Inches(1.05), Inches(3.6), Inches(0.4),
                 l2, size=13, align=PP_ALIGN.CENTER, color=INK_LIGHT)
        if i < 2:
            add_text(s, x + Inches(3.7), y + Inches(0.5),
                     Inches(0.7), Inches(0.6),
                     "→", size=32, color=ORANGE, bold=True,
                     align=PP_ALIGN.CENTER)

    add_sticky_note(s, Inches(1.5), Inches(6.55), 10.0, 0.7,
                    ["一次输入，两份产出 —— 这就是 Hermes 跟普通 AI 最大的区别：能把工作 “接力” 做下去。"],
                    fill=NOTE_PINK, rot=2, size=13)

    add_page_num(s, 16)
    add_foot_chip(s, "演示 · 任务接力")


def slide_17_demo_template(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "🎁 你的核心礼物 · 基础任务提示模板")

    elements = [
        ("🎯", "目标", "你希望", "得到什么"),
        ("🗂️", "背景", "让 AI 理解", "来龙去脉"),
        ("📦", "输入", "材料", "数据"),
        ("📋", "输出格式", "结构化", "要求"),
        ("🔍", "检查标准", "必须人工确认", "禁止编造"),
    ]
    for i, (icon, title, sub1, sub2) in enumerate(elements):
        x = Inches(0.7 + i * 2.5); y = Inches(2.3)
        # gift box outline (red top + center stripe simulated by outline)
        add_card(s, x, y, Inches(2.3), Inches(2.6))
        # red ribbon strip on top
        rb = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(2.3), Inches(0.15))
        rb.fill.solid(); rb.fill.fore_color.rgb = RED; rb.line.fill.background()
        # vertical ribbon
        vrb = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                 x + Inches(1.1), y, Inches(0.1), Inches(2.6))
        vrb.fill.solid(); vrb.fill.fore_color.rgb = RED; vrb.line.fill.background()
        add_text(s, x, y + Inches(0.4), Inches(2.3), Inches(0.9),
                 icon, size=40, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.3), Inches(2.3), Inches(0.5),
                 title, size=16, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.85), Inches(2.3), Inches(0.4),
                 sub1, size=11, color=INK_LIGHT, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(2.15), Inches(2.3), Inches(0.4),
                 sub2, size=11, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_text(s, Inches(0.6), Inches(5.5), Inches(12.5), Inches(0.6),
             "这五行字 → 能解决你工作里 80% 的 AI 任务。",
             size=22, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.6), Inches(6.2), Inches(12.5), Inches(0.5),
             "📸 请截图、保存、收藏。",
             size=18, align=PP_ALIGN.CENTER, color=INK_LIGHT)

    add_page_num(s, 17)
    add_foot_chip(s, "演示 · Round 3 · 提炼模板")


def slide_18_industry_case(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "🚗 行业实战 · 某头部车企「助理 Skill」")

    # before
    add_card(s, Inches(0.6), Inches(1.9), Inches(5.7), Inches(3.5),
             fill=RED_BG, line=RED)
    add_text(s, Inches(0.85), Inches(2.05), Inches(5.4), Inches(0.5),
             "📅 以前的一天", size=16, bold=True)
    before_steps = [
        "9:30 会议结束 → 文档里写纪要",
        "写完纪要 → 邮件同步相关人",
        "发完邮件 → 待办挂 “下周三跟进”",
        "然后下一个会又来了……",
    ]
    for i, t in enumerate(before_steps):
        add_text(s, Inches(1.0), Inches(2.65 + i * 0.45), Inches(5.2), Inches(0.4),
                 "• " + t, size=12)
    add_text(s, Inches(0.85), Inches(4.6), Inches(5.4), Inches(0.7),
             "信息在 4 个工具之间来回搬运 · 人成了搬运工",
             size=12, bold=True, color=RED)

    # arrow
    add_text(s, Inches(6.3), Inches(3.4), Inches(0.4), Inches(0.7),
             "→", size=36, color=ORANGE, bold=True, align=PP_ALIGN.CENTER)

    # after
    add_card(s, Inches(6.7), Inches(1.9), Inches(6.0), Inches(3.5),
             fill=GREEN_BG, line=GREEN)
    add_text(s, Inches(6.95), Inches(2.05), Inches(5.7), Inches(0.5),
             "💡 现在的一天", size=16, bold=True)

    # bubble
    bubble = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                Inches(6.95), Inches(2.6),
                                Inches(5.5), Inches(1.0))
    bubble.fill.solid(); bubble.fill.fore_color.rgb = NOTE_GREEN
    bubble.line.color.rgb = INK; bubble.line.width = Pt(1.5)
    add_text(s, Inches(7.05), Inches(2.65), Inches(5.3), Inches(0.95),
             ["💬 企微一句话：",
              "“把刚才会的纪要写一下，待办挂给小王，周三 18 点前。摘要发邮件抄项目组。”"],
             size=11, bold=True)

    after_steps = [
        "生成纪要 → 写进腾讯文档",
        "拆出待办 → 挂给指定的人",
        "写同步邮件 → 抄送项目组",
        "回复你：4 件事都做完了",
    ]
    for i, t in enumerate(after_steps):
        add_text(s, Inches(7.0), Inches(3.7 + i * 0.4), Inches(5.5), Inches(0.4),
                 "✓ " + t, size=11)

    # 5 chips
    chips = [
        ("Agent · 真的去做事", NOTE_GREEN),
        ("Chat · 企微一句话", NOTE_YELLOW),
        ("Skill · 4 件事打包", NOTE_PINK),
        ("上下文 · 主题/参会人", NOTE_BLUE),
        ("校验 · 你拍板", RGBColor(0xFF, 0xD9, 0xB3)),
    ]
    chip_w = 2.4
    for i, (t, fill) in enumerate(chips):
        add_chip(s, Inches(0.7 + i * 2.5), Inches(5.6), t, fill=fill, size=11, w=chip_w)

    add_text(s, Inches(0.6), Inches(6.3), Inches(12.5), Inches(0.5),
             "→ 这正是 第 5 期 我们要带你做的事：把每天反复做的那串动作，沉淀成一个属于你的 Skill。",
             size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_page_num(s, 18)
    add_foot_chip(s, "模块 4 · 行业案例（0:36 – 0:42）")


def slide_19_practice(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "✍️ 学员跟练 · 用模板跑一遍")

    # left
    add_text(s, Inches(0.6), Inches(2.0), Inches(8.0), Inches(0.6),
             "任务很简单：", size=20, bold=True)
    add_text(s, Inches(0.6), Inches(2.6), Inches(8.0), Inches(0.6),
             "用刚才的 5 要素模板，处理同一份会议记录，自己跑一遍。",
             size=15)

    pills = [
        ("2 min", "任务说明 + 材料发放"),
        ("9 min", "动手 · 讲师走动答疑"),
        ("2 min", "提交 + 现场抽点 2-3 份"),
    ]
    for i, (t, l) in enumerate(pills):
        x = Inches(0.6); y = Inches(3.4 + i * 0.7)
        add_card(s, x, y, Inches(8.5), Inches(0.55), shadow=False)
        tag = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                 x + Inches(0.15), y + Inches(0.1),
                                 Inches(1.0), Inches(0.35))
        tag.fill.solid(); tag.fill.fore_color.rgb = YELLOW
        tag.line.color.rgb = INK; tag.line.width = Pt(1.5)
        add_text(s, x + Inches(0.15), y + Inches(0.1), Inches(1.0), Inches(0.35),
                 t, size=11, bold=True, align=PP_ALIGN.CENTER,
                 anchor=MSO_ANCHOR.MIDDLE)
        add_text(s, x + Inches(1.3), y + Inches(0.1), Inches(7.0), Inches(0.4),
                 l, size=14)

    add_sticky_note(s, Inches(0.6), Inches(5.7), 8.5, 1.4,
                    ["三个提醒：",
                     "① 不追求完美，先跑一遍   ② 5 要素不一定每个都要长",
                     "③ 检查标准那行不能空 —— 今天的红线"],
                    fill=NOTE_YELLOW, rot=-2, size=12)

    # right qr
    qr = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(10.0), Inches(2.6), Inches(2.4), Inches(2.4))
    qr.fill.solid(); qr.fill.fore_color.rgb = CARD_BG
    qr.line.color.rgb = INK; qr.line.width = Pt(2)
    add_text(s, Inches(10.0), Inches(2.6), Inches(2.4), Inches(2.4),
             "材料 QR", size=20, bold=True, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, color=INK_LIGHT)
    add_text(s, Inches(10.0), Inches(5.15), Inches(2.4), Inches(0.4),
             "扫码进入", size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)
    add_text(s, Inches(10.0), Inches(5.5), Inches(2.4), Inches(0.4),
             "会议记录原文 + 模板表格", size=11, color=INK_LIGHT,
             align=PP_ALIGN.CENTER)
    add_text(s, Inches(10.0), Inches(6.0), Inches(2.4), Inches(0.4),
             "提交：企微群表格", size=12, bold=True, align=PP_ALIGN.CENTER)

    add_page_num(s, 19)
    add_foot_chip(s, "模块 5 · 学员跟练（0:42 – 0:55）")


def slide_20_qa(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "答疑 · 课程社群常驻")

    add_card(s, Inches(0.6), Inches(2.0), Inches(8.0), Inches(1.2))
    add_tag(s, Inches(0.8), Inches(1.85), "🙋 现场问答", fill=YELLOW, w=1.4)
    add_text(s, Inches(0.85), Inches(2.45), Inches(7.7), Inches(0.6),
             "举手 / 群里打字 —— 我会即兴回应。",
             size=14, color=INK_LIGHT)

    add_card(s, Inches(0.6), Inches(3.4), Inches(8.0), Inches(3.0),
             fill=NOTE_BLUE)
    add_tag(s, Inches(0.8), Inches(3.25), "💭 我猜你想问", fill=BLUE, w=1.6)
    add_text(s, Inches(0.85), Inches(3.85), Inches(7.7), Inches(0.5),
             "“我不会代码，能定义 Skill 吗？”", size=18, bold=True)
    add_text(s, Inches(0.85), Inches(4.55), Inches(7.7), Inches(0.7),
             "能。完全能。", size=28, bold=True, color=GREEN)
    add_text(s, Inches(0.85), Inches(5.5), Inches(7.7), Inches(0.7),
             ["第 5 期整整一节课，",
              "带你用对话方式做出第一个 Skill —— 一行代码都不写。"],
             size=13, color=INK_LIGHT)

    qr = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(10.0), Inches(2.4), Inches(2.4), Inches(2.4))
    qr.fill.solid(); qr.fill.fore_color.rgb = CARD_BG
    qr.line.color.rgb = INK; qr.line.width = Pt(2)
    add_text(s, Inches(10.0), Inches(2.4), Inches(2.4), Inches(2.4),
             "社群 QR", size=20, bold=True, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE, color=INK_LIGHT)
    add_text(s, Inches(10.0), Inches(4.95), Inches(2.4), Inches(0.4),
             "课程社群", size=12, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, Inches(10.0), Inches(5.3), Inches(2.4), Inches(0.4),
             "讲师 + 同学常驻", size=11, color=INK_LIGHT, align=PP_ALIGN.CENTER)
    add_sticky_note(s, Inches(10.0), Inches(5.85), 2.4, 1.0,
                    ["复杂问题", "24 小时内必复"],
                    fill=NOTE_GREEN, rot=2, size=13)

    add_page_num(s, 20)
    add_foot_chip(s, "模块 6 · 答疑收尾（0:55 – 1:00）")


def slide_21_homework(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "📋 课后作业 · 提交 4 部分")

    add_text(s, Inches(0.6), Inches(1.9), Inches(12.5), Inches(1.0),
             ["选你工作里 一个真实的轻量任务（比如：整理一份会议、写一份周报、改一篇说明），",
              "用今天的 5 要素模板写一遍提示，让 Hermes 跑一次。"],
             size=14)

    items = [
        ("①", "原始任务", "你想做", "什么", YELLOW, INK),
        ("②", "5 要素提示", "你怎么", "交代的", NOTE_BLUE, INK),
        ("③", "Hermes 输出", "它给了", "什么", NOTE_PINK, INK),
        ("④ ⭐", "你的修改", "改了什么", "为什么改", RED, RED),
    ]
    for i, (num, title, l1, l2, tag_fill, line_color) in enumerate(items):
        x = Inches(0.6 + i * 3.15); y = Inches(3.4)
        fill = RGBColor(0xFF, 0xF5, 0xE6) if i == 3 else CARD_BG
        add_card(s, x, y, Inches(2.95), Inches(2.6), fill=fill, line=line_color)
        add_tag(s, x + Inches(0.2), y - Inches(0.18), num, fill=tag_fill,
                w=0.9, size=11)
        add_text(s, x, y + Inches(0.6), Inches(2.95), Inches(0.6),
                 title, size=16, bold=True, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.4), Inches(2.95), Inches(0.5),
                 l1, size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)
        add_text(s, x, y + Inches(1.85), Inches(2.95), Inches(0.5),
                 l2, size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_sticky_note(s, Inches(1.0), Inches(6.3), 11.0, 0.8,
                    ["第 4 项最重要 —— 它告诉我们你跟 AI 的协作差距在哪。",
                     "第 2 期开头我会花 5 分钟点评几份优秀作业。"],
                    fill=NOTE_YELLOW, rot=2, size=12)

    add_page_num(s, 21)
    add_foot_chip(s, "模块 6 · 课后作业")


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
             "第 2 期 · 日常信息处理",
             size=44, bold=True, align=PP_ALIGN.CENTER)
    ul = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(7.0), Inches(2.32), Inches(3.5), Inches(0.1))
    ul.fill.solid(); ul.fill.fore_color.rgb = YELLOW; ul.line.fill.background()

    add_text(s, Inches(0.6), Inches(2.6), Inches(12.5), Inches(0.5),
             "把杂乱信息变成结构化结果 —— 让你不再被资料淹没",
             size=18, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    notes = [
        (["📄 30 页文档", "→ 1 页摘要"], NOTE_YELLOW, -3),
        (["🎙️ 会议录音", "→ 决策清单"], NOTE_PINK, 2),
        (["📚 知识库", "直接问，不再翻"], NOTE_BLUE, -2),
    ]
    for i, (lines, color, rot) in enumerate(notes):
        add_sticky_note(s, Inches(1.6 + i * 3.5), Inches(3.4),
                        2.8, 1.2, lines, fill=color, rot=rot, size=14)

    add_text(s, Inches(0.6), Inches(5.2), Inches(12.5), Inches(0.6),
             "AI 不替你思考 ——",
             size=26, bold=True, align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.6), Inches(5.85), Inches(12.5), Inches(0.7),
             "它把你的时间还给你。",
             size=30, bold=True, align=PP_ALIGN.CENTER, color=RED)

    cta = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                             Inches(4.7), Inches(6.6), Inches(4.0), Inches(0.55))
    cta.fill.solid(); cta.fill.fore_color.rgb = RED
    cta.line.color.rgb = INK; cta.line.width = Pt(2.5)
    tf = cta.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "下周三见 · 第 2 期等你"
    r.font.size = Pt(15); r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255); r.font.name = "Microsoft YaHei"

    add_page_num(s, 22)
    add_foot_chip(s, "Hermes Agent 培训营 · 第 1 期 · 完")


# ---------- main ----------

def build():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    slide_01_cover(prs)
    slide_02_poll(prs)
    slide_03_speaker(prs)
    slide_04_roadmap(prs)
    slide_05_concepts_overview(prs)
    slide_06_concept_agent(prs)
    slide_07_concept_chat(prs)
    slide_08_concept_skill(prs)
    slide_09_concept_context(prs)
    slide_10_concept_check(prs)
    slide_11_concepts_link(prs)
    slide_12_demo_intro(prs)
    slide_13_demo_round1(prs)
    slide_14_demo_round2(prs)
    slide_15_demo_compare(prs)
    slide_16_demo_relay(prs)
    slide_17_demo_template(prs)
    slide_18_industry_case(prs)
    slide_19_practice(prs)
    slide_20_qa(prs)
    slide_21_homework(prs)
    slide_22_closing(prs)

    prs.save(str(OUT))
    print(f"[ok] saved -> {OUT}  ({OUT.stat().st_size / 1024:.1f} KB)")


if __name__ == "__main__":
    build()
