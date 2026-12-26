# 练习 03 · 文件读写
- 日期：2026-12-26
- 关联课次：lessons/03-file-io.md
- 知识点：K04

## 题目
### Q1（K04 · 基础 · 来源：自编）
用 with 语句把 `"hello\nworld\n"` 写入 `out.txt`（UTF-8），再读回来逐行打印（去掉每行末尾换行）。
- 参考答案：`with open("out.txt", "w", encoding="utf-8") as f: f.write("hello\nworld\n")`；再 `with open("out.txt", encoding="utf-8") as f: for line in f: print(line.strip())`
- 评分点：`"w"` 模式、encoding、with 自动关闭、逐行 strip

### Q2（K04 · 基础 · 来源：自编）
向已有文件 `log.txt` 追加一行 `"done"`，不覆盖原有内容。
- 参考答案：`with open("log.txt", "a", encoding="utf-8") as f: f.write("done\n")`
- 评分点：`"a"` 模式、换行、不覆盖原内容

### Q3（K04 · 进阶 · 来源：自编）
写 `count_lines(path)` 返回文件行数，空文件返回 0。
- 参考答案：`with open(path, encoding="utf-8") as f: return sum(1 for _ in f)`；空文件自然返回 0
- 评分点：with、逐行迭代、空文件边界

## 答题表（在这里填写）
把答案写进「我的答案」列；代码/长答案写进下面的 `### Qn` 子块；保存后回复「读答案表」。
| 题号 | 我的答案 | 备注 |
| --- | --- | --- |
| Q1 | 见下方 Q1 | 我运行过，没问题 |
| Q2 | 见下方 Q2 | 不太确定模式用哪个 |
| Q3 |  |  |

### Q1（代码/长答案写这里，短答案可留空）
```python
with open("out.txt", "w", encoding="utf-8") as f:
    f.write("hello\nworld\n")
with open("out.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

### Q2（代码/长答案写这里，短答案可留空）
```python
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("done\n")
```

### Q3（代码/长答案写这里，短答案可留空）

## 作答与评估
### Q1
- 用户原答：表格「见下方 Q1」，备注「我运行过，没问题」；长答案：
```python
with open("out.txt", "w", encoding="utf-8") as f:
    f.write("hello\nworld\n")
with open("out.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```
- 结果：正确
- 证据等级：C-独立作答
- 说明：四个评分点全中：`"w"` 模式、`encoding="utf-8"`、with 自动关闭、逐行 `strip()`。备注只说“运行过，没问题”没贴真实输出，不按 A-运行结果 记；助手在 Windows 本地复跑这段代码，输出 `hello` / `world`，可确认写法无误。
- 去向：无

### Q2
- 用户原答：表格「见下方 Q2」，备注「不太确定模式用哪个」；长答案：
```python
with open("log.txt", "w", encoding="utf-8") as f:
    f.write("done\n")
```
- 结果：错误
- 证据等级：C-独立作答
- 说明：with、encoding、换行都对，但 `"w"` 会清空 `log.txt` 原有内容再写，违反“不覆盖原有内容”；追加要用 `"a"`。最小修正：把模式改成 `"a"`。助手实测：原文件有 `old-content` 一行，用 `"w"` 执行后只剩 `done`；改成 `"a"` 后两行都保留。
- 去向：error-book E03 / misconceptions M03
