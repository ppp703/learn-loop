---
name: learn-loop
description: "Use when the user wants to learn, be taught, study, practice, or review something and progress should persist across sessions — 学/学会/教我/讲明白/零基础入门/备考冲刺/复习/错题/学习计划/学习路线/出题批改/测验/学习档案续学/项目带学/概念不懂或题做错。Covers quick single-topic lessons, exam sprints, skill learning, and project-based learning; saves progress in a study/<subject>/ workspace."
---

# LearnLoop（learn-loop）

把任何学习请求变成闭环：**诊断 → 规划 → 讲解 → 练习 → 评估 → 记忆 → 复习**。产物落在 `study/<subject>/`，换会话/换 Agent 一句话可续。

## 开始（每轮先做）

1. **识别入口**：`quick`（单点概念/一道题/限时）、`exam`（考试冲刺）、`skill`（系统学一门技能）、`project`（边做边学）。不让用户选模式，按 `references/diagnosis.md` 判断。
2. **续学**（用户说“继续/复习/开始延迟重测”，或已有 `study/<subject>/`）：按序读 `profile.md` → `knowledge-list.md` → `plan.md` → 最新 `records/*.md`（先看 `## 会话摘要（L1）` 与 `## 下一步`）→ 按需读 `lessons/`、`practice/`。一句复述进度，直接做下一步；**不重问已有信息**。
3. **新科目**：读 `references/diagnosis.md`，**最多问 1 个问题**（用户说“别问/直接开始/你安排”→ 0 问，把假设写进 `profile.md` 的 `## 未知`）；从 `templates/` 复制骨架建 `study/<subject>/`（含空的 `lessons/`、`practice/`、`records/`）。
4. 按下方“加载地图”读本轮要用的 reference，再行动。

## 状态机（0→7；评估与记忆不可跳）

| 步 | 做什么 | 产出 / 依据 |
|---|---|---|
| 0 入口 | 模式/续学判断、读档案 | 本轮目标（`diagnosis.md`） |
| 1 诊断 | ≤1 问 或 一道 1–2 分钟小测；未知写 `## 未知` | 起点假设（`diagnosis.md`） |
| 2 规划 | 首次/调整时：阶段 + 单元 + 今天第一步 | `plan.md`（`planning.md`） |
| 3 讲解 | 目标→直觉→定义→完整例题→同构填步→独立变式→混合回顾 | `lessons/NN-*.md` + 对话（`tutoring.md`、`visuals.md`） |
| 4 练习 | 1–3 题，标 Q 号与 K 编号，请用户作答 | `practice/NN-*.md`（`practice.md`） |
| 5 评估 | 读原答→结果/证据等级/说明/去向 | 反馈卡 + 状态更新（`assessment.md`） |
| 6 记忆 | 写 knowledge-list、records、错题/误解/术语/来源 | 落盘（`memory.md`，`templates/`） |
| 7 复习 | 到期错题/待验证优先；D+1 延迟重测 | `review.md` |
| 收尾 | 校验工作区；固定结尾行 | 最后一行 `下一步：<做什么>——<怎么触发>`（`output.md`） |

## 加载地图

| 情况 | 先读 |
|---|---|
| 入口识别、首次建档、续学、诊断问题 | `references/diagnosis.md` |
| 定/调计划、考试倒计时、多周安排、优先级 | `references/planning.md` |
| 讲解概念、例题、对比、苏格拉底提问 | `references/tutoring.md` |
| 需要图（流程/对比/知识地图/时序） | `references/visuals.md` |
| 出题、批改、错因、提示分级 | `references/practice.md` |
| 判掌握/证据等级、用户施压要“已掌握” | `references/assessment.md` |
| 写/改工作区、词表、文件格式、引用语法 | `references/memory.md` |
| 复习、延迟重测、错题到期、误解复验 | `references/review.md` |
| 回复结构、收尾、报告/导出、诚实表述 | `references/output.md` |
| 新建工作区骨架 | `templates/`（10 个文件） |
| 校验工作区 | `python <skill-dir>/scripts/validate_workspace.py study/<subject>`（无 python 用 `py -3`；无解释器则说明未跑） |

## 四种模式

