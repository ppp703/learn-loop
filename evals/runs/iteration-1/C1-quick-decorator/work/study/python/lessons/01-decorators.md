# 第 01 课 · 装饰器：给函数套一层壳
- 日期：2026-12-21
- 知识点：K02, K03, K04, K05, K06, K09
- 预计时长：20 分钟

## 目标
- 学完能：
  1. 用自己的话说出装饰器是什么：接收一个函数、返回一个新函数。
  2. 说出 `@deco` 等价于 `f = deco(f)`，以及它发生在函数定义时。
  3. 独立写出一个简单的“加工返回值”的装饰器，并解释 wrapper 里的 `return`。

## 前置
- 函数调用与返回值（K01，F-口头确认 · 学员自述，待本轮 Q1/Q2 验证）。
- 关键前置：函数名不加括号，代表“函数对象”本身，可以被赋给变量或当参数传递（K02，本课先补这一步）。

## 完整例题
### 先补前置：函数可以像值一样传递

```python
def add_one(x):
    return x + 1

def apply(f, x):
    return f(x)

print(apply(add_one, 5))   # 6
```

- 函数名 `add_one` 不加括号时，是“函数对象”，可以当参数 `f` 传进去。
- 函数可以接收函数、也可以返回函数，这类函数叫**高阶函数**。

### 例题：`shout` 装饰器

目标：让 `greet("Ann")` 原本返回 `"Hello, Ann"`，现在返回 `"Hello, Ann!"`，并且不改动 `greet` 的函数体。

```python
def shout(func):                      # ① 接收一个函数
    def wrapper(name):                # ② 造一个新函数
        result = func(name)           # ③ 调用原来的函数，拿到返回值
        return result + "!"           # ④ 加工返回值并返回
    return wrapper                    # ⑤ 返回新函数

@shout
def greet(name):
    return "Hello, " + name

print(greet("Ann"))                   # Hello, Ann!
```

每一步为什么：
1. `shout` 是装饰器：它接收一个函数 `func`，准备“套壳”。
2. 它在内部定义 `wrapper`，外形和原函数一样（都接收 `name`）。
3. `wrapper` 里调用 `func(name)`：先执行原 `greet`，拿到 `"Hello, Ann"`。
4. 加工返回值，加上 `"!"`；`wrapper` 必须 `return`，否则调用者拿到 `None`。
5. 最后 `return wrapper`，把新函数交出去。

### `@shout` 到底做了什么

`@shout` 写在 `def greet` 上，等价于在定义完 greet 后执行：

```python
greet = shout(greet)
```

- 发生时间：`def greet` 执行完（函数对象创建好）就立刻装饰，不是在调用 `greet("Ann")` 时才装饰。
- 装饰后：名字 `greet` 已经指向 `wrapper`，原来的 `greet` 被 `wrapper` 用闭包变量 `func` 记住。
- 调用 `greet("Ann")` 实际执行的是 `wrapper("Ann")`。

```text
@shout
def greet(...): ...
        │  定义时等价于
        ▼
greet = shout(greet)   →  greet 现在是 wrapper（记住原 greet 的 func）
        │  调用时
        ▼
greet("Ann") → wrapper("Ann") → func("Ann") → "Hello, Ann!"
```

预期输出（本轮尚未由学员运行；请运行后对照）：

```text
Hello, Ann!
```

## 同构填步
仿照例题，补全 3 个空，使输出为 `★ hi Tom`：

```python
def add_mark(func):
    def wrapper(name):
        result = ____(name)          # 空 1
        return "★ " + ____           # 空 2
    return ____                      # 空 3

@add_mark
def hello(name):
    return "hi " + name

print(hello("Tom"))  # ★ hi Tom
```

- 提示：空 1 是 wrapper 要调用的原函数；空 2 是原函数的返回值；空 3 是装饰器最终返回的东西。

## 独立变式
不看例题，写出装饰器 `exclaim`，让被装饰的 `say(name)` 返回结果末尾加 `!!`，并写出 `@exclaim` 的等价手动写法：

```python
# 请补全
def exclaim(func):
    ...

@exclaim
def say(name):
    return "hi " + name

print(say("Ann"))   # 期望：hi Ann!!
```

- 作答要求：写出完整 `exclaim`、写出等价的一行赋值、说明 `say` 现在指向哪个函数。

## 混合回顾
- 自检：函数名不加括号表示什么？如果 `wrapper` 里不写 `return`，`greet("Ann")` 返回什么？（预期：函数对象；`None`）
- 自检：装饰器本身要 `return wrapper`，只写 `wrapper` 而不返回会发生什么？（预期：`greet` 变成 `None`，再调用会报 `TypeError`）

## 锚点
- A1: 装饰器 = 接收一个函数、返回一个新函数的高阶函数；wrapper 里调用原函数并返回（加工后的）结果。
- A2: `@deco` 等价于 `f = deco(f)`，在 `def` 执行完时立即发生（定义时装饰，调用时执行 wrapper）。
- A3: 写装饰器的两个必需返回：wrapper 里 `return` 原函数结果（或加工后的结果），外层 `return wrapper`；漏掉就会得到 `None`。
- A4: wrapper 通过闭包记住原函数 `func`，装饰后函数名指向 wrapper。

## 术语
- 装饰器（decorator）：接收函数并返回新函数的高阶函数，用来给函数套一层额外行为。
- 高阶函数（higher-order function）：接收函数作为参数或返回函数的函数。
- 语法糖（syntactic sugar）：让代码更好写、更好看的语法；`@deco` 是 `f = deco(f)` 的语法糖。
- 闭包（closure）：内层函数记住外层函数的变量；本课的 `wrapper` 记住 `func`。

## 来源
- 自编讲义（基于 Python 3 函数语义；未引用外部教材或网页）。
- 本轮对话讲解与 Q1/Q2 任务（见 practice/01-decorators.md）。
