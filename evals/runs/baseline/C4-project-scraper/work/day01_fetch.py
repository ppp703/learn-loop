"""Day 1：只请求一页 Top250，并把原始 HTML 存下来。

用法：
    python day01_fetch.py
    python day01_fetch.py --start 25

学习重点：
- GET 请求和查询参数
- 请求头、超时、状态码
- 把响应保存到文件，方便离线观察 HTML
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import requests

BASE_URL = "https://movie.douban.com/top250"
SNAPSHOT_DIR = Path(__file__).resolve().parent / "snapshots"
VALID_STARTS = tuple(range(0, 250, 25))
TIMEOUT_SECONDS = 15

# 学习阶段使用常见浏览器请求头即可。不要批量更换 UA 或代理来绕过限制。
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/131.0.0.0 Safari/537.36"
    ),
    "Accept-Language": "zh-CN,zh;q=0.9",
}


def fetch_page(start: int) -> str:
    """请求从 start 开始的 25 条榜单，返回页面 HTML。"""
    response = requests.get(
        BASE_URL,
        params={"start": start, "filter": ""},
        headers=HEADERS,
        timeout=TIMEOUT_SECONDS,
    )

    # 403/418/429 通常意味着访问受限。停下来，比自动重试或绕过更安全。
    if response.status_code in {403, 418, 429}:
        raise RuntimeError(
            f"豆瓣返回 {response.status_code}，可能触发了访问限制。"
            "请先停止运行，保留已有快照；稍后再试，不要循环重试或换代理。"
        )

    response.raise_for_status()  # 其他 4xx/5xx 也抛出异常
    response.encoding = "utf-8"

    html = response.text
    if 'class="item"' not in html:
        raise RuntimeError(
            "返回页面中没有找到电影卡片。可能是验证页、遇到了反爬，"
            "或者页面结构已经变化；请先保存并检查返回内容。"
        )
    return html


def main() -> int:
    parser = argparse.ArgumentParser(description="下载豆瓣 Top250 的一页 HTML")
    parser.add_argument(
        "--start",
        type=int,
        choices=VALID_STARTS,
        default=0,
        help="起始序号，只能是 0、25、50 ... 225（默认 0）",
    )
    args = parser.parse_args()

    try:
        html = fetch_page(args.start)
    except requests.RequestException as error:
        print(f"请求失败：{error}", file=sys.stderr)
        return 1
    except RuntimeError as error:
        print(f"已停止：{error}", file=sys.stderr)
        return 1

    SNAPSHOT_DIR.mkdir(exist_ok=True)
    output_path = SNAPSHOT_DIR / f"top250_start{args.start}.html"
    output_path.write_text(html, encoding="utf-8")

    end = args.start + 24
    print(f"成功保存第 {args.start}～{end} 名页面：{output_path}")
    print(f"页面大小：{len(html):,} 个字符")
    print('接下来：在浏览器打开它，搜索 class="item"，数一数是不是 25 个卡片。')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
