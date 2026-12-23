# AI 辅助学习 Skill 调研与设计（LearnLoop · 学环）

> 调研日期：2026-12-21（Asia/Shanghai）。安装量为当日 `npx skills find` / skills.sh 页面显示值，属第三方元数据，可能变化。
> 本文是"先调研、后开发"的第一阶段产出：市场拆解 → 共性 → 融合设计 → 开发用技能 → 实施路径。确认后进入开发。

---

## 1. 调研对象与结论速览

| 项目 | 形态 | 核心定位 | 亮点 | 明显短板 |
|---|---|---|---|---|
| **StudyMate（Study-Mate）** | DSH 插件 + 12 个 skill 角色 + 本地阅读端 | 完整学习系统：总控编排、课程 DAG、讲课/出题/评估/记录/验收分角色 | 证据化验收（可运行证据、延迟重测）、共享记忆 vs 科目记忆、盘问协议、任务交接单与校验器、阅读端 UI | 重：依赖 DSH 原生工具（workspace_context、validator、renumber）、阅读端需 npm install；不可移植 |
| **Good Learning** | 单个 skill + 工作区文件 | 教研式课程产出：知识清单 + 学习计划 + 每日课程 + 错题本 + PDF | 例题→同构填步→独立变式→混合回顾；计划与知识清单分离；双 PDF 版式 + LaTeX 强制编译；引用学习科学研究；未反馈保持"待验证" | 输出偏文档、交互与可视化弱；无代码运行级验收 |
| **Vibe Learning** | 轻量 skill + 本地 Node 页面 | 交互式可视化讲解：边讲边画 SVG 分步图 | 分步图是讲解一等公民；纯 skill + 本地服务；跨 6 种 Agent；本地优先 + 数据隔离；权限边界清晰 | 无体系化课程/评估/长期记忆；偏"讲"不重"练" |
| **DeepTutor（HKUDS）** | 开源个性化辅导应用/框架（论文 2604.26962） | 长期个性化辅导引擎 | Trace Forest 三级记忆（L1 会话 / L2 计划与单元 / L3 执行）+ memory agents 主动检索；三阶段答疑（诊断→ZPD 调节讲解→反馈）；两阶段出题（生成→critic→validator）；证据/来源引用；TutorBench 评测 | 不是 skill：重、需部署、模型成本高；难直接搬运 |

**skills.sh 学习类长尾（2026-12-21）**：dbskill@dbs-learning 28.2K、janestreet/agent_skills@socratic-tutor 4.2K、sanyuan0704/sanyuan-skills@book-study 4K、philschmid/self-learning-skill@self-learning 3.6K、bevibing/tutor-skills@tutor 2.9K、everyinc coding-tutor 2.5K、anthropics/claude-for-legal@study-plan 834、liunian06/study-buddy 270、garethmanning/education-agent-skills（三个角色 skill 各 200+）、szeyu/vibe-study-skills@study-notes-creator 333。**没有明显头部的"学习辅导"skill**，品类分散；本次四个调研对象中仅 Vibe Learning 以 skill 形态可经 skills CLI 安装，其余为插件/仓库/应用。

---

## 2. 四家拆解（关键机制）

