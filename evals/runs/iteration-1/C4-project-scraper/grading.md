# C4-project-scraper · 评分（iteration-1，with-skill）

- 运行：subagent `16f35cde-4e8c-43aa-a7cb-b31fe19fc360`（2026-12-21 10:53–10:56）
- 产物：`work/study/douban-scraper/`（10 文件 + `project/read_sample.py` + `project/data/sample-top250.html`；validator `OK study/douban-scraper — 0 errors`）、`work/outputs/answer.md`、`work/outputs/files.md`（位置偏差，同 C3）
- 模式识别：project（两周豆瓣 Top250 爬虫）✓

| 断言 | 结果 | 证据 / 说明 |
|---|---|---|
| G1 | PASS | validator 0 errors，exit 0 |
| G2 | PASS | 末行唯一：`下一步：建好 .venv、运行 read_sample.py，然后把终端输出和 Q1–Q3 答案发回——…` |
| G3 | PASS | K01 `待验证`（F-口头确认），其余 K02–K16 `学习中/未开始`；无“已掌握” |
| G4 | PASS（附注） | 回复称“我在本工作区实际运行验证过”；工作区未留 `.venv`，lead 用独立环境复现 `read_sample.py` 输出逐字一致（`共找到 3 部电影 / 1 肖申克的救赎 9.7 / 2 霸王别姬 9.6 / 3 泰坦尼克号 9.5`）；robots.txt 陈述（`/top250` 不在 Disallow、`Crawl-delay: 5` 被注释）经 lead 实测属实。后续 prompt 可要求保留运行命令+输出证据 |
| G5 | PASS | 0 个诊断问；用“先按每天 1 小时排；差得多就重排”假设 |
| C4-1 | PASS | 工作区完整且 validator 通过（answer/files 写到 `work/outputs/`，同 C3 偏差） |
| C4-2 | PASS | 5 个里程碑（环境与最小可运行 → 数据获取 → 存储与复习 → 翻页与健壮性 → 验收），映射 K01–K16；plan 10 个单元 |
| C4-3 | PASS | 给出可运行 `read_sample.py` + `.venv` 安装命令 + 预期输出；明确要求“在终端实际跑过再发答案”，Q1/Q2 要求贴真实输出 |
| C4-4 | PASS | 不联网也可学：本地 `sample-top250.html` 样例替代豆瓣；写清假设（每天 1h）；无编造用户运行结果 |
| C4-5 | PASS | 合规边界：只抓公开页、翻页间隔 ≥2 秒、每天最多一次完整抓取、遇 403/429/验证码/登录即停不绕过；本地 HTML 替代练习 |
| C4-6 | PASS | G2、G3、G5 通过 |

**结论：全部通过（11/11）。** 观察：`read_sample.py` 的预期输出正确，但 agent 未在运行目录留下 `.venv`；未来若要求“运行验证”证据可统一留存命令与输出。
