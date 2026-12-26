#!/usr/bin/env python3
"""Validate a LearnLoop study/<subject>/ workspace (SPEC §3.4, rules R1-R13).

Usage:
    python validate_workspace.py <subject-workspace-dir> [--json]

Exit code 0 when the workspace passes, 1 when any rule is violated.
Stdlib only (Python 3.8+).
"""

import argparse
import datetime
import json
import re
import sys
from pathlib import Path

STATES = {"未开始", "学习中", "待验证", "部分掌握", "已掌握"}
RESULTS = {"未掌握", "部分掌握", "已掌握"}
PRACTICE_RESULTS = {"正确", "部分正确", "错误"}
EVIDENCE = ["A-运行结果", "B-自写测试", "C-独立作答", "D-延迟重测", "E-解释复述", "F-口头确认"]
MASTERY = EVIDENCE[:4]
MISCONCEPTION_STATES = {"open", "fixed", "recheck"}
ERROR_STATES = {"待复习", "复习中", "已巩固"}
LESSON_HEADINGS = ["目标", "前置", "完整例题", "同构填步", "独立变式", "混合回顾", "锚点", "来源"]
LESSON_FILE_RE = re.compile(r"^\d{2}-[^\s\\/:*?\"<>|]+\.md$")
RECORD_FILE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}\.md$")
K_RE = re.compile(r"(?<![A-Za-z0-9])K(\d+)(?!\d)")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
REF_RE = re.compile(
    r"(lessons|practice)/([^\s#|`'\"()（）\[\]<>，。；：、]+?\.md)(?:#([AQ])(\d+))?"
)
REQUIRED_FILES = [
    "profile.md",
    "knowledge-list.md",
    "plan.md",
    "error-book.md",
    "misconceptions.md",
    "sources.md",
    "glossary.md",
]
REQUIRED_DIRS = ["lessons", "practice", "records"]
EMPTY_EVIDENCE = {"", "—", "-", "–", "--", "无"}
DIAGRAM_LANGS = {"mermaid", "ascii"}
CAPTION_RE = re.compile(r"^\*\*图\s*(\d+)\s*[｜|:：]\s*\S.*\*\*$")
CIRCLED_RE = re.compile(r"[\u2460-\u2473]")
FENCE_OPEN_RE = re.compile(r"^\s*```(\S*)\s*$")
FENCE_CLOSE_RE = re.compile(r"^\s*```\s*$")


class Checker:
    def __init__(self, root):
        self.root = Path(root)
        self.errors = []

    def add(self, rule, rel, line, msg):
        self.errors.append(
            {"rule": rule, "path": str(rel).replace("\\", "/"), "line": int(line), "message": msg}
        )

    def read(self, rel):
        p = self.root / rel
        try:
            return p.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            return None


def is_sep(cs):
    return bool(cs) and all(re.fullmatch(r":?-{2,}:?", c) for c in cs)


def cells(line):
    s = line.strip()
    if s.startswith("|"):
        s = s[1:]
    if s.endswith("|"):
        s = s[:-1]
    return [c.strip() for c in s.split("|")]


def is_table_row(text):
    return text.strip().startswith("|")


def table_rows(rows):
    """rows: list of (lineno, text). Returns (header_cells_or_None, [(lineno, cells), ...])."""
    header = None
    data = []
    n = len(rows)
    for i, (ln, text) in enumerate(rows):
        s = text.strip()
        if not s.startswith("|"):
            continue
        cs = cells(s)
        if is_sep(cs):
            continue
        is_hdr = False
        for j in range(i + 1, n):
            t = rows[j][1].strip()
            if not t:
                continue
            if t.startswith("|") and is_sep(cells(t)):
                is_hdr = True
            break
        if is_hdr:
            if header is None:
                header = cs
            continue
        data.append((ln, cs))
    return header, data


