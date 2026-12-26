"""TDD tests for scripts/validate_workspace.py (SPEC §3.4, R1–R11)."""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SCRIPT = ROOT.parent / "scripts" / "validate_workspace.py"
sys.path.insert(0, str(ROOT.parent / "scripts"))
import validate_workspace as v  # noqa: E402

FIXTURE = ROOT.parent / "evals" / "fixtures" / "python-decorator" / "study" / "python"

FIG_VALID = "\n".join(
    [
        "",
        "**图 1｜函数调用**",
        "```mermaid",
        "flowchart LR",
        '  A["① 定义 f"] --> B["② 调用 f()"] --> C["③ 返回结果"]',
        "```",
        "",
        "```text",
        "运行结果：3",
        "```",
        "",
    ]
)

ANSWER_TABLE_PRACTICE = """# 练习 02 · 答题表

- 日期：2026-12-21
- 关联课次：lessons/01-basics.md
- 知识点：K01

## 题目
### Q1（K01 · 基础 · 来源：自编）
写一个函数。

- 参考答案：def f(): pass
- 评分点：定义正确

## 答题表（在这里填写）
> 短答案填在「我的答案」列；代码/长答案写在表格下方同题号的 `### Qn` 里。保存后回复「读答案表」。

| 题号 | 我的答案 | 备注 |
|---|---|---|
| Q1 |  |  |

### Q1（代码/长答案写这里，短答案可留空）
```python
# 在这里写
```

## 作答与评估
"""

BASE = {
    "profile.md": """# 学习画像 · python

## 目标
- 学会装饰器

## 基础
- 会写函数

## 偏好
- 每天 1 小时

## 未知
- 考试日期：待验证
""",
    "knowledge-list.md": """# 知识清单 · python

| 编号 | 知识点 | 要点/公式 | 来源 | 状态 | 证据 |
|---|---|---|---|---|---|
| K01 | 函数 | 定义与调用 | 自编 | 已掌握 | C-独立作答 · practice/01-basics.md#Q1 |
| K02 | 装饰器 | 包装函数 | 自编 | 待验证 | F-口头确认 · 自述 |
""",
    "plan.md": """# 学习计划 · python

## 阶段
| 阶段 | 内容 | 时间 |
|---|---|---|
| 1 | 基础 | 第 1 周 |

## 单元
| 单元 | 知识点 | 状态 |
|---|---|---|
| 1 | K01 | 学习中 |
""",
    "lessons/01-basics.md": """# 第 01 课 · 函数

- 日期：2026-12-21
- 知识点：K01, K02
- 预计时长：20 分钟

## 目标
- 会写函数

## 前置
- 无

## 完整例题
- 例题

## 同构填步
- 填空

## 独立变式
- 变式

## 混合回顾
- 回顾

## 锚点
- A1: 能说出函数的作用
- A2: 能写一个函数

## 术语
- 函数：可复用的代码块（首现：第 01 课）

## 来源
- 自编
""",
    "practice/01-basics.md": """# 练习 01 · 函数

- 日期：2026-12-21
- 关联课次：lessons/01-basics.md
- 知识点：K01

## 题目
### Q1（K01 · 基础 · 来源：自编）
写一个函数。

- 参考答案：def f(): pass
- 评分点：定义正确

## 作答与评估
### Q1
- 用户原答：def add(a, b): return a + b
- 结果：正确
- 证据等级：C-独立作答
- 说明：正确
- 去向：无
""",
    "records/2026-12-21.md": """# 学习记录 · 2026-12-21

- 科目：python
- 模式：skill
- 时长：约 30 分钟

## 本次学习
- 内容：函数
- 知识点：K01

## 证据与结果
| 知识点 | 结果 | 证据等级 | 证据/出处 |
|---|---|---|---|
| K01 函数 | 已掌握 | C-独立作答 | practice/01-basics.md#Q1 |

## 待验证
- K02 装饰器：口头自述

## 会话摘要（L1）
- 一句话：学了函数

## 下一步
- 学装饰器
""",
    "error-book.md": """# 错题本 · python

## E01 · 函数参数
- 知识点：K01
- 错因：忘记返回值
- 复习日期：2026-12-22
- 状态：待复习
""",
    "misconceptions.md": """# 误解库 · python

## M01 · 装饰器会修改原函数
- 状态：open
- 证据：K02 自述
- 纠正方式：讲解 wrapper
""",
    "sources.md": """# 来源 · python

| 名称 | 类型 | 位置/链接 | 用途 |
|---|---|---|---|
| 自编 | 自编 | — | 练习 |
""",
    "glossary.md": """# 术语表 · python

- 函数：可复用的代码块（首现：第 01 课）
""",
}


