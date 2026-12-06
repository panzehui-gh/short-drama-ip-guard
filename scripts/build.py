#!/usr/bin/env python3
"""Rebuild ALL-IN-ONE.md and the upload packages in dist/.

Run from anywhere:  python3 scripts/build.py

Outputs
  ALL-IN-ONE.md                        SKILL.md plus every reference file, in one file
  dist/short-drama-ip-guard.zip        skill folder at the zip root (Claude, ChatGPT)
  dist/short-drama-ip-guard-flat.zip   SKILL.md at the zip root (Gemini app and
                                       platforms that expect it there)

Only SKILL.md and references/ go into the packages. Standard library only.
"""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NAME = "short-drama-ip-guard"
REFERENCES = [
    "story-adaptation.md",
    "likeness-and-voice.md",
    "downstream-prompts.md",
    "release-audit.md",
    "legal-basis.md",
]
# Fixed timestamp so that rebuilding unchanged sources gives identical zips.
ZIP_DATE = (2026, 1, 1, 0, 0, 0)


def read(path: Path) -> str:
    """Read as UTF-8 with LF line endings, whatever the checkout produced."""
    text = path.read_bytes().decode("utf-8-sig")
    return text.replace("\r\n", "\n").replace("\r", "\n")


def split_frontmatter(text: str) -> tuple[dict[str, str], str]:
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        sys.exit("SKILL.md has no YAML frontmatter")
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip('"')
    return fields, text[match.end():].lstrip("\n")


def check_frontmatter(fields: dict[str, str]) -> None:
    name = fields.get("name", "")
    description = fields.get("description", "")
    problems = []
    if name != NAME:
        problems.append(f"name is {name!r}, expected {NAME!r}")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64:
        problems.append("name must be lowercase letters, digits and hyphens, 64 characters at most")
    if not description:
        problems.append("description is empty")
    if len(description) > 1024:
        problems.append(f"description is {len(description)} characters, the limit is 1024")
    if "<" in description or ">" in description:
        problems.append("description must not contain angle brackets")
    if problems:
        sys.exit("SKILL.md frontmatter: " + "; ".join(problems))


def demote_headings(markdown: str) -> str:
    """Push every heading down one level, leaving fenced code blocks alone."""
    out, in_fence = [], False
    for line in markdown.splitlines():
        if line.lstrip().startswith("```"):
            in_fence = not in_fence
        if not in_fence and line.startswith("#"):
            line = "#" + line
        out.append(line)
    return "\n".join(out)


def render_all_in_one(body: str) -> str:
    parts = [
        "> short-drama-ip-guard 单文件版。由 `scripts/build.py` 生成，"
        "内容是 SKILL.md 和 references/ 下全部参考文件的合并，"
        "给读不了多文件 skill 的模型用：整份贴给模型，或作为附件上传。"
        "正文里提到的 `references/xxx.md` 都在本文件后半部分的同名章节。"
        "请完整阅读，并在整段对话里遵守。",
        "",
        body.rstrip(),
    ]
    for ref in REFERENCES:
        parts += [
            "",
            "---",
            "",
            f"（以下是 `references/{ref}` 的全文）",
            "",
            demote_headings(read(ROOT / "references" / ref)).rstrip(),
        ]
    return "\n".join(parts) + "\n"


def build_all_in_one(body: str) -> None:
    (ROOT / "ALL-IN-ONE.md").write_bytes(render_all_in_one(body).encode("utf-8"))


def write_zip(target: Path, prefix: str) -> None:
    files = [ROOT / "SKILL.md"] + [ROOT / "references" / ref for ref in REFERENCES]
    with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
        for path in files:
            info = zipfile.ZipInfo(prefix + path.relative_to(ROOT).as_posix(), date_time=ZIP_DATE)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, read(path).encode("utf-8"))


def main() -> None:
    missing = [ref for ref in REFERENCES if not (ROOT / "references" / ref).is_file()]
    if missing:
        sys.exit("missing reference files: " + ", ".join(missing))
    fields, body = split_frontmatter(read(ROOT / "SKILL.md"))
    check_frontmatter(fields)
    build_all_in_one(body)
    dist = ROOT / "dist"
    dist.mkdir(exist_ok=True)
    write_zip(dist / f"{NAME}.zip", f"{NAME}/")
    write_zip(dist / f"{NAME}-flat.zip", "")
    print("ALL-IN-ONE.md")
    print(f"dist/{NAME}.zip")
    print(f"dist/{NAME}-flat.zip")


if __name__ == "__main__":
    main()
