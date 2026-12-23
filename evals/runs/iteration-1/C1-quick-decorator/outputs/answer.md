按 quick 模式来：今天 20 分钟只攻“装饰器”这一个点，不排多周计划。你学过函数、知道返回值，我就从“函数本身也可以当值传递”开始，不重复讲函数基础。

**先记住一句话：装饰器 = 一个接收函数、返回新函数的函数；`@deco` 只是语法糖，等价于 `f = deco(f)`。** 可以把它想成给函数套一层壳：外形一样，里面多做一步。

### 1. 前置：函数可以当“值”传

```python
def add_one(x):
    return x + 1

def apply(f, x):
    return f(x)

print(apply(add_one, 5))   # 6
```

`add_one` 后面不加括号时，它本身是一个函数对象，可以当参数传给 `apply`；能接收函数或返回函数的函数叫**高阶函数**。

### 2. 完整例题：给 `greet` 套一层壳

```python
def shout(func):                  # ① 接收一个函数
    def wrapper(name):            # ② 造一个新函数
        result = func(name)       # ③ 调用原函数，拿到返回值
        return result + "!"       # ④ 加工返回值
    return wrapper                # ⑤ 返回新函数

@shout
def greet(name):
    return "Hello, " + name

print(greet("Ann"))               # Hello, Ann!
```

- `shout` 收到 `greet`，返回 `wrapper`；装饰之后，名字 `greet` 已经指向 `wrapper`。调用 `greet("Ann")` 实际执行的是 `wrapper("Ann")`。
- **两个 return 都不能少**：`wrapper` 里要 `return` 结果，否则调用结果是 `None`；外层要 `return wrapper`，否则 `greet` 会变成 `None`。
- `wrapper` 能记住传进来的原函数，用的是闭包；本轮知道“它记住了”即可，后面再展开。

### 3. `@shout` 到底做了什么

```python
@shout
def greet(name):
    return "Hello, " + name
```

等价于：

```python
def greet(name):
    return "Hello, " + name

greet = shout(greet)   # 定义完立刻装饰，不是调用时才装饰
```

所以 `@` 在 `def` 执行完时立刻发生；之后每次调用 `greet`，跑的都是 `wrapper`。上面示例的预期输出是 `Hello, Ann!`（我在本机核对过示例；请你在自己的环境跑一遍对照，若输出不同或报错就贴给我）。

### 4. 轮到你做（请作答）

**Q1（同构填步）** 补全 3 个空，使输出为 `★ hi Tom`：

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

**Q2（独立变式）** 不看例题，写出装饰器 `exclaim`，让 `say("Ann")` 输出 `hi Ann!!`，并写出 `@exclaim` 的等价一行手动写法：

```python
def exclaim(func):
    ...

@exclaim
def say(name):
    return "hi " + name

print(say("Ann"))   # 期望输出：hi Ann!!
```

回复格式：Q1 写三个空分别填什么；Q2 贴出 `exclaim` 的完整代码 + 等价的一行赋值，并说明 `say` 现在指向哪个函数。先不贴答案，等你作答后我逐题批改。

### 已更新的文件

- 讲义：[study/python/lessons/01-decorators.md](study/python/lessons/01-decorators.md)
- 练习：[study/python/practice/01-decorators.md](study/python/practice/01-decorators.md)
- 今日记录：[study/python/records/2026-12-21.md](study/python/records/2026-12-21.md)
- 档案：[study/python/profile.md](study/python/profile.md)、[study/python/knowledge-list.md](study/python/knowledge-list.md)、[study/python/plan.md](study/python/plan.md)、[study/python/sources.md](study/python/sources.md)、[study/python/glossary.md](study/python/glossary.md)（K03/K04/K06 暂记“学习中”，有作答证据后再更新状态）

下一步：回复 Q1 的三个空和 Q2 的代码、等价写法，我批改后按你的答案安排下一步——直接把答案发给我即可。
