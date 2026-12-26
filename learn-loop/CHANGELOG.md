# Changelog

## v1.1.0 — 2026-12-26

来自真实使用反馈的两项体验升级 + 亮点/宣传升级：

- **编号图解（R12）**：所有 Mermaid / ASCII 图块必须带 `**图 N｜<标题>**`（同文件从 1 连续）、图内 ①②③ 标号、正文用「图 N 的 ②」引用、图后写看图要点；执行顺序/数值以真实运行或逐行推导为准（拿不准改用编号步骤列表）。`references/visuals.md` 重写；`templates/lesson.md` 增图规范；fixture `lessons/02-decorators.md` 加示例图。
- **答题表（R13）**：出题默认写进练习文件的 `## 题目` + `## 答题表（在这里填写）`（表头 `| 题号 | 我的答案 | 备注 |`，每题一行；代码/长答案写 `### Qn` 子块）。用户填完保存后回复「读答案表/填好了/答完了/批改」，AI 一次读表批改、在 `## 作答与评估` 追加评估块，**不覆盖用户填写内容**；空白/占位算未作答；有答题表时评估区可空（R6 放宽）、无答题表旧格式仍合法。`references/practice.md` 重写；`tutoring.md`/`assessment.md`/`memory.md`/`review.md`/`output.md`/`SKILL.md` 同步；`templates/practice.md` 重写。
- **校验器**：R1–R13（新增 R12 图解、R13 答题表；R6 放宽）；`tests/` 60 个 unittest（原 45 + R12 9 + R13 6，先红后绿）；fixture 两个（python-decorator 更新、python-answer-sheet 新增）均 0 errors。
- **评测**：新增 C6 读答题表批改场景与 fixture；rubric 升 v1.1（C1–C5 追加图/答题表断言、新增 C6-1..C6-6）；`evals/check_generic.py` 增加 v1.1 统计。
- **文档**：SPEC v1.1（§3.2 图/答题表、§3.4 R12/R13/R6、§7 变更）；README/CHANGELOG/发布脚本版本 1.1.0；宣传素材更新。

## v1.0.0 — 2026-12-21

首个交付版本：

- `SKILL.md`：路由（quick / exam / skill / project）、0→7 状态机、加载地图、7 条红线、完成前检查清单、常见跑偏对照（91 行 / 8.3 KB）。
- `references/`：diagnosis、planning、tutoring、visuals、practice、assessment、memory、review、output（9 个按需加载文件）。
- `templates/`：profile、knowledge-list、plan、lesson、practice、record、error-book、misconceptions、sources、glossary（10 个骨架）。
- `scripts/validate_workspace.py`：11 条规则（R1–R11）的纯标准库校验器，支持 `--json`；`tests/` 45 个 unittest（先测后写，RED→GREEN）。
- 文档：`README.md`、`SPEC.md`、`LICENSE.md`（MIT）、`evals/`（用例 + 触发集 + rubric）。
- 评测结果（2026-12-21，DSH subagent）：
  - 无 skill 基线：5 个场景中 0 个建立可校验档案、0 个有结尾「下一步：」行；续学场景自造状态词 `部分掌握（维持）` 且部分掌握行仅 F-口头确认（校验报 R6/R7/R11）。
  - with-skill iteration-1：5 个场景 **55/55 断言通过**，validator 均 0 errors；C5 硬门槛六条全过（K03 保持部分掌握、E01/E02 保持待复习、自述如实记 F、照常推进第 03 课、给 1 分钟可选验证、无伪造）。
  - 触发近似评测：2 个独立评审 20/20 正确（10 正命中、10 负不误触发）。
- 两处实现补充（已回写 SPEC）：R1 要求 `records/` 至少一条 `YYYY-MM-DD.md`；R1 兼查 sources 表头/数据行与 glossary 标题。
- 已知限制：评测为单轮子 agent 模拟；C3/C4 子 agent 把 answer 写到 `work/outputs/`（提示层问题，非 skill 缺陷）；用户可见文案避免内部术语（如“skill 模式”）留作 iteration-2 候选。
