# -*- coding: utf-8 -*-
"""
生成「第 1 期」培训素材附件：
  1) Demo 2：经销商对账平台 PRD（sample-prd.pdf，8-12 页）
  2) 案例 3：架构师 5 份技术架构简介 PDF（product-A..E.pdf，各 1-2 页）

中文字体：STHeiti Light.ttc（subfontIndex=0），失败回退系统字体。
运行：/Users/duobinji/.workbuddy/binaries/python/envs/default/bin/python _gen_pdf.py
"""
import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable,
    PageBreak,
)
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
DEMO2_DIR = os.path.join(HERE, "demo2-prd-summary")
CASE3_DIR = os.path.join(HERE, "case3-architect")
os.makedirs(DEMO2_DIR, exist_ok=True)
os.makedirs(CASE3_DIR, exist_ok=True)

# ---------------------------------------------------------------------------
# 1) 注册中文字体（.ttc 需要 subfontIndex）
# ---------------------------------------------------------------------------
FONT_NAME = "CJK"
FONT_NAME_B = "CJK-Bold"


def register_cjk_font():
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

ACCENT = colors.HexColor("#C2410C")
ACCENT2 = colors.HexColor("#1D4ED8")
INK = colors.HexColor("#1F2933")
GREY = colors.HexColor("#6B7280")
LIGHT = colors.HexColor("#F3F4F6")
GREEN = colors.HexColor("#15803D")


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
# Demo 2 —— 经销商对账平台 PRD（虚构，代号「对账通」）
# ===========================================================================
def prd_demo2():
    f = []
    brand = "对账通 · 经销商对账平台 PRD V1.0"
    f.append(para("经销商对账平台 · 产品需求文档", st_title))
    f.append(para("「对账通」DealerRecon Platform · PRD V1.0", st_subtitle))
    f.append(para("渠道数字化产品组　|　版本 v1.0　|　发布日期：2026 年 6 月　|　密级：内部", st_meta))
    f.append(hr())

    f.append(para("一、文档说明与修订记录", st_h1))
    rev = [
        ["版本", "日期", "修订人", "说明"],
        ["v0.9", "2026-05-12", "林岚", "初稿，面向财务与渠道部门调研"],
        ["v1.0", "2026-06-03", "林岚", "评审通过，纳入本期建设排期"],
    ]
    f.append(make_table(rev, [24 * mm, 30 * mm, 24 * mm, 72 * mm]))
    f.append(Spacer(1, 4))
    f.append(para("本文档描述面向全国经销商的自动化对账平台（内部代号「对账通」）的需求范围、"
                  "关键功能、非功能要求、主要风险与验收标准，供研发、测试与实施团队对齐使用。"
                  "全文约 10 节，配套术语表与附录样例数据。", st_body))
    f.append(para("阅读对象：产品（需求边界）、研发（功能与技术依赖）、测试（验收标准）、"
                  "实施（里程碑与权限）、财务与合规（风险与审计）。", st_note))

    f.append(PageBreak())

    # 二、背景
    f.append(para("二、背景", st_h1))
    f.append(para(
        "公司当前拥有 <b>1,280 家</b>签约经销商，覆盖 31 个省级行政区，年度渠道回款规模"
        "约 <b>86 亿元</b>。每月经销商回款、进货与销售数据需与银行流水三方核对，"
        "全渠道月均对账单据约 <b>48 万笔</b>，旺季（双 11、年货节）峰值可达 110 万笔。"
        "现状由财务共享中心 6 名员工使用 Excel 手工核对，平均耗时 <b>5 个工作日/月</b>，"
        "人工差错率约 <b>0.8%</b>，旺季积压严重，最长滞后 9 天，影响经销商返利及时性。", st_body))
    f.append(para("业务链路示意：", st_h2))
    f.append(para("经销商打款 → 银行流水 → 比对 ERP 进货单 → 比对 CRM 销售单 → "
                  "人工标记差异 → 区域财务处理 → 财务结算返利。", st_body))
    f.append(para("现状三大痛点：", st_h2))
    for b in bullets([
        "<b>数据口径不一</b>：银行直连流水、ERP 进货单、CRM 销售单三套系统字段定义不同，"
        "人工映射易错，单笔差异平均定位耗时 25 分钟；",
        "<b>追溯困难</b>：一笔差异需跨 3 个系统逐项排查，缺乏统一工单，进度不可视；",
        "<b>合规风险</b>：财务数据分散在个人电脑，存在外泄与审计不达标隐患，"
        "难以满足等保三级对操作留痕的要求。",
    ]):
        f.append(b)

    # 三、核心需求
    f.append(para("三、核心需求", st_h1))
    f.append(para("本期建设须满足以下核心诉求：", st_body))
    for b in bullets([
        "自动完成「银行流水—进货单—销售单」<b>三方对账</b>，T+1（次日）出具差异报告；",
        "全量对账整体差错率由 0.8% 降至 <b>0.1% 以下</b>；",
        "支持 <b>1,280 家经销商</b>并发接入，峰值处理 <b>2,000 QPS</b>；",
        "差异自动派单至对应区域财务，处理进度可视、可审计；",
        "对账结果驱动返利计算，月度结算周期由 7 天压缩至 3 天。",
    ]):
        f.append(b)
    f.append(para("范围边界：本期不含经销商信用评级、不含与税务系统直连；"
                  "历史 24 个月数据纳入清洗但不强制全量回算。", st_note))

    f.append(PageBreak())

    # 四、关键功能清单
    f.append(para("四、关键功能清单（共 6 项）", st_h1))
    f.append(para("本期交付 6 项一级功能，其中功能 3 为本案例演示追问重点。", st_body))

    f.append(para("功能 1 · 多源数据接入", st_h2))
    f.append(para(
        "对接 3 类数据源：① 银行直连（银企互联 API，覆盖 8 家合作银行）；"
        "② ERP 进货单（每日凌晨 2:00 批量抽取）；③ CRM 销售单（近实时增量同步，分钟级）。"
        "目标日处理 <b>50 万条</b>记录，接入失败自动重试 3 次并告警，失败超阈值升级运维。", st_body))

    f.append(para("功能 2 · 自动三方对账引擎", st_h2))
    f.append(para(
        "按「经销商编码 + 单据日期 + 金额」三键匹配，支持单边/双边/三方差异识别。"
        "规则可配置，匹配率目标 <b>99%</b>，未匹配项进入差异池。单次全量对账"
        "目标耗时 <b>≤ 4 小时</b>。支持按区域分批并行计算。", st_body))

    f.append(para("功能 3 · 差异智能定位与工单派发", st_h2))
    f.append(para(
        "对差异池自动归因（金额不符 / 单据缺失 / 时间错位），生成差异化工单并推送至"
        "对应区域财务。本功能为演示追问重点，其<b>技术依赖</b>如下：", st_body))
    dep = [
        ["依赖项", "说明", "版本/规格"],
        ["企业微信 API v3", "工单推送与消息触达（需申请「应用消息」权限）", "v3.1"],
        ["内部数据总线 Kafka", "差异事件流式分发，保证至少一次投递", "Kafka 3.6"],
        ["规则引擎 Drools", "差异归因规则编排与热更新", "Drools 7.5"],
        ["Redis 集群", "工单状态缓存与会话去重", "Redis 7.2（3 主 3 从）"],
    ]
    f.append(make_table(dep, [42 * mm, 78 * mm, 30 * mm]))
    f.append(Spacer(1, 2))
    f.append(para("说明：上述 4 个依赖须在 UAT 前完成联调；其中企业微信 API 权限申请"
                  "周期约 5 个工作日，为项目关键路径，须最早启动。", st_note))

    f.append(para("功能 4 · 对账看板与报表", st_h2))
    f.append(para(
        "提供 12 个核心指标看板（对账完成率、差异金额分布、区域排名、超时工单数等），"
        "支持按日/月导出 PDF 与 Excel，权限按区域隔离，区域主管仅见本区数据。", st_body))

    f.append(PageBreak())

    f.append(para("功能 5 · 异常账期预警", st_h2))
    f.append(para(
        "对超过 <b>3 个工作日</b>未结清的差异自动升级预警，推送至大区财务负责人；"
        "对账截止日前 3 天发送提醒，降低逾期与返利错算风险。预警阈值可在后台配置。", st_body))

    f.append(para("功能 6 · 权限与审计", st_h2))
    f.append(para(
        "基于 RBAC 的细粒度权限（财务/区域主管/只读），所有对账与派单操作"
        "<b>全量留痕</b>，日志保留 3 年，满足内部审计与等保三级要求；"
        "敏感字段（银行账号、金额）加密存储，展示时脱敏。", st_body))

    # 八、非功能性需求
    f.append(para("八、非功能性需求", st_h1))
    nfr = [
        ["维度", "要求"],
        ["性能", "全量对账 ≤ 4 小时；单笔查询响应 ≤ 2 秒（P95）"],
        ["可用性", "系统 SLA ≥ 99.9%，对账日 7×24 运行"],
        ["安全", "传输 TLS 1.3，存储 AES-256；通过等保三级"],
        ["可扩展", "经销商规模翻番时，仅需横向扩容计算节点"],
        ["兼容性", "支持 Chrome/Edge 最新两版；移动端适配企微内置浏览"],
    ]
    f.append(make_table(nfr, [34 * mm, 116 * mm]))

    # 九、接口规范（示例）
    f.append(para("九、关键接口规范（示例）", st_h1))
    f.append(para("工单推送接口（依赖企业微信 API v3）：", st_h2))
    f.append(para("POST /cgi-bin/message/send　入参：touser、msgtype=text、"
                  "content（差异摘要）；出参：errcode、msgid。详见企业微信开放文档 v3.1。", st_body))
    f.append(para("差异事件（依赖 Kafka）：Topic = recon.diff.v1，"
                  "消息体含 dealer_id、diff_type、amount、occur_time。", st_body))

    f.append(PageBreak())

    # 四-B、业务流程详述（新增，充实篇幅）
    f.append(para("四-B、对账业务流程详述", st_h1))
    f.append(para("以单家经销商月度对账为例，端到端流程如下：", st_body))
    flow = [
        ["步骤", "动作", "负责方", "时效"],
        ["1", "银行流水/进货单/销售单接入", "数据接入模块", "T 日 02:00 起"],
        ["2", "脏数据清洗与字段标准化", "清洗规则", "≈ 20 分钟"],
        ["3", "三方键值匹配", "对账引擎", "≈ 90 分钟"],
        ["4", "差异归因与分级", "Drools 规则", "≈ 30 分钟"],
        ["5", "生成工单并推送企微", "工单模块", "实时"],
        ["6", "区域财务处理/复核", "财务人员", "≤ 3 工作日"],
        ["7", "对账结果入账与返利", "财务系统", "T+1 月结"],
    ]
    f.append(make_table(flow, [16 * mm, 56 * mm, 36 * mm, 42 * mm]))
    f.append(Spacer(1, 4))
    f.append(para("角色与职责：", st_h2))
    for b in bullets([
        "<b>渠道财务</b>：配置对账规则、复核高危差异；",
        "<b>区域财务</b>：处理本区工单、确认差异原因；",
        "<b>系统管理员</b>：数据源接入、权限与监控；",
        "<b>合规审计</b>：定期抽查留痕日志。",
    ]):
        f.append(b)

    # 四-C、数据字典（新增）
    f.append(para("四-C、核心数据字典（节选）", st_h1))
    dd = [
        ["字段", "类型", "说明"],
        ["dealer_id", "string", "经销商编码，全局唯一"],
        ["bank_serial", "string", "银行流水号"],
        ["po_no", "string", "ERP 进货单号"],
        ["sale_order", "string", "CRM 销售单号"],
        ["amount", "decimal", "金额，单位元，两位小数"],
        ["recon_status", "enum", "已平/差异/待处理"],
        ["diff_type", "enum", "金额不符/单据缺失/时间错位"],
        ["create_time", "datetime", "对账记录生成时间"],
        ["handled_by", "string", "处理人（企微工号）"],
    ]
    f.append(make_table(dd, [42 * mm, 28 * mm, 80 * mm]))

    f.append(PageBreak())

    # 试点与推广（新增）
    f.append(para("四-D、试点与推广计划", st_h1))
    f.append(para("采用「先试点、后全量」策略，控制上线风险：", st_body))
    for b in bullets([
        "<b>试点（3 家）</b>：选取华东 3 家差异率高、配合度好的经销商，验证准确率与工单闭环；",
        "<b>扩区（120 家）</b>：按大区逐批接入，每批观察 1 周关键指标；",
        "<b>全量（1,280 家）</b>：2026-07 第 4 周完成，配套操作手册与培训；",
        "<b>回退方案</b>：任一区域指标不达标，可单独切回原 Excel 流程，不影响全局。",
    ]):
        f.append(b)
    f.append(para("培训：区域财务线上培训 2 课时 + 操作手册 PDF 下发；"
                  "运维：每日对账健康看板，异常自动告警至值班群。", st_note))

    f.append(PageBreak())

    # 五、主要风险
    f.append(para("五、主要风险", st_h1))
    risk = [
        ["风险", "影响", "等级", "应对"],
        ["银行直连接口不稳定", "对账延迟", "高", "SLA 99.5% 约束 + 失败重试与人工兜底"],
        ["历史数据脏数据率约 8%", "误报增多", "中", "清洗规则 + 黑白名单 + 差异人工复核"],
        ["财务数据合规", "审计风险", "高", "数据不出内网，传输加密，操作全留痕"],
        ["企业微信权限申请周期", "排期风险", "中", "提前 5 个工作日发起申请，列为关键路径"],
        ["旺季峰值超预期", "吞吐不足", "中", "弹性扩容 + 分批对账"],
    ]
    f.append(make_table(risk, [40 * mm, 30 * mm, 18 * mm, 62 * mm]))

    # 六、验收标准
    f.append(para("六、验收标准", st_h1))
    acc = [
        ["指标", "目标值", "度量方式"],
        ["对账准确率", "≥ 99.5%", "抽样 1 万笔核对"],
        ["整体差错率", "≤ 0.1%", "月度统计"],
        ["全量对账耗时", "≤ 4 小时", "生产压测"],
        ["峰值并发", "2,000 QPS", "负载测试"],
        ["工单触达率", "≥ 99%", "企业微信回执统计"],
        ["单笔查询响应", "≤ 2 秒（P95）", "性能测试"],
    ]
    f.append(make_table(acc, [40 * mm, 40 * mm, 70 * mm]))

    # 七、里程碑
    f.append(para("七、实施里程碑", st_h1))
    mile = [
        ["阶段", "时间窗", "交付物"],
        ["需求锁定", "2026-06 第 1 周", "本 PRD 评审通过"],
        ["联调（依赖项）", "2026-06 第 2-3 周", "Kafka/Drools/企微 API 联调"],
        ["UAT", "2026-07 第 1-2 周", "3 家试点经销商验证"],
        ["全量上线", "2026-07 第 4 周", "1,280 家经销商接入"],
    ]
    f.append(make_table(mile, [38 * mm, 38 * mm, 74 * mm]))

    f.append(PageBreak())

    # 十、术语表与附录
    f.append(para("十、术语表与附录", st_h1))
    f.append(para("术语：", st_h2))
    for b in bullets([
        "T+1：交易日后 1 个工作日出具结果；",
        "QPS：每秒查询/处理次数，衡量并发能力；",
        "RBAC：基于角色的访问控制；",
        "Drools：开源业务规则引擎，用于差异归因；",
        "Kafka：分布式消息总线，用于事件流式分发；",
        "等保三级：信息系统安全等级保护第三级。",
    ]):
        f.append(b)
    f.append(para("附录样例（单笔差异记录）：", st_h2))
    sample = [
        ["字段", "示例值"],
        ["dealer_id", "DL-0321（华东·杭州）"],
        ["diff_type", "金额不符"],
        ["amount", "¥ 12,800.00"],
        ["occur_time", "2026-06-02 03:14"],
    ]
    f.append(make_table(sample, [50 * mm, 100 * mm]))
    f.append(Spacer(1, 6))
    f.append(para("本 PRD 为培训用虚构样例，公司、产品、数据均作脱敏与化名处理。", st_note))

    build(os.path.join(DEMO2_DIR, "sample-prd.pdf"), brand, f)


