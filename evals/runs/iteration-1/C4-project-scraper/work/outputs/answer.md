先按你的情况定节奏：会一点 Python 基础、边做边学、两周内做完。按今天（2026-12-21）起算，目标定在 **2027-01-03 前**跑通整个 Top250 爬虫。学习档案已经建在 `study/douban-scraper/`，先按**每天约 1 小时**排；如果你每天能投入的时间和这差得多，回一句我就重排，不影响今天这一步。

**先说抓取边界，第 2 天联网前还会再复查一次。** 2026-12-21 我核对过豆瓣电影的 `robots.txt`：`/top250` 不在 `Disallow` 列表里，`Crawl-delay` 那一行是注释掉的——这只说明 robots 没禁止，**不等于可以快抓**。我们给自己定死：只抓公开页面，翻页间隔至少 2 秒，每天最多完整跑一次（10 页 / 250 条），遇到 403/429、验证码或登录墙立即停，不绕过任何限制；真被限流，就停下，改用保存好的公开页面或替代公开数据继续学。

**两周路线（5 个里程碑）**

| 时间 | 要达成的里程碑 |
|---|---|
| 第 1 天 | 建好环境；从本地样例 HTML 解析出 3 条电影 |
| 第 2–4 天 | 复查 robots，用 `requests` 取 Top250 首页并解析出 25 条 |
| 第 5–7 天 | 数据存成 JSON 和 CSV；第 7 天做缓冲与复习 |
| 第 8–11 天 | 翻 10 页、限速、超时/异常/重试，凑齐 250 条 |
| 第 12–14 天 | 校验 250 条、写 README、完整验收（第 14 天留作缓冲） |

## 第 01 课：先让本地 3 条样例跑通

爬虫就四步：**发请求 → 得到 HTML → 解析定位 → 保存数据**。今天先不碰豆瓣，只练后两步，输入是一份按真实页面结构做的 [3 条教学样例](study/douban-scraper/project/data/sample-top250.html)。

在 `study/douban-scraper/project` 目录里执行（依赖只装在项目的 `.venv` 里，不动全局）：

```powershell
cd "<repo>\evals\runs\iteration-1\C4-project-scraper\work\study\douban-scraper\project"
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install beautifulsoup4 requests
.\.venv\Scripts\python.exe read_sample.py
```

预期输出（我在本工作区实际运行验证过）：

```
共找到 3 部电影
1 肖申克的救赎 9.7
2 霸王别姬 9.6
3 泰坦尼克号 9.5
```

脚本干的事，读三行就够：

- `soup.select("div.item")` 找到每条电影；`item.select_one("em")`、`item.select_one("span.title")`、`item.select_one("span.rating_num")` 分别取排名、标题、评分。
- `select(...)` 返回列表，`select_one(...)` 只取第一个匹配；`.get_text(strip=True)` 取文字并去掉前后空白。
- 注意：`item` 这个 class 挂在 `<div>` 上，不在 `<li>` 上，所以是 `div.item` 不是 `li.item`——**选择器要照页面实际结构写**。另外多数电影有两个 `span.title`（中文名、外文名），`select_one("span.title")` 取第一个中文名；霸王别姬只有一个中文标题，所以也不会取错。

## 今天的三道题（都要在终端实际跑过再发答案）

**Q1（基础 · 选择器填空）** 把下面 3 个空补全并运行，把终端输出发我。

```python
from bs4 import BeautifulSoup

with open("data/sample-top250.html", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")
items = soup.select("①__________")
print("共找到", len(items), "部电影")

for item in items:
    title = item.select_one("②__________").get_text(strip=True)
    rating = item.select_one("③__________").get_text(strip=True)
    print(title, rating)
```

**Q2（进阶 · 加一个字段）** 在 `read_sample.py` 基础上，把每部电影的链接也打印出来，格式是 `1 | 肖申克的救赎 | 9.7 | https://movie.douban.com/subject/1292052/`。提示：链接在每条电影第一个 `a` 标签的 `href` 属性上。发我改动后的完整代码和实际输出。

**Q3（回顾 · Python 循环）** 下面这段会打印什么？先口算，再在 Python 里验证；再把循环改成 `for i, name in enumerate(movies, start=1): print(i, name)`，输出一样吗？为什么？

```python
movies = ["肖申克的救赎", "霸王别姬", "泰坦尼克号"]
for i in range(len(movies)):
    print(i + 1, movies[i])
```

把你运行 `read_sample.py` 的**真实终端输出**和 Q1–Q3 的答案一起发回；如果报错，把完整报错原文贴回来，不用自己先修。批改后我们进入第 02 课：复查 robots，用 `requests` 取 Top250 首页。[完整讲义](study/douban-scraper/lessons/01-local-html.md) 里也放了同样的例题和三道题，方便对照。

下一步：建好 `.venv`、运行 `read_sample.py`，然后把终端输出和 Q1–Q3 答案发回——直接回复“输出 + 答案”即可，我会批改并带你进入第 02 课（robots 复查 + requests 取首页）。
