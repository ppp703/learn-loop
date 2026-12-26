# 第 02 课 · 装饰器入门
- 日期：2026-12-20
- 知识点：K02, K03
- 预计时长：25 分钟

## 目标
- 理解函数是对象；能写出不带参数的装饰器

## 前置
- 第 01 课 A1、A2；闭包概念

## 完整例题
```python
def timer(func):
    def wrapper(*args, **kwargs):
        print("before")
        result = func(*args, **kwargs)
        print("after")
        return result
    return wrapper

@timer
def greet(name):
    return "hi " + name

print(greet("Li"))  # before / after / hi Li
```

**图 1｜装饰器调用顺序**

```mermaid
sequenceDiagram
    participant U as 用户代码
    participant W as wrapper()
    participant G as 原 greet()
    U->>W: ① 调用 greet("Li")
    W->>G: ② 调用原 greet("Li")
    G-->>W: ③ 返回 "hi Li"
    W-->>U: ④ 返回 "hi Li"
```
看图要点：① 先进入 wrapper；② wrapper 里才真正调用原函数；③ 原函数返回结果；④ wrapper 把结果返回给调用者。图 1 的 ②③ 对应代码里 `result = func(*args, **kwargs)` 那一行。

## 同构填步
把上面的 `timer` 改写成 `@log`，在调用前后各打印一行，并让 `greet("Li")` 仍返回 `"hi Li"`。

## 独立变式
写一个装饰器 `repeat(times)`，让被装饰函数连续执行 `times` 次并返回最后一次结果。

## 混合回顾
- `@timer` 和 `greet = timer(greet)` 是不是一回事？
- 带参数装饰器 `repeat(3)` 的调用顺序是什么？

## 锚点
- A1: 装饰器 = 接收函数并返回新函数的函数
- A2: @deco 等价于 f = deco(f)
- A3: 带参装饰器先执行 deco(参数)，再执行返回的装饰器

## 术语
- 装饰器：接收函数、返回增强后函数的高阶函数（首现）

## 来源
- 自编讲义
