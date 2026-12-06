#!/usr/bin/env python3
"""Check that this copy of short-drama-ip-guard is complete and loadable.

Run from anywhere:  python3 scripts/selfcheck.py

It reads files only and changes nothing. The last line of output is either
  SELFCHECK PASSED
or
  SELFCHECK FAILED: <n> problem(s)
and the exit code is 0 or 1 to match. Standard library only.
"""

from __future__ import annotations

import re
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import build  # noqa: E402  (the sibling build.py)

ROOT = build.ROOT
NAME = build.NAME

problems: list[str] = []
warnings: list[str] = []


def ok(message: str) -> None:
    print(f"[OK]   {message}")


def fail(message: str) -> None:
    problems.append(message)
    print(f"[FAIL] {message}")


def warn(message: str) -> None:
    warnings.append(message)
    print(f"[WARN] {message}")


def normalized(data: bytes) -> str:
    return data.decode("utf-8-sig").replace("\r\n", "\n").replace("\r", "\n")


def check_skill_md() -> str | None:
    path = ROOT / "SKILL.md"
    if not path.is_file():
        fail("SKILL.md is missing from the skill folder")
        return None
    raw = path.read_bytes()
    try:
        text = normalized(raw)
    except UnicodeDecodeError as error:
        fail(f"SKILL.md is not valid UTF-8 ({error})")
        return None
    if raw.startswith(b"\xef\xbb\xbf"):
        warn("SKILL.md starts with a byte order mark; some loaders reject that")
    if b"\r\n" in raw:
        warn("SKILL.md has Windows line endings; strict loaders may not find the frontmatter")
    match = re.match(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        fail("SKILL.md does not start with a YAML frontmatter block between two --- lines")
        return None
    fields: dict[str, str] = {}
    for line in match.group(1).splitlines():
        key, sep, value = line.partition(":")
        if sep:
            fields[key.strip()] = value.strip().strip('"')
    name = fields.get("name", "")
    description = fields.get("description", "")
    if name == NAME:
        ok(f"frontmatter name is {NAME}")
    else:
        fail(f"frontmatter name is {name!r}, expected {NAME!r}")
    if not description:
        fail("frontmatter description is empty")
    elif len(description) > 1024:
        fail(f"description is {len(description)} characters, the limit is 1024")
    elif "<" in description or ">" in description:
        fail("description contains angle brackets")
    else:
        ok(
            f"description is {len(description)} characters, "
            f"{len(description.encode('utf-8'))} bytes (limit 1024)"
        )
    extra = sorted(set(fields) - {"name", "description"})
    if extra:
        warn("frontmatter has extra keys that some tools reject: " + ", ".join(extra))
    if ROOT.name == NAME:
        ok("folder name matches the skill name")
    else:
        warn(
            f"the folder is named {ROOT.name!r}; tools that follow the Agent Skills "
            f"standard expect {NAME!r}, so rename it if the skill does not show up"
        )
    version = re.search(r"版本\s*([0-9]+\.[0-9]+\.[0-9]+)", text)
    if version:
        ok(f"skill version {version.group(1)}")
    else:
        warn("no version line found at the end of SKILL.md")
    return text


def check_references(skill_text: str | None) -> None:
    for ref in build.REFERENCES:
        path = ROOT / "references" / ref
        if not path.is_file():
            fail(f"references/{ref} is missing")
            continue
        try:
            text = normalized(path.read_bytes())
        except UnicodeDecodeError as error:
            fail(f"references/{ref} is not valid UTF-8 ({error})")
            continue
        if len(text.strip()) < 200:
            fail(f"references/{ref} is almost empty")
            continue
        if skill_text is not None and f"references/{ref}" not in skill_text:
            warn(f"SKILL.md never mentions references/{ref}")
        ok(f"references/{ref} ({len(text)} characters)")


def check_all_in_one(skill_text: str | None) -> None:
    path = ROOT / "ALL-IN-ONE.md"
    if not path.is_file():
        warn("ALL-IN-ONE.md is not here (fine for an uploaded package, expected in a clone)")
        return
    if skill_text is None:
        return
    _, body = build.split_frontmatter(skill_text)
    if normalized(path.read_bytes()) == build.render_all_in_one(body):
        ok("ALL-IN-ONE.md matches SKILL.md and references/")
    else:
        fail("ALL-IN-ONE.md is out of date; run python3 scripts/build.py")


def check_archives(skill_text: str | None) -> None:
    layouts = {f"{NAME}.zip": f"{NAME}/", f"{NAME}-flat.zip": ""}
    for filename, prefix in layouts.items():
        path = ROOT / "dist" / filename
        if not path.is_file():
            warn(f"dist/{filename} is not here (fine for an uploaded package, expected in a clone)")
            continue
        try:
            with zipfile.ZipFile(path) as archive:
                names = set(archive.namelist())
                wanted = [prefix + "SKILL.md"] + [
                    f"{prefix}references/{ref}" for ref in build.REFERENCES
                ]
                missing = [name for name in wanted if name not in names]
                if missing:
                    fail(f"dist/{filename} lacks " + ", ".join(missing))
                    continue
                packed = normalized(archive.read(prefix + "SKILL.md"))
        except zipfile.BadZipFile:
            fail(f"dist/{filename} is not a readable zip (was it checked out as text?)")
            continue
        if skill_text is not None and packed != skill_text:
            fail(f"dist/{filename} holds an older SKILL.md; run python3 scripts/build.py")
        else:
            ok(f"dist/{filename} is complete and current")


def main() -> int:
    print(f"short-drama-ip-guard selfcheck in {ROOT}")
    skill_text = check_skill_md()
    check_references(skill_text)
    check_all_in_one(skill_text)
    check_archives(skill_text)
    if problems:
        print(f"SELFCHECK FAILED: {len(problems)} problem(s)")
        return 1
    print("SELFCHECK PASSED" + (f" with {len(warnings)} warning(s)" if warnings else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
