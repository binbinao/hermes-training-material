# -*- coding: utf-8 -*-
"""
Demo4 · 三部门项目进度表合并
按「项目编号」合并 A/B/C 三表 -> 统一 6 列：
  编号 / 项目名 / 负责人 / 进度 / 风险 / 进度口径
规则：
  1) 自动列名映射（负责同学=PM=Owner 等）
  2) B 表第1行是合并分组表头，真正表头在第2行 -> 自动识别
  3) 同编号多表出现 -> 并集/互补；冲突同格标注两来源值
  4) 进度口径：A/B=百分比、C=文字，保留原值 + 进度口径列，不硬换算
  5) 缺失字段一律填「缺失」，不猜测
  6) 另列「负责人=缺失」「风险=缺失」行
"""
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side

SRC = "/Users/duobinji/Documents/GitHub/hermes-training-material/docs/session-02-inputs/demo4-excel-merge"
FILES = {
    "A": f"{SRC}/dept-A-progress.xlsx",
    "B": f"{SRC}/dept-B-progress.xlsx",
    "C": f"{SRC}/dept-C-progress.xlsx",
}

# ---------- 列名 -> 标准字段 映射（关键词匹配，大小写不敏感） ----------
def resolve_field(header):
    h = (header or "").strip().lower()
    if not h:
        return None
    # 顺序很重要：先窄后宽
    if "项目号" in h or "编号" in h or h == "projectid" or h == "id":
        return "id"
    if "负责" in h or h == "pm" or h == "owner":
        return "owner"
    if "完成" in h or "进度" in h or "status" in h or "%" in h:
        return "progress"
    if "风险" in h or "risk" in h:
        return "risk"
    if "项目" in h:
        return "name"
    return None

# 进度原始值 -> 展示字符串
def fmt_progress(src, val):
    if val is None or (isinstance(val, str) and val.strip() == ""):
        return None
    if src == "A":  # 小数百分比 0.72 -> 72%
        return f"{round(float(val) * 100)}%"
    if src == "B":  # 整数百分比 90 -> 90%
        return f"{int(val)}%"
    if src == "C":  # 文字
        return str(val).strip()
    return str(val)

# ---------- 读单文件，返回 {id: {field: value, ...}, ...} ----------
def read_sheet(path, src_key):
    wb = openpyxl.load_workbook(path, data_only=True)
    ws = wb.active
    # 表头行识别：若第1行含合并单元格（分组表头）-> 真正表头在第2行
    has_group_header = any(
        mc.min_row == 1 for mc in ws.merged_cells.ranges
    )
    header_row = 2 if has_group_header else 1
    # 读表头
    field_by_col = {}
    for c in range(1, ws.max_column + 1):
        raw = ws.cell(row=header_row, column=c).value
        fld = resolve_field(raw)
        if fld:
            field_by_col[c] = fld
    # 读数据
    records = {}
    for r in range(header_row + 1, ws.max_row + 1):
        pid = ws.cell(row=r, column=1).value  # 第1列通常是编号（兜底）
        # 用映射出的 id 列定位编号
        pid_val = None
        for c, fld in field_by_col.items():
            if fld == "id":
                pid_val = ws.cell(row=r, column=c).value
                break
        if pid_val is None or str(pid_val).strip() == "":
            continue
        pid_val = str(pid_val).strip()
        rec = {}
        for c, fld in field_by_col.items():
            v = ws.cell(row=r, column=c).value
            if v is None:
                v = None
            elif isinstance(v, str):
                v = v.strip()
                if v == "":
                    v = None
            rec[fld] = v
        records[pid_val] = rec
    wb.close()
    return records, header_row

# ---------- 主流程 ----------
all_records = {}
header_rows = {}
for k, p in FILES.items():
    recs, hr = read_sheet(p, k)
    all_records[k] = recs
    header_rows[k] = hr

# 所有编号
all_ids = []
seen = set()
for k in ["A", "B", "C"]:
    for pid in all_records[k]:
        if pid not in seen:
            seen.add(pid)
            all_ids.append(pid)
# 排序：P-1xxx 在前，P-2xxx，P-3xxx
all_ids.sort(key=lambda x: (x.split("-")[0], int(x.split("-")[1])))

MISSING = "缺失"

