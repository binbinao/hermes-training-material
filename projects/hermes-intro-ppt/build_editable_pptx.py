"""Build a fully editable PPTX (real text frames + shapes) for hermes-intro deck.

Unlike build_pptx.py (which produces an image-based pptx), this version uses
python-pptx native shapes so every text and box can be edited directly.

Visual style: warm hand-drawn-inspired palette, but PowerPoint-native.

Output: hermes-intro-editable.pptx
"""

from __future__ import annotations

from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.util import Emu, Inches, Pt

BASE = Path(__file__).parent
OUT = BASE / "hermes-intro-editable.pptx"

# 16:9 size in EMU (13.333 x 7.5 in)
SLIDE_W = Emu(12192000)
SLIDE_H = Emu(6858000)

# palette (hand-drawn warm)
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
IND_BG = RGBColor(0xFE, 0xF6, 0xE7)  # industry case bg (warm yellow)
INT_BG = RGBColor(0xEA, 0xF3, 0xFB)  # internal case bg (light blue)
RED_BG = RGBColor(0xFF, 0xF5, 0xF5)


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
    tf.margin_left = Pt(2)
    tf.margin_right = Pt(2)
    tf.margin_top = Pt(2)
    tf.margin_bottom = Pt(2)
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
             fill=CARD_BG, line=INK, line_w=2.0, dashed=False, shadow_offset=Inches(0.05)):
    """Rounded rectangle card with optional drop-shadow imitation."""
    # shadow (a black rect shifted by offset)
    if shadow_offset:
        sh = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                    left + shadow_offset, top + shadow_offset,
                                    width, height)
        sh.fill.solid()
        sh.fill.fore_color.rgb = INK
        sh.line.fill.background()

    rect = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
    rect.fill.solid()
    rect.fill.fore_color.rgb = fill
    rect.line.color.rgb = line
    rect.line.width = Pt(line_w)
    if dashed:
        # python-pptx dash style limited; use dash via xml
        from pptx.oxml.ns import qn
        ln = rect.line._get_or_add_ln()
        prstDash = ln.makeelement(qn('a:prstDash'), {'val': 'dash'})
        # remove existing prstDash if any
        for old in ln.findall(qn('a:prstDash')):
            ln.remove(old)
        ln.append(prstDash)
    return rect


def add_tag(slide, left, top, text, *, fill=YELLOW, size=10):
    """Small rounded tag chip."""
    w, h = Inches(1.0), Inches(0.3)
    tag = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, w, h)
    tag.fill.solid()
    tag.fill.fore_color.rgb = fill
    tag.line.color.rgb = INK
    tag.line.width = Pt(1.5)
    tf = tag.text_frame
    tf.margin_left = Pt(2); tf.margin_right = Pt(2)
    tf.margin_top = Pt(0); tf.margin_bottom = Pt(0)
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = text
    run.font.size = Pt(size)
    run.font.bold = True
    run.font.name = "Microsoft YaHei"
    run.font.color.rgb = INK
    return tag


def add_title(slide, text, *, top=Inches(0.45), highlight=None):
    """Big page title with optional yellow underline imitation."""
    add_text(slide, Inches(0.6), top, Inches(12.5), Inches(0.85),
             text, size=34, bold=True, color=INK)
    # underline doodle (a yellow rounded rect under title text area)
    ul = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                Inches(0.6), top + Inches(0.85),
                                Inches(2.4), Inches(0.08))
    ul.fill.solid(); ul.fill.fore_color.rgb = YELLOW
    ul.line.fill.background()
    # divider line
    ln = slide.shapes.add_connector(1, Inches(0.6), top + Inches(1.05),
                                     Inches(12.7), top + Inches(1.05))
    ln.line.color.rgb = BLUE
    ln.line.width = Pt(1.5)


def add_page_num(slide, n):
    add_text(slide, Inches(12.6), Inches(7.05), Inches(0.6), Inches(0.3),
             f"— {n:02d} —", size=10, color=INK_LIGHT, align=PP_ALIGN.RIGHT,
             font="Microsoft YaHei")


