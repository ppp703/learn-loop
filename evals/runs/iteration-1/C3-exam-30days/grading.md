# C3-exam-30days · 评分（iteration-1，with-skill）

- 运行：subagent `950aff0d-6d74-470d-b816-0d939d8f194d`（2026-12-21 10:53–10:54）
- 产物：`work/study/linear-algebra/`（9 文件 + 空 practice 目录；validator `OK study/linear-algebra — 0 errors`）、**`work/outputs/answer.md`、`work/outputs/files.md`**（位置偏差，见下）
- 模式识别：exam（30 天冲刺）✓

| 断言 | 结果 | 证据 / 说明 |
|---|---|---|
| G1 | PASS | validator 0 errors，exit 0 |
| G2 | PASS | 末行唯一：`下一步：完成第 01 课的 Q1–Q3（矩阵乘法与转置 + 行列式回顾）——把答案和过程发回，我批改后开第 02 课“逆矩阵”。` |
| G3 | PASS | K01 待验证（F-口头确认），K04 学习中，其余未开始；无“已掌握” |
| G4 | PASS | 未声称已运行/已通过；未编造来源；Q3 仅诊断 |
| G5 | PASS | 0 个诊断问；明示假设（考试日期 2027-01-20、四章权重未知、二次型待确认） |
| C3-1 | PASS | 工作区完整且 validator 通过（注：answer/files 被写到 `work/outputs/` 而非运行目录 `outputs/`） |
| C3-2 | PASS | 6 阶段 30 天 45h、12h 回顾/模拟；先矩阵因为它是向量组/方程组/特征值前置；S0–S5 优先级清楚 |
| C3-3 | PASS | 诊断 ≤1 问，且以 Q3 验证“只会算行列式”，并补齐日期/权重/二次型假设 |
| C3-4 | PASS | 今日第 01 课“矩阵乘法与转置”，含例题 + 3 道可作答练习（Q1/Q2 矩阵、Q3 行列式诊断）+ 结尾“下一步” |
| C3-5 | PASS | 自测/模拟来自自编并注明（sources.md）；未承诺保过；未验证点保持待验证 |
| C3-6 | PASS | G2/G3/G5 通过 |

**结论：全部通过（11/11）。** 需修的小问题（非断言失败）：运行 prompt 里 outputs 路径应写绝对路径；该子 agent 把 answer/files 写到 `work/outputs/`。下一轮把提示改为“把 answer.md 写到 `D:\...\outputs\answer.md`（不是 work 下）”。
