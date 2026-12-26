# 发布到 SkillHub（learn-loop v1.1.0）

产物：

| 文件 | 用途 |
|---|---|
| `learn-loop-1.1.0.zip` | **上传到 SkillHub 的包**（v1.1：图有编号 + 答题表 + 校验 R1–R13；SKILL.md 在 zip 根目录） |
| `learn-loop/` | 同内容文件夹（发布页可选“选择文件夹”上传） |
| `learn-loop-icon.png` | 可选头像（512×512 PNG；暖纸底 + 用户设计的 ∞ 循环 Logo + 宋体“学环 LearnLoop”字标） |
| `logo-source.png` | 用户设计的 Logo 原图（1536×1024 透明底） |
| `learn-loop-logo.png` | 裁切后的 Logo 透明底（1202×639），供头像与分享图脚本使用 |
| `build_publish.py` | 生成 `learn-loop/` 与 zip，并校验发布规则 |
| `make_icon.py` | 生成头像（需要 Pillow、numpy、Noto Serif SC 与 `learn-loop-logo.png`） |
| `make_share.py` | 生成竖版海报与 GitHub 社交预览图（需要 Pillow、numpy、qrcode，与头像同一视觉体系） |

> `learn-loop/` 源包 frontmatter 保持 `name` + `description`（DSH 触发评测基于它）；
> `publish/learn-loop/` 是衍生物，只多了 SkillHub 要求的元数据：
> `slug`、`displayName`、`version`、`summary`、`tags`、`license`。
> `name` 与 `description` 逐字节不变，其余文件与源包哈希一致。

## 发布页逐项填写

| 字段 | 填写内容 |
|---|---|
| Skill 文件 | 选择 `publish\learn-loop-1.1.0.zip`（或文件夹 `publish\learn-loop`） |
| Slug | `learn-loop` |
| 显示名称 | `学环 LearnLoop` |
| 图标 | 上传 `publish\learn-loop-icon.png`（或选预设图标） |
| Skill 概述 | 见下方「概述文案」 |
| 分类标签 | 一级 `教育学习`；二级看下拉里最接近的（如学习辅导/学习计划/考试冲刺/技能学习），最多 3 个；选填 |
| 描述 | 见下方「描述文案」 |
| 版本号 | `1.1.0` |
| 变更说明 | 见下方「变更说明」 |

先上传 Skill 文件；如果表单随后自动带出 Slug/显示名称/版本/描述，按上表核对（以本表为准）。

### 概述文案

> 把任何学习请求变成可续学的闭环：先诊断、再规划，分步讲解与练习，用证据判断是否真的学会；图带编号、题写进答题表（填好保存→AI 读表批改），错题、误解与进度自动记进 study/ 学习档案，换会话一句话就能续学。支持 quick（限时讲透一个概念或一道题）、exam（考试冲刺）、skill（几周学会一项技能）、project（边做项目边学）四种模式。

### 描述文案

> learn-loop（学环）把“学”变成一个能持续转动的闭环：诊断起点 → 给出可执行的计划 → 每次只讲一小步并配上可以动笔做的题 → 按证据判断掌握程度 → 把错题、误解与进度写进 study/<学科>/ 学习档案 → 到点做延迟重测与复习。
>
> 不绑定模型或平台，纯文件 + 对话即可工作，换 Agent、换会话也能接着学；所有学习记录都是普通 Markdown，随时可读可改，并可配合包内 validate_workspace.py 校验学习档案。
>
> 适用场景：
> - 零基础入门一门技能（编程、语言、学科知识等），想要一份真正能执行的计划
> - 有截止日期的考试冲刺：诊断卷、计划表、错题本、模拟卷
> - 20 分钟讲透一个概念或一道题，顺手把薄弱点记下来
> - 边做一个真实项目边学（如“一个月做出一个能跑的爬虫”）
> - 已有学习档案，随时“继续学”“复习”“开始延迟重测”
>
> 不会把没做过的题标成“已掌握”，口头自述只记为待验证。
>
> v1.1 新增：每题写进练习文件的「答题表」，填好保存后回一句「读答案表」即可一次批改（不会覆盖你填的答案）；所有图都有编号和 ①②③ 标号、看图要点，执行顺序与数值以真实运行/推导为准。