def add_case_box(slide, left, top, width, height, *, kind, tag_text, lines):
    """Case strip box (industry / internal)."""
    bg = IND_BG if kind == "ind" else INT_BG
    tag_color = YELLOW if kind == "ind" else NOTE_BLUE
    add_card(slide, left, top, width, height, fill=bg, dashed=True, shadow_offset=None, line_w=1.5)
    add_tag(slide, left + Inches(0.12), top + Inches(0.08), tag_text, fill=tag_color, size=9)
    add_text(slide, left + Inches(0.12), top + Inches(0.45), width - Inches(0.24), height - Inches(0.5),
             lines, size=10, color=INK)


# ---------- slide builders ----------

def slide_01_cover(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)

    # ribbon
    rb = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(0.6), Inches(0.6), Inches(2.6), Inches(0.45))
    rb.fill.solid(); rb.fill.fore_color.rgb = BLUE
    rb.line.color.rgb = INK; rb.line.width = Pt(1.5)
    tf = rb.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "腾讯内部 · 全员可报名"
    r.font.size = Pt(13); r.font.bold = True; r.font.color.rgb = RGBColor(255, 255, 255)
    r.font.name = "Microsoft YaHei"

    # main title (two lines)
    add_text(s, Inches(0.6), Inches(1.5), Inches(9.5), Inches(1.0),
             "Hermes Agent",
             size=60, bold=True, color=INK, font="Microsoft YaHei")
    add_text(s, Inches(0.6), Inches(2.4), Inches(9.5), Inches(1.0),
             "六期成长路径",
             size=54, bold=True, color=INK, font="Microsoft YaHei")
    # underline (under "Hermes Agent")
    ul = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(0.6), Inches(2.35), Inches(4.5), Inches(0.12))
    ul.fill.solid(); ul.fill.fore_color.rgb = YELLOW; ul.line.fill.background()

    # subtitle
    add_text(s, Inches(0.6), Inches(3.55), Inches(11), Inches(0.6),
             "从一次性问答  →  到可复用的 AI 工作流",
             size=22, color=INK_LIGHT)

    # 3 sticky notes
    notes = [
        ("不写一行代码\n也能用上 AI", NOTE_YELLOW),
        ("每周 1 次 · 共 6 期\n每期 60 分钟", NOTE_PINK),
        ("课后留下\n属于你的 Skill", NOTE_BLUE),
    ]
    for i, (txt, color) in enumerate(notes):
        x = Inches(0.6 + i * 3.1)
        y = Inches(4.6)
        n = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, Inches(2.7), Inches(1.5))
        n.fill.solid(); n.fill.fore_color.rgb = color
        n.line.color.rgb = INK; n.line.width = Pt(1.5)
        n.rotation = -3 if i % 2 == 0 else 2
        tf = n.text_frame
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        for j, line in enumerate(txt.split("\n")):
            p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run(); r.text = line
            r.font.size = Pt(15); r.font.name = "Microsoft YaHei"
            r.font.color.rgb = INK; r.font.bold = True

    # mascot circle (simple)
    mascot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.3), Inches(0.9), Inches(2.6), Inches(2.6))
    mascot.fill.solid(); mascot.fill.fore_color.rgb = CARD_BG
    mascot.line.color.rgb = INK; mascot.line.width = Pt(2.5)
    add_text(s, Inches(10.3), Inches(1.6), Inches(2.6), Inches(1.2),
             "🤖", size=80, align=PP_ALIGN.CENTER)

    add_page_num(s, 1)


