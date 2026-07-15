# -*- coding: utf-8 -*-
"""
Hermes Agent 第 2 期 · Demo 4 素材生成脚本
生成 3 份【故意格式不一致】的部门项目进度表 Excel，用于现场演示"多源数据合并与清洗"。

运行：
  /Users/duobinji/.workbuddy/binaries/python/envs/default/bin/python _gen_excel.py

设计要点（演示的核心差异）：
  - 部门A：标准表，列名/顺序一套，进度=百分比数字
  - 部门B：列名换说法、顺序打乱、有合并单元格（按模块分组的表头合并）、风险列部分留空
  - 部门C：列名中英混排，进度用"进行中/已完成/延期"文字（口径不一致），部分行缺负责人
  - 三份表有【部分相同的项目编号】（可按项目编号合并），也各有独有项目
"""

import os
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

BASE = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(BASE, "demo4-excel-merge")
os.makedirs(OUT_DIR, exist_ok=True)

# ---- 通用样式 ----
HEADER_FILL = PatternFill("solid", fgColor="FCE4C6")   # 浅橙
GROUP_FILL = PatternFill("solid", fgColor="DDEBD8")    # 浅绿（分组表头）
BOLD = Font(bold=True)
CENTER = Alignment(horizontal="center", vertical="center", wrap_text=True)
LEFT = Alignment(horizontal="left", vertical="center", wrap_text=True)
THIN = Side(style="thin", color="BFBFBF")
BORDER = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def style_header_row(ws, row_idx, ncols):
    for c in range(1, ncols + 1):
        cell = ws.cell(row=row_idx, column=c)
        cell.fill = HEADER_FILL
        cell.font = BOLD
        cell.alignment = CENTER
        cell.border = BORDER


def apply_body_border(ws, first_row, last_row, ncols, align=LEFT):
    for r in range(first_row, last_row + 1):
        for c in range(1, ncols + 1):
            cell = ws.cell(row=r, column=c)
            cell.border = BORDER
            if cell.alignment is None or cell.alignment.horizontal is None:
                cell.alignment = align


def set_widths(ws, widths):
    for col, w in widths.items():
        ws.column_dimensions[col].width = w


# ==========================================================
# 部门 A —— 标准表
# 列名：项目号 / 项目 / 负责同学 / 完成度 / 风险点
# 进度用百分比（0-1 数字，显示为百分比）
# ==========================================================
def gen_dept_a():
    wb = Workbook()
    ws = wb.active
    ws.title = "部门A项目进度"

    headers = ["项目号", "项目", "负责同学", "完成度", "风险点"]
    ws.append(headers)
    style_header_row(ws, 1, len(headers))

    # 项目号：P-1001 ~ 与 B/C 部分重叠
    rows = [
        ["P-1001", "凤凰-车机语音助手 2.0", "林岚",   0.72, "唤醒率在嘈杂环境仍偏低，需补数据"],
        ["P-1002", "麒麟-OTA 灰度发布平台",  "赵承宇", 0.90, "灰度回滚脚本待压测"],
        ["P-1003", "玄武-座舱多屏互联",       "周桐",   0.45, "A客户样车交付节点前置，人力紧"],
        ["P-1004", "白泽-电池热管理算法",     "孙悦",   0.60, "夏季高温工况标定数据不足"],
        ["P-1005", "青鸾-充电桩调度中台",     "陈墨",   0.85, "无"],
        ["P-1006", "朱雀-智驾数据回灌链路",   "林岚",   0.30, "标注外包排期滞后两周"],
        ["P-1007", "腾蛇-整车网络安全基线",   "吴桐雨", 0.55, "渗透测试第三方档期未定"],
        ["P-1008", "鲲鹏-云端仿真集群扩容",   "赵承宇", 0.68, "GPU 采购审批流程卡在财务"],
        ["P-1009", "海东青-语音多方言支持",   "周桐",   0.20, "方言语料版权待法务确认"],
    ]
    for r in rows:
        ws.append(r)

    apply_body_border(ws, 2, 1 + len(rows), len(headers))
    # 完成度显示为百分比
    for r in range(2, 2 + len(rows)):
        ws.cell(row=r, column=4).number_format = "0%"
        ws.cell(row=r, column=4).alignment = CENTER
        ws.cell(row=r, column=1).alignment = CENTER

    set_widths(ws, {"A": 12, "B": 26, "C": 12, "D": 10, "E": 34})
    ws.freeze_panes = "A2"

    path = os.path.join(OUT_DIR, "dept-A-progress.xlsx")
    wb.save(path)
    return path


