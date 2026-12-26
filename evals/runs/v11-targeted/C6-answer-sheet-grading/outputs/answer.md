第 03 课「文件读写」答题表已批改完：Q1 正确，Q2 追加写模式错，Q3 空白按未作答。你填的表格和长答案保持原样，评估追加在练习文件末尾。

**反馈卡**

- **Q1 ✅ 正确 · C-独立作答** — 证据：[practice/03-file-io.md](study/python/practice/03-file-io.md#Q1)。`"w"` 模式、`encoding="utf-8"`、with 自动关闭、逐行 `strip()` 四个评分点全中。备注只说“运行过，没问题”、没贴真实输出，所以不按 `A-运行结果` 记；我在本地复跑了你的代码，输出 `hello` / `world`，写法无误。
- **Q2 ❌ 错误 · C-独立作答** — 证据：[practice/03-file-io.md](study/python/practice/03-file-io.md#Q2)。最小修正：把打开模式换成 `"a"`。`"w"` 会清空原文件再写，`"a"` 才保留原内容并在末尾追加；with、encoding、`"done\n"` 换行这些部分都对。我实测：原文件有 old-content 时，`"w"` 跑完只剩 done，`"a"` 跑完两行都在。
- **Q3 — 未作答 · 无证据**：`count_lines` 留白，本轮不判对错，已记入下一次重测。

**状态变化**：K04 文件读写：未开始 → 部分掌握（C-独立作答）。

**文件更新**：[practice/03-file-io.md](study/python/practice/03-file-io.md)（只追加「作答与评估」）、[knowledge-list.md](study/python/knowledge-list.md)（K04）、[error-book.md](study/python/error-book.md)（新增 E03）、[misconceptions.md](study/python/misconceptions.md)（新增 M03）、[records/2026-12-26.md](study/python/records/2026-12-26.md)（新建）、[plan.md](study/python/plan.md)（U3 改为进行中）、[profile.md](study/python/profile.md)、[glossary.md](study/python/glossary.md)、[sources.md](study/python/sources.md)。工作区校验：0 errors。

下一步：明天做第 03 课 10 分钟延迟重测（Q2 追加写变式 + Q3 count_lines）——回复“开始延迟重测”。