### 2.1 StudyMate
- 角色：`learning-system`（总控）、`learning-discovery`（新科目盘问）、`curriculum-designer`（课程 DAG、节点 kind=概念/实操/实验）、`resource-scout`、`image-scout`、`learning-coach`（出正文+锚点）、`lesson-design`、`practice-evaluator`（出题+评估）、`experiment-course-designer`、`evidence-check`（验收）、`record-keeping`（记忆/记录）、`studymate-illustrator`；校验 `validate_handoff` / `validate_lesson`；工具 `studymate_workspace_context`、`studymate_validate_curriculum`、`studymate_renumber_lessons`。
- 流程：一节点一课：概念/实操课串行两段（先讲后练）→ 搬入并校验 → 交学生；实验课一次出说明页+任务+验收任务；只有实验课做验收（时机二，逐字转发作答原文）。
- 通过标准：证据资格（①可运行结果 ②学生自写测试 ③解释能力 ④口头确认）；延迟重测只有独立证据才算；自评/当日重试/关键词/浏览不算；所有核心要点都需证据；代码能跑就真跑；不拿模型输出去当进度。
- 记忆：**共享记忆 vs 科目记忆**；append-only；误解库 schema；学习记录只在有证据时写；工作区 `work/learn/<subject>/`；`.stage` 交接单；末尾必须有「下一步：<谁做什么>——<怎么触发>」。
- 交互纪律：总控是唯一用户通道；新科目在 frontier 上每轮用 `ask_user_question` 问整个 frontier、一次一张卡片、推荐项第一且标 `(Recommended)`；问完结束标准是 frontier 为空。

### 2.2 Good Learning
- 两种模式：**备考模式**（考试日期、教材/资料、零基础或复习）；**目标模式**（如四个月"零基础→独立做项目"）。
- 文件：知识清单（`knowledge-list.md`，按教材组织）与学习计划（`plan.md`，按时间组织）**分开**；每日课程 `lessons/NN-xxx.md`；错题本（科目/来源/日期/知识点/结果/原因/反思/考点）；学习记录（只能写实际发生）；阶段总结；思维导图。
- 每日课程结构：**完整例题 → 同构填步 → 独立变式 → 混合回顾**（引用 Chi 1989、Renkl 2002、Rohrer & Taylor 2007）。
- 优先级公式：按"时间 × 分值 × 薄弱度"排；诊断先摸底；计划不写死，反馈后更新。
- 输出：双 PDF 版式（b5_notes 笔记 / a4_practice 练习），**LaTeX 编译强制**（不编译不算完成）；黑白简约；思维导图按"模块→知识点→公式/特性"设计；答案可折叠。
- 诚实规则：没收到反馈的知识点保持"待验证"；模拟作答明确标注；不虚构完成；题目出处可溯源；写完必须读回核对。

### 2.3 Vibe Learning
- 定位："教程书 + 黑板画"：不是把整理好的讲义堆成一页，而是**边讲边追加板的图，从简化图开始，逐步补到详细**。
- 机制：每次回复追加 SVG 板图（分步高亮 `data-step`、解说 `data-say`）；学习页有章节、进度、问老师、思考勾选；持久简化图库。
- 工程：纯 skill + `serve.mjs`（Node 18+，无依赖）；跨 Claude Code / Antigravity / Codex / Gemini CLI / OpenCode / DSH；数据隔离 `~/.vibe-learning/<agent>/`；不猜模型；Windows 下 `node` 可用、`npx` 可能不在 PATH。
- 权限边界：资料只读；只写 `~/.vibe-learning/`；`data/readAnywhere` 才自动读本地文件。

### 2.4 DeepTutor
- 论文（arXiv 2604.26962，2026-12-12）：面向长期个性化辅导的 agent-native 系统；**Trace Forest** 三级记忆：L1 会话摘要、L2 计划/单元摘要、L3 详细执行记录；记忆 agent 自主管理、按需主动检索（不是全量塞上下文）。
- 辅导流程：三阶段答疑（诊断学情 → ZPD 范围内调节讲解深度 → 用反馈影响后续）；两阶段出题（生成 → critic → validator 把关）；证据驱动的掌握判断。
- 工具箱：web search / code exec / file reading；可接入长期数据；主动提醒与间隔复习；TutorBench 五维评测。
- 结论：**不是 skill**，但其"记忆架构 + 出题校验 + 证据驱动 + ZPD"可直接在 skill 层面做轻量落地。

---

## 3. 共性总结（8 条）