def collect(field):
    """收集某编号在某字段上、各来源的非空值 -> dict{src: value}"""
    out = {}
    for src in ["A", "B", "C"]:
        rec = all_records[src].get(pid)
        if not rec:
            continue
        v = rec.get(field)
        if v is None or (isinstance(v, str) and v == ""):
            continue
        out[src] = v
    return out

rows = []
for pid in all_ids:
    present_srcs = [s for s in ["A", "B", "C"] if pid in all_records[s]]
    # 项目名
    name_map = collect("name")
    names = list(dict.fromkeys([str(v) for v in name_map.values()]))  # 去重保序
    name_val = " ／ ".join(names) if names else MISSING
    # 负责人
    owner_map = collect("owner")
    owners = list(dict.fromkeys([str(v) for v in owner_map.values()]))
    owner_val = " ／ ".join(owners) if owners else MISSING
    # 风险（'无' 视为有效值，保留）
    risk_map = collect("risk")
    risks = list(dict.fromkeys([str(v) for v in risk_map.values()]))
    risk_val = " ／ ".join(risks) if risks else MISSING
    # 进度
    prog_map = {s: fmt_progress(s, all_records[s][pid].get("progress"))
                for s in present_srcs
                if all_records[s][pid].get("progress") is not None}
    prog_vals = list(dict.fromkeys([prog_map[s] for s in ["A", "B", "C"] if s in prog_map]))
    prog_val = " ／ ".join(prog_vals) if prog_vals else MISSING
    # 进度口径
    cal_parts = []
    if "A" in prog_map: cal_parts.append("A=百分比")
    if "B" in prog_map: cal_parts.append("B=百分比")
    if "C" in prog_map: cal_parts.append("C=文字")
    cal = " / ".join(cal_parts)
    # 进度冲突标注：A 与 B 数值不同
    conflict_note = ""
    if "A" in prog_map and "B" in prog_map and prog_map["A"] != prog_map["B"]:
        conflict_note = f"（注：A={prog_map['A']}、B={prog_map['B']} 数值不一致，需回原表核对）"
    if conflict_note:
        cal = cal + conflict_note
    rows.append({
        "id": pid,
        "name": name_val,
        "owner": owner_val,
        "progress": prog_val,
        "risk": risk_val,
        "caliber": cal,
        "srcs": "".join(present_srcs),
    })

# ---------- 缺失清单 ----------
owner_missing = [r for r in rows if r["owner"] == MISSING]
risk_missing = [r for r in rows if r["risk"] == MISSING]

# 补充：来源级缺口 + 需核对（即便已被他表补全，仍提示用户）
def src_gap(pid, field):
    """返回有哪些来源缺该字段（其本身有此编号但字段为空）"""
    gaps = []
    for s in ["A", "B", "C"]:
        if pid in all_records[s]:
            v = all_records[s][pid].get(field)
            if v is None or (isinstance(v, str) and v.strip() == ""):
                gaps.append(s)
    return gaps

need_fill = []
for r in rows:
    pid = r["id"]
    og = src_gap(pid, "owner")
    rg = src_gap(pid, "risk")
    if og:
        need_fill.append((pid, "负责人", "仅" + r["srcs"] + "有值" if r["owner"] != MISSING else "全空",
                           f"来源 {og} 缺负责人"))
    if rg:
        need_fill.append((pid, "风险", "仅" + r["srcs"] + "有值" if r["risk"] != MISSING else "全空",
                           f"来源 {rg} 缺风险"))

# ---------- 写 Excel ----------
out_path = f"{SRC}/merged-master.xlsx"
wb = openpyxl.Workbook()

HEAD_FILL = PatternFill("solid", fgColor="1F4E78")
HEAD_FONT = Font(bold=True, color="FFFFFF")
MISS_FILL = PatternFill("solid", fgColor="FCE4D6")
WARN_FILL = PatternFill("solid", fgColor="FFF2CC")
thin = Side(style="thin", color="BFBFBF")
BORDER = Border(left=thin, right=thin, top=thin, bottom=thin)
WRAP = Alignment(wrap_text=True, vertical="top")

def style_header(ws, ncol):
    for c in range(1, ncol + 1):
        cell = ws.cell(row=1, column=c)
        cell.fill = HEAD_FILL
        cell.font = HEAD_FONT
        cell.alignment = Alignment(horizontal="center", vertical="center")
        cell.border = BORDER

