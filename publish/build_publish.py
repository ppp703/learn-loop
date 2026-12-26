#!/usr/bin/env python3
"""Build the SkillHub publish package for learn-loop.

Usage:
    python publish/build_publish.py

What it does:
    1. copies ``learn-loop/`` (source of truth, untouched) to ``publish/learn-loop/``
    2. rewrites the YAML front matter of the copy's SKILL.md with the extra
       fields SkillHub requires/recommends (slug, displayName, version,
       summary, tags, license) while keeping ``name`` and ``description``
       byte-for-byte identical
    3. zips the package with SKILL.md at the zip root ->
       ``publish/learn-loop-<version>.zip``
    4. validates the publish rules (required fields, kebab-case slug,
       SemVer, file count <= 200, uncompressed size <= 10 MB, and the
       SkillHub extension allowlist -- files without an allowed extension,
       e.g. an extensionless ``LICENSE``, are rejected by SkillHub upload)

Re-run this script after editing anything under ``learn-loop/``.
"""
from __future__ import annotations

import re
import shutil
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "learn-loop"
OUT = ROOT / "publish"
PKG = OUT / "learn-loop"

SLUG = "learn-loop"
DISPLAY_NAME = "学环 LearnLoop"
VERSION = "1.1.0"
LICENSE = "MIT"
TAGS = ["学习", "教育", "学习计划", "考试冲刺", "间隔复习", "错题本", "学习档案", "learning"]
SUMMARY = (
    "把任何学习请求变成可续学的闭环：先诊断、再规划，分步讲解与练习，"
    "用证据判断是否真的学会；图带编号、题写进答题表（填好保存→AI 读表批改），"
    "错题、误解与进度自动记进 study/ 学习档案，换会话一句话就能续学。"
    "支持 quick（限时讲透一个概念或一道题）、exam（考试冲刺）、"
    "skill（几周学会一项技能）、project（边做项目边学）四种模式。"
)

IGNORE = shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store")
MAX_FILES = 200
MAX_BYTES = 10 * 1024 * 1024
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SEMVER_RE = re.compile(r"^\d+\.\d+\.\d+$")

# SkillHub server allowlist (SkillPackagePolicy.ALLOWED_EXTENSIONS).
# Upload is rejected when any package entry lacks one of these extensions;
# an extensionless file such as ``LICENSE`` is the classic offender.
ALLOWED_EXTENSIONS = {
    ".md", ".txt", ".json", ".yaml", ".yml", ".html", ".css", ".csv", ".pdf",
    ".toml", ".xml", ".xsd", ".xsl", ".dtd", ".ini", ".cfg", ".env",
    ".js", ".cjs", ".mjs", ".ts", ".py", ".sh", ".rb", ".go", ".rs", ".java", ".kt",
    ".lua", ".sql", ".r", ".bat", ".ps1", ".zsh", ".bash",
    ".png", ".jpg", ".jpeg", ".svg", ".gif", ".webp", ".ico",
    ".doc", ".xls", ".ppt", ".docx", ".xlsx", ".pptx",
}


def split_front_matter(text: str) -> tuple[list[str], str]:
    """Return (front matter lines, body) of a SKILL.md."""
    if not text.startswith("---"):
        raise SystemExit("SKILL.md must start with YAML front matter")
    parts = text.split("---", 2)
    if len(parts) != 3:
        raise SystemExit("SKILL.md front matter is not closed with ---")
    return parts[1].strip("\n").splitlines(), parts[2]


def field_line(lines: list[str], key: str) -> str:
    """Return the raw 'key: value' line for a single-line front matter field."""
    prefix = key + ":"
    for line in lines:
        if line.startswith(prefix):
            return line.strip()
    raise SystemExit(f"SKILL.md front matter is missing required field: {key}")


def yaml_quote(value: str) -> str:
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def build_front_matter(orig_lines: list[str]) -> str:
    name_line = field_line(orig_lines, "name")
    desc_line = field_line(orig_lines, "description")
    fields = [
        name_line,
        f"slug: {SLUG}",
        f"displayName: {DISPLAY_NAME}",
        f"version: {VERSION}",
        f"summary: {yaml_quote(SUMMARY)}",
        desc_line,
        "tags:",
        *[f"  - {t}" for t in TAGS],
        f"license: {LICENSE}",
    ]
    return "---\n" + "\n".join(fields) + "\n---\n"


def validate_front_matter(front: str) -> None:
    required = ("name:", "slug:", "displayName:", "version:", "summary:", "description:")
    for key in required:
        if key not in front:
            raise SystemExit(f"publish front matter is missing: {key}")
    if not SLUG_RE.match(SLUG) or not (2 <= len(SLUG) <= 128):
        raise SystemExit(f"slug is not kebab-case (2-128): {SLUG!r}")
    if not SEMVER_RE.match(VERSION):
        raise SystemExit(f"version is not SemVer: {VERSION!r}")


def main() -> int:
    src_skill = SRC / "SKILL.md"
    if not src_skill.is_file():
        raise SystemExit(f"missing source skill: {src_skill}")

    orig_lines, body = split_front_matter(src_skill.read_text(encoding="utf-8"))
    front = build_front_matter(orig_lines)
    validate_front_matter(front)

    OUT.mkdir(parents=True, exist_ok=True)
    if PKG.exists():
        shutil.rmtree(PKG)
    shutil.copytree(SRC, PKG, ignore=IGNORE)
    (PKG / "SKILL.md").write_text(front + body, encoding="utf-8", newline="\n")

    files = sorted(p for p in PKG.rglob("*") if p.is_file())
    total = sum(p.stat().st_size for p in files)
    if len(files) > MAX_FILES:
        raise SystemExit(f"too many files: {len(files)} > {MAX_FILES}")
    if total > MAX_BYTES:
        raise SystemExit(f"package too large: {total} > {MAX_BYTES} bytes")
    bad_ext = [
        p.relative_to(PKG).as_posix()
        for p in files
        if p.suffix.lower() not in ALLOWED_EXTENSIONS
    ]
    if bad_ext:
        raise SystemExit(f"files without a SkillHub-allowed extension: {bad_ext}")

    zip_path = OUT / f"{SLUG}-{VERSION}.zip"
    if zip_path.exists():
        zip_path.unlink()
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for f in files:
            zf.write(f, f.relative_to(PKG).as_posix())

    with zipfile.ZipFile(zip_path) as zf:
        names = zf.namelist()
        if "SKILL.md" not in names:
            raise SystemExit("zip root has no SKILL.md")
        bad = [n for n in names if n.startswith("/") or ".." in n.split("/")]
        if bad:
            raise SystemExit(f"unsafe zip entries: {bad}")

    print(f"package : {PKG}")
    print(f"zip     : {zip_path}  ({zip_path.stat().st_size} bytes)")
    print(f"files   : {len(files)}  (uncompressed {total} bytes)")
    print(f"slug    : {SLUG}  | displayName: {DISPLAY_NAME} | version: {VERSION}")
    print("front matter:")
    print(front.rstrip())
    return 0


if __name__ == "__main__":
    sys.exit(main())