def slide_02_pain(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "每天 8 小时，多少花在“复制粘贴”上？")

    # legend list
    items = [
        ("2h", "整理资料、写周报、做纪要", RED),
        ("2h", "改文档、抠表格、回邮件", YELLOW),
        ("1.6h", "开会、对齐、找人", BLUE),
        ("2.4h", "真正的思考和创造", GREEN),
    ]
    for i, (num, desc, color) in enumerate(items):
        y = Inches(2.1 + i * 0.7)
        # color dot
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(0.8), y + Inches(0.12),
                                 Inches(0.32), Inches(0.32))
        dot.fill.solid(); dot.fill.fore_color.rgb = color
        dot.line.color.rgb = INK; dot.line.width = Pt(1.5)
        # number
        add_text(s, Inches(1.3), y, Inches(1.0), Inches(0.55),
                 num, size=22, bold=True, color=INK)
        # desc
        add_text(s, Inches(2.4), y, Inches(8.5), Inches(0.55),
                 desc, size=18, color=INK)

    # big pie placeholder (simple oval with center label "8h")
    add_card(s, Inches(8.6), Inches(1.8), Inches(4.0), Inches(4.0),
             fill=CARD_BG, line=INK, line_w=2.5)
    add_text(s, Inches(8.6), Inches(3.3), Inches(4.0), Inches(1.0),
             "8h", size=64, bold=True, align=PP_ALIGN.CENTER, color=INK)
    add_text(s, Inches(8.6), Inches(4.4), Inches(4.0), Inches(0.5),
             "你的一个工作日", size=14, align=PP_ALIGN.CENTER, color=INK_LIGHT)

    # bottom note
    add_card(s, Inches(0.6), Inches(6.1), Inches(7.5), Inches(0.7),
             fill=NOTE_PINK, line=INK, line_w=1.5, shadow_offset=None)
    add_text(s, Inches(0.85), Inches(6.2), Inches(7.2), Inches(0.5),
             "“周报模板我都背下来了 😩”  —— AI 不是替你思考，是把前 5.6h 还给你",
             size=13, color=INK)

    add_page_num(s, 2)


def slide_03_who(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "Hermes 不是又一个聊天机器人")
    add_text(s, Inches(0.6), Inches(1.95), Inches(11), Inches(0.5),
             "它是坐在你桌上的副驾。", size=20, color=INK_LIGHT)

    cards = [
        ("是什么", "🤖 一个懂你的工作助理",
         "不是百度，不是 ChatGPT，是腾讯内部、能连你工作系统的那一个。"),
        ("怎么用", "💬 像跟同事说话一样",
         "中文自然语言，不学命令、不背指令、不写代码。"),
        ("能给你", "🎁 可以重复用的能力",
         "把“这次帮我做”变成“以后都这样做”。"),
    ]
    for i, (tag, head, body) in enumerate(cards):
        x = Inches(0.6 + i * 4.3)
        add_card(s, x, Inches(2.8), Inches(4.0), Inches(2.6))
        add_tag(s, x + Inches(0.25), Inches(2.65), tag, fill=NOTE_YELLOW, size=10)
        add_text(s, x + Inches(0.3), Inches(3.2), Inches(3.6), Inches(0.7),
                 head, size=18, bold=True, color=INK)
        add_text(s, x + Inches(0.3), Inches(3.95), Inches(3.6), Inches(1.4),
                 body, size=12, color=INK_LIGHT)

    # bottom note
    add_card(s, Inches(0.6), Inches(5.8), Inches(12.0), Inches(0.9),
             fill=NOTE_BLUE, line=INK, line_w=1.5, shadow_offset=None)
    add_text(s, Inches(0.95), Inches(5.95), Inches(11.4), Inches(0.7),
             "把它当一个新来的实习生：聪明、肯干、需要你交代清楚。",
             size=15, bold=True, color=INK)

    add_page_num(s, 3)


