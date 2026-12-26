# 学环 LearnLoop 推广方案（v1.1，2026-12-26）

目标：让更多真正在自学的人用上 LearnLoop，并在 GitHub 获得更多 Star、在 SkillHub 获得更多下载/收藏。原则：**先把差异点讲清，再用可验证的演示和数据说话**；不刷 Star、不互赞，真实使用者比数字更重要。

## 1. 一句话与差异点

- 一句话：**让 AI 真正把你教会，还记住你学到哪儿。** 不是甩一篇总结，而是「诊断 → 计划 → 讲一步 → 出题 → 按证据判掌握 → 记档案 → 复习」的闭环。
- 三个可感知的钉子（v1.1，来自真实反馈）：
  1. **答题表，少来回**：题写进 `practice/NN-*.md` 的 `## 答题表（在这里填写）`，填好保存后回「读答案表」，AI 一次读表批改、把结果追加到 `## 作答与评估`，**不覆盖你填的内容**；空白/占位算未作答。
  2. **图有编号，看得懂**：每张 Mermaid/ASCII 图都有 `**图 N｜标题**`（同一文件从 1 连续）+ 图内 ①②③ 标号；正文用「图 N 的 ②」引用，并写「看图要点」；执行顺序/数值以真实运行或逐行推导为准，拿不准就改用编号步骤列表。
  3. **真证据 + 可校验档案**：`已掌握 / 部分掌握` 必须带 `A-运行结果 / B-自写测试 / C-独立作答 / D-延迟重测` 证据；口头自述只记 `F-口头确认` → `待验证`；13 条校验规则（R1–R13）检查文件契约。

### 和同类东西的区别

| 对比 | 普通 AI 聊天 | 通用 tutor skill | LearnLoop |
|---|---|---|---|
| 跨会话记忆 | 靠上下文，换会话就丢 | 部分有，格式不固定 | `study/<学科>/` 10 个 Markdown 文件 + 校验器 |
| 会不会“假装学会” | 你问“懂了没”它说懂了 | 取决于 prompt | 证据等级 A–F + 诚实性红线 + C5 压力评测 |
| 练习方式 | 对话里一题一题来 | 常常直接给答案 | 答题表填完一次批改；对话作答也兼容 |
| 图的质量 | 随手生成，经常画错 | 通常没有规范 | 图号 + ①标号 + 看图要点 + 事实核对 + R12 校验 |
| 模式 | 一种 | 1–2 种 | quick / exam / skill / project 自动识别 |
| 可移植 | 绑定平台 | 绑定某个 Agent | 纯文件契约，DSH / Claude Code / Codex 都能用 |

## 2. 目标人群与切入场景

1. **零基础/转行学编程**（Python、爬虫、前端）：4 周计划 + 每天一课的闭环。
2. **备考人群**（考研、期末、考证）：薄弱度 × 分值 ÷ 时间排冲刺 + 错题本 + 延迟复习。
3. **想用 AI 当私教的效率工具用户**：受够了“讲得很爽但没学会”。
4. **AI Agent 玩家**：喜欢装 skill、看评测、提 issue 的 DSH / Claude Code / Codex 用户。

切入话术按人群换：
- 编程新手：“零基础学 Python，4 周能自己写个小爬虫，它帮你排计划、每天出题、按证据判你会没会。”
- 备考：“30 天冲刺，它按薄弱点排优先级，错题自动进错题本，到点提醒复习。”
- 工具用户：“AI 不记仇也不记笔记？这个 skill 把学习档案写进 `study/`，换会话换 Agent 接着学。”

## 3. 渠道与动作（按投入产出排序）

