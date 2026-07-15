# -*- coding: utf-8 -*-
"""
生成 Demo 5 竞品白皮书 PDF（虚构友商 A / B）。
中文字体：优先 STHeiti Light.ttc（macOS 自带），失败回退 Songti.ttc。
运行：/Users/duobinji/.workbuddy/binaries/python/envs/default/bin/python _gen_pdf.py
"""
import os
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
OUT_DIR = os.path.join(HERE, "demo5-pdf-compare")
os.makedirs(OUT_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# 1) 注册中文字体（.ttc 需要 subfontIndex）
# ---------------------------------------------------------------------------
FONT_NAME = "CJK"
FONT_NAME_B = "CJK-Bold"


def register_cjk_font():
    """尝试注册中文字体，返回实际使用的字体文件路径。"""
    candidates = [
        ("/System/Library/Fonts/STHeiti Light.ttc", 0),
        ("/System/Library/Fonts/STHeiti Medium.ttc", 0),
        ("/System/Library/Fonts/Supplemental/Songti.ttc", 0),
        ("/System/Library/Fonts/Hiragino Sans GB.ttc", 0),
    ]
    used = None
    for path, idx in candidates:
        if not os.path.exists(path):
            continue
        try:
            pdfmetrics.registerFont(TTFont(FONT_NAME, path, subfontIndex=idx))
            used = (path, idx)
            break
        except Exception as e:  # noqa
            print(f"[warn] register failed {path} idx={idx}: {e}")
            continue
    if used is None:
        raise RuntimeError("未能注册任何中文字体，请检查系统字体路径。")

    # 粗体：优先 STHeiti Medium，否则复用同一字体
    bold_candidates = [
        ("/System/Library/Fonts/STHeiti Medium.ttc", 0),
        ("/System/Library/Fonts/Supplemental/Songti.ttc", 2),
        (used[0], used[1]),
    ]
    for path, idx in bold_candidates:
        if not os.path.exists(path):
            continue
        try:
            pdfmetrics.registerFont(TTFont(FONT_NAME_B, path, subfontIndex=idx))
            break
        except Exception:
            continue
    else:
        pdfmetrics.registerFont(TTFont(FONT_NAME_B, used[0], subfontIndex=used[1]))
    return used


USED_FONT = register_cjk_font()
print(f"[info] 使用中文字体: {USED_FONT}")

# ---------------------------------------------------------------------------
# 2) 样式
# ---------------------------------------------------------------------------
styles = getSampleStyleSheet()

ACCENT = colors.HexColor("#C2410C")      # 橙棕
ACCENT2 = colors.HexColor("#1D4ED8")     # 蓝
INK = colors.HexColor("#1F2933")
GREY = colors.HexColor("#6B7280")
LIGHT = colors.HexColor("#F3F4F6")


def S(name, **kw):
    base = dict(fontName=FONT_NAME, textColor=INK, leading=16, fontSize=10.5)
    base.update(kw)
    return ParagraphStyle(name, **base)


st_title = S("title", fontName=FONT_NAME_B, fontSize=22, leading=28,
             textColor=ACCENT, alignment=TA_CENTER, spaceAfter=4)
st_subtitle = S("subtitle", fontSize=11.5, leading=16, textColor=GREY,
                alignment=TA_CENTER, spaceAfter=2)
st_meta = S("meta", fontSize=8.5, leading=12, textColor=GREY, alignment=TA_CENTER)
st_h1 = S("h1", fontName=FONT_NAME_B, fontSize=14, leading=20, textColor=ACCENT2,
          spaceBefore=12, spaceAfter=4)
st_h2 = S("h2", fontName=FONT_NAME_B, fontSize=11.5, leading=17, textColor=INK,
          spaceBefore=8, spaceAfter=2)
st_body = S("body", fontSize=10.5, leading=17, alignment=TA_JUSTIFY, spaceAfter=4)
st_bullet = S("bullet", fontSize=10.5, leading=16, leftIndent=12, spaceAfter=1)
st_cell = S("cell", fontSize=9.5, leading=13)
st_cell_h = S("cellh", fontName=FONT_NAME_B, fontSize=9.5, leading=13,
              textColor=colors.white)
st_note = S("note", fontSize=8.5, leading=12, textColor=GREY)


def make_table(data, col_widths, header=True):
    t = Table(data, colWidths=col_widths, hAlign="LEFT")
    ts = [
        ("FONTNAME", (0, 0), (-1, -1), FONT_NAME),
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
        ts += [
            ("BACKGROUND", (0, 0), (-1, 0), ACCENT2),
            ("FONTNAME", (0, 0), (-1, 0), FONT_NAME_B),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ]
    t.setStyle(TableStyle(ts))
    return t


def hr():
    return HRFlowable(width="100%", thickness=1, color=ACCENT, spaceBefore=6,
                      spaceAfter=6, lineCap="round")


def para(text, style=st_body):
    return Paragraph(text, style)


def bullets(items):
    return [Paragraph(f"•&nbsp;&nbsp;{x}", st_bullet) for x in items]


def footer(canvas, doc, brand):
    canvas.saveState()
    canvas.setFont(FONT_NAME, 8)
    canvas.setFillColor(GREY)
    canvas.drawString(20 * mm, 12 * mm, brand)
    canvas.drawRightString(A4[0] - 20 * mm, 12 * mm, f"第 {doc.page} 页")
    canvas.setStrokeColor(colors.HexColor("#E5E7EB"))
    canvas.line(20 * mm, 15 * mm, A4[0] - 20 * mm, 15 * mm)
    canvas.restoreState()


def build(path, brand, flow):
    doc = SimpleDocTemplate(
        path, pagesize=A4,
        leftMargin=20 * mm, rightMargin=20 * mm,
        topMargin=18 * mm, bottomMargin=20 * mm,
        title=brand, author=brand,
    )
    doc.build(
        flow,
        onFirstPage=lambda c, d: footer(c, d, brand),
        onLaterPages=lambda c, d: footer(c, d, brand),
    )
    print(f"[ok] 生成 {path}  ({os.path.getsize(path)} bytes)")


# ===========================================================================
# 竞品 A —— 「云翼智答」企业级智能客服平台（口径：标准/规范化）
# ===========================================================================
def whitepaper_A():
    f = []
    f.append(para("云翼智答 · 企业级智能客服平台", st_title))
    f.append(para("CloudWing SmartDesk · 产品白皮书 V4.2", st_subtitle))
    f.append(para("云翼网络科技（深圳）有限公司　|　发布日期：2026 年 5 月", st_meta))
    f.append(hr())

    f.append(para("一、产品概述", st_h1))
    f.append(para(
        "云翼智答是面向大中型企业的一站式智能客服平台，融合大语言模型对话引擎、"
        "工单流转、知识库检索与全渠道接入能力。平台已服务金融、零售、政务等行业的 "
        "1200+ 家企业客户，单日峰值处理会话量超过 3800 万次，意图识别准确率在标准"
        "测试集上达到 92.6%。", st_body))

    f.append(para("二、核心性能指标", st_h1))
    f.append(para(
        "以下指标基于官方标准压测环境（8 核 16G × 4 节点集群）测得，供选型参考：",
        st_body))
    perf = [
        ["指标项", "规格 / 数值", "说明"],
        ["单会话平均响应时延", "480 毫秒", "P95 时延 ≤ 900 毫秒"],
        ["单集群并发会话数", "12,000 路", "可横向扩展至 5 万路"],
        ["意图识别准确率", "92.6%", "金融行业标准测试集"],
        ["知识库容量上限", "50 万条", "单知识库"],
        ["系统可用性 SLA", "99.95%", "年度承诺，按月结算"],
        ["支持渠道数", "11 个", "含网页/App/微信/企微/电话等"],
    ]
    f.append(make_table(perf, [40 * mm, 45 * mm, 65 * mm]))

    f.append(para("三、价格与授权方式", st_h1))
    f.append(para(
        "云翼智答采用<b>按坐席年费</b>订阅模式，标准商用版定价如下（不含税，人民币）：",
        st_body))
    price = [
        ["版本", "年费 / 坐席", "起订坐席", "包含服务"],
        ["标准版", "¥ 6,800 / 年", "10 席", "工单+知识库+3 渠道"],
        ["专业版", "¥ 9,600 / 年", "20 席", "全渠道+大模型对话"],
        ["旗舰版", "¥ 14,800 / 年", "50 席", "专业版+私有化选项"],
    ]
    f.append(make_table(price, [28 * mm, 34 * mm, 26 * mm, 62 * mm]))
    f.append(Spacer(1, 4))
    f.append(para(
        "注：私有化部署为一次性授权费 ¥ 88 万起，另收年度维保费（授权费的 18%）。"
        "首年赠送 200 小时专业服务包。", st_note))

    f.append(para("四、适用场景", st_h1))
    for b in bullets([
        "<b>金融行业</b>：银行/保险的 7×24 智能问答、账户查询、风控话术合规检查。",
        "<b>零售电商</b>：大促期间弹性扩容，支撑瞬时高并发咨询与售后工单。",
        "<b>政务热线</b>：12345 类政务热线的知识库统一管理与话务分流。",
        "<b>企业内部 IT 服务台</b>：员工 IT 报障、HR 政策问答自助化。",
    ]):
        f.append(b)

    f.append(para("五、服务与支持", st_h1))
    svc = [
        ["支持项", "内容"],
        ["技术支持时间", "7×24 小时（旗舰版）/ 5×8 小时（标准/专业版）"],
        ["响应时效", "P1 故障 30 分钟响应，4 小时内给出解决方案"],
        ["实施交付", "标准版 5 个工作日上线，私有化 4-6 周"],
        ["培训", "免费线上培训 8 课时，现场培训按 ¥ 5,000/天"],
        ["数据合规", "通过等保三级、ISO 27001，支持数据本地化存储"],
    ]
    f.append(make_table(svc, [32 * mm, 118 * mm]))
    f.append(Spacer(1, 6))
    f.append(para(
        "本白皮书数据来源于云翼智答官方标准测试环境，实际表现因业务场景与网络环境"
        "而异。文中价格为 2026 年 5 月标准报价，最终以商务合同为准。", st_note))

    build(os.path.join(OUT_DIR, "competitor-A-whitepaper.pdf"),
          "云翼智答 · CloudWing SmartDesk", f)


# ===========================================================================
# 竞品 B —— 「智汇通」智能客服系统（口径：故意与 A 不一致）
#   - 时延用「秒」而非毫秒；并发用「万」；报价按「月」；含美元双币；SLA 表述不同
# ===========================================================================
def whitepaper_B():
    f = []
    f.append(para("智汇通智能客服系统", st_title))
    f.append(para("ZhiHuiTong AI Service Suite · 技术白皮书（2026 春季版）",
                  st_subtitle))
    f.append(para("智汇通信息技术（北京）股份有限公司", st_meta))
    f.append(hr())

    f.append(para("产品简介", st_h1))
    f.append(para(
        "智汇通是新一代对话式 AI 客服系统，主打「开箱即用、按量弹性」。截至 2026 年"
        "第一季度，累计签约客户约 800 家，覆盖互联网、制造、教育等多个赛道。系统采用"
        "多模型路由架构，可在通用大模型与行业小模型之间动态调度。", st_body))

    f.append(para("性能表现（实测参考）", st_h1))
    f.append(para(
        "下列数据取自智汇通生产环境抽样统计，口径与传统压测略有差异，仅供横向参考：",
        st_body))
    perf = [
        ["能力维度", "表现"],
        ["平均首字响应", "约 0.6 秒（高峰期约 1.2 秒）"],
        ["并发承载", "单实例约 1 万并发，多实例线性扩展"],
        ["机器人解决率", "行业均值约 85%，头部客户可达九成以上"],
        ["知识条目", "不限条数，按存储空间计费"],
        ["服务连续性", "月度在线率 99.9% 以上"],
        ["接入渠道", "支持主流全渠道（网站、小程序、公众号、热线等）"],
    ]
    f.append(make_table(perf, [45 * mm, 105 * mm]))

    f.append(para("定价方案", st_h1))
    f.append(para(
        "智汇通推荐<b>按月订阅 + 按量计费</b>组合。海外客户可选美元结算，"
        "汇率参考 1 USD ≈ 7.2 RMB：", st_body))
    price = [
        ["套餐", "月费", "折合美元", "坐席/用量"],
        ["入门", "¥ 720 / 月起", "≈ $100 / mo", "5 个坐席"],
        ["成长", "¥ 2,160 / 月", "≈ $300 / mo", "不限坐席，按会话量"],
        ["企业", "面议（¥ 30 万+/年）", "—", "含私有部署选项"],
    ]
    f.append(make_table(price, [26 * mm, 40 * mm, 34 * mm, 50 * mm]))
    f.append(Spacer(1, 4))
    f.append(para(
        "* 按量计费部分：超出套餐的对话按 ¥ 0.08 / 次结算；短信、语音通道费用另计。"
        "私有化交付为项目制报价，一般 4 周左右完成。", st_note))

    f.append(para("典型应用", st_h1))
    for b in bullets([
        "互联网 SaaS 产品的用户答疑与转化引导。",
        "制造业售后报修工单的智能派发。",
        "教育机构招生咨询与课程答疑机器人。",
        "跨境电商多语言客服（内置中英日等语言包）。",
    ]):
        f.append(b)

    f.append(para("服务保障", st_h1))
    for b in bullets([
        "支持时间：工作日 9:00–21:00 在线支持；VIP 客户提供 7×24 值班。",
        "故障处理：紧急问题 1 小时内介入，普通问题当日答复。",
        "上线周期：标准 SaaS 版最快当天开通，定制项目约一个月。",
        "培训服务：提供在线文档 + 视频教程，付费可申请专属实施顾问。",
        "合规资质：已获 ISO 27001 认证，数据加密传输与存储。",
    ]):
        f.append(b)
    f.append(Spacer(1, 6))
    f.append(para(
        "本文所列性能为抽样实测，非标准压测口径；价格为 2026 年春季市场指导价，"
        "最终以订单为准。", st_note))

    build(os.path.join(OUT_DIR, "competitor-B-whitepaper.pdf"),
          "智汇通 · ZhiHuiTong AI Service Suite", f)


if __name__ == "__main__":
    whitepaper_A()
    whitepaper_B()
    print("[done] 全部 PDF 生成完毕。")
