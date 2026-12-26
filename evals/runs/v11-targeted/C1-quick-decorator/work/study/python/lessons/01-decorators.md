# 第 01 课 · 装饰器：给函数套一层壳
- 日期：2026-12-26
- 知识点：K02, K03, K04, K05
- 预计时长：20 分钟

## 目标
- 学完能：用一句话说清“装饰器是什么”，读懂并写出最简单的 `@deco` 函数。
- 学完能：说出 `@shout` 等价于哪一行，并按顺序讲出调用 `greet("Ann")` 时谁先执行。

## 前置
- K01 函数与返回值：`def` 定义函数，`return` 交回结果。
- 关键前提：不加括号的函数名是一个“值”。例如 `greet` 是函数本身，`greet("Ann")` 才是调用它。装饰器就是把这个函数值传给另一个函数。

## 完整例题
先看完整代码：

```python
def shout(func):
    def wrapper(name):
        result = func(name)
        return result.upper() + "!"
    return wrapper

@shout
def greet(name):
    return f"Hello, {name}"

print(greet("Ann"))
```

实际运行输出（Python 3.12.10，2026-12-26 本机运行）：

```text
HELLO, ANN!
```

逐步看发生了什么（为什么这样写）：

1. 定义 `shout`：它是一个普通函数，参数 `func` 用来接收一个函数。
2. 定义 `greet`，随后 `@shout` 生效，相当于执行 `greet = shout(greet)`。`shout` 内部定义了 `wrapper`，并 **返回 `wrapper` 函数本身**（注意没有括号）；于是 `greet` 指向 `wrapper`，而 `wrapper` 里的 `func` 仍指向原来的 `greet`。
3. 调用 `greet("Ann")`：实际进入 `wrapper("Ann")`。
4. `wrapper` 里执行 `func("Ann")`，调用原 `greet`，得到 `"Hello, Ann"`。
5. 回到 `wrapper`，`result.upper() + "!"` 得到 `"HELLO, ANN!"`，返回并打印。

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

看图要点：`@shout` 之后，名字 `greet` 指向的是 `wrapper`；原 `greet` 只在图 1 的 ② 才真正执行。自检：把图 1 的 ④ 里的 `.upper()` 去掉，会返回什么？

不写 `@` 的等价写法：

```python
def greet(name):
    return f"Hello, {name}"

greet = shout(greet)   # 与在 def 上方写 @shout 等价
```

常见坑：如果写成 `return wrapper()`，装饰阶段就会立刻调用 `wrapper`，`greet` 不再指向函数；之后调用 `greet("Ann")` 会报 `TypeError: 'str' object is not callable`。

## 同构填步
用同一个 `shout`，补全下面三处（与例题同构，只是换成了 `bye`）：

```python
@shout
def bye(name):
    return f"Bye, {name}"

# ① @shout 等价于：bye = ______(bye)
# ② 调用 bye("Bob") 时，最先执行的是 ______
# ③ print(bye("Bob")) 的输出是 ______
```

题目见 `practice/01-decorators.md#Q1`，请把答案写进该文件的答题表；参考答案在题目区，先别往下翻。

## 独立变式
换一个场景：写一个装饰器 `emphasize`，让被装饰函数返回的字符串**开头**加上 `*** `、**结尾**加上 ` ***`。用它装饰：

```python
@emphasize
def title():
    return "Python"
```

要求：写出完整装饰器与装饰代码，并给出 `print(title())` 的输出。题目见 `practice/01-decorators.md#Q2`。

## 混合回顾
- 普通函数 `def double(x): return x * 2`，调用 `double(3)` 的结果是 ______。
- 如果把 `return x * 2` 里的 `return` 去掉，`double(3)` 会得到什么？为什么？
（这两问回扣 K01“函数与返回值”，不用写进答题表，心里或口头回答即可。）

## 锚点
- A1: 装饰器 = 接收一个函数、返回一个新函数的函数；`@deco` 写在 `def f` 上方等价于 `f = deco(f)`。
- A2: 调用 `greet("Ann")` 时先进入 `wrapper`，由 `wrapper` 在原函数执行前后加工结果（见图 1 的 ②④）。
- A3: `return wrapper` 返回函数本身；写成 `return wrapper()` 会立刻调用它，是常见错误。

## 术语
- 装饰器：接收函数并返回新函数的函数（首现于本课）。
- 包装函数（wrapper）：装饰器内部定义的新函数，它调用原函数并加工返回值（首现于本课）。
- 语法糖：写起来更短、但会转换为等价代码的写法；`@deco` 是 `f = deco(f)` 的语法糖（首现于本课）。
- 闭包：内层函数能够使用外层函数的变量；本例中 wrapper 能使用外层的 `func`（首现于本课）。

## 来源
- 自编讲义（本课）。
- Python 官方文档《Function definitions》，装饰器语义参考：<https://docs.python.org/3/reference/compound_stmts.html#function-definitions>。
- 例题、Q1、Q2 的代码均在 Python 3.12.10 上实际运行核对：例题输出 `HELLO, ANN!`，Q1 输出 `BYE, BOB!`，Q2 输出 `*** Python ***`。