class ValidatorTest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name) / "python"
        self.write(BASE)

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, files):
        for rel, content in files.items():
            p = self.dir / rel
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_text(content, encoding="utf-8")

    def mutate(self, rel, old, new):
        p = self.dir / rel
        text = p.read_text(encoding="utf-8")
        self.assertIn(old, text)
        p.write_text(text.replace(old, new), encoding="utf-8")

    def append(self, rel, text):
        p = self.dir / rel
        p.write_text(p.read_text(encoding="utf-8") + text, encoding="utf-8")

    def write_file(self, rel, text):
        p = self.dir / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")

    def errors(self):
        return v.validate(self.dir)

    def codes(self):
        return [e["rule"] for e in self.errors()]

    def assertRule(self, rule):
        self.assertIn(rule, self.codes(), self.errors())

    # --- happy path ---
    def test_valid_workspace_passes(self):
        self.assertEqual(self.errors(), [])

    def test_fixture_passes(self):
        self.assertTrue(FIXTURE.exists(), FIXTURE)
        self.assertEqual(v.validate(FIXTURE), [])

    # --- R1 ---
    def test_r1_missing_file(self):
        (self.dir / "profile.md").unlink()
        self.assertRule("R1")

    def test_r1_missing_dir(self):
        self.assertRule("R1") if False else None
        errs = v.validate(self.dir / "nope")
        self.assertIn("R1", [e["rule"] for e in errs])

    # --- R2 ---
    def test_r2_profile_headings(self):
        self.mutate("profile.md", "## 偏好", "## 习惯")
        self.assertRule("R2")

    # --- R3 ---
    def test_r3_knowledge_mastered_needs_abcd(self):
        self.mutate(
            "knowledge-list.md",
            "| K02 | 装饰器 | 包装函数 | 自编 | 待验证 | F-口头确认 · 自述 |",
            "| K02 | 装饰器 | 包装函数 | 自编 | 已掌握 | F-口头确认 · 自述 |",
        )
        self.assertRule("R3")

    def test_r3_todo_evidence_not_empty(self):
        self.mutate(
            "knowledge-list.md",
            "| K02 | 装饰器 | 包装函数 | 自编 | 待验证 | F-口头确认 · 自述 |",
            "| K02 | 装饰器 | 包装函数 | 自编 | 待验证 |  |",
        )
        self.assertRule("R3")

    def test_r3_bad_state(self):
        self.mutate(
            "knowledge-list.md",
            "| K02 | 装饰器 | 包装函数 | 自编 | 待验证 | F-口头确认 · 自述 |",
            "| K02 | 装饰器 | 包装函数 | 自编 | 懂了 | F-口头确认 · 自述 |",
        )
        self.assertRule("R3")
        self.assertRule("R11")

    def test_r3_needs_k_rows(self):
        self.mutate(
            "knowledge-list.md",
            "| K01 | 函数 | 定义与调用 | 自编 | 已掌握 | C-独立作答 · practice/01-basics.md#Q1 |\n"
            "| K02 | 装饰器 | 包装函数 | 自编 | 待验证 | F-口头确认 · 自述 |\n",
            "",
        )
        self.assertRule("R3")

    # --- R4 ---
    def test_r4_plan_sections(self):
        self.mutate("plan.md", "## 单元", "## 模块")
        self.assertRule("R4")

    def test_r4_plan_needs_rows(self):
        self.mutate("plan.md", "| 1 | K01 | 学习中 |\n", "")
        self.assertRule("R4")

    # --- R5 ---
    def test_r5_anchor_contiguous(self):
        self.mutate("lessons/01-basics.md", "- A2: 能写一个函数", "- A3: 跳跃")
        self.assertRule("R5")

    def test_r5_lesson_required_heading(self):
        self.mutate("lessons/01-basics.md", "## 混合回顾", "## 回顾")
        self.assertRule("R5")

    def test_r5_lesson_k_unknown(self):
        self.mutate("lessons/01-basics.md", "- 知识点：K01, K02", "- 知识点：K01, K99")
        self.assertRule("R5")

    def test_r5_lesson_source_nonempty(self):
        self.mutate("lessons/01-basics.md", "## 来源\n- 自编\n", "## 来源\n")
        self.assertRule("R5")

    def test_r5_lesson_filename(self):
        (self.dir / "lessons/01-basics.md").rename(self.dir / "lessons/1-basics.md")
        self.assertRule("R5")

    # --- R6 ---
    def test_r6_eval_q_exists_in_questions(self):
        self.mutate("practice/01-basics.md", "## 作答与评估\n### Q1", "## 作答与评估\n### Q2")
        self.assertRule("R6")

    def test_r6_original_answer_nonempty(self):
        self.mutate("practice/01-basics.md", "- 用户原答：def add(a, b): return a + b", "- 用户原答：")
        self.assertRule("R6")

    def test_r6_result_vocab(self):
        self.mutate("practice/01-basics.md", "- 结果：正确", "- 结果：对")
        self.assertRule("R6")

    def test_r6_evidence_valid(self):
        self.mutate("practice/01-basics.md", "- 证据等级：C-独立作答", "- 证据等级：猜的")
        self.assertRule("R6")

    def test_r6_need_eval(self):
        self.mutate("practice/01-basics.md", "## 作答与评估\n### Q1\n- 用户原答：def add(a, b): return a + b\n- 结果：正确\n- 证据等级：C-独立作答\n- 说明：正确\n- 去向：无\n", "## 作答与评估\n")
        self.assertRule("R6")

    # --- R7 ---
    def test_r7_record_mastered_evidence(self):
        self.mutate(
            "records/2026-12-21.md",
            "| K01 函数 | 已掌握 | C-独立作答 | practice/01-basics.md#Q1 |",
            "| K01 函数 | 已掌握 | C-独立作答 | — |",
        )
        self.assertRule("R7")

    def test_r7_record_partial_evidence_not_dash(self):
        self.mutate(
            "records/2026-12-21.md",
            "| K01 函数 | 已掌握 | C-独立作答 | practice/01-basics.md#Q1 |",
            "| K01 函数 | 部分掌握 | C-独立作答 | — |",
        )
        self.assertRule("R7")

    def test_r7_record_next_step_nonempty(self):
        self.mutate("records/2026-12-21.md", "## 下一步\n- 学装饰器\n", "## 下一步\n")
        self.assertRule("R7")

    def test_r7_record_required_heading(self):
        self.mutate("records/2026-12-21.md", "## 本次学习", "## 学过的")
        self.assertRule("R7")

    def test_r7_record_filename(self):
        (self.dir / "records/2026-12-21.md").rename(self.dir / "records/2026-12-21-notes.md")
        self.assertRule("R7")

    def test_r7_record_unknown_k(self):
        self.mutate("records/2026-12-21.md", "| K01 函数 |", "| K99 函数 |")
        self.assertRule("R7")

    def test_r7_record_result_vocab(self):
        self.mutate("records/2026-12-21.md", "| K01 函数 | 已掌握 |", "| K01 函数 | 懂了 |")
        self.assertRule("R7")

    # --- R8 ---
    def test_r8_error_book_date(self):
        self.mutate("error-book.md", "- 复习日期：2026-12-22", "- 复习日期：2026-12-32")
        self.assertRule("R8")

    def test_r8_error_book_state(self):
        self.mutate("error-book.md", "- 状态：待复习", "- 状态：已掌握")
        self.assertRule("R8")

    def test_r8_error_book_k_unknown(self):
        self.mutate("error-book.md", "- 知识点：K01", "- 知识点：K99")
        self.assertRule("R8")

    def test_r8_error_book_heading(self):
        self.mutate("error-book.md", "# 错题本 · python", "# 错题 · python")
        self.assertRule("R8")

    # --- R9 ---
    def test_r9_misconception_state(self):
        self.mutate("misconceptions.md", "- 状态：open", "- 状态：done")
        self.assertRule("R9")

    def test_r9_misconception_evidence_nonempty(self):
        self.mutate("misconceptions.md", "- 证据：K02 自述", "- 证据：")
        self.assertRule("R9")

    # --- R10 ---
    def test_r10_practice_ref_anchor_missing(self):
        self.mutate(
            "knowledge-list.md",
            "practice/01-basics.md#Q1",
            "practice/01-basics.md#Q9",
        )
        self.assertRule("R10")

    def test_r10_lesson_anchor_missing(self):
        self.mutate(
            "records/2026-12-21.md",
            "practice/01-basics.md#Q1",
            "lessons/01-basics.md#A9",
        )
        self.assertRule("R10")

    def test_r10_ref_file_missing(self):
        self.mutate(
            "records/2026-12-21.md",
            "practice/01-basics.md#Q1",
            "practice/09-none.md#Q1",
        )
        self.assertRule("R10")

    def test_r10_todo_k_unknown(self):
        self.mutate("records/2026-12-21.md", "- K02 装饰器：口头自述", "- K88 装饰器：口头自述")
        self.assertRule("R10")

    def test_r10_misconception_k_unknown(self):
        self.mutate("misconceptions.md", "- 证据：K02 自述", "- 证据：K77 自述")
        self.assertRule("R10")

    # --- R11 / misc ---
    def test_r11_evidence_vocab_in_record(self):
        self.mutate(
            "records/2026-12-21.md",
            "| K01 函数 | 已掌握 | C-独立作答 | practice/01-basics.md#Q1 |",
            "| K01 函数 | 已掌握 | 感觉会了 | practice/01-basics.md#Q1 |",
        )
        self.assertRule("R11")

    def test_sources_needs_row(self):
        self.mutate("sources.md", "| 自编 | 自编 | — | 练习 |\n", "")
        self.assertRule("R1") if False else None
        self.assertTrue(self.errors(), "sources without data rows must produce an error")

    # --- R12: numbered, labelled diagrams ---
    def test_r12_valid_mermaid_figure_passes(self):
        self.append("lessons/01-basics.md", FIG_VALID)
        self.assertEqual(self.errors(), [])

    def test_r12_missing_caption(self):
        self.append(
            "lessons/01-basics.md",
            "\n```mermaid\nflowchart LR\n  A[\"① 调用 f\"] --> B[\"② 返回\"]\n```\n",
        )
        self.assertRule("R12")

    def test_r12_missing_labels(self):
        self.append(
            "lessons/01-basics.md",
            "\n**图 1｜函数调用**\n```mermaid\nflowchart LR\n  A[\"定义 f\"] --> B[\"调用 f\"]\n```\n",
        )
        self.assertRule("R12")

    def test_r12_bad_caption_format(self):
        self.append(
            "lessons/01-basics.md",
            "\n图 1 函数调用\n```mermaid\nflowchart LR\n  A[\"① 开始\"]\n```\n",
        )
        self.assertRule("R12")

    def test_r12_sequence_must_start_at_one(self):
        self.append("lessons/01-basics.md", FIG_VALID.replace("**图 1｜", "**图 2｜"))
        self.assertRule("R12")

    def test_r12_sequence_gap(self):
        fig = "\n".join(
            [
                "",
                "**图 1｜函数调用**",
                "```mermaid",
                "flowchart LR",
                '  A["① 调用 f"] --> B["② 返回"]',
                "```",
                "",
                "**图 3｜调用栈**",
                "```mermaid",
                "flowchart TD",
                '  A["① 压栈"] --> B["② 弹栈"]',
                "```",
                "",
            ]
        )
        self.append("lessons/01-basics.md", fig)
        self.assertRule("R12")

    def test_r12_ascii_figure_passes_and_text_block_ignored(self):
        block = "\n".join(
            [
                "",
                "**图 1｜装饰器执行顺序**",
                "```ascii",
                "① 调用 repeat(3) → ② 得到装饰器 → ③ 装饰函数",
                "```",
                "",
                "```text",
                "一段普通文本输出，不是图",
                "```",
                "",
            ]
        )
        self.append("lessons/01-basics.md", block)
        self.assertEqual(self.errors(), [])

    def test_r12_unclosed_block(self):
        self.append(
            "lessons/01-basics.md",
            "\n**图 1｜流程**\n```mermaid\nflowchart LR\n  A[\"① 开始\"] --> B[\"② 结束\"]\n",
        )
        self.assertRule("R12")

    def test_r12_ascii_requires_caption(self):
        self.append(
            "lessons/01-basics.md",
            "\n```ascii\n① 开始 → ② 结束\n```\n",
        )
        self.assertRule("R12")

    # --- R13: answer table ---
    def test_r13_answer_table_empty_eval_allowed(self):
        self.write_file("practice/02-answer.md", ANSWER_TABLE_PRACTICE)
        self.assertEqual(self.errors(), [])

    def test_r13_bad_header(self):
        self.write_file("practice/02-answer.md", ANSWER_TABLE_PRACTICE)
        self.mutate("practice/02-answer.md", "| 题号 | 我的答案 | 备注 |", "| 题号 | 答案 | 备注 |")
        self.assertRule("R13")

    def test_r13_missing_row(self):
        self.write_file("practice/02-answer.md", ANSWER_TABLE_PRACTICE)
        self.mutate("practice/02-answer.md", "| Q1 |  |  |\n", "")
        self.assertRule("R13")

    def test_r13_unknown_row(self):
        self.write_file("practice/02-answer.md", ANSWER_TABLE_PRACTICE)
        self.mutate("practice/02-answer.md", "| Q1 |  |  |\n", "| Q1 |  |  |\n| Q9 | x |  |\n")
        self.assertRule("R13")

    def test_r13_long_answer_unknown_question(self):
        self.write_file("practice/02-answer.md", ANSWER_TABLE_PRACTICE)
        self.mutate(
            "practice/02-answer.md",
            "### Q1（代码/长答案写这里，短答案可留空）",
            "### Q2（代码/长答案写这里，短答案可留空）",
        )
        self.assertRule("R13")

    def test_r13_filled_answers_and_eval_pass(self):
        self.write_file("practice/02-answer.md", ANSWER_TABLE_PRACTICE)
        self.mutate("practice/02-answer.md", "| Q1 |  |  |", "| Q1 | def f(): pass |  |")
        self.mutate(
            "practice/02-answer.md",
            "## 作答与评估\n",
            "## 作答与评估\n### Q1\n- 用户原答：def f(): pass\n- 结果：正确\n- 证据等级：C-独立作答\n- 说明：正确\n- 去向：无\n",
        )
        self.assertEqual(self.errors(), [])

    # --- CLI ---
    def run_cli(self, *args):
        return subprocess.run(
            [sys.executable, str(SCRIPT), *args],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )

    def test_cli_ok_exit_0(self):
        r = self.run_cli(str(self.dir))
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)

    def test_cli_error_exit_1_and_line_format(self):
        self.mutate("profile.md", "## 偏好", "## 习惯")
        r = self.run_cli(str(self.dir))
        self.assertEqual(r.returncode, 1, r.stdout + r.stderr)
        self.assertIn("R2 profile.md", r.stdout)

    def test_cli_json(self):
        self.mutate("profile.md", "## 偏好", "## 习惯")
        r = self.run_cli(str(self.dir), "--json")
        self.assertEqual(r.returncode, 1)
        data = json.loads(r.stdout)
        self.assertFalse(data["ok"])
        self.assertTrue(any(e["rule"] == "R2" for e in data["errors"]))

    def test_cli_json_ok(self):
        r = self.run_cli(str(self.dir), "--json")
        self.assertEqual(r.returncode, 0)
        data = json.loads(r.stdout)
        self.assertTrue(data["ok"])
        self.assertEqual(data["errors"], [])


if __name__ == "__main__":
    unittest.main()
