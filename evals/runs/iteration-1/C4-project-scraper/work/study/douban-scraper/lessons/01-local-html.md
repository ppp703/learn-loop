# 第 01 课 · 从本地 HTML 里取出电影列表
- 日期：2026-12-21
- 知识点：K02, K03, K04, K05, K06, K07
- 预计时长：30 分钟

## 目标
- 能用自己的话讲出爬虫四步：发请求 → 拿到 HTML → 解析定位 → 保存数据。
- 能看懂样例的层级：`ol.grid_view → li → div.item → div.hd → span.title`，以及 `span.rating_num`、`em`。
- 能在 `project/` 目录运行 `read_sample.py`，用 BeautifulSoup 从本地 `data/sample-top250.html` 取出 3 部电影的排名、标题、评分。
- 能说出抓取前的三条规矩：先看 robots、控频、不绕验证码/登录；今天只读本地样例。

## 前置
- Python 基础：会运行脚本、`open()` 读文件、`for` 循环、`print()`；`K01` 待 Q3 验证。
- 合规边界（下一课联网会用到）：
  - 2026-12-21 查阅 `https://movie.douban.com/robots.txt`：`/top250` 不在 `Disallow` 列表里，`Crawl-delay` 那一行是注释掉的。这只说明 robots 没禁止该路径，不代表可以高频抓。
  - 本项目的自我约束：只抓公开页面；每页间隔 ≥2 秒；每天最多跑 1 次完整抓取（10 页 / 250 条）；遇到验证码、登录墙、403/429 立即停；不绕过限制；不对外重新发布完整数据集。
  - 今天全程离线，只读本地样例，不产生真实请求。

## 完整例题
先建立画面（看图要点：今天走的是后半段，输入已经是一份 HTML）：

```mermaid
flowchart LR
  A["发请求"] --> B["拿到 HTML"]
  B --> C["解析定位"]
  C --> D["保存数据"]
```

本课输入：`project/data/sample-top250.html`（3 条公开条目的教学切片，结构按 2026-12-21 的豆瓣 Top250 首页核对）。目标输出：3 行“排名 标题 评分”。

**第 0 步 · 建环境**（在 `study/douban-scraper/project` 目录执行；依赖只装在项目的 `.venv` 里，不动全局）

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install beautifulsoup4 requests
```

> `requests` 本课不用，下一课用；一次装好省事。

**第 1 步 · 打开 HTML，交给 BeautifulSoup**

```python
from bs4 import BeautifulSoup

with open("data/sample-top250.html", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")
```

`encoding="utf-8"` 不能省：页面里有中文，编码不对会乱码。

**第 2 步 · 找到每条电影**

```python
items = soup.select("div.item")
```

为什么是 `div.item` 而不是 `li.item`？看样例：`<li>` 里面是 `<div class="item">`——`item` 这个 class 在 `div` 上，不在 `li` 上。**选择器要照着页面写，不能背教程。** 这个页面的 `<em>` 也没有 class，直接写 `em` 就行。

**第 3 步 · 在每条电影里取字段**

```python
for item in items:
    rank = item.select_one("em").get_text(strip=True)
    title = item.select_one("span.title").get_text(strip=True)
    rating = item.select_one("span.rating_num").get_text(strip=True)
    print(rank, title, rating)
```

- `select(...)` 返回**列表**（所有匹配），`select_one(...)` 只返回**第一个**匹配。
- 《肖申克的救赎》有两个 `span.title`（中文名 + 外文名），`select_one("span.title")` 取第一个，即中文名；《霸王别姬》只有一个中文 `span.title`，所以也不会取错。
- `.get_text(strip=True)` 把标签里的文字取出来，并去掉前后空白。

完整脚本已放在 `project/read_sample.py`，在 `project` 目录运行：

```powershell
.\.venv\Scripts\python.exe read_sample.py
```

预期输出（本工作区用 Python 3.12 + beautifulsoup4 实际运行验证过，2026-12-21）：

```
共找到 3 部电影
1 肖申克的救赎 9.7
2 霸王别姬 9.6
3 泰坦尼克号 9.5
```

如果输出不一致：先检查是不是在 `project` 目录运行、`.venv` 里有没有装 `beautifulsoup4`，再把报错原文或实际输出发回来。

## 同构填步
**Q1**（K05、K07 · 基础 · 来源：自编）：补全 3 个空，实际运行并把输出发回。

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

## 独立变式
**Q2**（K05、K07 · 进阶 · 来源：自编）：在 `read_sample.py` 的基础上，把每部电影的**链接**也取出来，按四列打印：

```
1 | 肖申克的救赎 | 9.7 | https://movie.douban.com/subject/1292052/
```

提示：
- 链接在 `a` 标签的 `href` 属性上，取法如 `item.select_one("a")["href"]`。
- 每条电影里有两个 `a`（海报和标题），指向同一部电影，取第一个即可。
- 发回：改动后的完整代码 + 终端输出。

## 混合回顾
**Q3**（K01 · 基础 · 来源：自编）：下面这段代码会打印什么？先口算，再在 Python 里验证。

```python
movies = ["肖申克的救赎", "霸王别姬", "泰坦尼克号"]
for i in range(len(movies)):
    print(i + 1, movies[i])
```

再回答：如果把循环改成 `for i, name in enumerate(movies, start=1): print(i, name)`，输出一样吗？为什么？

## 锚点
- A1: 爬虫四步 = 发请求 → 得到 HTML → 解析定位 → 保存数据。
- A2: `select("div.item")` 找全部电影，`select_one("span.title")` 取第一条标题；选择器要按页面实际结构写。
- A3: 抓取前三条规矩：先看 robots、控频（间隔 ≥2 秒）、不绕验证码/登录；遇限流就停。
- A4: `select` 返回列表，`select_one` 返回第一个匹配；`get_text(strip=True)` 取文字并去空白。

## 术语
- HTML：描述网页结构的标签语言，浏览器读取它并渲染成页面（首现于本课）
- 标签（元素）：`<开始标签>内容</结束标签>` 组成的一块结构（首现于本课）
- class：标签上的分类名，选择器里用 `.类名` 定位（首现于本课）
- CSS 选择器：告诉解析器找哪些标签的表达式（首现于本课）
- BeautifulSoup：Python 的 HTML 解析库（首现于本课）
- robots.txt：网站根目录下的爬虫规则文件（首现于本课）
- 虚拟环境（venv）：给单个项目隔离 Python 依赖的环境（首现于本课）

## 来源
- 自编讲义（本文件）。
- 豆瓣电影 Top 250：https://movie.douban.com/top250 （2026-12-21 查阅，核对页面结构与前 3 条公开条目）。
- 豆瓣电影 robots.txt：https://movie.douban.com/robots.txt （2026-12-21 查阅）。