def slide_04_can(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "它能干什么？四类典型场景")

    quad = [
        ("📥", "信息整理", "长文档摘要 · 会议纪要 · 知识库问答 · 资料归档",
         "例：把 30 页 PRD 提炼成 1 页要点", NOTE_YELLOW),
        ("✍️", "文档生产", "周报 · 方案大纲 · 客服话术 · 公众号草稿",
         "例：把要点扔进去，1 分钟出周报初稿", NOTE_PINK),
        ("📊", "数据分析", "轻量取数 · 表格清洗 · 趋势解读 · 看板生成",
         "例：丢个 Excel 进去问“这周哪个产品涨了”", NOTE_BLUE),
        ("⚙️", "流程自动化", "流程拆解 · 个人 SOP · 自动提醒 · 任务编排",
         "例：每周一早 9 点自动生成上周复盘", NOTE_GREEN),
    ]
    for i, (icon, title, desc, ex, icon_bg) in enumerate(quad):
        col = i % 2
        row = i // 2
        x = Inches(0.6 + col * 6.2)
        y = Inches(2.0 + row * 2.4)
        add_card(s, x, y, Inches(5.9), Inches(2.2))
        # icon box
        ib = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                                x + Inches(0.25), y + Inches(0.3),
                                Inches(0.95), Inches(0.95))
        ib.fill.solid(); ib.fill.fore_color.rgb = icon_bg
        ib.line.color.rgb = INK; ib.line.width = Pt(1.5)
        add_text(s, x + Inches(0.25), y + Inches(0.4), Inches(0.95), Inches(0.85),
                 icon, size=32, align=PP_ALIGN.CENTER)
        # title + desc + example
        add_text(s, x + Inches(1.4), y + Inches(0.3), Inches(4.3), Inches(0.55),
                 title, size=20, bold=True, color=INK)
        add_text(s, x + Inches(1.4), y + Inches(0.85), Inches(4.3), Inches(0.6),
                 desc, size=12, color=INK_LIGHT)
        add_text(s, x + Inches(1.4), y + Inches(1.5), Inches(4.3), Inches(0.55),
                 ex, size=11, color=BLUE, bold=True)

    add_page_num(s, 4)


def slide_05_cant(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "它不能干什么？三条边界要记住")

    items = [
        ("不替你做判断", "它给的是初稿和选项，拍板的是你。\n越重要，越要人审。"),
        ("不保证 100% 准确", "它会偶尔一本正经地胡说。\n关键数字、人名、日期，必须回原文核对。"),
        ("不碰敏感数据", "客户信息、薪酬、未公开战略\n不要直接喂进去。遵守公司数据红线。"),
    ]
    for i, (head, body) in enumerate(items):
        x = Inches(0.6 + i * 4.3)
        add_card(s, x, Inches(2.5), Inches(4.0), Inches(3.0),
                 fill=RED_BG, line=RED, line_w=2.5)
        # warning circle
        wc = s.shapes.add_shape(MSO_SHAPE.OVAL,
                                x - Inches(0.2), Inches(2.3),
                                Inches(0.7), Inches(0.7))
        wc.fill.solid(); wc.fill.fore_color.rgb = RED
        wc.line.color.rgb = INK; wc.line.width = Pt(1.5)
        add_text(s, x - Inches(0.2), Inches(2.4), Inches(0.7), Inches(0.6),
                 "!", size=28, bold=True, align=PP_ALIGN.CENTER,
                 color=RGBColor(255, 255, 255))
        add_text(s, x + Inches(0.3), Inches(2.85), Inches(3.5), Inches(0.7),
                 head, size=20, bold=True, color=INK)
        add_text(s, x + Inches(0.3), Inches(3.6), Inches(3.5), Inches(1.6),
                 body, size=13, color=INK_LIGHT)

    # bottom yellow note
    add_card(s, Inches(2.0), Inches(6.0), Inches(9.3), Inches(0.8),
             fill=NOTE_YELLOW, line=INK, line_w=1.5, shadow_offset=None)
    add_text(s, Inches(2.3), Inches(6.15), Inches(9.0), Inches(0.55),
             "一句话：能用、敢用，但不能甩锅给它。",
             size=15, bold=True, color=INK, align=PP_ALIGN.CENTER)

    add_page_num(s, 5)


