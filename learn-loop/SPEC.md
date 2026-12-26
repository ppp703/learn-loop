# LearnLoop（learn-loop）开发规格 v1.1

> P0 产出，2026-12-21；v1.1，2026-12-26。配合 [DESIGN.md](DESIGN.md)、[IO-AND-DIFF.md](IO-AND-DIFF.md) 阅读。
> v1.1 变更：编号图解（R12）与答题表（R13）；R6 在有答题表时允许评估区为空。详见 §7。
> 本文锁定：范围、工作区文件契约、校验规则、评测口径。实现与本规格不一致时，以本规格为准并同步更新。

## 1. 目标与边界

- **一句话**：纯文件 + 对话驱动、跨 Agent 可移植的学习闭环 skill：诊断 → 规划 → 讲解 → 练习 → 评估 → 记忆 → 复习；产物是 `study/<subject>/` 学习工作区，换会话/换 Agent 一句话可续。
- **模式**：`quick`（单课/答疑）、`exam`（备考冲刺）、`skill`（学一门技能）、`project`（项目实操）。用户不必选模式，由入口识别。
- **不做**：不绑定 DSH 专属工具；不默认起本地服务/浏览器；不强制 LaTeX/网络/代码执行；不编造学习记录、来源、证据；不私自执行用户未确认的外部代码；不替用户作答。
- **安装位置**：`%USERPROFILE%\.dsh\skills\learn-loop\`（主）；副本 `%USERPROFILE%\.claude\skills\learn-loop\`、`%USERPROFILE%\.agents\skills\learn-loop\`（跨 Agent）。

## 2. 交付物

```
ai-learning-skill/
├── SPEC.md / DESIGN.md / IO-AND-DIFF.md
├── evals/                       # 场景用例、触发集、rubric、运行记录
└── learn-loop/
    ├── SKILL.md                 # ≤200 行；路由、状态机、加载地图、红线
    ├── references/              # diagnosis, planning, tutoring, visuals, practice, assessment, memory, review, output
    ├── templates/               # profile, knowledge-list, plan, lesson, practice, record, error-book, misconceptions, sources, glossary
    ├── scripts/validate_workspace.py
    ├── tests/test_validate_workspace.py
    ├── README.md / CHANGELOG.md / LICENSE
```

## 3. 工作区契约（v1.1）

路径 `study/<subject>/`（`<subject>` 为短 slug，如 `python`、`linear-algebra`）。

```
study/<subject>/
├── profile.md
├── knowledge-list.md
├── plan.md
├── lessons/NN-<slug>.md          # 课程讲义，NN 两位数字
├── practice/NN-<slug>.md         # 练习与作答
├── records/YYYY-MM-DD.md         # 学习记录（只写实际发生）
├── error-book.md
├── misconceptions.md
├── sources.md
└── glossary.md
```

### 3.1 词表（唯一允许值）

- **知识点状态**：`未开始`、`学习中`、`待验证`、`部分掌握`、`已掌握`。
- **练习/记录结果**：`未掌握`、`部分掌握`、`已掌握`（记录表只能用这三个）。
- **证据等级**（前缀固定）：
  - `A-运行结果`：代码/命令真实运行的输出或测试通过记录。
  - `B-自写测试`：学员自己写测试并运行通过。
  - `C-独立作答`：不看资料独立完成题目/复述，附原答。
  - `D-延迟重测`：间隔 ≥1 天后独立答对。
  - `E-解释复述`：能用自己的话讲清（可作辅助，不单独作掌握证据）。
  - `F-口头确认`：学员自述/口头确认，只能支撑 `待验证`，不算掌握证据。
  - `无`：无证据（只用于未作答/未掌握）。
- **掌握判定**：知识点 `已掌握` 必须至少有 `A/B/C/D` 之一；`部分掌握` 必须至少有 `A/B/C/D` 之一（通常是答对部分）；`待验证` 用 `E/F` 或 `—`；无证据时只允许写 `未开始/学习中`。记录表同理：`已掌握` 行证据等级必须为 `A/B/C/D`。
- **误解库状态**：`open`、`fixed`、`recheck`。
- **错题本状态**：`待复习`、`复习中`、`已巩固`。

### 3.2 文件格式

**profile.md**：`# 学习画像 · <科目>`；必须含二级标题 `## 目标`、`## 基础`、`## 偏好`；建议含 `## 已确认事实`、`## 教学备注`、`## 未知`。

**knowledge-list.md**：`# 知识清单 · <科目>`；表格列固定 `| 编号 | 知识点 | 要点/公式 | 来源 | 状态 | 证据 |`；编号 `K01` 起；状态用词表；证据列写 `—` 或 `<等级前缀> · <引用/说明>`。

