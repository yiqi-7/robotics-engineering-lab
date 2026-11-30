#!/usr/bin/env python3
"""Check repository constraints, tutorial index and markdown links."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")

TEXT_CHECKS = [
    ("docs/ROADMAP.md", "SLAM（必学重点）"),
    ("docs/ROADMAP.md", "MoveIt 2 | C/选学"),
    ("docs/ROADMAP.md", "百度 Apollo 和 Autoware 不进入当前计划"),
    ("docs/WEEKLY_PLAN.md", "Nav2 + SLAM 联调"),
    ("docs/WEEKLY_PLAN.md", "百度 Apollo、Autoware 不安排学习周"),
    ("docs/TUTORIAL_INDEX.md", "05-slam.md"),
    ("docs/LEARNING_METHOD.md", "输入、状态、输出"),
]

TUTORIALS = [
    "docs/tutorials/01-fastdds.md",
    "docs/tutorials/02-ros2.md",
    "docs/tutorials/03-sim-robot.md",
    "docs/tutorials/04-nav2.md",
    "docs/tutorials/05-slam.md",
    "docs/tutorials/06-planning-control.md",
    "docs/tutorials/07-capstone.md",
    "docs/tutorials/08-engineering-practice.md",
]


def main() -> int:
    errors: list[str] = []

    for rel, needle in TEXT_CHECKS:
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"missing {rel}")
            continue
        if needle not in path.read_text(encoding="utf-8"):
            errors.append(f"expected text missing in {rel}: {needle}")

    for rel in TUTORIALS:
        path = ROOT / rel
        if not path.is_file():
            errors.append(f"missing tutorial {rel}")
            continue
        if len(path.read_text(encoding="utf-8")) < 1000:
            errors.append(f"tutorial too short {rel}")

    md_files = [
        p for p in ROOT.rglob("*.md")
        if "build" not in p.parts and ".git" not in p.parts
    ]
    for path in md_files:
        text = path.read_text(encoding="utf-8")
        for match in LINK_RE.finditer(text):
            target = match.group(1).split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"broken link in {path.relative_to(ROOT)}: {target}")

    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1

    print(f"PASS: constraints, tutorials and links ({len(md_files)} markdown files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
