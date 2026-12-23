我按 **skill 模式**（系统学 + 小爬虫目标）来安排：4 周 × 每天 1 小时 = 28 小时，约 6 天留给复盘、验收和缓冲。先按“零基础、Windows PowerShell、每天能保证 1 小时、最终写一个抓公开页面并存成 CSV 的小爬虫”假设；如果哪条不对，你说一声我就改计划。

**4 周路线**
- 第 1 周：环境 + 变量/字符串/条件/循环/列表，写出小脚本
- 第 2 周：字典、函数、异常与读报错、文件、JSON/CSV
- 第 3 周：HTTP 与 `requests`、BeautifulSoup 解析、分页与限速合规
- 第 4 周：整合小爬虫 v1（超时/重试/README），验收 + 总复盘

每周留 1 天复盘/缓冲；抓取只抓公开页面、控制频率、遵守 robots、不绕验证码或登录。完整计划见 [plan.md](study/python/plan.md)。

**今天（第 1 天）：让第一行代码跑起来（25–40 分钟）**

1. 打开 PowerShell，运行 `python --version`，确认能看到 `Python 3.x`；如果提示找不到，试 `py --version`，还不行就装 python.org 版本（安装时勾选 Add python.exe to PATH）。
2. 新建文件夹（如 `D:\python-study`），在里面新建 `hello.py`，写入：

```python
name = "小明"
age = 18
print(name)
print(age)
```

3. 在 PowerShell 里进入该文件夹，运行 `python hello.py`。

预期输出：

```text
小明
18
```

读法：`=` 是赋值，把右边的值存进左边变量；`print(name)` 打印变量里存的值（所以输出“小明”）；文本要加英文引号，数字不加。注意：这段代码我没有在你电脑上运行过，需要你真实运行。完整讲义（含同构填步自测和常见错误）在 [01-first-program.md](study/python/lessons/01-first-program.md)。

**请作答（回复这两题即可）**

- **Q1**（K01 运行环境、K02 变量）：写一个 `me.py`：用变量 `nick` 存昵称（文本），用变量 `age` 存年龄（数字），用两行 `print()` 打印；运行后把**代码**和**真实终端输出**贴回来。报错的话把报错原文也贴上。
- **Q2**（K02 变量）：下面程序输出 `杭州` 还是 `city`？如果把第二行改成 `print("city")`，输出会变成什么？用一句话说为什么：

```python
city = "杭州"
print(city)
```

**档案已建好**（`study/python/`）：[profile.md](study/python/profile.md)、[knowledge-list.md](study/python/knowledge-list.md)、[plan.md](study/python/plan.md)、[01-first-program.md](study/python/lessons/01-first-program.md)、[2026-12-21.md](study/python/records/2026-12-21.md)、错题本/误解库/来源/术语表。K01、K02 目前只记「学习中」——等你贴出真实运行输出并答对 Q2，才会升级。工作区已通过 `validate_workspace.py` 校验（0 errors）。

下一步：完成 Q1 并把代码和真实终端输出贴回来，同时回答 Q2——直接回复“Q1 代码+输出 / Q2 答案”。