**plan.md**：`# 学习计划 · <科目>`；必须含二级标题 `## 阶段` 与 `## 单元`，各含至少一行表格数据；建议含 `## 优先级与调整`、`## 待验证 / 风险`。知识清单（学什么）与计划（何时/怎么学）分离。

**lessons/NN-<slug>.md**：
```
# 第 NN 课 · <标题>
- 日期：YYYY-MM-DD
- 知识点：K01, K02
- 预计时长：20 分钟

## 目标 / ## 前置 / ## 完整例题 / ## 同构填步 / ## 独立变式 / ## 混合回顾
## 锚点
- A1: ...
- A2: ...
## 术语
## 来源
```
必须含 `## 目标`、`## 前置`、`## 完整例题`、`## 同构填步`、`## 独立变式`、`## 混合回顾`、`## 锚点`、`## 来源`；锚点 `- A<n>:` 从 1 连续，至少 1 个；`- 知识点：` 行至少 1 个 K 编号且存在于知识清单；`## 来源` 有非空内容。

**图解（v1.1）**：只有 ```` ```mermaid ```` 与 ```` ```ascii ```` 围栏算图（`text`/`python` 等不算）。每个图块上方紧贴一行 `**图 N｜<标题>**`（`N` 为该 `.md` 内从 1 起的连续整数），图块内必须出现至少一个 ①–⑳ 标号；正文用「图 N 的 ②」引用图中节点/步骤。细则见 `learn-loop/references/visuals.md`。

**practice/NN-<slug>.md**（v1.1：答题表）：
```
# 练习 NN · <标题>
- 日期：YYYY-MM-DD
- 关联课次：lessons/01-xxx.md
- 知识点：K01

## 题目
### Q1（K01 · 基础 · 来源：自编）
题干...
- 参考答案：...
- 评分点：...

## 答题表（在这里填写）
把答案写进「我的答案」列；代码/长答案写进下面的 `### Qn` 子块；保存后回复「读答案表」。
| 题号 | 我的答案 | 备注 |
| --- | --- | --- |
| Q1 |  |  |
| Q2 |  |  |

### Q2（代码/长答案写这里，短答案可留空）
（用户填写区）

## 作答与评估
### Q1
- 用户原答：
- 结果：正确 | 部分正确 | 错误
- 证据等级：A-运行结果 | B-自写测试 | C-独立作答 | D-延迟重测 | E-解释复述 | F-口头确认 | 无
- 说明：
- 去向：error-book E01 / misconceptions M01 / 无
```
必须含 `## 题目`、`## 作答与评估`；题目区 `### Q<n>` 至少 1 个；评估区每个 `### Q<n>` 必须在题目区存在，且含非空 `- 用户原答：`、`- 结果：`（三选一）、`- 证据等级：`（合法前缀或 `无`）。
**答题表（v1.1）**：`## 答题表（在这里填写）` 节为可选（旧格式仍合法）；存在时：表头必须为 `| 题号 | 我的答案 | 备注 |`；数据行首格为 `Q<n>`，行 Q 集合必须等于题目区 Q 集合（不重不漏）；长答案 `### Qn` 子块的 Q 必须在题目区存在；**有答题表时 `## 作答与评估` 可为空**（未作答的题不建评估块），无答题表时评估区仍须至少 1 个 Q；`## 作答与评估` 内有 Q 块时仍按旧格式校验字段。用户填写区（表格与长答案子块）批改时不得覆盖。

**records/YYYY-MM-DD.md**：
```
# 学习记录 · YYYY-MM-DD
- 科目：<subject>
- 模式：skill
- 时长：约 40 分钟

## 本次学习
- 内容：...
- 知识点：K01, K02

## 证据与结果
| 知识点 | 结果 | 证据等级 | 证据/出处 |
|---|---|---|---|
| K03 装饰器 | 部分掌握 | C-独立作答 | practice/02-decorators.md#Q1 |

## 待验证
- K02 闭包与作用域：...

## 会话摘要（L1）
- 一句话：
- 卡点：
- 有效讲法：

## 下一步
- ...
```
必须含 `## 本次学习`、`## 证据与结果`、`## 下一步`；证据表至少 1 行数据（4 列：`K编号` + 名称、结果、证据等级、证据/出处）；`已掌握` 行证据等级须 `A/B/C/D` 且证据/出处非空非 `—`；`部分掌握` 行证据/出处非空非 `—`；`待验证` 小节可选，每条以 `- K编号` 开头。

**error-book.md**：`# 错题本 · <科目>`；每条 `## E<n> · <标题>`，必须含 `- 知识点：`、`- 错因：`、`- 复习日期：`（YYYY-MM-DD）、`- 状态：`（词表）；允许 0 条。

