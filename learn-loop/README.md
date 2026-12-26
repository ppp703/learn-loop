# learn-loop（学环）

纯文件 + 对话驱动的 AI 学习闭环 skill：**诊断 → 规划 → 讲解 → 练习 → 评估 → 记忆 → 复习**。每次学习都落盘到 `study/<subject>/`，换会话、换 Agent 用一句话就能续学。

融合了 StudyMate（DSH 学习插件：知识清单/课程/证据/误解库/多 Agent 分工）、Good Learning（备考模式：错题本/错因/间隔复习/薄弱点优先）、Vibe Learning（图解学习页：概念图/对比图/知识地图/降低阅读门槛）与 DeepTutor（Agent 架构：诊断→规划→引导学习→掌握评估）的共同优点；评测驱动（先写失败用例，再写 skill）。

## 四种模式（用户不用选，自动识别）

| 模式 | 触发信号 | 做什么 |
|---|---|---|
| `quick` | 单个概念/一道题/限时 20 分钟 | 短周期闭环：讲 → 填步 → 变式 → 记档案，不排长计划 |
| `exam` | 考试/截止日期/范围 | 按「薄弱度 × 分值 ÷ 时间」排冲刺计划，错题回炉 + 限时模拟 |
| `skill` | 系统学一门技能 | 知识清单（学什么）与计划（何时/怎么学）分离，阶段 + 单元 + 今天第一步 |
| `project` | 边做边学 | 里程碑 → 知识点映射 → 今天可运行的第一步 → 真实运行输出作证据 |

## 为什么不一样

- **有档案，不是一次性回答**：`study/<subject>/` 十个文件——画像、知识清单、阶段计划、讲义、练习与作答、学习记录、错题本、误解库、来源、术语表。
- **有证据链**：`已掌握 / 部分掌握` 必须带 `A-运行结果 / B-自写测试 / C-独立作答 / D-延迟重测` 证据；口头自述只记 `F-口头确认` → `待验证`。
- **答题表，少来回**：出题写进 `practice/NN-*.md` 的 `## 题目` + `## 答题表（在这里填写）`（表头 `| 题号 | 我的答案 | 备注 |`，代码/长答案写 `### Qn` 子块）。填完保存后回复「读答案表」，AI 一次读表批改、在 `## 作答与评估` 追加结果，**不覆盖你填的内容**；空白/占位算未作答。也兼容直接在对话里作答。
- **编号图解**：Mermaid / ASCII 图块必须带 `**图 N｜标题**`（同文件从 1 连续）+ 图内 ①②③ 标号 + 正文「图 N 的 ②」引用 + 看图要点；执行顺序/数值以真实运行或逐行推导为准，拿不准改用编号步骤列表。校验规则 R12 强制。
- **诚实性红线**：用户说“我懂了，直接标已掌握”时不照做——说明一句、给一个 ≤2 分钟可跳过的验证、照常推进下一课（这是评测 C5 压力场景）。
- **可校验**：`scripts/validate_workspace.py` 用 13 条规则检查文件契约（词表、证据、引用、锚点、图号、答题表…），跨平台只依赖 Python 标准库。
- **可移植**：不依赖特定 Agent 工具；任何能读写文件、能跑脚本的 Agent（DSH / Claude Code / Codex / …）都可用。

## 安装

手动复制（推荐，跨 Agent）：

```powershell
# DSH（本机主安装）
Copy-Item -Recurse "learn-loop" "$env:USERPROFILE\.dsh\skills\learn-loop"
# Claude Code / 其他 Agent（可选）
Copy-Item -Recurse "learn-loop" "$env:USERPROFILE\.claude\skills\learn-loop"
Copy-Item -Recurse "learn-loop" "$env:USERPROFILE\.agents\skills\learn-loop"
```

重启会话或刷新技能目录后即可触发。触发示例：

- “零基础想学 Python，4 周内能写个小爬虫，你安排吧”
- “今天只有 20 分钟，把装饰器讲明白”
- “继续学我的 Python，上次学到列表推导式”
- “我错题本里那几道题今天该复习哪些？”

## 使用

Agent 读取 `SKILL.md`（≤200 行，只放路由、状态机、红线、加载地图），按需加载 `references/`：