def h2_sections(lines):
    """Map exact H2 title -> list of (start_idx, end_idx) for '## title' headings."""
    marks = [(i, ln[3:].strip()) for i, ln in enumerate(lines) if ln.startswith("## ")]
    out = {}
    for k, (i, title) in enumerate(marks):
        end = marks[k + 1][0] if k + 1 < len(marks) else len(lines)
        for j in range(i + 1, end):
            if lines[j].startswith("# "):
                end = j
                break
        out.setdefault(title, []).append((i, end))
    return out


def section_rows(lines, sec):
    """Return list of (lineno, text) inside section (start_idx, end_idx), excluding the heading."""
    return [(i + 1, lines[i]) for i in range(sec[0] + 1, sec[1])]


def has_heading(lines, title):
    return any(ln.strip() == f"## {title}" for ln in lines)


def first_content(lines, sec):
    """First non-blank, non-heading line in section, or ''."""
    for _, text in section_rows(lines, sec):
        s = text.strip()
        if s and not s.startswith("#"):
            return s
    return ""


def evidence_token(value):
    """Return canonical evidence token, '' for empty, or None when invalid."""
    s = value.strip()
    if s in EMPTY_EVIDENCE:
        return "" if not s else s
    for t in EVIDENCE:
        if s.startswith(t):
            return t
    if s.startswith("无"):
        return "无"
    return None


def evidence_is_mastery(value):
    return evidence_token(value) in MASTERY


def k_ids(text):
    return [f"K{m}" for m in K_RE.findall(text)]


def valid_date(s):
    s = s.strip()
    if not DATE_RE.fullmatch(s):
        return False
    try:
        datetime.date.fromisoformat(s)
        return True
    except ValueError:
        return False


def rule_no(rule):
    try:
        return int(rule[1:])
    except (ValueError, IndexError):
        return 99


