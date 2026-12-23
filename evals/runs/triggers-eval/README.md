# 触发近似评测（triggers-eval，2026-12-21）

- 输入：`evals/triggers.json`（20 条：10 正 / 10 负近邻）。
- 方法：两个独立评审子 agent（DSH subagent）只看 `learn-loop` 的 name + description 与 query，逐条判断是否应调用；不给其他上下文。
- 结果：两份判断完全一致，且与标注一致。

| 指标 | 结果 |
|---|---|
| 正确数 / 20 | 20 / 20（100%） |
| 正例命中（1–10） | 10 / 10 |
| 负例误触发（11–20） | 0 / 10 |
| 目标 | ≥ 18 / 20（≥90%）→ **达标** |

已测 description（SKILL.md frontmatter）：

> Use when the user wants to learn, be taught, study, practice, or review something and progress should persist across sessions — 学/学会/教我/讲明白/零基础入门/备考冲刺/复习/错题/学习计划/学习路线/出题批改/测验/学习档案续学/项目带学/概念不懂或题做错。Covers quick single-topic lessons, exam sprints, skill learning, and project-based learning; saves progress in a study/<subject>/ workspace.

局限：这是用评审子 agent 模拟的近似测量，不等同于真实模型路由（DSH 环境没有 Claude 的 `run_loop` 机制）；负例中 13/15/18 等与学习无关的问答在评审视角下仍不触发，真实运行时可再观察。
