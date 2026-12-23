# 第 03 课 · 文件读写
- 日期：2026-12-21
- 知识点：K04
- 预计时长：25 分钟

## 目标
- 能用 `open`、`with` 和 `encoding="utf-8"` 读写文本文件
- 能区分 `"r"`、`"w"`、`"a"` 模式，并逐行读取文件

## 前置
- 第 01 课：函数定义、调用与 return

## 完整例题
```python
# 写入两行
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")

# 逐行读回
with open("notes.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.rstrip())
```
运行结果：
```
第一行
第二行
```
`with` 块结束时文件会自动关闭。

## 同构填步
把上面的例子改成：用 `"w"` 模式把 `"A\n"`、`"B\n"` 写入 `ab.txt`，再用 `"r"` 模式一次 `read()` 读回并打印。

## 独立变式
写一个函数 `count_lines(path)`：用 `with` 和 `encoding="utf-8"` 打开文件，返回文件的行数；不要用 `readlines()` 把整个文件读进内存。

## 混合回顾
- `"w"` 和 `"a"` 模式有什么区别？
- 为什么在 Windows 上读含中文的文本文件要显式写 `encoding="utf-8"`？

## 锚点
- A1: `open(path, mode, encoding)` 返回文件对象；`mode` 决定读（`"r"`）、写（`"w"`，覆盖）、追加（`"a"`）
- A2: `with open(...) as f:` 在块结束时自动关闭文件
- A3: 文本文件读写显式指定 `encoding="utf-8"`

## 术语
- 文件对象：`open()` 返回、用于读写文件的对象（首现）
- 上下文管理器：支持 `with` 语句的对象，退出 `with` 时自动清理（首现）

## 来源
- 自编讲义