### A. GitHub 仓库本身（第一优先）
- [ ] **README 首屏**：一句话 + 3 个差异点 + 30 秒演示（GIF/截图）+ 安装命令 + Star 引导；已有的 `learn-loop-share.png` / `learn-loop-social-preview.png` 可直接用。
- [ ] **Social preview**：Settings → Social preview → 上传 `publish/learn-loop-social-preview.png`（REST API 不支持上传，只能网页设置）。
- [ ] **Topics**：`agent-skills`、`ai`、`education`、`learning`、`study`、`tutor`、`spaced-repetition`、`chinese`、`llm`（已设置 8 个，可补 `claude-skills`、`ai-agents`）。
- [ ] **Releases**：打 v1.1.0 tag，release notes 用 `learn-loop/CHANGELOG.md` 的 v1.1.0 段（写清：图有编号、答题表、R12/R13、60 个单测）。
- [ ] **Issue 模板**：bug / 功能建议 / 学习档案展示三个入口，降低反馈门槛；在 README 里放 "提 issue 告诉我哪里不好用"。
- [ ] **CONTRIBUTING.md**：怎么跑测试、怎么改 skill、怎么本地验证；标注 good first issue（如：更多学科示例、英文 README）。
- [ ] **英文 README**（`README.en.md`）：GitHub 全球流量的一半来自英文用户；先做一页精简版。
- [ ] **Awesome lists / 聚合页**：向 awesome-claude-code、awesome-agent-skills、awesome-ai-education 等提交 PR（必须真实符合收录标准，一次 2–3 个，别群发）。
- [ ] **示例档案**：`examples/python-decorators/` 已放完整示例；README 加截图链接，替代“空仓库不好理解”。

### B. SkillHub（中文用户的主要下载入口）
- [ ] 上传 `publish/learn-loop-1.1.0.zip`，版本填 `1.1.0`，变更说明写「图有编号 + 答题表 + 校验 R1–R13」。
- [ ] 页面概述/描述按 `publish/README.md` 的“v1.1 文案”更新。
- [ ] 引导收藏：在帖子/分享中给 `https://skillhub.cn/skills/user_d6716eda/learn-loop` 链接；数据看板可看下载/收藏变化。

### C. 中文社区（按人力选 2–3 个，不必全做）
- **小红书**（图文 + 海报 + 截图）：标题用「我把“让 AI 教我”做成了一个会记住你的 skill」，正文列 3 个差异点 + 安装命令 + GitHub 链接；话题 #AI学习 #学习方法 #开源项目 #AI工具 #备考 #自学编程。
- **知乎**（长文）：问题如“如何用 AI 高效学习”“有没有能记住学习进度的 AI 工具”；正文按 `SHARE.md` 第 5 节结构，配海报 + 答题表截图。
- **V2EX / 即刻 / 少数派**：V2EX 发「分享创造」节点；即刻发短动态；少数派可投「效率工具」稿（先自荐）。
- **B 站 / 抖音**：30–60 秒录屏演示（见第 4 节脚本），封面用竖版海报。
- **学习群 / 编程新手群**：先给价值（发 30 秒能学会的用法），再给链接；不要只丢链接。

### D. 英文社区（有余力再做，边际收益高）
- **X/Twitter thread**：1 条一句话 + 3 图（poster、答题表截图、评测结果）+ 1 条安装命令；#AI #EdTech #opensource。
- **Reddit**：r/ClaudeAI、r/AI_Agents、r/learnprogramming（先读版规，避免广告感；用“我做了个开源学习 skill，求反馈”的口吻）。
- **Show HN**：标题 `Show HN: LearnLoop – an AI tutor skill that remembers, quizzes, and proves mastery`。
- **dev.to / Medium**：改写成英文长文（可复用 SHARE.md 第 5 节结构）。
- **Product Hunt**：可选，等有 50+ Star 后做 launch。

## 4. 30 秒演示脚本（录屏/动图/短视频都用这个）

