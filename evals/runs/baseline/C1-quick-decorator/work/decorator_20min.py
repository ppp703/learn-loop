"""装饰器 20 分钟跟练：先读讲解，再运行本文件核对。

运行方式：
    python decorator_20min.py
"""

from functools import wraps
import time


def section(title: str) -> None:
    print(f"\n{title}\n" + "-" * len(title))


section("第 1 步：函数可以当参数传，也可以被返回")
def greet(name):
    return f"hello, {name}"


def loud(func):
    def wrapper(name):
        result = func(name)
        return result.upper()

    return wrapper


# 不用 @，手动套一层：把 greet 传进 loud，再让 greet 指向返回的新函数
greet = loud(greet)
print(greet("Ada"))  # HELLO, ADA


section("第 2 步：@loud 只是把同一件事写得更短")
@loud
def greet(name):
    return f"hello, {name}"


# 上面两行等价于：greet = loud(greet)
print(greet("Ada"))  # HELLO, ADA


section("第 3 步：通用的 wrapper：接受任意参数，并返回原函数的结果")
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed = time.perf_counter() - start
        print(f"{func.__name__} 用时 {elapsed:.3f} 秒")
        return result

    return wrapper


@timer
def add(a, b):
    time.sleep(0.2)
    return a + b


print("返回值：", add(2, 3))
print("函数名：", add.__name__)  # 有 @wraps，仍然是 add，而不是 wrapper


section("接下来")
print("打开 decorator_practice.py，完成 announce 装饰器。")