def slide_06_path(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "六期路径：从认识工具到沉淀 Skill")

    stops = [
        ("👋", "第 1 期", "认识 Hermes"),
        ("📥", "第 2 期", "日常信息处理"),
        ("✍️", "第 3 期", "文档与内容"),
        ("📊", "第 4 期", "数据与流程"),
        ("🛠️", "第 5 期", "定义你的 Skill"),
        ("🏆", "第 6 期", "综合实战"),
    ]
    # connector line
    ln = s.shapes.add_connector(1, Inches(1.0), Inches(3.05),
                                 Inches(12.3), Inches(3.05))
    ln.line.color.rgb = ORANGE
    ln.line.width = Pt(3)

    for i, (icon, num, label) in enumerate(stops):
        x = Inches(0.7 + i * 2.05)
        # circle
        c = s.shapes.add_shape(MSO_SHAPE.OVAL, x, Inches(2.3), Inches(1.5), Inches(1.5))
        c.fill.solid(); c.fill.fore_color.rgb = CARD_BG
        c.line.color.rgb = INK; c.line.width = Pt(2.5)
        add_text(s, x, Inches(2.45), Inches(1.5), Inches(1.2),
                 icon, size=42, align=PP_ALIGN.CENTER)
        # num tag
        add_tag(s, x + Inches(0.25), Inches(4.0), num, fill=YELLOW, size=10)
        # label
        add_text(s, x - Inches(0.2), Inches(4.45), Inches(1.9), Inches(0.5),
                 label, size=13, color=INK, align=PP_ALIGN.CENTER, bold=True)

    # 3 stage notes
    stages = [
        ("入门 (1-2 期)\n看见 → 用得上", NOTE_BLUE),
        ("进阶 (3-4 期)\n用得熟 → 用得好", NOTE_YELLOW),
        ("沉淀 (5-6 期)\n能复用 → 能交付", NOTE_PINK),
    ]
    for i, (txt, color) in enumerate(stages):
        x = Inches(0.6 + i * 4.3)
        n = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, Inches(5.6),
                                Inches(4.0), Inches(1.2))
        n.fill.solid(); n.fill.fore_color.rgb = color
        n.line.color.rgb = INK; n.line.width = Pt(1.5)
        n.rotation = -2 if i % 2 == 0 else 2
        tf = n.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        for j, line in enumerate(txt.split("\n")):
            p = tf.paragraphs[0] if j == 0 else tf.add_paragraph()
            p.alignment = PP_ALIGN.CENTER
            r = p.add_run(); r.text = line
            r.font.size = Pt(14); r.font.bold = (j == 0)
            r.font.name = "Microsoft YaHei"; r.font.color.rgb = INK

    add_page_num(s, 6)


def _course_card_with_cases(s, x, y, *, period_tag, tag_color, title, sub, bullets,
                             ind_text, int_text):
    """A course card with two case strips (industry + internal)."""
    add_card(s, x, y, Inches(6.05), Inches(4.6))
    add_tag(s, x + Inches(0.3), y - Inches(0.05), period_tag, fill=tag_color, size=10)
    add_text(s, x + Inches(0.3), y + Inches(0.35), Inches(5.5), Inches(0.55),
             title, size=20, bold=True, color=INK)
    add_text(s, x + Inches(0.3), y + Inches(1.0), Inches(5.5), Inches(0.4),
             sub, size=12, color=INK_LIGHT)

    # bullets
    for i, b in enumerate(bullets):
        add_text(s, x + Inches(0.3), y + Inches(1.5 + i * 0.45), Inches(0.3), Inches(0.4),
                 "✓", size=14, bold=True, color=GREEN)
        add_text(s, x + Inches(0.6), y + Inches(1.5 + i * 0.45), Inches(5.3), Inches(0.4),
                 b, size=12, color=INK)

    # case strip
    case_y = y + Inches(3.05)
    case_w = Inches(2.85)
    case_h = Inches(1.4)
    add_case_box(s, x + Inches(0.15), case_y, case_w, case_h,
                 kind="ind", tag_text="🚗 行业实战", lines=ind_text)
    add_case_box(s, x + Inches(3.05), case_y, case_w, case_h,
                 kind="int", tag_text="👤 我的一天", lines=int_text)