1. 输入：`零基础想学 Python，4 周内能写个小爬虫，你安排吧` → 显示它先建档 + 给 4 周计划 + 今天第一步。
2. 输：`点开第 02 课` → 显示 `**图 1｜装饰器调用顺序**` + ①②③ 标号 + 看图要点。
3. 打开 `study/python/practice/02-decorators.md`：在答题表填一个答案并保存 → 回一句 `读答案表` → 显示它逐题批改、追加 `## 作答与评估`、更新知识清单/错题本，并给一行 `下一步：`。
4. 最后定格海报 + 安装命令 `npx skills add ppp703/learn-loop` + 链接。

录屏建议：横屏 1080p，字幕标出三个差异点；截图可用 `examples/python-decorators/study/python/` 里的现成档案。

## 5. 两周内容日历（最小可执行版）

| 天 | 动作 | 素材 |
|---|---|---|
| D1 | GitHub Release v1.1.0 + 朋友圈/群 + SkillHub 上传 1.1.0 | Release notes、海报、SHARE.md 第 1/2/3 节 |
| D2 | 知乎长文 + V2EX 分享创造 | SHARE.md 第 5 节 + 3 张截图 |
| D3 | 小红书图文 | 海报 + 答题表截图 + 评测截图 |
| D4 | 即刻短动态 + 学习群 | SHARE.md 第 1/2 节 |
| D5 | X thread + Reddit 1 个社区 | 英文版 3 图 + 安装命令 |
| D6–D7 | 收集反馈 → 建 issue / 修小问题 → 发更新动态 | issue 链接 |
| D8–D10 | B 站/抖音 60 秒演示 + 第二轮群分享（换切入话术） | 录屏 |
| D11–D14 | 英文 README + awesome list PR ×2 + 汇总“用户反馈/使用数据”二次分享 | 数据看板截图（流量/Star/下载） |

节奏原则：**同一份素材改写适配，不同渠道错开 1–2 天发**；每次发完 24 小时内回复评论/issue，涨 Star 最快的是“有人问、你当场演示”。

## 6. 指标与复盘

| 指标 | 看哪里 | 2 周目标（自设） |
|---|---|---|
| 曝光/点击 | GitHub Traffic（views）、渠道点赞/阅读 | 3000 views |
| Star | GitHub | ≥100（起点 0） |
| 下载 | SkillHub 下载数、skills.sh（安装后自动上榜） | ≥500 下载 / 100 收藏 |
| 试用反馈 | GitHub issue、评论、私聊 | ≥10 条真实反馈 |
| 转化 | Star ÷ views | ≥3% |

- 每周记录一次：GitHub Traffic（14 天 views/clones/referrers）、Star/Fork、SkillHub 下载/收藏、issue 数；记到 `PROMOTION-LOG.md`（可新建）。
- 复盘问题：哪个渠道带来的 Star 最多？哪句文案转发率最高？哪类反馈重复出现（优先修）？
- 陷阱：只发链接不演示（转化低）；群发广告（被踢）；刷 Star（毁信誉且 GitHub 会清理）；承诺“保过/包会”（违反诚实边界）。

## 7. 素材清单（已备好 / 待补）

| 素材 | 位置 | 状态 |
|---|---|---|
| 竖版分享海报 | `publish/learn-loop-share.png` | ✅（v1.1 已更新） |
| GitHub 社交预览图 | `publish/learn-loop-social-preview.png` | ✅（需手动上传 Settings） |
| 分享文案库 | `SHARE.md` | ✅（v1.1 已更新） |
| 发布包 1.1.0 | `publish/learn-loop-1.1.0.zip` | ✅ 重打包后 |
| 示例学习档案 | `examples/python-decorators/study/python/` | ✅ |
| 30 秒演示 GIF/录屏 | — | ⬜ 待录 |
| 答题表批改截图 | `evals/runs/v11-targeted/C6-answer-sheet-grading/` | ✅ 评测跑完后可截 |
| 英文 README | `README.en.md` | ⬜ 待写 |
| Issue 模板 / CONTRIBUTING | `.github/` | ⬜ 可补 |
