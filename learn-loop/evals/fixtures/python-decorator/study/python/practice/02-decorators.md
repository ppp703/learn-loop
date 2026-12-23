# 练习 02 · 装饰器入门
- 日期：2026-12-20
- 关联课次：lessons/02-decorators.md
- 知识点：K02, K03

## 题目
### Q1（K03 · 基础 · 来源：自编）
用 `@log` 装饰 `greet(name)`，使调用前打印 `[call] greet`，调用后打印 `[done] greet`，返回值不变。
- 参考答案：在 wrapper 中用 `func.__name__` 取函数名，再打印
- 评分点：wrapper 返回原函数结果、打印顺序正确、函数名动态取

### Q2（K03 · 基础 · 来源：自编）
把带参装饰器 `repeat(3)` 改写成等价的手动调用形式，并标出两步调用。
- 参考答案：`greet = repeat(3)(greet)`，先 `repeat(3)` 得到装饰器，再作用到 `greet`
- 评分点：能写出两次调用顺序

## 作答与评估
### Q1
- 用户原答：`def log(func): def wrapper(*a, **k): print("[call] greet"); r = func(*a, **k); print("[done] greet"); return r; return wrapper`
- 结果：部分正确
- 证据等级：C-独立作答
- 说明：装饰器顺序和返回值对，但打印的 greet 写死，换函数名就不对。
- 去向：error-book E01 / misconceptions M01

### Q2
- 用户原答：不会，先执行 repeat？还是先执行 greet？
- 结果：错误
- 证据等级：无
- 说明：带参装饰器顺序不清。
- 去向：misconceptions M02