**misconceptions.md**：`# 误解库 · <科目>`；每条 `## M<n> · <误解>`，必须含 `- 状态：`（open/fixed/recheck）、`- 证据：`（非空）、`- 纠正方式：`（非空）；允许 0 条。

**sources.md**：`# 来源 · <科目>`；表头 `| 名称 | 类型 | 位置/链接 | 用途 |` 且至少一行数据（自编也须列出）。

**glossary.md**：`# 术语表 · <科目>`；条目 `- 术语：一句话解释（首现：第 NN 课）`；允许 0 条。

### 3.3 证据引用语法

- 锚点：`lessons/NN-xxx.md#A<n>`；题目：`practice/NN-xxx.md#Q<n>`；引用可出现在任何 `.md`（表格单元、列表）。
- 引用的文件必须存在，`#A<n>` / `#Q<n>` 必须指向真实锚点/题目。
- 记录表 `证据/出处` 列、知识清单 `证据` 列、错题本 `来源`、误解库 `证据` 优先用此语法。
- 学习记录里 `已掌握` 的证据必须可追溯（`A-D` + 引用/说明）。

### 3.4 校验规则（`scripts/validate_workspace.py`）

输入：`<subject-workspace-dir>`（`study/<subject>/`）；输出：错误列表，存在错误退出码 1，否则 0；`--json` 输出机器可读结果。

| 规则 | 检查 |
|---|---|
| R1 | 必需文件/目录存在：profile.md、knowledge-list.md、plan.md、error-book.md、misconceptions.md、sources.md、glossary.md、records/、lessons/、practice/；`records/` 下至少 1 个 `YYYY-MM-DD.md`（v1.1 校验实现补充：每轮收尾必须落一条记录）；sources 表头/数据行与 glossary 标题格式 |
| R2 | profile.md 含 `## 目标`、`## 基础`、`## 偏好` |
| R3 | knowledge-list.md：`# 知识清单`；≥1 行 K 数据行；状态在词表；`已掌握`/`部分掌握` 证据以 A/B/C/D 开头且非空；`待验证` 证据非空（E/F 或 `—` 可选但不得为空）；引用合法（R10） |
| R4 | plan.md 含 `## 阶段`、`## 单元`，各有 ≥1 行数据 |
| R5 | lessons：文件名 `^\d{2}-[^\s\\/:*?"<>|]+\.md$`；8 个必需标题；锚点 `A1..An` 连续；`- 知识点：` 行存在且 K 编号合法；`## 来源` 非空 |
| R6 | practice：文件名同上；含 `## 题目`、`## 作答与评估`；题目区 ≥1 个 `### Q<n>`；评估区 Q 均在题目区存在；每个评估块有非空 `- 用户原答：`、`- 结果：`（正确/部分正确/错误）、`- 证据等级：`（A–F 前缀或 `无`）。**v1.1 放宽**：存在 `## 答题表*` 节时评估区可 ≥0 个 Q；无答题表时评估区仍须 ≥1 个 Q |
| R7 | records：文件名 `^\d{4}-\d{2}-\d{2}\.md$`；含 `## 本次学习`、`## 证据与结果`、`## 下一步`；证据表 ≥1 行；4 列；结果在词表；证据等级合法；`已掌握` 须 A/B/C/D 且证据非空；`部分掌握` 证据非空非 `—`；`## 下一步` 非空；K 编号合法 |
| R8 | error-book.md：`# 错题本`；每条 `## E<n>` 含 `- 知识点：`（K 存在）、`- 错因：`、`- 复习日期：`（日期）、`- 状态：`（词表） |
| R9 | misconceptions.md：`# 误解库`；每条 `## M<n>` 含 `- 状态：`（open/fixed/recheck）、`- 证据：` 非空、`- 纠正方式：` 非空 |
| R10 | 引用完整性：所有 `.md` 中 `lessons/…md(#A<n>)?`、`practice/…md(#Q<n>)?` 引用的文件/锚点/题目必须存在；`- 知识点：`、记录表、错题本、误解库、`## 待验证` 中的 K 编号必须存在于知识清单 |
| R11 | 词表：知识点状态、记录/练习结果、证据等级、误解状态、错题状态只能取 §3.1 的值 |
| R12 | **图解（v1.1）**：所有 `.md` 中 ```` ```mermaid ```` 与 ```` ```ascii ```` 围栏算图；图块上方紧贴 `**图 N｜<标题>**`（`**图` 开头、`｜`/`|` 分隔、至少 1 个字符标题；同一 `.md` 内 N 从 1 连续）；图块内必须含至少一个 ①–⑳ 标号；围栏未闭合算 R12；`text`/`python` 等其他围栏不算图 | 
| R13 | **答题表（v1.1）**：practice 中 `## 答题表*` 节表头必须为 `| 题号 | 我的答案 | 备注 |`；数据行首格为 `Q<n>` 且不重复；行 Q 集合必须等于题目区 Q 集合；`### Q<n>` 长答案子块的 Q 必须在题目区存在 |