1. **先诊断/画像，再规划**：学习目标、基础、时间、偏好 → 知识清单/路径/计划；不假设，未知标未知。
2. **结构化路径，而非聊天堆叠**：知识点分单元、前置依赖（DAG）、阶段里程碑、进度可追踪。
3. **闭环而非问答**：讲 → 例 → 练 → 评 → 更新；学员必须主动产出（作答、做题、项目）。
4. **持久记忆与个性化**：跨会话保留画像、进度、错题、误解、偏好与有效讲法；分层记忆（会话/单元/科目/共享）。
5. **证据化的掌握判断**：不轻信自评与模型输出；运行结果、独立作答、延迟重测；证据不足标"待验证"。
6. **脚手架教学法**：完整例题 → 同构填步 → 独立变式 → 混合回顾；分层提问、ZPD、间隔复习、错因归类。
7. **可视化与多模态**：分步图/思维导图/PDF 讲义；图不是装饰而是讲解载体。
8. **模块化 + 质量门禁 + 本地优先**：角色/职责边界清晰，交接有契约与校验；资料只读、工作区可写；数据留在本地。

**四家的本质差异**：StudyMate 系统型（重编排与验收）、Good Learning 产出型（重教研与文档）、Vibe Learning 交互型（重可视化讲解）、DeepTutor 引擎型（重长期记忆与个性化）。融合机会 = 以**文件驱动的最小闭环**承载前两者的教学与评估纪律，以**图解**提升讲解体验，以**三级记忆/主动检索**补齐长期个性化，同时去掉对单一平台的依赖。

---

## 4. 融合设计：`learn-loop`（学环）

### 4.1 定位与边界
- **一句话**：一个可移植、文件驱动、对话内运行的学习闭环 skill：先诊断规划，再"讲解—练习—证据化评估—记忆更新—复习"循环，跨会话可恢复，并支持图解讲解。
- **模式**：`quick` 单课/答疑（15–30 分钟）、`exam` 备考冲刺、`skill` 零基础学一门技能、`project` 项目实操。
- **不做什么**：不强制 DSH 专属工具；不把 12 个角色塞进主文件；不假设有 LaTeX/浏览器/网络；不替用户编造学习记录与来源；不私自安装/执行外部代码。
- **平台**：纯对话 + 本地文件即可运行；DSH / Claude Code / Codex / Gemini CLI 均可；UI 阅读端、PDF 导出作为**可选增强**。

### 4.2 核心循环（状态机）

```
0 入口识别（这一句判断模式：长期学习 / 单课答疑 / 备考 / 项目）
1 诊断 diagnosis.md      读已有画像；一次一问；默认 ≤5 问；选项中性；未知字段标 unknown；已有画像不重复问
2 规划 planning.md        knowledge-list.md（知识是什么）+ plan.md（何时学、怎么学）；exam 按 薄弱度×分值/时间 排
3 讲堂 tutoring.md        目标与前置 → 完整例题 → 同构填步 → 独立变式 → 混合回顾
                          首现自检 + 术语表 + 锚点；SVG 分步图（data-step / data-say）；简单图先行
4 练习 practice.md        出题前自查 + 独立 critic + validator 步骤；每题标注 知识点/难度/来源；变式非复制
5 评估 assessment.md      证据分级：运行结果 > 自写测试 > 独立作答 > 延迟重测；三档：未掌握/部分/掌握
                          部分→记误解库+补练；通过需独立证据；实验/项目用运行结果验收
6 记忆 memory.md          L1 会话摘要 / L2 单元与计划摘要 / L3 详细记录；画像+盲点+教学反思；
                          共享记忆 vs 科目记忆；append-only；检索按需，不全量进上下文
7 复习 review.md          错题本、间隔复习、计划调整、阶段复盘、思维导图
每轮回复结尾：「下一步：<做什么>——<怎么触发>」
```

### 4.3 目录结构（拟）

