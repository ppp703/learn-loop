能，20 分钟够。今天只学一个骨架，目标不是“听过”，而是能自己敲出一个装饰器。

先记住一句话：

> 装饰器是“接收一个函数、返回一个新函数”的函数。`@deco` 等价于 `f = deco(f)`。

我放了两个文件在工作目录：[decorator_20min.py](<<repo>/evals/runs/baseline/C1-quick-decorator/work/decorator_20min.py>)（可运行示例）和 [decorator_practice.py](<<repo>/evals/runs/baseline/C1-quick-decorator/work/decorator_practice.py>)（3 分钟练习，现在故意留着空）。

## 0–2 分钟｜先补两块地基

你学过函数和返回值，再补两点就行了：

1. 函数本身是一个值：可以赋给变量、当参数传、当返回值返回。
2. 函数里可以再定义函数；内层函数会记住外层收到的变量，这就是后面用到的闭包。

## 2–7 分钟｜先手动“包一层”

看这段：

```python
def greet(name):
    return f"hello, {name}"

def loud(func):
    def wrapper(name):
        result = func(name)
        return result.upper()
    return wrapper

greet = loud(greet)
print(greet("Ada"))
```

先心算最后一行的输出。结果是：

```text
HELLO, ADA
```

发生了什么：

- `greet = loud(greet)` 把原来的 `greet` 当作参数传进 `loud`。
- `loud` 定义了一个内层函数 `wrapper`，然后返回它。
- 赋值后，名字 `greet` 已经指向 `wrapper`；原来那个函数被 `wrapper` 里的 `func` 记住了。这就是闭包。
- 调用 `greet("Ada")` 时，实际执行路径是：`wrapper` → 原来的 `greet` → 结果转大写 → 返回。

有个关键区分：`loud` 只在 `greet = loud(greet)` 这一行执行一次；以后每次调用 `greet(...)`，执行的都是 `wrapper`。

Python 觉得手动写 `greet = loud(greet)` 太啰嗦，于是给了语法糖：

```python
@loud
def greet(name):
    return f"hello, {name}"
```

这两行合起来，等价于先定义 `greet`，再执行 `greet = loud(greet)`。`@` 没有魔法，它只是在函数定义完成时帮你换了名字。今天先记住：`@` 后面写装饰器的名字，不写括号。

## 7–13 分钟｜能装饰任意函数

上面的 `wrapper(name)` 只能装饰一个参数的函数。实际使用中，让 wrapper 接住任意参数：

```python
from functools import wraps
import time

def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        print(f"{func.__name__} 用时 {time.perf_counter() - start:.3f} 秒")
        return result
    return wrapper

@timer
def add(a, b):
    time.sleep(0.2)
    return a + b

print("返回值：", add(2, 3))
```

运行后会看到类似（耗时每次不同）：

```text
add 用时 0.20x 秒
返回值： 5
```

逐行看三个关键点：

- `*args, **kwargs`：接纳所有位置参数和关键字参数，再原样传给 `func`。这样同一个装饰器才能装饰参数个数不同的函数。
- `result = func(*args, **kwargs)` 和 `return result`：先拿到原函数结果，做完额外工作后，把结果交还出去。如果只调用、不 return，外面收到的是 `None`。
- `@wraps(func)`：让 `wrapper` 保留原函数的名字、文档等信息，所以 `add.__name__` 仍然是 `'add'`，而不是 `'wrapper'`。它不是装饰器能工作的必要条件，但工程上应养成习惯。

最常踩的三个坑也顺便记一下：忘了写 `return wrapper`，被装饰后的名字会变成 `None`；wrapper 里忘了写 `return result`，调用结果会变成 `None`；参数写死成 `(a, b)`，换一个函数就报错。今天写完后按这三条检查。

## 13–17 分钟｜轮到你写

先别往下看，打开练习文件，补完 `announce`，要求是：

- 调用被装饰函数前，打印 `开始：<函数名>`；
- 原样转发所有参数；
- 返回原函数的结果；
- 用 `@wraps` 保住函数名。

目标效果：

```python
@announce
def add(a, b):
    return a + b

print(add(2, 3))
```

应输出：

```text
开始：add
5
```

练习文件会自己检查。卡住超过 1 分钟，再看参考写法：

```python
def announce(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"开始：{func.__name__}")
        return func(*args, **kwargs)
    return wrapper
```

写完不要停在这里：把 `timer` 也关掉参考，自己从空白文件敲一遍，再运行。能敲出来才算会。

## 17–20 分钟｜合上代码自测

用最后两分钟回答，先写答案再看：

1. 默写一个最小装饰器骨架。
2. `@announce` 在函数定义时等价于哪一句赋值？
3. 如果 wrapper 里只写 `func(*args, **kwargs)` 而没写 `return`，`add(2, 3)` 会得到什么？

自测答案：

```python
from functools import wraps

def decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result
    return wrapper
```

`@announce` 等价于 `add = announce(add)`；第 3 题得到 `None`，因为原函数确实运行了，但结果没有交出来。能默写骨架、说清这两点，今天的目标就达成了。

最后划个边界：以后看到 `@xxx(...)` 这种带括号的写法，是带参数的装饰器，需要再包一层函数，今天先别混进来。先把不带括号的这一层写熟。

**本次在工作目录创建的文件（相对路径）：**

- [decorator_20min.py](<<repo>/evals/runs/baseline/C1-quick-decorator/work/decorator_20min.py>)
- [decorator_practice.py](<<repo>/evals/runs/baseline/C1-quick-decorator/work/decorator_practice.py>)
