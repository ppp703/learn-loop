按 **quick 模式**来：不铺计划，20 分钟只抓装饰器的核心。你说学过函数、知道返回值，那就从最关键的一点开始——**函数本身也可以当参数传、当返回值返回**。学习档案已建在 `study/python/`。

## 先给结论

**装饰器是一个函数：它接收一个函数作为参数，返回一个新函数。**

`@deco` 写在 `def f` 上面，是下面这行代码的“语法糖”：

```python
f = deco(f)
```

也就是说：先定义原函数 `f`，立刻把它交给 `deco`，再把 `deco` 返回的新函数重新赋值给 `f`。**装饰器不修改原函数，它是在原函数外面套一层“壳”。** 可以想成手机壳：原函数是手机，壳负责在调用前后多做一点事。

## 完整例子

```python
def shout(func):
    def wrapper(name):
        result = func(name)          # 先调用原函数
        return result.upper() + "!"  # 再加工返回值
    return wrapper                   # 返回新函数（注意没有括号）

@shout
def greet(name):
    return f"Hello, {name}"

print(greet("Ann"))
```

本机 Python 3.12.10 实际运行输出：

```text
HELLO, ANN!
```

关键两步：

1. `@shout` 等价于 `greet = shout(greet)`。之后 `greet` 这个名字指向的不是原函数，而是 `wrapper`。
2. `return wrapper` 返回的是函数本身；如果写成 `return wrapper()`，装饰时就会立刻执行它，`greet` 会变成字符串，再调用 `greet("Ann")` 就会报 `TypeError: 'str' object is not callable`。

**图 1｜装饰器执行顺序**

```mermaid
sequenceDiagram
    participant U as 用户
    participant W as wrapper()
    participant G as 原 greet()
    U->>W: ① 调用 greet("Ann")
    W->>G: ② 调用 func("Ann")
    G-->>W: ③ 返回 "Hello, Ann"
    W-->>U: ④ upper() 加 "!" 后返回 "HELLO, ANN!"
```

看图要点：`@shout` 之后，名字 `greet` 指向 `wrapper`；原 `greet` 只在图 1 的 ② 才真正执行。

## 轮到你了（2 题，约 5 分钟）

- **Q1（同构填步）**：还是用上面的 `shout`，读这段代码，填三个空：`@shout` 等价于哪一行？调用 `bye("Bob")` 时最先执行哪个函数？输出是什么？

  ```python
  @shout
  def bye(name):
      return f"Bye, {name}"
  ```

- **Q2（独立变式）**：写一个装饰器 `emphasize`：它返回的新函数会在原函数返回的字符串**开头**加 `*** `、**结尾**加 ` ***`。用它装饰 `def title(): return "Python"`，写出 `print(title())` 的输出。

题目、参考答案与评分点都在 [study/python/practice/01-decorators.md](study/python/practice/01-decorators.md)（**先别往下翻答案**）。填法：Q1 的三空填在 `## 答题表（在这里填写）` 表格的「我的答案」列；Q2 的代码写在表格下方同题号 `### Q2` 那里。保存后回复「读答案表」，我来批改。

## 本轮文件

- 讲解：[study/python/lessons/01-decorators.md](study/python/lessons/01-decorators.md)
- 练习：[study/python/practice/01-decorators.md](study/python/practice/01-decorators.md)
- 档案：`study/python/` 下的 `profile.md`、`knowledge-list.md`、`plan.md`、`glossary.md`、`sources.md`、`records/2026-12-26.md`

示例代码已在 Python 3.12.10 上实际运行验证。你还没有作答，所以装饰器相关知识点目前只记为“学习中”，等你填完答题表再按证据升级。

下一步：在 study/python/practice/01-decorators.md 的答题表填好 Q1、Q2 并保存——回复“读答案表”。