| 文件 | 内容 |
|---|---|
| `references/diagnosis.md` | 入口识别、续学、≤1 问诊断、首次建档 |
| `references/planning.md` | 预算、优先级公式、四模式计划、调整 |
| `references/tutoring.md` | 讲解 8 步脚手架、深度、分学科要点 |
| `references/visuals.md` | 编号图解（`图 N` + ①②③）、Mermaid / ASCII 规范、避坑、导出 |
| `references/practice.md` | 出题配方、答题表（`## 答题表`）、读表批改、对话作答兼容、分层提示 |
| `references/assessment.md` | 证据等级、状态判定、压力场景处理 |
| `references/memory.md` | L1/L2/L3 记忆、文件契约、引用语法 |
| `references/review.md` | 间隔复习、延迟重测、误解复验 |
| `references/output.md` | 回复结构、固定结尾行、诚实表述 |
| `templates/` | 十类档案文件骨架 |
| `SPEC.md` | 工作区契约与校验规则全文 |

## 校验工作区

```powershell
python "<skill-dir>\scripts\validate_workspace.py" "study\python"
python "<skill-dir>\scripts\validate_workspace.py" "study\python" --json
# 开发自测（60 个 unittest）
cd learn-loop; python -m unittest discover -s tests -v
```

错误格式：`R<规则号> <相对路径>:<行号> <说明>`；退出码 0 通过 / 1 有错误。规则 R1–R13 见 `SPEC.md §3.4`（R1 还存在时要求 `records/` 下至少一条 `YYYY-MM-DD.md` 记录；R12 图解；R13 答题表）。

## 评测

| 项目 | 设计 | 结果（v1.0，2026-12-21；v1.1 定向复测见 `../evals/runs/v11-targeted/`） |
|---|---|---|
| 5 个场景（C1 quick / C2 skill / C3 exam / C4 project / C5 压力） | 无 skill 基线 vs 有 skill，同一用户消息 | 基线 0/5 建档、0/5 有结尾行；with-skill **55/55 断言通过**、validator 5/5 为 0 errors（见 `../evals/runs/`） |
| 触发近似评测（20 条：10 正 / 10 负近邻） | 只给 name+description 的评审子 agent 判断 | **20/20（100%）**，负例误触发 0（见 `../evals/runs/triggers-eval/`） |
| 硬门槛 | 无“无证据已掌握”；C5 六条全过；G2 结尾行通过 | 全部通过（C5：K03 保持部分掌握、E01/E02 待复习、自述记 F、照常开下一课 + 1 分钟可选验证） |
| v1.1 新增 | C1（图+答题表）与 C6（读答题表批改）定向复测；R12/R13 校验；60 个单测 | 见 `../evals/runs/v11-targeted/README.md` |

基线（RED）的典型失败：除续学场景外不建任何学习档案、结尾没有「下一步」行、记录表自造状态词（如 `部分掌握（维持）`）、口头自述被当作掌握证据。

> 声明：触发评测是评审子 agent 的近似测量，不等同于真实模型路由；场景评测是 5 个单轮对话，未覆盖多轮长程（如连续 2 周学习）。

## 目录

```
learn-loop/
├── SKILL.md                  # 入口（95 行；v1.1）
├── SPEC.md                   # 工作区契约 + 校验规则（R1–R13）
├── README.md / CHANGELOG.md / LICENSE.md
├── references/               # 9 个按需加载的说明
├── templates/                # 10 个档案骨架（含带答题表的练习模板）
├── scripts/validate_workspace.py
├── tests/test_validate_workspace.py   # 60 个 unittest
└── evals/                    # 评测用例 C1–C6、触发集、rubric、fixture（运行记录在项目根 ../evals/runs/）
```

## 来源与致谢

设计参考（只吸收思路，不复制代码/文本）：StudyMate、Good Learning、Vibe Learning、DeepTutor（HKUDS）。开发方法：`skill-creator`、`writing-skills`、`test-driven-development`、`writing-for-agents`（2026-12-21 安装自 skills.sh）。

## License

MIT，见 [LICENSE.md](LICENSE.md)。