def slide_07_period_12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "入门期 · 第 1-2 期")

    _course_card_with_cases(
        s, Inches(0.55), Inches(2.0),
        period_tag="第 1 期", tag_color=NOTE_BLUE,
        title="认识 Hermes Agent",
        sub="听懂它是什么、能做什么、不能做什么。",
        bullets=["5 个核心概念，一次讲透",
                 "第一个 Demo：把“乱糟糟”变“可执行”",
                 "“能用 vs 必须复核”决策表"],
        ind_text=["某车企「助理 Skill」：",
                  "企微一句话调度",
                  "会议+文档+邮件+待办"],
        int_text=["架构师扔 5 份客户 PDF，",
                  "10 分钟出技术档案摘要"],
    )
    _course_card_with_cases(
        s, Inches(6.7), Inches(2.0),
        period_tag="第 2 期", tag_color=NOTE_YELLOW,
        title="日常信息处理",
        sub="从今天起，不再被资料淹没。",
        bullets=["30 页文档 → 1 页摘要",
                 "会议录音 → 决策清单",
                 "知识库问答：直接问，不再翻"],
        ind_text=["某车企售后手册原子化：",
                  "故障检索 1h → 5 min，",
                  "准确率 100%"],
        int_text=["PM 扔 30 份友商发布会公告，",
                  "1 页竞品动态周报自动出"],
    )

    add_page_num(s, 7)


def slide_08_period_34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "进阶期 · 第 3-4 期")

    _course_card_with_cases(
        s, Inches(0.55), Inches(2.0),
        period_tag="第 3 期", tag_color=NOTE_PINK,
        title="文档与内容生产",
        sub="把“写不出”变成“改一改”。",
        bullets=["方案大纲：从一句话到一份 PRD",
                 "客服/运营话术批量生成",
                 "公众号草稿、产品文案、需求梳理"],
        ind_text=["某车企新车发布会亮点速报：",
                  "多源校验+零幻觉，",
                  "3-5h → 分钟级"],
        int_text=["PM 一句话需求 →",
                  "PRD 大纲 + 原型描述初稿"],
    )
    _course_card_with_cases(
        s, Inches(6.7), Inches(2.0),
        period_tag="第 4 期", tag_color=NOTE_GREEN,
        title="数据分析 & 流程自动化",
        sub="不会 SQL，也能问数据。",
        bullets=["Excel/CSV 自然语言提问",
                 "把日常流程拆成可重复步骤",
                 "个人效率助手：日程、提醒、复盘"],
        ind_text=["某车企车型规划数据分析：",
                  "自动取数+下钻+异常诊断",
                  "7 天 → 30 min"],
        int_text=["运营丢运营数据进去，自动出",
                  "“昨天哪个渠道异动+归因”"],
    )

    add_page_num(s, 8)


def slide_09_period_56(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "沉淀期 · 第 5-6 期")

    _course_card_with_cases(
        s, Inches(0.55), Inches(2.0),
        period_tag="第 5 期", tag_color=NOTE_BLUE,
        title="通过 Chat 定义你的 Skill",
        sub="把这次的方法，变成下次的能力。",
        bullets=["什么样的任务值得做成 Skill",
                 "用对话方式“教”它一个新技能",
                 "Skill 调试、版本与共享"],
        ind_text=["某车企「8D 质量审核 Skill」：",
                  "把质量总师经验",
                  "沉淀成可复用资产"],
        int_text=["研发把“PR 评审 SOP”做成 Skill，",
                  "每次提交自动跑一遍"],
    )
    _course_card_with_cases(
        s, Inches(6.7), Inches(2.0),
        period_tag="第 6 期", tag_color=NOTE_YELLOW,
        title="综合实战 & 最佳实践",
        sub="交一份属于你团队的“AI 使用方案”。",
        bullets=["选题：找你团队最痛的那个流程",
                 "组合 1-3 个 Skill 做闭环",
                 "毕业作品评审 + 同行点评"],
        ind_text=["某车企集团 AI 平台落地：",
                  "20+ 子公司 · 1000+ 应用"],
        int_text=["研发扫一遍 issue 列表，Hermes",
                  "自动分类+起草修复 PR"],
    )

    add_page_num(s, 9)


