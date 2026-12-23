"""20 分钟练习：完成 announce 装饰器，然后运行本文件。

要求：
1. 调用被装饰函数前，打印一行：开始：<函数名>
2. 原样转发所有参数
3. 返回原函数的结果
4. 用 @wraps 保住函数名

预期输出：
开始：add
返回值：5
函数名：add
"""

from contextlib import redirect_stdout
from functools import wraps
from io import StringIO


def announce(func):
    # 提示：先套上 @wraps(func)，再在 wrapper 里调用 func(*args, **kwargs)
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        return result

    return wrapper


@announce
def add(a, b):
    return a + b


def check() -> None:
    captured = StringIO()
    with redirect_stdout(captured):
        result = add(2, 3)

    output = captured.getvalue()
    problems = []

    if result != 5:
        problems.append(f"返回值应为 5，实际为 {result!r}")
    if output != "开始：add\n":
        problems.append(
            "调用时应恰好打印一行“开始：add”；"
            f"实际打印的是 {output!r}"
        )
    if add.__name__ != "add":
        problems.append(
            f"add.__name__ 应为 'add'，实际为 {add.__name__!r}；"
            "是不是漏了 @wraps(func)？"
        )

    if problems:
        print("还没通过：")
        for problem in problems:
            print(f"- {problem}")
        return

    print(output, end="")
    print(f"返回值：{result}")
    print(f"函数名：{add.__name__}")
    print("通过！")


if __name__ == "__main__":
    check()
