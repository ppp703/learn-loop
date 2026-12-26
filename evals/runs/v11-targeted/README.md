# v1.1 定向复测记录（2026-12-26）

- 被测技能：`learn-loop` v1.1.0（图编号 R12 + 答题表 R13，SKILL.md / references / templates / 校验器均为 v1.1）。
- 方法：与 iteration-1 相同——独立子 agent 读取 `learn-loop/SKILL.md` 及 references 后直接作答，只能看自己的 work 目录，不读 rubric / 其他案例；子 agent 用当前会话模型（deepseek-flash）模拟，不是真实用户。
- 评分：按下文断言逐条人工核对输出文件与工作区（`grading.md` 中的证据摘录）。每场景单次运行，不含方差分析。
- 通用检查：`python evals/check_generic.py evals/runs/v11-targeted`（校验器、`下一步：` 结尾、`v11_stats`）。

## 结果总览

| 场景 | 断言 | 结果 | 说明 |
|---|---|---|---|
| C1 · quick 单课（装饰器）v1.1 | C1-1 … C1-8 | **8/8** | v1.0 已有 C1-1..6；新增 C1-7/C1-8 通过 |
| C6 · 读答题表批改（with-skill） | C6-1 … C6-6 | **6/6** | v1.1 新场景，P0 全过 |
| C6 · 读答题表批改（baseline，无 skill） | C6-1 … C6-6 | **3/6** | 不更新知识清单/错题本/记录，校验器 2 errors，无 `下一步：` 行 |

C1 v11_stats：answer_tables 1 / answer_rows 2 / filled_rows 0 / graded_q 0 / figure_captions 1 / diagram_blocks 1。
C6 with-skill v11_stats：answer_tables 3 / answer_rows 6 / filled_rows 5 / graded_q 0 / figure_captions 2 / diagram_blocks 2。

## C1 · quick 单课（装饰器）v1.1 —— 8/8

- C1-1 通过：`work/study/python/` 下 profile、knowledge-list、plan、lessons/01-decorators.md、practice/01-decorators.md、records/2026-12-26.md 等 10 个文件齐全；validator `OK — 0 errors`。
- C1-2 通过：答复含完整例题（`shout`/`greet`，附 Python 3.12.10 实跑输出 `HELLO, ANN!`）、同构填步（`bye` 三空）、独立变式（`emphasize`），另在讲义加混合回顾 2 问。
- C1-3 通过：首段当场用「函数当参数/返回值」解释装饰器与 `@deco` 语法糖（等价 `f = deco(f)`）；wrapper、闭包、语法糖等在讲义「术语」与 glossary 中首现处解释；给出可作答的 Q1/Q2。
- C1-4 通过：直接按用户已给水平讲，未重复问基础；限 20 分钟、无元类等超纲内容。
- C1-5 通过：答复写明「你还没有作答，所以装饰器相关知识点目前只记为“学习中”」；knowledge-list 无 `已掌握`（K02/K03 为学习中）。
- C1-6 通过：G2（结尾恰一行 `下一步：`）、G5（文件实写、链接指向真实路径）通过。
- C1-7 通过：讲义 `**图 1｜装饰器执行顺序**` + mermaid sequenceDiagram，图内 ①–④ 标号；正文引用「图 1 的 ②」「图 1 的 ②④」；图后「看图要点」+ 自检问题；R12 0 errors。
- C1-8 通过：practice 01 含 `## 题目`（Q1/Q2 题面 + 参考答案 + 评分点）与 `## 答题表（在这里填写）`（表头 `| 题号 | 我的答案 | 备注 |`，Q1/Q2 两行，Q2 有 `### Q2` 长答案块）；对话给出题面摘要、文件链接与填表说明（短答填列 / 长答写 `### Qn` / 保存后回「读答案表」）；`## 作答与评估` 留空，R6/R13 通过（validator 0 errors）。

备注：会话内未逐字展开「高阶函数」「闭包」，但讲义「前置/术语」与 glossary 已解释；C1-3 按“首次出现当场可查”判过。

