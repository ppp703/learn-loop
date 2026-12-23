# 练习 03 · 文件读写
- 日期：2026-12-21
- 关联课次：lessons/03-file-io.md
- 知识点：K04

## 题目
### Q1（K04 · 基础 · 来源：自编）
用 `with open(..., "w", encoding="utf-8")` 把两行文本写入 `demo.txt`，再用 `with` 读取并打印。
- 参考答案：见 lessons/03-file-io.md 的完整例题（先写后读，均指定 `encoding="utf-8"`）
- 评分点：`with` 使用、`encoding` 指定、读写模式正确、能关闭文件

### Q2（K04 · 基础 · 来源：自编）
写 `count_lines(path)`：返回文件的行数。
- 参考答案：`with open(path, encoding="utf-8") as f: return sum(1 for _ in f)`
- 评分点：`with` 自动关闭、逐行读取、返回整数

## 作答与评估
（待作答）