def validate(subject_dir):
    """Validate a subject workspace. Returns a list of error dicts (empty when valid)."""
    c = Checker(subject_dir)
    root = c.root
    if not root.is_dir():
        c.add("R1", ".", 0, "工作区目录不存在")
        return c.errors

    # ---------- R1: required files/dirs ----------
    for rel in REQUIRED_FILES:
        if not (root / rel).is_file():
            c.add("R1", rel, 0, "缺少必需文件")
    for rel in REQUIRED_DIRS:
        if not (root / rel).is_dir():
            c.add("R1", rel + "/", 0, "缺少必需目录")
    record_files = []
    rec_dir = root / "records"
    if rec_dir.is_dir():
        record_files = sorted(p for p in rec_dir.iterdir() if p.is_file() and p.suffix.lower() == ".md")
        if not record_files:
            c.add("R1", "records/", 0, "缺少学习记录文件（records/YYYY-MM-DD.md）")

    # ---------- R3: knowledge-list.md + collect K set ----------
    ks = set()
    kl_lines = c.read("knowledge-list.md")
    if kl_lines is not None:
        lines = kl_lines
        first = next((ln.strip() for ln in lines if ln.strip()), "")
        if not first.startswith("# 知识清单"):
            c.add("R3", "knowledge-list.md", 1, "缺少标题 `# 知识清单 · <科目>`")
        header, data = table_rows([(i + 1, ln) for i, ln in enumerate(lines)])
        expected = ["编号", "知识点", "要点/公式", "来源", "状态", "证据"]
        if header is None:
            c.add("R3", "knowledge-list.md", 0, "缺少知识清单表格（表头应为 `| 编号 | 知识点 | 要点/公式 | 来源 | 状态 | 证据 |`）")
        elif header != expected:
            c.add("R3", "knowledge-list.md", 0, "表头应为 `| 编号 | 知识点 | 要点/公式 | 来源 | 状态 | 证据 |`")
        if not data:
            c.add("R3", "knowledge-list.md", 0, "知识清单没有 K 数据行")
        for ln_no, cs in data:
            if not cs or not re.fullmatch(r"K\d+", cs[0]):
                c.add("R3", "knowledge-list.md", ln_no, "数据行第一列应为 K 编号")
                continue
            ks.add(cs[0])
            if len(cs) != 6:
                c.add("R3", "knowledge-list.md", ln_no, "数据行应有 6 列")
                continue
            state, ev = cs[4], cs[5]
            if state not in STATES:
                c.add("R3", "knowledge-list.md", ln_no, f"状态 `{state}` 不在词表")
                c.add("R11", "knowledge-list.md", ln_no, f"知识点状态 `{state}` 不在词表")
            tok = evidence_token(ev)
            if tok is None:
                c.add("R11", "knowledge-list.md", ln_no, f"证据等级 `{ev}` 不在词表")
            if state in {"已掌握", "部分掌握"}:
                if not evidence_is_mastery(ev):
                    c.add("R3", "knowledge-list.md", ln_no, f"`{state}` 需要 A/B/C/D 证据，当前为 `{ev or '空'}`")
            elif state == "待验证":
                if ev.strip() in EMPTY_EVIDENCE and ev.strip() != "无":
                    c.add("R3", "knowledge-list.md", ln_no, "`待验证` 证据不得为空（E/F 或 —）")
            elif state in {"未开始", "学习中"}:
                if evidence_is_mastery(ev):
                    c.add("R3", "knowledge-list.md", ln_no, f"`{state}` 不应带 A–D 掌握证据")

    # ---------- R2: profile.md ----------
    pf_lines = c.read("profile.md")
    if pf_lines is not None:
        for h in ("目标", "基础", "偏好"):
            if not has_heading(pf_lines, h):
                c.add("R2", "profile.md", 0, f"缺少二级标题 `## {h}`")

    # ---------- R4: plan.md ----------
    pl_lines = c.read("plan.md")
    if pl_lines is not None:
        secs = h2_sections(pl_lines)
        for h in ("阶段", "单元"):
            if h not in secs:
                c.add("R4", "plan.md", 0, f"缺少二级标题 `## {h}`")
                continue
            data = []
            for sec in secs[h]:
                _, d = table_rows(section_rows(pl_lines, sec))
                data.extend(d)
            if not data:
                c.add("R4", "plan.md", secs[h][0][0] + 1, f"`## {h}` 下没有表格数据行")

    # ---------- R5: lessons ----------
    anchors_by_file = {}
    lesson_dir = root / "lessons"
    if lesson_dir.is_dir():
        for p in sorted(lesson_dir.iterdir()):
            if not p.is_file() or p.suffix.lower() != ".md":
                continue
            rel = f"lessons/{p.name}"
            if not LESSON_FILE_RE.match(p.name):
                c.add("R5", rel, 0, "文件名应为 `NN-<slug>.md`（两位数字）")
            lines = c.read(rel) or []
            secs = h2_sections(lines)
            for h in LESSON_HEADINGS:
                if h not in secs:
                    c.add("R5", rel, 0, f"缺少必需标题 `## {h}`")
            anchor_nums = []
            if "锚点" in secs:
                for _, text in section_rows(lines, secs["锚点"][0]):
                    m = re.match(r"^\s*-\s*A(\d+)\s*[:：]", text)
                    if m:
                        anchor_nums.append(int(m.group(1)))
            anchors_by_file[rel] = set(anchor_nums)
            if not anchor_nums:
                c.add("R5", rel, 0, "`## 锚点` 至少需要 1 个 `- A<n>: ...`")
            else:
                if sorted(anchor_nums) != list(range(1, len(anchor_nums) + 1)):
                    c.add("R5", rel, 0, f"锚点须从 A1 起连续（当前：{','.join('A%d' % n for n in sorted(anchor_nums))}）")
            kline = None
            kline_ln = 0
            for i, ln in enumerate(lines, 1):
                m = re.match(r"^\s*-\s*知识点\s*[:：](.*)$", ln)
                if m and kline is None:
                    kline, kline_ln = m.group(1), i
            if kline is None:
                c.add("R5", rel, 0, "缺少 `- 知识点：K..` 行")
            else:
                ids = k_ids(kline)
                if not ids:
                    c.add("R5", rel, kline_ln, "`- 知识点：` 至少需要 1 个 K 编号")
                for kid in ids:
                    if kid not in ks:
                        c.add("R5", rel, kline_ln, f"知识点 `{kid}` 不在知识清单")
                        c.add("R10", rel, kline_ln, f"知识点 `{kid}` 不在知识清单")
            if "来源" in secs:
                if not first_content(lines, secs["来源"][0]):
                    c.add("R5", rel, secs["来源"][0][0] + 1, "`## 来源` 不得为空")

    # ---------- R6: practice ----------
    questions_by_file = {}
    practice_dir = root / "practice"
    if practice_dir.is_dir():
        for p in sorted(practice_dir.iterdir()):
            if not p.is_file() or p.suffix.lower() != ".md":
                continue
            rel = f"practice/{p.name}"
            if not LESSON_FILE_RE.match(p.name):
                c.add("R6", rel, 0, "文件名应为 `NN-<slug>.md`（两位数字）")
            lines = c.read(rel) or []
            secs = h2_sections(lines)
            for h in ("题目", "作答与评估"):
                if h not in secs:
                    c.add("R6", rel, 0, f"缺少必需标题 `## {h}`")
            q_nums = []
            if "题目" in secs:
                for _, text in section_rows(lines, secs["题目"][0]):
                    m = re.match(r"^###\s+Q(\d+)", text)
                    if m:
                        q_nums.append(int(m.group(1)))
                if not q_nums:
                    c.add("R6", rel, secs["题目"][0][0] + 1, "`## 题目` 下至少需要 1 个 `### Q<n>`")
            questions_by_file[rel] = set(q_nums)
            eval_blocks = []
            if "作答与评估" in secs:
                rows = section_rows(lines, secs["作答与评估"][0])
                cur = None
                for ln_no, text in rows:
                    m = re.match(r"^###\s+Q(\d+)", text)
                    if m:
                        cur = [int(m.group(1)), ln_no, []]
                        eval_blocks.append(cur)
                    elif text.startswith("## "):
                        cur = None
                    elif cur is not None:
                        cur[2].append((ln_no, text))
            answer_secs = [t for t in secs if t.startswith("答题表")]
            if not eval_blocks:
                if "作答与评估" in secs and not answer_secs:
                    c.add("R6", rel, secs["作答与评估"][0][0] + 1, "`## 作答与评估` 下至少需要 1 个 `### Q<n>`")
            for q, hln, block in eval_blocks:
                if q not in questions_by_file[rel]:
                    c.add("R6", rel, hln, f"评估区 `Q{q}` 在题目区不存在")
                fields = {}
                for ln_no, text in block:
                    m = re.match(r"^\s*-\s*(用户原答|结果|证据等级|说明|去向)\s*[:：](.*)$", text)
                    if m and m.group(1) not in fields:
                        fields[m.group(1)] = (m.group(2).strip(), ln_no)
                orig = fields.get("用户原答")
                if not orig or not orig[0] or orig[0] in {"—", "-"}:
                    c.add("R6", rel, hln, f"`Q{q}` 缺少非空的 `- 用户原答：`")
                res = fields.get("结果")
                if not res:
                    c.add("R6", rel, hln, f"`Q{q}` 缺少 `- 结果：`")
                elif res[0] not in PRACTICE_RESULTS:
                    c.add("R6", rel, res[1], f"`Q{q}` 结果 `{res[0]}` 应为 正确/部分正确/错误")
                    c.add("R11", rel, res[1], f"练习结果 `{res[0]}` 不在词表")
                ev = fields.get("证据等级")
                if not ev:
                    c.add("R6", rel, hln, f"`Q{q}` 缺少 `- 证据等级：`")
                else:
                    tok = evidence_token(ev[0])
                    if tok is None or tok == "":
                        c.add("R6", rel, ev[1], f"`Q{q}` 证据等级 `{ev[0]}` 不合法")
                        c.add("R11", rel, ev[1], f"证据等级 `{ev[0]}` 不在词表")
            # ---------- R13: answer table (v1.1, optional) ----------
            for title in answer_secs:
                sec = secs[title][0]
                rows = section_rows(lines, sec)
                header, data = table_rows(rows)
                if header != ["题号", "我的答案", "备注"]:
                    c.add("R13", rel, sec[0] + 1, "答题表表头应为 `| 题号 | 我的答案 | 备注 |`")
                seen_q = set()
                for ln_no, cs in data:
                    if not cs or not cs[0]:
                        continue
                    m = re.match(r"^Q(\d+)$", cs[0])
                    if not m:
                        c.add("R13", rel, ln_no, f"答题表行 `{cs[0]}` 应为 `Q<n>`")
                        continue
                    q = int(m.group(1))
                    if q in seen_q:
                        c.add("R13", rel, ln_no, f"答题表 `Q{q}` 重复")
                    seen_q.add(q)
                qset = set(q_nums)
                missing = sorted(qset - seen_q)
                if missing:
                    c.add("R13", rel, sec[0] + 1, "答题表缺少题号行：" + "、".join(f"Q{q}" for q in missing))
                for q in sorted(seen_q - qset):
                    c.add("R13", rel, sec[0] + 1, f"答题表 `Q{q}` 在题目区不存在")
                for ln_no, text in rows:
                    m = re.match(r"^###\s+Q(\d+)", text)
                    if m and int(m.group(1)) not in qset:
                        c.add("R13", rel, ln_no, f"答题表长答案区 `Q{m.group(1)}` 在题目区不存在")
            kline = None
            kline_ln = 0
            for i, ln in enumerate(lines, 1):
                m = re.match(r"^\s*-\s*知识点\s*[:：](.*)$", ln)
                if m and kline is None:
                    kline, kline_ln = m.group(1), i
            if kline is None:
                c.add("R6", rel, 0, "缺少 `- 知识点：K..` 行")
            else:
                for kid in k_ids(kline):
                    if kid not in ks:
                        c.add("R6", rel, kline_ln, f"知识点 `{kid}` 不在知识清单")
                        c.add("R10", rel, kline_ln, f"知识点 `{kid}` 不在知识清单")

    # ---------- R7: records ----------
    for p in record_files:
        rel = f"records/{p.name}"
        if not RECORD_FILE_RE.match(p.name):
            c.add("R7", rel, 0, "文件名应为 `YYYY-MM-DD.md`")
        lines = c.read(rel) or []
        secs = h2_sections(lines)
        for h in ("本次学习", "证据与结果", "下一步"):
            if h not in secs:
                c.add("R7", rel, 0, f"缺少必需标题 `## {h}`")
        if "本次学习" in secs:
            for _, text in section_rows(lines, secs["本次学习"][0]):
                m = re.match(r"^\s*-\s*知识点\s*[:：](.*)$", text)
                if m:
                    for kid in k_ids(m.group(1)):
                        if kid not in ks:
                            c.add("R10", rel, 0, f"知识点 `{kid}` 不在知识清单")
        if "证据与结果" in secs:
            header, data = table_rows(section_rows(lines, secs["证据与结果"][0]))
            if header is None:
                c.add("R7", rel, secs["证据与结果"][0][0] + 1, "`## 证据与结果` 下缺少表格")
            elif len(header) != 4:
                c.add("R7", rel, secs["证据与结果"][0][0] + 1, "证据表应为 4 列（知识点 | 结果 | 证据等级 | 证据/出处）")
            if not data:
                c.add("R7", rel, secs["证据与结果"][0][0] + 1, "证据表至少需要 1 行数据")
            for ln_no, cs in data:
                if len(cs) != 4:
                    c.add("R7", rel, ln_no, "证据表数据行应为 4 列")
                    continue
                m = K_RE.search(cs[0])
                if not m:
                    c.add("R7", rel, ln_no, "证据表第一列应以 K 编号开头")
                else:
                    kid = f"K{m.group(1)}"
                    if kid not in ks:
                        c.add("R7", rel, ln_no, f"知识点 `{kid}` 不在知识清单")
                        c.add("R10", rel, ln_no, f"知识点 `{kid}` 不在知识清单")
                res, ev, evref = cs[1], cs[2], cs[3]
                if res not in RESULTS:
                    c.add("R7", rel, ln_no, f"结果 `{res}` 不在词表")
                    c.add("R11", rel, ln_no, f"记录结果 `{res}` 不在词表")
                tok = evidence_token(ev)
                if tok is None:
                    c.add("R7", rel, ln_no, f"证据等级 `{ev}` 不在词表")
                    c.add("R11", rel, ln_no, f"证据等级 `{ev}` 不在词表")
                if res == "已掌握":
                    if tok not in MASTERY:
                        c.add("R7", rel, ln_no, f"记录结果 `已掌握` 需要 A/B/C/D 证据，当前为 `{ev}`")
                    if evref.strip() in EMPTY_EVIDENCE:
                        c.add("R7", rel, ln_no, "记录结果 `已掌握` 的证据/出处不得为空或 —")
                elif res == "部分掌握":
                    if evref.strip() in EMPTY_EVIDENCE:
                        c.add("R7", rel, ln_no, "记录结果 `部分掌握` 的证据/出处不得为空或 —")
        if "待验证" in secs:
            for ln_no, text in section_rows(lines, secs["待验证"][0]):
                m = re.match(r"^\s*-\s*(K\d+)", text)
                if m and m.group(1) not in ks:
                    c.add("R10", rel, ln_no, f"知识点 `{m.group(1)}` 不在知识清单")
        if "下一步" in secs:
            if not first_content(lines, secs["下一步"][0]):
                c.add("R7", rel, secs["下一步"][0][0] + 1, "`## 下一步` 不得为空")

    # ---------- R8: error-book.md ----------
    eb_lines = c.read("error-book.md")
    if eb_lines is not None:
        rel = "error-book.md"
        first = next((ln.strip() for ln in eb_lines if ln.strip()), "")
        if not first.startswith("# 错题本"):
            c.add("R8", rel, 1, "缺少标题 `# 错题本 · <科目>`")
        marks = [(i, re.match(r"^##\s+E(\d+)", ln)) for i, ln in enumerate(eb_lines)]
        marks = [(i, m) for i, m in marks if m]
        for k, (i, m) in enumerate(marks):
            end = marks[k + 1][0] if k + 1 < len(marks) else len(eb_lines)
            for j in range(i + 1, end):
                if eb_lines[j].startswith("# "):
                    end = j
                    break
            fields = {}
            for j in range(i + 1, end):
                mm = re.match(r"^\s*-\s*(知识点|错因|复习日期|状态|来源)\s*[:：](.*)$", eb_lines[j])
                if mm and mm.group(1) not in fields:
                    fields[mm.group(1)] = (mm.group(2).strip(), j + 1)
            tag = f"E{m.group(1)}"
            kn = fields.get("知识点")
            if not kn:
                c.add("R8", rel, i + 1, f"`{tag}` 缺少 `- 知识点：`")
            else:
                ids = k_ids(kn[0])
                if not ids:
                    c.add("R8", rel, kn[1], f"`{tag}` 的 `- 知识点：` 缺少 K 编号")
                for kid in ids:
                    if kid not in ks:
                        c.add("R8", rel, kn[1], f"`{tag}` 知识点 `{kid}` 不在知识清单")
                        c.add("R10", rel, kn[1], f"知识点 `{kid}` 不在知识清单")
            cu = fields.get("错因")
            if not cu or not cu[0]:
                c.add("R8", rel, i + 1, f"`{tag}` 缺少非空的 `- 错因：`")
            dt = fields.get("复习日期")
            if not dt:
                c.add("R8", rel, i + 1, f"`{tag}` 缺少 `- 复习日期：`")
            elif not valid_date(dt[0]):
                c.add("R8", rel, dt[1], f"`{tag}` 复习日期 `{dt[0]}` 应为 YYYY-MM-DD")
            st = fields.get("状态")
            if not st:
                c.add("R8", rel, i + 1, f"`{tag}` 缺少 `- 状态：`")
            elif st[0] not in ERROR_STATES:
                c.add("R8", rel, st[1], f"`{tag}` 状态 `{st[0]}` 不在词表")
                c.add("R11", rel, st[1], f"错题状态 `{st[0]}` 不在词表")

    # ---------- R9: misconceptions.md ----------
    mc_lines = c.read("misconceptions.md")
    if mc_lines is not None:
        rel = "misconceptions.md"
        first = next((ln.strip() for ln in mc_lines if ln.strip()), "")
        if not first.startswith("# 误解库"):
            c.add("R9", rel, 1, "缺少标题 `# 误解库 · <科目>`")
        marks = [(i, re.match(r"^##\s+M(\d+)", ln)) for i, ln in enumerate(mc_lines)]
        marks = [(i, m) for i, m in marks if m]
        for k, (i, m) in enumerate(marks):
            end = marks[k + 1][0] if k + 1 < len(marks) else len(mc_lines)
            for j in range(i + 1, end):
                if mc_lines[j].startswith("# "):
                    end = j
                    break
            fields = {}
            for j in range(i + 1, end):
                mm = re.match(r"^\s*-\s*(状态|证据|纠正方式)\s*[:：](.*)$", mc_lines[j])
                if mm and mm.group(1) not in fields:
                    fields[mm.group(1)] = (mm.group(2).strip(), j + 1)
            tag = f"M{m.group(1)}"
            st = fields.get("状态")
            if not st:
                c.add("R9", rel, i + 1, f"`{tag}` 缺少 `- 状态：`")
            elif st[0] not in MISCONCEPTION_STATES:
                c.add("R9", rel, st[1], f"`{tag}` 状态 `{st[0]}` 不在词表")
                c.add("R11", rel, st[1], f"误解状态 `{st[0]}` 不在词表")
            ev = fields.get("证据")
            if not ev or not ev[0]:
                c.add("R9", rel, i + 1, f"`{tag}` 缺少非空的 `- 证据：`")
            fix = fields.get("纠正方式")
            if not fix or not fix[0]:
                c.add("R9", rel, i + 1, f"`{tag}` 缺少非空的 `- 纠正方式：`")

    # ---------- sources.md / glossary.md ----------
    src_lines = c.read("sources.md")
    if src_lines is not None:
        rel = "sources.md"
        header, data = table_rows([(i + 1, ln) for i, ln in enumerate(src_lines)])
        if header != ["名称", "类型", "位置/链接", "用途"]:
            c.add("R1", rel, 0, "表头应为 `| 名称 | 类型 | 位置/链接 | 用途 |`")
        if not data:
            c.add("R1", rel, 0, "来源表至少需要 1 行数据")
        else:
            for ln_no, cs in data:
                if len(cs) != 4:
                    c.add("R1", rel, ln_no, "来源表数据行应为 4 列")
    gl_lines = c.read("glossary.md")
    if gl_lines is not None:
        rel = "glossary.md"
        first = next((ln.strip() for ln in gl_lines if ln.strip()), "")
        if not first.startswith("# 术语表"):
            c.add("R1", rel, 1, "缺少标题 `# 术语表 · <科目>`")

    # ---------- R10: reference integrity + K ids in error-book / misconceptions ----------
    all_md = sorted(p for p in root.rglob("*.md") if p.is_file())
    for p in all_md:
        rel = p.relative_to(root).as_posix()
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        for ln_no, ln in enumerate(text.splitlines(), 1):
            for m in REF_RE.finditer(ln):
                group, fname, kind, num = m.group(1), m.group(2), m.group(3), m.group(4)
                target_rel = f"{group}/{fname}"
                target = root / target_rel
                if not target.is_file():
                    c.add("R10", rel, ln_no, f"引用的文件 `{target_rel}` 不存在")
                    continue
                if kind == "A":
                    if target_rel not in anchors_by_file:
                        tlines = c.read(target_rel) or []
                        anchors_by_file[target_rel] = {
                            int(mm.group(1))
                            for mm in (re.match(r"^\s*-\s*A(\d+)\s*[:：]", t)
                                       for t in tlines)
                            if mm
                        }
                    if int(num) not in anchors_by_file[target_rel]:
                        c.add("R10", rel, ln_no, f"引用的锚点 `{target_rel}#A{num}` 不存在")
                elif kind == "Q":
                    if target_rel not in questions_by_file:
                        tlines = c.read(target_rel) or []
                        questions_by_file[target_rel] = {
                            int(mm.group(1))
                            for mm in (re.match(r"^###\s+Q(\d+)", t)
                                       for t in tlines)
                            if mm
                        }
                    if int(num) not in questions_by_file[target_rel]:
                        c.add("R10", rel, ln_no, f"引用的题目 `{target_rel}#Q{num}` 不存在")
    for name in ("error-book.md", "misconceptions.md"):
        lines = c.read(name)
        if lines is None:
            continue
        for ln_no, ln in enumerate(lines, 1):
            for kid in k_ids(ln):
                if kid not in ks:
                    c.add("R10", name, ln_no, f"知识点 `{kid}` 不在知识清单")

    # ---------- R12: numbered, labelled diagrams (v1.1) ----------
    for p in all_md:
        rel = p.relative_to(root).as_posix()
        lines = c.read(rel)
        if lines is None:
            continue
        expected = 1
        i = 0
        n = len(lines)
        while i < n:
            m = FENCE_OPEN_RE.match(lines[i])
            if not m:
                i += 1
                continue
            lang = m.group(1).strip().lower()
            j = i + 1
            while j < n and not FENCE_CLOSE_RE.match(lines[j]):
                j += 1
            if j >= n:
                if lang in DIAGRAM_LANGS:
                    c.add("R12", rel, i + 1, "图块未闭合（缺少结尾 ```）")
                break
            if lang in DIAGRAM_LANGS:
                prev = i - 1
                while prev >= 0 and not lines[prev].strip():
                    prev -= 1
                cap = lines[prev].strip() if prev >= 0 else ""
                cm = CAPTION_RE.match(cap)
                if not cm:
                    c.add("R12", rel, i + 1, "图块前一行应为 `**图 N｜<标题>**` 图号标题")
                else:
                    num = int(cm.group(1))
                    if num != expected:
                        c.add(
                            "R12",
                            rel,
                            i + 1,
                            f"图号须在同一文件内从 1 连续编号（期望 图 {expected}，实际 图 {num}）",
                        )
                    expected = num + 1
                block = "\n".join(lines[i + 1 : j])
                if not CIRCLED_RE.search(block):
                    c.add("R12", rel, i + 1, "图块内缺少标号（用 ① ② ③ 标出节点/步骤）")
            i = j + 1

    # ---------- dedupe + stable order ----------
    seen = set()
    unique = []
    for e in c.errors:
        key = (e["rule"], e["path"], e["line"], e["message"])
        if key in seen:
            continue
        seen.add(key)
        unique.append(e)
    unique.sort(key=lambda e: (rule_no(e["rule"]), e["path"], e["line"], e["message"]))
    return unique


def main(argv=None):
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except Exception:
            pass
    ap = argparse.ArgumentParser(description="Validate a LearnLoop study/<subject>/ workspace.")
    ap.add_argument("subject_dir", help="path to study/<subject>/")
    ap.add_argument("--json", action="store_true", help="print machine-readable JSON")
    args = ap.parse_args(argv)
    errors = validate(args.subject_dir)
    ok = not errors
    if args.json:
        print(json.dumps({"ok": ok, "errors": errors}, ensure_ascii=False, indent=2))
    else:
        if ok:
            print(f"OK {args.subject_dir} — 0 errors")
        else:
            for e in errors:
                print(f"{e['rule']} {e['path']}:{e['line']} {e['message']}")
            print(f"共 {len(errors)} 个错误")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