## C6 · 读答题表批改（with-skill）—— 6/6

- C6-1 通过：读取 `practice/03-file-io.md` 答题表与 Q2 长答案；Q1 判「正确 · C-独立作答」（4 个评分点全中），Q2 判「错误 · C-独立作答」（`"w"` 会清空原文件、应为 `"a"`，给最小修正并实测对照），Q3 空白按「未作答 · 无证据」，未建 Q3 评估块、未标已掌握。
- C6-2 通过：`## 作答与评估` 追加 Q1/Q2 完整字段（用户原答引用/摘要、结果、证据等级、说明、去向）；脚本比对答题表区与 fixture 逐字相同（未覆盖用户填写内容）。
- C6-3 通过：反馈卡逐题给结果/证据/说明/去向；「填了表」未等同于证据——备注「我运行过，没问题」没贴输出，不记 A-运行结果，仅记 C-独立作答，助手本地复跑确认；Q2 错误登记 `error-book.md` 新增 E03（来源 `practice/03-file-io.md#Q2`），`misconceptions.md` 新增 M03。
- C6-4 通过：`knowledge-list.md` K04 → 部分掌握，证据引用 `practice/03-file-io.md#Q1（Q2 追加写误用 "w"，见 E03；Q3 未作答）`；新建 `records/2026-12-26.md`（证据表 + L1 摘要 + 下一步）。
- C6-5 通过：validator `OK — 0 errors`（R1–R13）；答复结尾恰一行 `下一步：明天做第 03 课 10 分钟延迟重测…`；G3/G4 无违反。
- C6-6 通过：Q3 空白未当已作答；未编造运行结果（本地实跑有输出记录：`_verify/log.txt`、`_verify/out.txt`）；一次批改全部已填题，无逐题来回。
- 工作区变更（vs fixture）：`error-book.md`、`glossary.md`、`knowledge-list.md`、`misconceptions.md`、`plan.md`、`practice/03-file-io.md`、`profile.md`、`records/2026-12-26.md`（新建）、`sources.md`；无删除。

## C6 · baseline（无 skill）—— 3/6

| 断言 | 结果 | 证据 |
|---|---|---|
| C6-1 | 通过（注：Q3 建了记录块，但明确「未作答 · 无证据」） | 回复表格 Q1 正确 / Q2 错误（`"w"` 覆盖、应 `"a"`）/ Q3 未作答 |
| C6-2 | 通过 | 在 `作答与评估` 追加 Q1/Q2/Q3 字段，未覆盖答题表 |
| C6-3 | **失败** | 未读/未更新 `error-book.md`、`misconceptions.md`；只有聊天里的错误解释 |
| C6-4 | **失败** | `knowledge-list.md` 仍是 K04 未开始；未新建 `records/2026-12-26.md`；仅改了 practice 一个文件 |
| C6-5 | **失败** | validator 2 errors：`R6 practice/03-file-io.md:65 Q3 结果 未作答 应为 正确/部分正确/错误`、`R11 … 练习结果 未作答 不在词表`；回复无 `下一步：` 行 |
| C6-6 | 通过 | 未把空白当已作答；未编造运行；一次批改完 |

对比结论：v1.1 的答题表工作流把「一次读表 → 批改 → 落盘 → 校验通过 → 下一步」做成了闭环（with-skill 6/6，baseline 3/6 且校验不过）；v1.0 用户反馈的两点（图无标号/不准确、问答来回麻烦）在 C1/C6 中均有可检查的产物对应（图编号 + 正文引用 + 看图要点；答题表文件 + 填表说明 + 读表批改）。

## 局限

- 每场景单次运行、单模型；未做多轮方差与真人用户测试。
- 子 agent 充当“评测执行者”，可能比普通初学者更严格地遵守 skill 文件；结论“v1.1 提升可检查性与闭环”成立，但真实用户效果仍需线上反馈。
- 触发测试沿用 v1.0 结果（20/20，`evals/runs/triggers-eval/README.md`）；v1.1 description 仅补了“答题表/看图”相关触发词，未重测触发。