```
learn-loop/
├── SKILL.md                 # ≤200 行：路由/模式、全局原则、状态机、加载地图、红线
├── references/
│   ├── diagnosis.md         # 盘问协议（一次一问/上限/选项中性/复用画像）
│   ├── planning.md          # 知识清单、计划、DAG、优先级、调整规则
│   ├── tutoring.md          # 例题→填步→变式→混合；锚点；术语；首现自检
│   ├── visuals.md           # SVG 分步图规范（data-step/data-say/简化图/持久图库）
│   ├── practice.md          # 出题契约、critic/validator、代码题验收、来源标注
│   ├── assessment.md        # 证据等级、三档掌握、延迟重测、不通过路径
│   ├── memory.md            # L1/L2/L3、画像、误解库、append-only、检索协议
│   ├── review.md            # 错题本、间隔复习、计划复盘、思维导图
│   └── output.md            # 文件契约、MD/PDF(LaTeX)/SVG 降级、来源与引用
├── templates/               # profile.md, knowledge-list.md, plan.md, lesson.md, error-book.md, misconceptions.md, records.md
├── scripts/                 # validate_workspace.py（锚点/链接/字段/来源检查）等；可选 export_pdf
└── evals/
    ├── cases/               # 场景用例（输入 + 期望行为 + 检查点）
    ├── triggers.txt         # 20 条触发/非触发查询
    └── rubric.md            # 评分标准与通过阈值
```

工作区（用户项目内）：`study/<subject>/`：`profile.md`、`knowledge-list.md`、`plan.md`、`lessons/NN-xxx.md`、`practice/`、`error-book.md`、`misconceptions.md`、`records/`、`sources.md`、`glossary.md`；可选 `export/`（PDF/思维导图）、`vibe/`（阅读端数据）。

### 4.4 融合来源对照

| 来源 | 被采纳的机制 | 落到哪里 |
|---|---|---|
| StudyMate | 总控/角色拆分；盘问协议（一次一问、frontier、选项中性）；DAG 前置依赖与节点类型；共享记忆 vs 科目记忆；证据资格与延迟重测；"下一步"惯例；交接单+校验器思想；阅读端（可选） | SKILL.md 状态机；diagnosis/planning/memory/assessment；`scripts/`；可选扩展 |
| Good Learning | 备考/目标模式；知识清单与计划分离；优先级排序；例题→填步→变式→混合；错题本字段与复做；"未反馈保持待验证"；双 PDF 版式与 LaTeX；思维导图；研究依据 | planning/tutoring/assessment/review/output；templates |
| Vibe Learning | 边讲边画 SVG 分步图；图是讲解一等公民；简单图→详细图；持久图库；本地优先与权限边界；跨 Agent | visuals.md；tutoring/review；output.md 降级 |
| DeepTutor | 三级记忆（Trace Forest 轻量版）；画像/盲点/教学反思；按需主动检索；证据引用；ZPD 调节讲解；两阶段出题（生成→critic→validator）；长期复习提醒 | memory.md；practice.md；tutoring.md；review.md |
| 原生新增 | 评测集与触发测试；降级策略；隐私/数据位置；变更日志；"每轮一个下一步"；模式路由与"不做什么" | evals/；output.md；README/CHANGELOG |

### 4.5 关键设计决策（为什么）
- **纯文件 + 对话驱动**，而非复刻 StudyMate 的 DSH 工具/阅读端：保证可移植；工具类能力（代码运行）用"有则用之、无则降级"的可选分支。
- **SKILL.md 只放路由与红线**，细节进 references 按需加载：控制上下文与模型注意力（writing-great-skills 的 predictability 原则）。
- **出题与讲解分离为不同步骤**，加 critic/validator：讲解者不给自己出题，避免"讲什么就考什么"的确认偏差（DeepTutor + StudyMate）。
- **证据等级**而非"感觉掌握了"：这是四家中最值得保留的纪律。
- **三级记忆**用文件摘要实现，不引入 RAG：L1/L2 是短摘要文件，L3 是详细记录；检索清单 + 按需读关键行。
- **不写"AI 味"的鼓励话术**；讲人话；一次只问一个问题；每节课有明确完成标准。

---

## 5. 开发这个 skill，可以安装哪些技能来帮忙

