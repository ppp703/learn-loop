# 练习 01 · 装饰器入门
- 日期：2026-12-26
- 关联课次：lessons/01-decorators.md
- 知识点：K02, K03, K04, K05

## 题目
### Q1（K02, K03, K05 · 基础 · 来源：自编）
沿用例题里的 `shout`，阅读代码后补全三处：

```python
def shout(func):
    def wrapper(name):
        result = func(name)
        return result.upper() + "!"
    return wrapper

@shout
def bye(name):
    return f"Bye, {name}"
```

① `@shout` 等价于哪一行？② 调用 `bye("Bob")` 时最先执行哪个函数？③ `print(bye("Bob"))` 的输出是什么？

- 参考答案：① `bye = shout(bye)`；② `wrapper`（由它再去调用原 `bye`）；③ `BYE, BOB!`
- 评分点：① 写出 `shout(bye)` 的等价赋值；② 能指出先进入 `wrapper`；③ 输出大小写和感叹号都正确。三空全对才算对。

### Q2（K02, K03, K04 · 进阶 · 来源：自编）
写一个装饰器 `emphasize`：它接收一个函数，返回的新函数会在原函数返回的字符串**开头**加 `*** `、**结尾**加 ` ***`。用它装饰下面的 `title`，并写出 `print(title())` 的输出：

```python
@emphasize
def title():
    return "Python"
```

- 参考答案：

```python
def emphasize(func):
    def wrapper():
        return "*** " + func() + " ***"
    return wrapper

@emphasize
def title():
    return "Python"

print(title())  # *** Python ***
```

- 评分点：① 正确写出接收 `func`、内部定义 `wrapper`、`return wrapper` 的结构；② wrapper 调用 `func()` 并加工返回值；③ 输出 `*** Python ***`。核心是“接收函数、返回新函数”，不是直接改 `title` 的原定义。

## 答题表（在这里填写）
> 短答案填在「我的答案」列；代码/长答案写在表格下方同题号的 `### Qn` 里（表格行保留不删）。保存后回复「读答案表」。

| 题号 | 我的答案 | 备注 |
|---|---|---|
| Q1 |  |  |
| Q2 |  |  |

### Q2（代码/长答案写这里；短答案可留空）
```python
# 在这里写你的代码
```

## 作答与评估