# Sheet 1: 合并总表
ws1 = wb.active
ws1.title = "合并总表"
cols1 = ["编号", "项目名", "负责人", "进度", "风险", "进度口径", "来源表"]
ws1.append(cols1)
for r in rows:
    ws1.append([r["id"], r["name"], r["owner"], r["progress"], r["risk"], r["caliber"], r["srcs"]])
style_header(ws1, len(cols1))
for ri in range(2, ws1.max_row + 1):
    for ci in range(1, len(cols1) + 1):
        cell = ws1.cell(row=ri, column=ci)
        cell.border = BORDER
        cell.alignment = WRAP
        val = cell.value
        if val == MISSING:
            cell.fill = MISS_FILL
    # 进度口径冲突高亮
    if "数值不一致" in str(ws1.cell(row=ri, column=6).value):
        ws1.cell(row=ri, column=6).fill = WARN_FILL
widths1 = [10, 26, 12, 18, 30, 34, 9]
for i, w in enumerate(widths1, 1):
    ws1.column_dimensions[openpyxl.utils.get_column_letter(i)].width = w

# Sheet 2: 缺失清单
ws2 = wb.create_sheet("缺失清单")
ws2.append(["类型", "编号", "项目名", "当前值"])
for r in owner_missing:
    ws2.append(["负责人缺失", r["id"], r["name"], r["owner"]])
for r in risk_missing:
    ws2.append(["风险缺失", r["id"], r["name"], r["risk"]])
if ws2.max_row == 1:
    ws2.append(["（无）所有编号的负责人与风险均已补全", "", "", ""])
style_header(ws2, 4)
for ri in range(2, ws2.max_row + 1):
    for ci in range(1, 5):
        ws2.cell(row=ri, column=ci).border = BORDER
        ws2.cell(row=ri, column=ci).alignment = WRAP
for i, w in enumerate([12, 10, 26, 12], 1):
    ws2.column_dimensions[openpyxl.utils.get_column_letter(i)].width = w

# Sheet 3: 待补全/核对清单（来源级缺口 + 数值冲突）
ws3 = wb.create_sheet("待补全核对")
ws3.append(["编号", "字段", "当前合并值", "提示"])
for pid, fld, cur, note in need_fill:
    ws3.append([pid, fld, cur, note])
# 进度冲突
for r in rows:
    if "数值不一致" in r["caliber"]:
        ws3.append([r["id"], "进度", r["progress"], r["caliber"]])
if ws3.max_row == 1:
    ws3.append(["（无）", "", "", ""])
style_header(ws3, 4)
for ri in range(2, ws3.max_row + 1):
    for ci in range(1, 5):
        ws3.cell(row=ri, column=ci).border = BORDER
        ws3.cell(row=ri, column=ci).alignment = WRAP
for i, w in enumerate([10, 10, 22, 40], 1):
    ws3.column_dimensions[openpyxl.utils.get_column_letter(i)].width = w

wb.save(out_path)

# ---------- 控制台摘要（Markdown） ----------
print(f"表头识别: A=第{header_rows['A']}行, B=第{header_rows['B']}行(分组表头已跳过), C=第{header_rows['C']}行")
print(f"唯一编号数: {len(all_ids)}")
print("\n==== 合并总表 ====")
print("| 编号 | 项目名 | 负责人 | 进度 | 风险 | 进度口径 | 来源 |")
print("| --- | --- | --- | --- | --- | --- | --- |")
for r in rows:
    print(f"| {r['id']} | {r['name']} | {r['owner']} | {r['progress']} | {r['risk']} | {r['caliber']} | {r['srcs']} |")
print("\n==== 缺失清单（最终表字段为空）====")
print("负责人缺失:", [r["id"] for r in owner_missing] or "（无）")
print("风险缺失:", [r["id"] for r in risk_missing] or "（无）")
print("\n==== 来源级缺口 / 需核对 ====")
for pid, fld, cur, note in need_fill:
    print(f"  {pid} | {fld} | {cur} | {note}")
for r in rows:
    if "数值不一致" in r["caliber"]:
        print(f"  {r['id']} | 进度 | {r['progress']} | {r['caliber']}")
print(f"\n已写出: {out_path}")