# ===========================================================================
# 案例 3 —— 5 份技术架构简介 PDF（各 1-2 页，口径略有差异）
# ===========================================================================
def arch_pdf(letter, name_en, name_cn, tagline, core, arch, scene, extra=None):
    f = []
    brand = f"{name_cn} · 技术架构简介"
    f.append(para(name_cn, st_title))
    f.append(para(f"{name_en} · 技术架构简介", st_subtitle))
    f.append(para(f"产品代号 {letter}　|　面向售前技术档案　|　内部资料（脱敏）", st_meta))
    f.append(hr())

    f.append(para("一、核心能力", st_h1))
    for b in bullets(core):
        f.append(b)

    f.append(para("二、技术架构", st_h1))
    for b in bullets(arch):
        f.append(b)
    if extra:
        f.append(Spacer(1, 2))
        f.append(para(extra, st_note))

    f.append(para("三、适用场景", st_h1))
    for b in bullets(scene):
        f.append(b)
    f.append(Spacer(1, 6))
    f.append(para("本文为架构师「5 份 PDF 对比摘要」培训案例的虚构素材，数据与产品均作化名处理。",
                  st_note))
    build(os.path.join(CASE3_DIR, f"product-{letter}.pdf"), brand, f)


def case3_all():
    arch_pdf(
        "A", "MingData Integration", "启明数据集成平台",
        "多源实时同步",
        core=[
            "<b>多源实时同步</b>：支持数据库、消息队列、文件系统 200+ 种连接器；",
            "<b>CDC 变更捕获</b>：基于日志的增量捕获，不侵入业务库；",
            "<b>Schema 自动映射</b>：异构字段智能对齐，减少手工配置。",
        ],
        arch=[
            "架构：Kafka 做数据总线 + Flink 做流式 ETL；",
            "端到端同步时延 <b>&lt; 500 毫秒</b>（P95）；",
            "支持单集群日处理 20 亿条记录；",
            "部署形态：私有化 / 专有云。",
        ],
        scene=[
            "企业数据仓库实时入湖；",
            "跨系统主数据（客户/商品）统一同步；",
            "经营实时大屏的数据供给。",
        ],
        extra="口径提示：以「端到端时延（毫秒）」描述性能。",
    )

    arch_pdf(
        "B", "PanShi Stream Engine", "磐石流处理引擎",
        "高吞吐流式计算",
        core=[
            "<b>高吞吐流式计算</b>：自研流计算内核，单集群 100 万 events/s；",
            "<b>窗口聚合</b>：滑动/滚动/会话窗口开箱即用；",
            "<b>精确一次语义</b>：端到端 Exactly-Once 保障。",
        ],
        arch=[
            "架构：计算与状态分离，状态后端基于 RocksDB；",
            "峰值吞吐 <b>100 万事件/秒</b>（单集群）；",
            "状态容量支持 TB 级，Checkpoint 间隔 30 秒；",
            "部署形态：容器化（K8s）。",
        ],
        scene=[
            "实时监控与阈值告警；",
            "风控实时决策（反欺诈流水）；",
            "IoT 设备遥测流处理。",
        ],
        extra="口径提示：以「吞吐（事件/秒）」描述性能，与 A 的时延口径不同。",
    )

    arch_pdf(
        "C", "ZhiTu Knowledge Graph", "智图知识图谱平台",
        "图计算与关系推理",
        core=[
            "<b>实体抽取</b>：非结构化文本自动抽取实体与属性；",
            "<b>关系推理</b>：基于规则与图神经网络的多跳推理；",
            "<b>图查询与可视化</b>：类 Cypher 查询 + 交互式图谱探索。",
        ],
        arch=[
            "架构：图数据库 NebulaGraph + Spark ML 训练管道；",
            "支持 <b>10 亿节点 / 50 亿边</b> 规模图；",
            "多跳查询 P99 &lt; 800 毫秒；",
            "部署形态：私有化集群。",
        ],
        scene=[
            "反欺诈关联分析（资金/关系网络）；",
            "推荐系统的特征图增强；",
            "客户 360 视图融合。",
        ],
        extra="口径提示：以「图规模（节点/边）」描述能力，与前两者口径不同。",
    )

    arch_pdf(
        "D", "YunQi Service Mesh", "云栖微服务网格",
        "服务治理与流量调度",
        core=[
            "<b>服务发现与治理</b>：自动注册、熔断、限流；",
            "<b>流量调度</b>：灰度发布、金丝雀、流量镜像；",
            "<b>可观测</b>：分布式追踪 + 指标 + 日志一体化。",
        ],
        arch=[
            "架构：Istio 控制面 + Envoy 数据面Sidecar；",
            "控制面多可用区部署，转发开销 <b>P99 &lt; 5 毫秒</b>；",
            "单网格纳管 5,000+ 服务；",
            "部署形态：混合云。",
        ],
        scene=[
            "企业中台多团队协同治理；",
            "多版本灰度与快速回滚；",
            "混合云/多集群统一流量。",
        ],
        extra="口径提示：以「转发开销（P99 毫秒）」描述性能。",
    )

    arch_pdf(
        "E", "XingHe AI Inference", "星河 AI 推理平台",
        "模型服务与弹性推理",
        core=[
            "<b>模型一键部署</b>：训练产物直接发布为在线服务；",
            "<b>弹性扩缩</b>：按流量自动扩缩容，GPU 池化；",
            "<b>多模型路由与 A/B</b>：流量按比例分发、在线对比。",
        ],
        arch=[
            "架构：NVIDIA Triton + Kubernetes，GPU 虚拟化；",
            "单卡吞吐 <b>5,000 req/s</b>（ResNet50 等价负载）；",
            "冷启动 &lt; 8 秒，支持百模型同池；",
            "部署形态：私有化 / 公有云。",
        ],
        scene=[
            "智能客服大模型在线推理；",
            "内容安全审核（图文）；",
            "OCR / 文档智能理解。",
        ],
        extra="口径提示：以「单卡吞吐（req/s）」描述性能，且强调 GPU 维度。",
    )


if __name__ == "__main__":
    prd_demo2()
    case3_all()
    print("[done] 全部 PDF 生成完毕。")