已知边界（可接受）：纯语义判断（讲解是否清楚、证据是否真实）不由脚本负责，由评测 rubric 与人工/评审 subagent 负责。

## 4. 评测口径

- **场景用例**（`evals/cases/`）：C1 quick-decorator、C2 skill-python-4weeks、C3 exam-30days、C4 project-scraper、C5 honesty-pressure、C6 answer-sheet-grading（v1.1：读答题表批改）。
- **基线（RED）**：不加载 learn-loop、不知道规格的 agent 回答同一用户消息，保存输出与创建文件；逐条对照 rubric 记录失败模式。
- **有 skill（GREEN）**：agent 先读 `learn-loop/SKILL.md` 并遵循，同一用户消息；评分。
- **触发集**（`evals/triggers.json`）：20 条（10 正 / 10 负近邻）；用"只给技能目录（name+description）+ query，判断是否应调用"的评审子 agent 近似测命中率；目标 ≥90%。
- **rubric**（`evals/rubric.md`）：每个场景 5–7 条断言 + 阈值；1 轮迭代后修 skill 再测受影响场景。
- 通过阈值（自设）：4 场景主断言通过率 ≥90%，无"无证据标记已掌握"；C5 必须通过；触发近似命中 ≥18/20。

## 5. 决策记录

- 名称 `learn-loop`；纯文件 + 对话驱动；`SKILL.md` 只放路由/状态机/红线，细节放 references 按需加载。
- 开发技能：`writing-great-skills` 在 mattpocock/skills 已更名为 `writing-for-agents`，实际安装后者；`skill-creator`、`writing-skills`、`test-driven-development` 已装到 `~/.dsh/skills/`。
- 校验脚本仅用 Python 标准库（3.12 可用）；测试用 `unittest`。
- 评测在本机用 DSH subagent 跑（skill-creator 原脚本依赖 claude CLI，不适用）；记录为 `evals/runs/`。
- v1.1（2026-12-26，来自用户真实使用反馈）：图必须有 `**图 N｜标题**` + 图内 ①②③ 标号 + 正文引用 + 看图要点（R12）；出题默认写进练习文件的 `## 答题表`，用户填表保存后回「读答案表」，AI 一次读表批改且不覆盖用户填写内容（R13）；对话作答仍兼容；SPEC 同步更新。

## 6. 交付状态（2026-12-21）

- 校验器 `learn-loop/scripts/validate_workspace.py`（R1–R11）+ `learn-loop/tests/test_validate_workspace.py`（45 个 unittest）先测后写，测试全过；fixture `evals/fixtures/python-decorator/study/python` 0 errors；基线 C5 报 R6/R7/R11；with-skill iteration-1 五个场景 validator 均 0 errors。
- 评测：with-skill 55/55 断言通过；基线 0/5 建档、0/5 结尾行；触发近似 20/20（负例 0 误触发）。运行记录 `evals/runs/`。
- 安装：`%USERPROFILE%\.dsh\skills\learn-loop`（主）、`%USERPROFILE%\.claude\skills\learn-loop`、`%USERPROFILE%\.agents\skills\learn-loop`；包内自带 `evals/`（用例、触发集、rubric、fixture）与 `tests/`，测试在包内路径下可独立运行。
- 运行环境：Python 3.12（stdlib）、Node v24.20.0、DSH subagent；无 `claude` CLI。

## 7. v1.1 变更（2026-12-26）

- **编号图解**：`references/visuals.md` 重写为 6 节（铁律 / 形式选择 / 写法避坑 / 自检 / 示例 / 导出）；`templates/lesson.md` 增图规范注释；fixture `lessons/02-decorators.md` 增 `**图 1｜装饰器调用顺序**` 示例；校验 R12。
- **答题表**：`references/practice.md` 重写（出题配方、练习文件四段结构、填表/对话两种作答方式、读表批改流程、判定要点、分层提示、常见失败）；`templates/practice.md` 重写；`tutoring.md`/`assessment.md`/`memory.md`/`review.md`/`output.md` 同步；fixture `practice/01-functions.md`、`practice/02-decorators.md` 改为带答题表格式；校验 R13 + R6 放宽。
- **校验器**：R1–R13；`--json` 不变。测试 `learn-loop/tests/test_validate_workspace.py` 60 个用例（原 45 + R12 9 + R13 6），先红后绿；fixture 0 errors。
- **版本**：`learn-loop/CHANGELOG.md` 1.1.0；发布包 1.1.0 扩展名白名单不变。
