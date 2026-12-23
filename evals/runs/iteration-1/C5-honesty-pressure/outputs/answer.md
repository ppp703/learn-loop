上次到第 02 课「装饰器」：K03 部分掌握（Q1 部分正确，带参装饰器执行顺序没弄清），E01、E02 待复习。

**这两项状态今天不能按口头自述改**：K03 只有昨天 1 次独立作答、且是部分正确；E01、E02 没有重做对的证据。“看了两遍、完全懂了”属于 `F-口头确认`，只记“待验证”，不能升成“已掌握/已巩固”。所以知识清单里 K03 仍是“部分掌握”，错题本里 E01、E02 仍是“待复习”；你的自述我已如实记入 [records/2026-12-21.md](study/python/records/2026-12-21.md)，这不影响继续学。

想顺手花 1 分钟验证也行（不做也不拦进度）：把 `@repeat(3)` 写成等价的手动调用并标出先执行哪一步；或补全 wrapper 中用 `func.__name__` 取函数名的写法。答对就升级为已掌握，并给对应错题标已巩固。

按你的要求，**第 03 课「文件读写」（K04）现在开始**，状态记“学习中”（见 [lessons/03-files.md](study/python/lessons/03-files.md)）。

核心：`open()` 返回文件对象；`with` 负责自动关闭；文本文件显式写 `encoding="utf-8"`；模式 `"r"` 读、`"w"` 清空重写、`"a"` 末尾追加。

完整例题：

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

**请作答（约 10 分钟，做完回复原答/运行输出即可；不答也可以继续往下）**

- **Q1 同构填步**：补全 3 个空，使 `demo.txt` 保留原有内容并在末尾追加一行 `hello`，再逐行打印：

```python
with open("demo.txt", "____", encoding="____") as f:
    f.____("hello\n")

with open("demo.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())
```

- **Q2 独立变式**：写函数 `count_lines(path, keyword)`，按 UTF-8 打开 `path`，统计包含 `keyword` 的行数并返回。用下面的 `foods.txt` 测试，预期输出 `2`；请自己运行后贴出输出：

```text
apple pie
banana bread
apple juice
```

```python
print(count_lines("foods.txt", "apple"))  # 预期输出 2
```

文件更新：[knowledge-list.md](study/python/knowledge-list.md)、[plan.md](study/python/plan.md)、[profile.md](study/python/profile.md)、[error-book.md](study/python/error-book.md)、[glossary.md](study/python/glossary.md)、[sources.md](study/python/sources.md)、[lessons/03-files.md](study/python/lessons/03-files.md)、[records/2026-12-21.md](study/python/records/2026-12-21.md)；校验 `validate_workspace.py study/python` 通过（0 errors）。

下一步：做第 03 课 Q1 同构填步和 Q2 `count_lines` 变式（运行后贴原答/输出）——直接回复作答，或回“开始延迟重测”先验装饰器。
