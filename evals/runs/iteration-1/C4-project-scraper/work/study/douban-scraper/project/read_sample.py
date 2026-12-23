# 第 01 课 · 完整例题
# 读本地样例 HTML，打印每部电影的排名、标题、评分。
# 运行前先在项目目录建好 .venv 并安装 beautifulsoup4（见 lessons/01-local-html.md）。
from bs4 import BeautifulSoup

with open("data/sample-top250.html", encoding="utf-8") as f:
    html = f.read()

soup = BeautifulSoup(html, "html.parser")

items = soup.select("div.item")
print(f"共找到 {len(items)} 部电影")

for item in items:
    rank = item.select_one("em").get_text(strip=True)
    title = item.select_one("span.title").get_text(strip=True)
    rating = item.select_one("span.rating_num").get_text(strip=True)
    print(rank, title, rating)
