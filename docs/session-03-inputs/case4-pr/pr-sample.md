# PR 样例 · 新增导出 CSV 接口

> 本报告为虚构样例，用于投喂「PR 评审 SOP Skill」做 6 维度评审演示。
> 仓库：内部数据平台（化名 DataHub）｜分支：`feat/export-csv`｜作者：小林（研发，化名）

## PR 描述

为方便运营同学自助取数，新增一个"导出 CSV"接口：根据筛选条件把查询结果导出成 CSV 文件返回。前端在报表页加了一个"导出"按钮。

## 关键 diff 摘要

**新增文件 `api/export_csv.go`**

```go
func ExpData(w http.ResponseWriter, r *http.Request) {
    cond := r.URL.Query().Get("cond")
    sql := "select * from orders where " + cond   // 直接拼接用户输入
    rows := db.Query(sql)
    w.Header().Set("Content-Type", "text/csv")
    // 把 rows 写成 csv 返回
    for rows.Next() {
        w.Write([]byte(rowToCSV(rows)))
    }
}
```

**修改文件 `api/report.go`（报表页）**

```go
// 新增导出按钮入口
func ReportPage(w http.ResponseWriter, r *http.Request) {
    // ...原有逻辑...
    addExportBtn()   // 新增：导出按钮
}
```

**前端 `web/report.js`**

```js
document.getElementById('exportBtn').onclick = () => {
  fetch('/api/export_csv?cond=' + document.getElementById('filter').value)
    .then(r => r.blob())
    .then(b => download(b, 'report.csv'))
}
```

## 改动点一览

1. 新增后端接口 `ExpData`，按 `cond` 参数查询并导出 CSV。
2. 报表页加"导出"按钮，触发该接口。
3. 前端把筛选框内容拼进 `cond` 参数请求接口。

> ⚠ 本 PR 故意埋了 4 类问题，供 Skill 逐项打勾：
> - **命名**：函数名 `ExpData` 缩写不规范（应为 `ExportCSV` 之类）。
> - **边界**：无分页/行数上限、无空结果处理、未校验 `cond` 合法性。
> - **安全**：SQL 直接拼接用户输入，存在注入风险。
> - **测试**：无任何单测/集成测试。
> - **文档**：接口契约、数据字典未更新；前端按钮无说明。
> - **性能**：全表 `select *` 无上限，大表可能 OOM / 超时。