# ==========================================================
# 部门 B —— 列名换说法 + 顺序打乱 + 合并单元格 + 风险部分留空
# 顶部一行合并的分组表头（按模块分组），第二行才是真正的字段名
# 字段顺序：编号 / 备注风险 / 项目名称 / PM / 进度(%)   （故意打乱顺序）
# 进度用百分比（带 % 的文本感：这里用数字 + %）
# ==========================================================
def gen_dept_b():
    wb = Workbook()
    ws = wb.active
    ws.title = "部门B进度跟踪"

    # 第 1 行：分组表头（合并单元格）—— 演示重点
    # 布局：A1:B1 = "基础信息"，C1:D1 = "归属"，E1 = "进度"
    ws["A1"] = "基础信息"
    ws["C1"] = "归属"
    ws["E1"] = "进度"
    ws.merge_cells("A1:B1")   # 合并单元格 1
    ws.merge_cells("C1:D1")   # 合并单元格 2
    # E1 单独一格（也可视作一个分组），再补一个跨行合并做示范
    for coord in ["A1", "C1", "E1"]:
        ws[coord].fill = GROUP_FILL
        ws[coord].font = BOLD
        ws[coord].alignment = CENTER
        ws[coord].border = BORDER

    # 第 2 行：真正字段名（顺序打乱）
    headers = ["编号", "备注风险", "项目名称", "PM", "进度(%)"]
    ws.append([])  # 占位，让下面从第 2 行写
    for c, h in enumerate(headers, start=1):
        ws.cell(row=2, column=c, value=h)
    style_header_row(ws, 2, len(headers))

    # 数据：编号与 A/C 部分重叠（P-1002/1004/1005/1007 重叠），也有独有 P-2001/2002/2003
    # 备注风险故意留空 3 处
    rows = [
        ["P-1002", "",                              "麒麟-OTA 灰度发布平台",   "赵承宇", 90],
        ["P-1004", "夏季高温标定数据缺口，需台架补测", "白泽-电池热管理算法",     "孙悦",   62],
        ["P-1005", "",                              "青鸾-充电桩调度中台",     "陈墨",   88],
        ["P-1007", "第三方渗透测试档期仍未锁定",       "腾蛇-整车网络安全基线",   "吴桐雨", 50],
        ["P-2001", "供应商 SDK 版本兼容问题",          "天璇-HUD 抬头显示适配",   "何晓",   40],
        ["P-2002", "",                              "天枢-车规级芯片选型评估", "何晓",   75],
        ["P-2003", "B客户需求频繁变更，范围待冻结",     "摇光-售后诊断小程序",     "郑凯文", 33],
        ["P-2004", "联调环境不稳定，偶发超时",         "开阳-远程车控网关",       "郑凯文", 58],
    ]
    for r in rows:
        ws.append(r)

    first_body = 3
    last_body = first_body + len(rows) - 1
    apply_body_border(ws, first_body, last_body, len(headers))
    for r in range(first_body, last_body + 1):
        ws.cell(row=r, column=1).alignment = CENTER   # 编号
        ws.cell(row=r, column=4).alignment = CENTER   # PM
        ws.cell(row=r, column=5).alignment = CENTER   # 进度

    set_widths(ws, {"A": 12, "B": 30, "C": 26, "D": 10, "E": 10})
    ws.freeze_panes = "A3"

    path = os.path.join(OUT_DIR, "dept-B-progress.xlsx")
    wb.save(path)
    return path


# ==========================================================
# 部门 C —— 列名中英混排 + 进度用文字（口径不一致）+ 部分缺负责人
# 列名：ProjectID / 项目 / Owner / Status / Risk
# Status 用 "进行中/已完成/延期" 文字
# ==========================================================
def gen_dept_c():
    wb = Workbook()
    ws = wb.active
    ws.title = "DeptC-Progress"

    headers = ["ProjectID", "项目", "Owner", "Status", "Risk"]
    ws.append(headers)
    style_header_row(ws, 1, len(headers))

    # ProjectID 与 A/B 部分重叠（P-1001/1003/1005/1006 重叠），也有独有 P-3001/3002
    # Owner 故意缺失 2 处（留空）
    rows = [
        ["P-1001", "凤凰-车机语音助手 2.0",   "林岚",   "进行中", "噪声场景唤醒率待优化"],
        ["P-1003", "玄武-座舱多屏互联",         "周桐",   "进行中", "A客户样车节点前置"],
        ["P-1005", "青鸾-充电桩调度中台",       "陈墨",   "已完成", "已上线，观察期"],
        ["P-1006", "朱雀-智驾数据回灌链路",     "",       "延期",   "标注外包滞后"],
        ["P-3001", "天权-语音情感识别 PoC",      "苏婉清", "进行中", "样本量偏小，结论谨慎"],
        ["P-3002", "闪电-充电故障根因分析",      "",       "进行中", "日志字段口径不统一"],
        ["P-3003", "游龙-车队能耗看板",          "苏婉清", "已完成", "无"],
    ]
    for r in rows:
        ws.append(r)

    apply_body_border(ws, 2, 1 + len(rows), len(headers))
    for r in range(2, 2 + len(rows)):
        ws.cell(row=r, column=1).alignment = CENTER   # ProjectID
        ws.cell(row=r, column=3).alignment = CENTER   # Owner
        ws.cell(row=r, column=4).alignment = CENTER   # Status

    set_widths(ws, {"A": 12, "B": 26, "C": 12, "D": 10, "E": 28})
    ws.freeze_panes = "A2"

    path = os.path.join(OUT_DIR, "dept-C-progress.xlsx")
    wb.save(path)
    return path


if __name__ == "__main__":
    paths = [gen_dept_a(), gen_dept_b(), gen_dept_c()]
    print("已生成 Excel 文件：")
    for p in paths:
        size = os.path.getsize(p)
        print(f"  - {p}  ({size} bytes)")
    print("完成。")
