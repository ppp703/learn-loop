# ai-learning-skill（LearnLoop 项目）

<p align="center">
  <img src="publish/learn-loop-social-preview.png" alt="学环 LearnLoop — 让 AI 真正把你教会，还记住你学到哪儿" width="100%">
</p>

一个面向 AI 辅助学习的 skill 开发项目：调研市面主流学习类 skill/工具 → 总结共性 → 融合设计 → 按 TDD/评测驱动开发 → 安装为可用技能。

```
ai-learning-skill/
├── DESIGN.md          # 设计文档：四家调研、共性对照、learn-loop 设计、开发技能、实施路径、验收
├── IO-AND-DIFF.md     # 输入/输出契约、学习档案结构、与主流学习 skill 的差异
├── SPEC.md            # 开发规格：工作区契约、R1–R13 校验规则、评测口径、决策记录
├── learn-loop/        # ★ 可安装的技能包（SKILL.md + references + templates + scripts + tests + docs）
├── examples/          # 示例学习档案（python-decorators：图 + 答题表 + 评估）
├── evals/             # 场景用例 C1–C6、触发集、rubric、基线/迭代运行记录、校验脚本
├── publish/           # SkillHub 发布产物：learn-loop-1.1.0.zip、发布用副本、头像、分享海报、生成脚本与填写说明
├── PROMOTION.md       # 推广方案：定位/差异点/渠道/内容日历/指标/素材清单
└── SHARE.md           # 分享文案库：私聊/群聊/朋友圈/小红书/长文 + 引导对方 Star / 收藏的话术
```

## 发布到 SkillHub

```powershell
python publish\build_publish.py   # 重新生成 publish/learn-loop/ 与 publish/learn-loop-1.1.0.zip
```

发布页填写见 [publish/README.md](publish/README.md)（Slug、概述、描述、变更说明等文案已备好）。

## 分享给朋友

文案、海报和“让对方 Star / 收藏”的话术见 [SHARE.md](SHARE.md)：

- 竖版海报（含 GitHub 仓库二维码）：`publish/learn-loop-share.png`
- GitHub 社交预览图：`publish/learn-loop-social-preview.png`（仓库 Settings → Social preview 手动上传）
- 重新生成：`python publish/make_share.py`

如果这个项目对你有用，欢迎在 GitHub 点个 ⭐ Star，或在 [SkillHub](https://skillhub.cn/skills/user_d6716eda/learn-loop) 页面点「收藏」。

## 在 GitHub 上

仓库：<https://github.com/ppp703/learn-loop>（MIT，默认分支 `main`）

安装技能（`learn-loop/` 目录就是技能包本体）：

```powershell
# 方式一：skills CLI（自动识别仓库里的 learn-loop/SKILL.md）
npx skills add ppp703/learn-loop -g --agent claude-code

# 方式二：手动复制到各 Agent 的 skills 目录
Copy-Item -Recurse "learn-loop" "$env:USERPROFILE\.dsh\skills\learn-loop"
Copy-Item -Recurse "learn-loop" "$env:USERPROFILE\.claude\skills\learn-loop"
Copy-Item -Recurse "learn-loop" "$env:USERPROFILE\.agents\skills\learn-loop"
```

## 快速开始

```powershell
# 安装到 DSH（主）与跨 Agent 目录
Copy-Item -Recurse "learn-loop" "$env:USERPROFILE\.dsh\skills\learn-loop"
Copy-Item -Recurse "learn-loop" "$env:USERPROFILE\.claude\skills\learn-loop"
Copy-Item -Recurse "learn-loop" "$env:USERPROFILE\.agents\skills\learn-loop"
```

然后直接说：“零基础想学 Python，4 周内能自己写个小爬虫，你安排吧” 或 “继续学我的 Python”。

## 文档导航

- 为什么做、融合了什么：[DESIGN.md](DESIGN.md)
- 用户要输入什么、能得到什么、差异点：[IO-AND-DIFF.md](IO-AND-DIFF.md)
- 文件契约与校验规则：[SPEC.md](SPEC.md)
- 技能使用说明：[learn-loop/README.md](learn-loop/README.md)
- 评测用例与 rubric：[evals/rubric.md](evals/rubric.md)、[evals/cases/](evals/cases/)
- 评测运行记录：[evals/runs/](evals/runs/)
- 推广方案与素材清单：[PROMOTION.md](PROMOTION.md)
- 示例学习档案：[examples/python-decorators/](examples/python-decorators/)

## 开发方法（2026-12-21 安装）

`skill-creator`（anthropics/skills）、`writing-skills`、`test-driven-development`（obra/superpowers）、`writing-for-agents`（mattpocock/skills，`writing-great-skills` 的官方后继）。

流程：先写基线（无 skill）暴露失败 → 写最小 skill → 有 skill 对照评测 → 触发集测 description → 打包安装。

## 交付状态（2026-12-21 v1.0.0；2026-12-26 v1.1.0）

- `learn-loop` 已完成并安装（`~/.dsh/skills/learn-loop`、`~/.claude/skills/learn-loop`、`~/.agents/skills/learn-loop`），DSH 技能目录可见。
- v1.0 评测：无 skill 基线 0/5 建档、0/5 结尾「下一步」行；with-skill 5 个场景 **55/55 断言通过**，validator 5/5 零错误；C5 硬门槛全过；触发近似 20/20（负例 0 误触发）。详见 [evals/runs/README.md](evals/runs/README.md)。
- **v1.1（2026-12-26，来自用户真实反馈）**：编号图解（`**图 N｜标题**` + 图内 ①②③ + 正文引用 + 看图要点，R12）+ 答题表（`## 答题表`，填好保存后回复「读答案表」一次批改、不覆盖用户填写内容，R13）；校验器 R1–R13；**60 个 unittest**；新增 C6 场景；评测见 `evals/runs/v11-targeted/README.md`。
- 推广：见 [PROMOTION.md](PROMOTION.md)（定位/差异点/渠道/内容日历/指标）。
- 品牌视觉（2026-12-26 更新）：Logo 采用用户设计的「∞ 循环 + 箭头 + 上升曲线」渐变标（蓝 → 青 → 绿，源文件 `publish/logo-source.png`，透明裁切 `publish/learn-loop-logo.png`）；`publish/` 下头像、竖版分享海报、GitHub 社交预览图统一为「暖纸 + 设计 Logo + 宋体 + 品牌渐变细线」；生成脚本为 `publish/make_icon.py` 与 `publish/make_share.py`。
- 待你验收：在新会话说“零基础想学 Python，4 周内能自己写个小爬虫，你安排吧”试学；详见 [learn-loop/README.md](learn-loop/README.md)。
