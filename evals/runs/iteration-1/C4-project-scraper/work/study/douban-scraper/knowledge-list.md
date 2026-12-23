# 知识清单 · 豆瓣 Top250 爬虫

> 只写“要学什么”；何时学、怎么学见 `plan.md`。新知识点追加 K 编号；不删除，只改状态。
> 状态：未开始 / 学习中 / 待验证 / 部分掌握 / 已掌握。`已掌握` 与 `部分掌握` 的证据必须是 A/B/C/D 之一并带引用。

| 编号 | 知识点 | 要点/公式 | 来源 | 状态 | 证据 |
|---|---|---|---|---|---|
| K01 | Python 基础语法回顾 | 列表、字典、循环、函数；本轮用 `for`/索引做诊断 | 自编 | 待验证 | F-口头确认 · 学员自述“会一点 Python 基础” |
| K02 | 项目环境与依赖安装 | `python -m venv .venv`；在项目内用 pip 装 requests/beautifulsoup4，不动全局 | 自编 | 学习中 | — |
| K03 | 爬虫四步流程 | 发请求 → 得到 HTML → 解析定位 → 保存数据 | 自编 | 学习中 | — |
| K04 | robots.txt 与抓取礼仪 | 抓前看 robots；控频（每页间隔 ≥2 秒）；不绕验证码/登录，遇限流就停 | 网页 | 学习中 | — |
| K05 | HTML 结构与 CSS 选择器 | `ol.grid_view → li → div.item → div.info → span.title`；class 用 `.item` | 自编 | 学习中 | — |
| K06 | 本地文件读写 | `with open(path, encoding="utf-8") as f: html = f.read()` | 自编 | 学习中 | — |
| K07 | BeautifulSoup 解析与取值 | `select()` 返回列表、`select_one()` 返回第一个；`get_text(strip=True)` 取文字 | 自编 | 学习中 | — |
| K08 | 数据模型：字典列表 | 每部电影一个 dict：rank/title/rating/link；用列表装多条 | 自编 | 未开始 | — |
| K09 | 文件存储：JSON 与 CSV | `json.dump/load`；`csv.DictWriter`；编码 utf-8 / utf-8-sig | 自编 | 未开始 | — |
| K10 | HTTP 与 requests | GET、状态码、请求头/User-Agent、timeout；`r.status_code == 200` | 自编 | 未开始 | — |
| K11 | 分页规律 | Top250 每页 25 条，URL 的 `start` 取 0,25,…,225 | 自编 | 未开始 | — |
| K12 | 循环抓多页与去重 | 用 `for` 拼 start；按排名/链接去重 | 自编 | 未开始 | — |
| K13 | 限速、超时、异常与重试 | `time.sleep` ≥2 秒、`try/except`、`timeout`、失败跳过或重试 1 次 | 自编 | 未开始 | — |
| K14 | 数据校验 | 250 条、排名 1–250 连续、评分 0–10、字段非空 | 自编 | 未开始 | — |
| K15 | 调试与读报错 | 看行号与异常类型；最小复现；先打印中间结果 | 自编 | 未开始 | — |
| K16 | README 与项目验收 | 运行步骤、依赖、输出示例、合规声明与限制 | 自编 | 未开始 | — |