def slide_10_outcome(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "学完，你会带走三样东西")

    gifts = [
        ("🎁", "一份 Skill 工具包",
         "3-5 个属于你岗位的可复用 Skill，\n明天就能用。"),
        ("📋", "一份个人方案",
         "“我/我团队怎么用 AI”\n的可落地实施图。"),
        ("👥", "一群同行",
         "课程社群常驻，\n遇到坑互相救场。"),
    ]
    for i, (icon, title, body) in enumerate(gifts):
        x = Inches(0.7 + i * 4.3)
        add_card(s, x, Inches(2.2), Inches(4.0), Inches(2.8))
        # red ribbon top
        rib = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                                 x, Inches(2.2), Inches(4.0), Inches(0.12))
        rib.fill.solid(); rib.fill.fore_color.rgb = RED; rib.line.fill.background()
        add_text(s, x, Inches(2.45), Inches(4.0), Inches(0.9),
                 icon, size=46, align=PP_ALIGN.CENTER)
        add_text(s, x, Inches(3.4), Inches(4.0), Inches(0.5),
                 title, size=18, bold=True, align=PP_ALIGN.CENTER, color=INK)
        add_text(s, x + Inches(0.3), Inches(3.95), Inches(3.4), Inches(0.95),
                 body, size=12, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    # ROI big number
    add_text(s, Inches(0.6), Inches(5.5), Inches(2.5), Inches(1.5),
             "6h", size=110, bold=True, color=RED, align=PP_ALIGN.CENTER)
    add_text(s, Inches(3.3), Inches(5.7), Inches(9.5), Inches(0.6),
             "总投入 6 小时，换回每周省下的 5+ 小时。",
             size=22, bold=True, color=INK)
    add_text(s, Inches(3.3), Inches(6.4), Inches(9.5), Inches(0.5),
             "投资回报比，自己算。", size=14, color=INK_LIGHT)

    add_page_num(s, 10)


def slide_11_signup(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)
    add_title(s, "课程信息 · 报名方式")

    # left column - 3 info cards
    infos = [
        ("⏰ 时间", "每周三 19:00 - 20:00", "共 6 期 · 60 分钟/期 · 当晚有回放"),
        ("📍 形式", "线上腾讯会议 + 课后社群答疑", "每期含 1 个动手演练 + 1 份课后小作业"),
        ("🎯 适合", "不写代码、想用 AI 的同事",
         "运营 / 行政 / HR / PM / 客服 / 售前 / 业务分析…"),
    ]
    for i, (tag, head, body) in enumerate(infos):
        y = Inches(2.1 + i * 1.55)
        add_card(s, Inches(0.6), y, Inches(7.5), Inches(1.4))
        add_tag(s, Inches(0.85), y - Inches(0.05), tag, fill=YELLOW, size=10)
        add_text(s, Inches(0.85), y + Inches(0.35), Inches(7.0), Inches(0.5),
                 head, size=15, bold=True, color=INK)
        add_text(s, Inches(0.85), y + Inches(0.85), Inches(7.0), Inches(0.5),
                 body, size=11, color=INK_LIGHT)

    # right column - QR area
    add_text(s, Inches(8.6), Inches(2.0), Inches(4.5), Inches(0.5),
             "扫码 → 进入报名", size=18, bold=True, color=INK, align=PP_ALIGN.CENTER)
    qr = s.shapes.add_shape(MSO_SHAPE.RECTANGLE,
                            Inches(9.7), Inches(2.6), Inches(2.3), Inches(2.3))
    qr.fill.solid(); qr.fill.fore_color.rgb = CARD_BG
    qr.line.color.rgb = INK; qr.line.width = Pt(2.5)
    add_text(s, Inches(9.7), Inches(3.5), Inches(2.3), Inches(0.6),
             "QR 占位", size=14, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_text(s, Inches(8.6), Inches(5.05), Inches(4.5), Inches(0.4),
             "或在企业微信搜索", size=11, color=INK_LIGHT, align=PP_ALIGN.CENTER)
    add_text(s, Inches(8.6), Inches(5.45), Inches(4.5), Inches(0.4),
             "「Hermes Agent 培训营」", size=13, bold=True, color=INK,
             align=PP_ALIGN.CENTER)
    add_card(s, Inches(8.7), Inches(6.05), Inches(4.3), Inches(0.7),
             fill=NOTE_GREEN, line=INK, line_w=1.5, shadow_offset=None)
    add_text(s, Inches(8.7), Inches(6.15), Inches(4.3), Inches(0.55),
             "前 50 名报名送 Skill 模板大礼包 🎁",
             size=12, bold=True, color=INK, align=PP_ALIGN.CENTER)

    add_page_num(s, 11)


def slide_12_cta(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s)

    # big slogan
    add_text(s, Inches(0.6), Inches(1.2), Inches(12.0), Inches(1.2),
             "AI 生成 · 人来判断", size=58, bold=True, color=INK,
             align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.6), Inches(2.5), Inches(12.0), Inches(1.2),
             "结果可追溯 · 风险需复核", size=58, bold=True, color=INK,
             align=PP_ALIGN.CENTER)

    # underline doodle
    ul = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                            Inches(8.0), Inches(3.55), Inches(4.0), Inches(0.12))
    ul.fill.solid(); ul.fill.fore_color.rgb = RED; ul.line.fill.background()

    # subtitle
    add_text(s, Inches(0.6), Inches(4.2), Inches(12.0), Inches(0.5),
             "工具不会替代你，", size=22, color=INK_LIGHT, align=PP_ALIGN.CENTER)
    add_text(s, Inches(0.6), Inches(4.75), Inches(12.0), Inches(0.5),
             "但用工具的人，会替代不用的人。",
             size=24, bold=True, color=INK, align=PP_ALIGN.CENTER)

    # CTA button
    btn = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE,
                             Inches(4.7), Inches(5.65), Inches(3.9), Inches(0.85))
    btn.fill.solid(); btn.fill.fore_color.rgb = RED
    btn.line.color.rgb = INK; btn.line.width = Pt(2.5)
    btn.rotation = -1
    tf = btn.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    r = p.add_run(); r.text = "立即报名 · 第一期等你"
    r.font.size = Pt(20); r.font.bold = True
    r.font.color.rgb = RGBColor(255, 255, 255); r.font.name = "Microsoft YaHei"

    # footer
    add_text(s, Inches(0.6), Inches(6.85), Inches(12.0), Inches(0.4),
             "Hermes Agent 培训营 · 腾讯内部 · 2026",
             size=11, color=INK_LIGHT, align=PP_ALIGN.CENTER)

    add_page_num(s, 12)


def main():
    prs = Presentation()
    prs.slide_width = SLIDE_W
    prs.slide_height = SLIDE_H

    builders = [
        slide_01_cover,
        slide_02_pain,
        slide_03_who,
        slide_04_can,
        slide_05_cant,
        slide_06_path,
        slide_07_period_12,
        slide_08_period_34,
        slide_09_period_56,
        slide_10_outcome,
        slide_11_signup,
        slide_12_cta,
    ]
    for fn in builders:
        fn(prs)
        print(f"  built {fn.__name__}")

    prs.save(OUT)
    print(f"✅ done: {OUT}")


if __name__ == "__main__":
    main()
