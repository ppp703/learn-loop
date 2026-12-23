# 练习 01 · 装饰器
- 日期：2026-12-21
- 关联课次：lessons/01-decorators.md
- 知识点：K03, K04, K06

## 题目
### Q1（K03 · 基础 · 来源：自编）
仿照讲义例题，补全下面 3 个空，使输出为 `★ hi Tom`：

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

- 参考答案：空 1 填 `func`；空 2 填 `result`；空 3 填 `wrapper`。
- 评分点：空 1 填 `func`（调用原函数）；空 2 填 `result`（加工原函数返回值）；空 3 填 `wrapper`（返回新函数）。三空全对得满分，错一空记部分正确。

### Q2（K04 · 进阶 · 来源：自编）
不看例题，写出装饰器 `exclaim`，使下面的 `say("Ann")` 输出 `hi Ann!!`，并写出 `@exclaim` 等价的一行手动写法：

```python
def exclaim(func):
    ...

@exclaim
def say(name):
    return "hi " + name

print(say("Ann"))   # 期望输出：hi Ann!!
```

- 参考答案：

```python
def exclaim(func):
    def wrapper(name):
        result = func(name)
        return result + "!!"
    return wrapper
```

等价写法：`say = exclaim(say)`。装饰后 `say` 指向 `wrapper`。
- 评分点：wrapper 接收 `name` 并调用 `func(name)`；加工返回值加 `!!`；外层 `return wrapper`；等价写法正确。4 点都对为正确，缺 1 点部分正确，缺 2 点以上错误。

## 作答与评估
### Q1
- 用户原答：未作答
- 结果：错误
- 证据等级：无
- 说明：本轮刚讲完，尚未作答；按未作答记为错误，不构成掌握判断。
- 去向：无