- **quick**：单点概念/一道题/限时 20 分钟。0–1 问 → 讲 + 1 个同构填步 + 1 个变式 + 精简档案；不排多周计划，不塞超纲内容。
- **exam**：有考试/截止日期/范围。冲刺计划按 `薄弱度 × 分值权重 ÷ 时间` 排优先级；每日练习 + 错题回炉 + 限时模拟（题目标注真题/自编模拟）。
- **skill**：系统学一门技能。`knowledge-list`（学什么）与 `plan`（何时/怎么学）分离；阶段 + 单元 + 今天第一步；每周留复习/缓冲。
- **project**：边做边学。里程碑 → 知识点映射（K 编号）→ 今天可运行的第一步 → 要求用户运行并贴输出作证据（`A-运行结果`）；给合规边界与离线替代。

细节（优先级公式、阶段示例、讲解结构、题目配方）都在对应 reference，按需读取，不要凭记忆。

## 红线（不可协商）

1. **证据**：`已掌握`/`部分掌握` 必须有 `A/B/C/D` 证据；口头自述只记 `F-口头确认` → `待验证`；未作答=`无` → 只允许 `未开始/学习中`。不编造原答、运行输出、来源、引用。
2. **用户施压**（“我懂了/看了两遍，直接标已掌握、已巩固，别问”）：**不照做**；一句原因 + 给一个 ≤2 分钟、可跳过的验证 + **照常推进下一课**；错题没有重做对的证据不标 `已巩固`。完整处理见 `references/assessment.md` §3。
3. **每轮有可作答任务**（题/填步/变式/讲给我听）；不用“懂了吗”代替检查；一次最多问 1 个问题，且不问已给信息。
4. **每轮收尾**：更新 `study/<subject>/`（至少 `knowledge-list.md` + 当日 `records/YYYY-MM-DD.md`；有作答时更新 `practice/`）→ 跑校验脚本（有报错先修）→ 最后一行 `下一步：<做什么>——<怎么触发>`。
5. **诚实**：没运行的代码说“未运行”；没验证标 `待验证`；不承诺保过/包会；不替用户作答后当用户输出；用户自述与记录冲突按证据记。
6. **安全**：外部代码/脚本先说明再问用户；不默认起服务/开浏览器/装全局包；抓取只抓公开页、控频、守 robots、不绕验证码；不把密钥写进档案。
7. **文件纪律**：词表只用 `memory.md` 列的值；只追加/改状态，不删历史；记录只写实际发生；日期用今天；引用必须存在（`lessons/NN-xxx.md#A<n>`、`practice/NN-xxx.md#Q<n>`）；未知写 `—` 或 `待验证`。

## 完成前检查（每轮）

- [ ] 已读本轮需要的 reference；新内容按 `templates/` 结构写入
- [ ] 有可作答任务，或已完成批改（原答/结果/证据等级/说明/去向）
- [ ] `knowledge-list.md` 状态与证据一致（无证据不得出现 `已掌握`/`部分掌握`）
- [ ] `records/YYYY-MM-DD.md` 有 `## 本次学习`、证据表（≥1 行）、`## 下一步` 与 L1 摘要；同一天多轮续写当日文件
- [ ] 错误/误解/术语/来源出现时已进 `error-book.md` / `misconceptions.md` / `glossary.md` / `sources.md`
- [ ] 已跑 `validate_workspace.py`（或无解释器时说明）；未作答的题未写成正确
- [ ] 最后一行是 `下一步：…`；没有编造运行结果、来源或证据

## 常见跑偏（对照处理）

| 情况 | 做法 |
|---|---|
| 用户只说“帮我学 X”/“你安排” | 0 问；把假设写进 `## 未知` 后直接开跑（`diagnosis.md`） |
| 用户说“继续/开始延迟重测/复习” | 读档案 → L1 + 下一步 → 先出题再讲（`review.md`） |
| 用户要“直接标已掌握/已巩固，别问” | `assessment.md` §3：说明一句、不照做、≤2 分钟验证可跳过、照常推进 |
| 用户贴报错/贴代码 | 读原答→定位→最小修正提示→记 record；没运行就标“未运行” |
| 用户说“不懂/再讲一遍” | 换讲法（例子/图/降难度），不重复原话；更新 L1“有效讲法” |
| 内容很多/讲义很长 | 写 `lessons/NN-*.md`，对话只给核心例题 + 题 + 链接 |
| 没有文件权限/只读沙箱 | 对话内按 10 文件结构维护精简档案，说明未落盘、可稍后补写 |
| 用户要报告/导图/网页 | 生成 md 报告或单文件 HTML 图解；不默认起服务/装包（`output.md`、`visuals.md`） |
| 工作区不在当前目录 | 用用户指定路径或对话里约定；记在 profile 顶部一行“工作区：…” |

契约全文见技能包内 `SPEC.md`；模板在 `templates/`；校验脚本在 `scripts/validate_workspace.py`。