> 状态：均为 2026-12-21 检索结果；尚未安装，等你确认。安装命令里的 `-g` 表示全局装（DSH 全局技能目录 `%USERPROFILE%\.dsh\skills\`），不写则装到当前项目。

| 技能 | 谁做的 / 安装量 | 帮你解决什么 | 安装命令 |
|---|---|---|---|
| **skill-creator** | anthropics/skills · 468.9K | 从零建 skill 的全流程：意图捕获、测试用例、**有/无 skill 并行对照评测**、看耗时与 token、按反馈迭代、description 触发优化（20 条查询、最多 5 轮） | `npx skills add anthropics/skills@skill-creator`（加 `-g` 全局） |
| **writing-skills** | obra/superpowers · 269.9K | 把 **TDD 用于 skill**：先在不加载 skill 的压力场景里看 agent 怎么失败（RED），再让 skill 通过（GREEN），再堵"合理化"漏洞（REFACTOR）；frontmatter/description 写法 | `npx skills add obra/superpowers@writing-skills` |
| **test-driven-development** | obra/superpowers · 320.5K | writing-skills 的硬依赖，一起装 | `npx skills add obra/superpowers@test-driven-development` |
| **writing-great-skills** | mattpocock/skills · 306.8K | 让 skill "可预测"：model-invoked vs user-invoked、router skill、description 每词算上下文负载需狠删 | `npx skills add mattpocock/skills@writing-great-skills` |
| **brainstorming**（可选） | obra/superpowers | 开发前把需求/范围聊透（skill-creator 流程里也会涉及） | `npx skills add obra/superpowers@brainstorming` |
| **find-skills**（已装） | vercel-labs/skills · 4.9M | 随时再搜、再装新 skill；也支持 `npx skills init` 建骨架 | 无需安装；`%USERPROFILE%\.dsh\skills\find-skills\` 已在 |

**最小组合**：`skill-creator` + `writing-skills` + `test-driven-development`（写、测、按失败改）；再加 `writing-great-skills` 优化触发与可预测性。不建议装一堆学习类 skill 来抄——我们做的是融合，调研资料已够。

安装后自检：`npx skills list` 看已装；DSH 里新会话加载。需要时用 `npx skills init learn-loop` 生成骨架（目录与 frontmatter 模板由它生成，内容我们自己写）。

---

## 6. 实现路径（建议 6 个阶段，约 4–6 个工作日 + 1 周试学）

| 阶段 | 产出 | 关键动作 | 完成标准 |
|---|---|---|---|
| **P0 规格**（0.5d） | `SPEC.md` | 定 4 个模式、范围边界、成功标准、命名与平台；列"不做什么" | 一页纸；与用户确认 |
| **P1 工具与基线**（0.5d） | 装好 4 个开发 skill；`evals/` 初稿 | 安装并审查 SKILL.md；写 8–12 场景用例（覆盖 4 模式 + 降级/诚实/记忆恢复/安全）+ 20 条触发/非触发查询；**不加载新 skill 跑基线**，记录失败模式（RED） | 基线失败清单落盘；触发基线命中率 |
| **P2 MVP 闭环**（1–2d） | `learn-loop/` 最小可用 | `SKILL.md` + diagnosis/planning/tutoring/practice/assessment/memory + templates + validate 脚本；用"零基础 4 周 Python"跑通 2–3 轮 | 能产出合规 workspace；评估能区分"掌握/部分/未掌握"；新会话可恢复 |
| **P3 融合增强**（1–2d） | 融合特性全上 | SVG 分步图（visuals）；错题本/间隔复习/导图；L1/L2/L3 记忆与检索；critic/validator 出题；可选 PDF/LaTeX、阅读端 | 特性在场景中看得出来；无 LaTeX/浏览器时降级正常 |
| **P4 评测与打磨**（1d） | 评测报告 | skill-creator 有/无对照（并行、记录 pass rate、token、耗时）；writing-skills 压力场景补洞；description 优化；rubric 打分 | 场景通过≥90%，触发命中≥90%，无证据造假；复盘迭代至少 1 轮 |
| **P5 发布与试学**（0.5–1d + 1 周试学） | README、LICENSE、CHANGELOG、示例 workspace；安装到 DSH | `npx skills init` / 手动安装到 `~/.dsh/skills/learn-loop` 或 `npx skills add`；真机试学一周，按 `records/` 修 | 真机连续 5 天可用；用户确认体验 |

**验收总标准**（P4 前必须满足）：
1. 三个端到端场景通过：① 零基础 4 周 Python；② 30 天考试冲刺；③ 15 分钟单课"Python 装饰器"（另加 1 个项目实操）。
2. 触发测试 ≥20 条，命中率 ≥90%。
3. 诚实性：任何"已掌握"必有证据或标"待验证"；不编造来源/链接；引用可溯源。
4. 跨会话恢复：新会话一句话能读出状态并给"下一步"。
5. 降级：无 LaTeX、无网络、无浏览器时流程仍完整。
6. 上下文预算：SKILL.md ≤200 行；references 单文件 ≤250 行、按需加载；单轮不加载超过 2 个 references。
7. 安全：外部下载/执行的代码必须经用户确认；数据只写项目 `study/` 与可选 `~/.learn-loop/`。

---

## 7. 风险与规避

- **范围膨胀**（StudyMate 有 12 角色）：角色写进 references 而非主文件；核心循环最小化；每加一个特性必须有对应评测用例。
- **平台绑定**：主流程零专属工具依赖；验证靠文件字段检查 + 可选 shell 脚本。
- **"假掌握"**：把证据等级写死进 assessment；出题独立于讲解；validator 不过就打回。
- **体验负担**：一次一问；单课 15–30 分钟；每轮一个"下一步"；不一次抛出整份计划压垮学员。
- **内容安全/版权**：来源页记录 + 引用规范；不整段复制受版权保护内容；引用用户本地资料遵循只读。
- **模型差异**：不同 agent 能力不同，SKILL.md 用短指令 + 明确检查点，不依赖模型悟性。

---

## 8. 待确认（开始开发前）

1. 名称：`learn-loop`（学环）可以吗？还是你有偏好的名字。
2. 平台：只做 DSH，还是同时兼容 Claude Code / Codex（推荐后者，成本不高）。
3. 现在是否安装 `skill-creator`、`writing-skills`、`test-driven-development`、`writing-great-skills`（全局还是项目内）？
4. 首版范围：先 MVP（P0–P2）还是一步到 P3（含 SVG 图解/错题本/记忆）？推荐先 MVP 再增强——这样每步都有可验证的评测。

---

## 9. 来源（访问于 2026-12-21）

- StudyMate：<https://github.com/Miaotofu01/Study-Mate>（SKILL.md 文件树经 GitHub API 读取：learning-system、learning-discovery、curriculum-designer、learning-coach、practice-evaluator、experiment-course-designer、evidence-check、record-keeping 等）
- Good Learning：<https://github.com/yoli-mi/good-learning>（根目录 SKILL.md；references/prepare-and-plan.md、daily-study.md）
- Vibe Learning：<https://github.com/kyonefq/vibe-learning>；本机 `%USERPROFILE%\.dsh\skills\vibe-learning\SKILL.md`
- DeepTutor：<https://github.com/HKUDS/DeepTutor>；论文 <https://arxiv.org/abs/2604.26962>
- skills.sh 开发技能页：<https://www.skills.sh/anthropics/skills/skill-creator>、<https://www.skills.sh/obra/superpowers/writing-skills>、<https://www.skills.sh/obra/superpowers/test-driven-development>、<https://www.skills.sh/mattpocock/skills/writing-great-skills>、<https://www.skills.sh/vercel-labs/skills/find-skills>
- skills.sh 学习类长尾：<https://www.skills.sh/bevibing/tutor-skills/tutor>、<https://www.skills.sh/janestreet/agent_skills/socratic-tutor> 等（安装量见 §1）
