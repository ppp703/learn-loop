# 第 03 课 · 文件读写
- 日期：2026-12-26
- 知识点：K04
- 预计时长：25 分钟

## 目标
- 会用 with open 读写文本文件，分清 `"w"` 与 `"a"`，知道文本模式要指定编码

## 前置
- 第 01 课 A1；第 02 课 A2

## 完整例题
```python
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n第二行\n")

with open("notes.txt", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

**图 1｜文件读写流程**

```mermaid
flowchart LR
    A["① open() 打开文件"] --> B["② 在 with 块里 write()/read()"]
    B --> C["③ 离开 with 块自动 close()"]
```
看图要点：① 用 open 拿到文件对象并指定模式与编码；② 读写发生在 with 块内；③ 离开 with 块自动关闭文件，不需要手动 close。图 1 的 ③ 就是 with 语句替我们做的事。

## 同构填步
把上面的例子改为：把 `notes2.txt` 逐行读入列表 `lines`，再打印这个列表（每行去掉末尾换行）。

## 独立变式
写一个 `count_lines(path)`，返回文件的行数：用 `with` 打开，按行迭代计数；空文件返回 0。

## 混合回顾
- `"w"` 和 `"a"` 模式有什么区别？各自会怎样对待已有内容？
- 为什么读文本文件时要写 `encoding="utf-8"`？

## 锚点
- A1: with open(...) as f: 块结束时自动关闭文件
- A2: 文本模式要显式指定 encoding="utf-8"
- A3: "w" 覆盖写，"a" 追加写

## 术语
- 文件对象：open() 返回的读写句柄（首现）

## 来源
- 自编讲义