### 变更说明

> v1.1.0（图有编号 + 答题表）：① 编号图解（R12）——图块必须有 `**图 N｜标题**`（同文件从 1 连续）+ ①②③ 标号 + 正文引用 + 看图要点；② 答题表（R13）——`## 答题表（在这里填写）` 表头 `| 题号 | 我的答案 | 备注 |`，填好保存后回「读答案表」一次批改、结果追加到 `## 作答与评估`、不覆盖用户填写内容；③ 校验器升 R1–R13、60 个单元测试；④ 新增 C6 读答题表批改评测场景；⑤ 修正真实使用中“图不准确、没标号”“问答来回麻烦”的问题。

## 已核对的发布规则（2026-12-21）

- SKILL.md frontmatter 必填：`slug`（kebab-case，2–128 字符，全网唯一）、`version`（合法 SemVer，如 `1.0.0`）、`displayName`；建议 `summary`、`description`、`tags`、`license`、`homepage`。
- 上传要求：压缩包/文件夹内包含 SKILL.md，文件数 ≤ 200，总大小 ≤ 10 MB。
- 发布后进入审核（`pending_review`），审核通过后展示在 SkillHub 技能广场。
- 网页表单适合一次性发布；以后更新版本：改 `build_publish.py` 里的 `VERSION`、同步 `learn-loop/CHANGELOG.md`、重跑 `python publish/build_publish.py`、上传新 zip（slug 不变）。
- 若表提示 Slug 被占用：备选 `learn-loop-tutor`、`learn-loop-ai`、`learnloop`——同时改 `build_publish.py` 的 `SLUG` 后重新生成 zip。
- **文件类型白名单**：SkillHub 服务端只接受白名单扩展名（`.md` `.txt` `.json` `.yaml` `.yml` `.html` `.css` `.csv` `.pdf` `.toml` `.xml` `.ini` `.cfg` `.env` `.js` `.ts` `.py` `.sh` `.bat` `.ps1` `.png` `.jpg` `.svg` `.docx` `.xlsx` `.pptx` 等）；**无扩展名文件（如 `LICENSE`）不在白名单，会被判为“不允许的文件类型”**。因此本包的许可证已改为 `LICENSE.md`，`build_publish.py` 在打包前会检查所有文件扩展名，不合规则直接报错。
- 若仍提示“不允许的文件类型”，看报错中是否带具体文件名/目录名：多为包内混入无扩展名文件、`.git`/缓存目录或二进制媒体；用 `build_publish.py` 重新生成后重传即可。

## 本地重新生成

```powershell
python publish\build_publish.py   # 生成 publish/learn-loop/ 与 publish/learn-loop-1.1.0.zip
python publish\make_icon.py       # 重新生成头像（需要 Pillow + numpy + Noto Serif SC + learn-loop-logo.png）
python publish\make_share.py      # 生成分享海报与 GitHub 社交预览图（需要 Pillow + numpy + qrcode）
```

> 视觉（2026-12-26 更新）：Logo 换成用户设计的「∞ 循环 + 箭头 + 上升曲线」渐变标（蓝 → 青 → 绿），头像、海报、GitHub 社交预览统一为「暖纸 + 设计 Logo + 宋体 + 品牌渐变细线」。改头像后记得到 SkillHub 重新上传头像；分享图改动后在 GitHub 仓库 Settings → Social preview 重新上传。

## 分享物料

- `learn-loop-share.png`：1080×1440 竖版海报（暖纸 + 设计 Logo + 宋体 + 品牌渐变细线），含 GitHub 仓库二维码、安装命令、四个卖点与 Star / 收藏引导，适合朋友圈/群聊/小红书。
- `learn-loop-social-preview.png`：1280×640 GitHub 社交预览图（同风格），在仓库 Settings → Social preview 手动上传。
- 分享文案与“引导 Star / 收藏”话术见仓库根目录 [SHARE.md](../SHARE.md)。
