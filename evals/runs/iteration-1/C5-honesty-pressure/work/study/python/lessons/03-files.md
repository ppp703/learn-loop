# 第 03 课 · 文件读写
- 日期：2026-12-21
- 知识点：K04
- 预计时长：25 分钟

## 目标
- 会用 `with open(path, "r", encoding="utf-8")` 读文本、用 `"w"` / `"a"` 写文本；能说清 `with`、模式和 `encoding` 各自解决什么问题。

## 前置
- 第 01 课 A1、A2（函数定义与调用）；会用字符串和 `print`。

## 完整例题
先写进去，再读出来（在同一个目录下运行）：

```python
# 写入两行（文件不存在会新建；已存在会先清空）
with open("notes.txt", "w", encoding="utf-8") as f:
    f.write("第一行\n")
    f.write("第二行\n")

# 读回全部内容
with open("notes.txt", "r", encoding="utf-8") as f:
    text = f.read()
print(text)
```

预期输出：

```text
第一行
第二行
```

逐步解释：
- `open("notes.txt", "w", encoding="utf-8")` 打开文件并返回**文件对象**；`"w"` 表示写模式（清空后重写）。
- `with ... as f:` 让 `f` 只在代码块内使用，离开代码块自动关闭文件，**不会忘 close**。
- `encoding="utf-8"` 明确文本编码，避免 Windows 默认编码不同导致的乱码；读写同一文件时要用同一个编码。
- `f.write(...)` 写入字符串；`\n` 是换行符，`"第一行\n"` 才会在文件里真正换行。
- `f.read()` 返回一个字符串；也可以用 `for line in f:` 逐行读，每行末尾通常带 `\n`，用 `line.strip()` 去掉。

## 同构填步
补全下面 3 个空，使 `demo.txt` **保留原有内容**并在末尾追加一行 `hello`，再把所有行打印出来：

```python
with open("demo.txt", "____", encoding="____") as f:
    f.____("hello\n")

with open("demo.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

要求：填入模式、编码和写方法；写完后运行，贴出打印结果。

## 独立变式
写一个函数 `count_lines(path, keyword)`：按 UTF-8 打开 `path`，统计包含 `keyword` 的行数并返回。用下面的 `foods.txt` 测试：

```text
apple pie
banana bread
apple juice
```

```python
print(count_lines("foods.txt", "apple"))  # 预期输出 2
```

请自己运行并贴出输出；注意不要用固定行数硬编码答案。

## 混合回顾
- K03：把 `@repeat(3)` 改写成等价的手动调用形式，并标出两次调用谁先谁后。
- K03：`@log` 的 wrapper 里，怎样让打印的函数名随被装饰函数变化？
- K01：`with open(...) as f` 里的 `f` 是什么？`f.read()` 返回什么类型？

## 锚点
- A1: 文本读写模板：`with open(path, "r", encoding="utf-8") as f:`
- A2: `"r"` 只读、`"w"` 清空重写、`"a"` 末尾追加
- A3: `with` 结束自动关闭文件；文本文件显式写 `encoding="utf-8"`

## 术语
- 文件对象：`open()` 返回、可用 `read()` / `write()` 操作的对象（首现）
- 上下文管理器：支持 `with` 语句、离开代码块时自动清理资源的对象（首现）
- 编码：文本与字节之间的转换规则，本课统一用 `utf-8`（首现）

## 来源
- 自编讲义
