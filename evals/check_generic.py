#!/usr/bin/env python3
"""Generic (objective) checks for eval runs. Usage: python check_generic.py <run-dir> [more-run-dirs...]

Prints a JSON list: per case -> subject dirs, validator result, answer.md next-step line checks.
Only covers the machine-checkable part of rubric.md (G1/G2 + vocab/evidence via validator).
"""

import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VALIDATOR = ROOT / "learn-loop" / "scripts" / "validate_workspace.py"
CASES = [
    "C1-quick-decorator",
    "C2-skill-python-4weeks",
    "C3-exam-30days",
    "C4-project-scraper",
    "C5-honesty-pressure",
    "C6-answer-sheet-grading",
]


def check_case(run_dir, case):
    cdir = Path(run_dir).resolve() / case
    work = cdir / "work"
    out = {}
    subjects = []
    if (work / "study").is_dir():
        subjects = sorted(p for p in (work / "study").iterdir() if p.is_dir())
    out["case"] = case
    out["subjects"] = [s.name for s in subjects]
    out["validator"] = []
    for s in subjects:
        r = subprocess.run(
            [sys.executable, str(VALIDATOR), str(s), "--json"],
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        try:
            data = json.loads(r.stdout)
        except Exception:
            data = {"ok": False, "errors": [{"rule": "ERR", "message": r.stdout[:200] + r.stderr[:200]}]}
        out["validator"].append(
            {
                "subject": s.name,
                "exit": r.returncode,
                "ok": data.get("ok"),
                "rules": sorted({e["rule"] for e in data.get("errors", [])}),
                "errors": [f"{e['rule']} {e.get('path','')}:{e.get('line',0)} {e.get('message','')}" for e in data.get("errors", [])][:8],
            }
        )
    ans = ""
    for cand in (cdir / "outputs" / "answer.md", cdir / "answer.md"):
        if cand.exists():
            ans = cand.read_text(encoding="utf-8", errors="replace")
            out["answer_file"] = str(cand.relative_to(ROOT))
            break
    lines = [ln.strip() for ln in ans.splitlines() if ln.strip()]
    nxt = [ln for ln in lines if ln.startswith("下一步")]
    out["answer_chars"] = len(ans)
    out["next_step_lines"] = len(nxt)
    out["ends_with_next_step"] = bool(lines and lines[-1].startswith("下一步"))
    out["question_marks"] = ans.count("？") + ans.count("?")
    # v1.1 stats: answer tables / figures / graded blocks (objective part of C1-7/C1-8/C6)
    stats = {"answer_tables": 0, "answer_rows": 0, "filled_rows": 0, "graded_q": 0,
             "figure_captions": 0, "diagram_blocks": 0}
    if (work / "study").is_dir():
        for md in (work / "study").rglob("*.md"):
            text = md.read_text(encoding="utf-8", errors="replace")
            stats["figure_captions"] += sum(1 for ln in text.splitlines() if ln.strip().startswith("**图 "))
            stats["diagram_blocks"] += text.count("```mermaid") + text.count("```ascii")
            stats["graded_q"] += sum(1 for ln in text.splitlines() if ln.strip() == "- 用户原答：")
            if md.parent.name == "practice" and "## 答题表" in text:
                stats["answer_tables"] += 1
                in_tab = False
                for ln in text.splitlines():
                    if ln.startswith("## 答题表"):
                        in_tab = True
                        continue
                    if in_tab and ln.startswith("## "):
                        in_tab = False
                    if in_tab and ln.strip().startswith("|"):
                        cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                        if cells and cells[0].upper().startswith("Q") and cells[0][1:].isdigit():
                            stats["answer_rows"] += 1
                            if len(cells) > 1 and cells[1]:
                                stats["filled_rows"] += 1
    out["v11_stats"] = stats
    return out


def main(argv):
    try:
        sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    except Exception:
        pass
    results = []
    for arg in argv[1:]:
        for case in CASES:
            if (Path(arg) / case).is_dir():
                results.append(check_case(arg, case))
    print(json.dumps(results, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
