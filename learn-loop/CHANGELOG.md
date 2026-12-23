# Changelog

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
