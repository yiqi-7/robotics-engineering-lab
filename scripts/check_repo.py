#!/usr/bin/env python3
"""Check repository constraints, tutorial index and markdown links."""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+)\)")
# 只把形如路径的目标当本地链接，散文/代码里的 [x](y) 不参与检查
BAD_TARGET_CHARS = set('"\'`,<>*[]')


def looks_like_path(target: str) -> bool:
    if not target or target.startswith("\\"):
        return False
    if target.startswith(("http://", "https://", "mailto:", "#")):
        return False
    return not (set(target) & BAD_TARGET_CHARS) and not any(c.isspace() for c in target)

TEXT_CHECKS = [
    ("docs/roadmap/ROADMAP.md", "SLAM（必学重点）"),
    ("docs/roadmap/ROADMAP.md", "MoveIt 2 | C/选学"),
    ("docs/roadmap/ROADMAP.md", "百度 Apollo 和 Autoware 不进入当前计划"),
    ("docs/roadmap/WEEKLY_PLAN.md", "Nav2 + SLAM 联调"),
    ("docs/roadmap/WEEKLY_PLAN.md", "百度 Apollo、Autoware 不安排学习周"),
    ("docs/tutorials/README.md", "一阶段一教程"),
    ("docs/tutorials/README.md", "11-project.md"),
    ("docs/guides/LEARNING_METHOD.md", "输入、状态、输出"),
    ("docs/fastdds/FASTDDS_LEARNING_MAP.md", "去哪读"),
    ("docs/fastdds/FASTDDS_LEARNING_MAP.md", "怎么练"),
    ("docs/fastdds/FASTDDS_LEARNING_MAP.md", "停在哪"),
    ("docs/fastdds/FASTDDS_DOC_LINKS.md", "A 档：必须深入"),
    ("docs/fastdds/FASTDDS_DOC_LINKS.md", "B 档：经典够用"),
    ("docs/fastdds/FASTDDS_DOC_LINKS.md", "C 档：知道边界"),
    ("docs/official/fastdds/README.md", "离线快照"),
]

TUTORIALS = [
    "docs/tutorials/01-fastdds.md",
    "docs/tutorials/02-fastdds-advanced.md",
    "docs/tutorials/03-ros2.md",
    "docs/tutorials/04-sim-robot.md",
    "docs/tutorials/05-nav2.md",
    "docs/tutorials/06-slam-frontend.md",
    "docs/tutorials/07-slam-backend.md",
    "docs/tutorials/08-planning.md",
    "docs/tutorials/09-control.md",
    "docs/tutorials/10-integration.md",
    "docs/tutorials/11-project.md",
    "docs/tutorials/12-moveit2-optional.md",
    "docs/tutorials/appendix-engineering-practice.md",
]

# Every tutorial is expected to carry the same engineering skeleton.
HEADING_CHECKS = [
    "读完能做到什么",
    "工程问题",
    "系统位置",
    "核心机制",
    "参数与取舍",
    "最小实验",
    "故障诊断",
    "指标与验收",
    "深度边界",
    "深度自检与权威参考",
]


def strip_code_fences(text: str) -> str:
    """去掉 ``` 围栏代码块和行内代码，避免把代码里的 [x](y) 当成链接。"""
    out: list[str] = []
    inside = False
    for line in text.splitlines():
        if line.lstrip().startswith("```"):
            inside = not inside
            out.append("")
            continue
        out.append("" if inside else re.sub(r"`[^`]*`", "", line))
    return "\n".join(out)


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
        text = path.read_text(encoding="utf-8")
        if len(text) < 1000:
            errors.append(f"tutorial too short {rel}")
        for heading in HEADING_CHECKS:
            if heading not in text:
                errors.append(f"tutorial skeleton missing in {rel}: {heading}")

    md_files = [
        p for p in ROOT.rglob("*.md")
        if "build" not in p.parts and ".git" not in p.parts
    ]

    snapshot = list((ROOT / "docs" / "official" / "fastdds").rglob("*.md"))
    if len(snapshot) < 150:
        errors.append(
            f"offline snapshot too small: {len(snapshot)} pages (expected >= 150), "
            "run scripts/fetch_official_docs.py"
        )
    for path in md_files:
        text = strip_code_fences(path.read_text(encoding="utf-8"))
        for match in LINK_RE.finditer(text):
            target = match.group(1).split("#", 1)[0]
            if not target or target.startswith(("http://", "https://", "#", "mailto:")):
                continue
            if not looks_like_path(target):
                continue
            resolved = (path.parent / target).resolve()
            if not resolved.exists():
                errors.append(f"broken link in {path.relative_to(ROOT)}: {target}")

    if errors:
        for error in errors:
            print(f"FAIL: {error}", file=sys.stderr)
        return 1

    print(f"PASS: constraints, tutorials, skeleton and links ({len(md_files)} markdown files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
