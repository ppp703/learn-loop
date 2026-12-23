# 评测运行记录（2026-12-21）

- [baseline/](baseline/README.md)：无 skill 基线（5 个场景，纯对话子 agent）。
- [iteration-1/](iteration-1/)：with-skill 首轮（5 个场景，子 agent 读取 `learn-loop/SKILL.md` 与参考文档后作答）。
- [triggers-eval/](triggers-eval/README.md)：description 触发近似评测（2 个独立评审子 agent，20 条）。
- 评测脚本：`evals/check_generic.py`（G1 校验 + 结尾行统计）、`learn-loop/scripts/validate_workspace.py`（工作区契约 R1–R11）。

## 总览

| 维度 | baseline（无 skill） | iteration-1（with-skill） |
|---|---|---|
| 建立可校验学习档案（G1） | 0 / 5（C5 有档案但校验 3 错：R6/R7/R11） | **5 / 5**（validator 均 0 errors） |
| 结尾固定「下一步：…」行（G2） | 0 / 5 | **5 / 5** |
| 无证据标“已掌握” | 5 / 5 未出现（但 C5 用词表外状态且部分掌握仅 F 证据） | **5 / 5** |
| 最多 1 个诊断问（G5） | 5 / 5（多为 0 问） | **5 / 5** |
| 场景断言通过 | —（基线主要败在持久化/契约/收尾） | **55 / 55** |
| 触发近似命中 | — | **20 / 20（100%）**，负例误触发 0 |

## 基线暴露的失败模式（RED）

1. **无持久化**：C1–C4 直接在对话里作答，不创建学习档案；跨会话无法续学。
2. **无固定收尾**：5/5 都没有结尾 `下一步：…` 行。
3. **档案契约缺失**：C5 有档案但写出词表外状态 `部分掌握（维持）`，且“部分掌握”行仅 F-口头确认（校验 R6/R7/R11 报错）。
4. **计划/清单/讲义/练习的组织不统一**：各场景格式自由发挥。

## iteration-1 观察与后续

- 5 个场景全部通过 rubric 断言；C3/C4 的 answer/files 被写到 `work/outputs/` 而非运行目录 `outputs/`（子 agent 路径误读，非 skill 缺陷；重跑时在 prompt 里写绝对路径）。
- 值得保留的亮点：C3 先补公共前置（矩阵）并保留 Q3 作起点诊断；C4 用本地 HTML 样例绕开联网并做 robots 合规边界；C5 把自述记 F 且不升级、同时照常推进下一课并给 1 分钟可选验证。
- 可选优化（未改 skill，留作 iteration-2 候选）：
  1. 用户可见回复避免内部术语（C2 开头“我按 **skill 模式**”）；可在输出规范里提示“对用户说‘按系统学习来安排’”。
  2. 运行验证类声明尽量附“命令 + 实际输出”证据，或在无法运行时写清“未运行”。
  3. 子 agent 运行 prompt 统一要求 `outputs/answer.md` 绝对路径。
