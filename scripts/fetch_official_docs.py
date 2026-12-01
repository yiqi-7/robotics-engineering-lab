#!/usr/bin/env python3
"""把 Fast DDS 官方文档的讲解页抓成本地 Markdown，供完全离线阅读。

设计取舍：
- 页面清单从官网 searchindex.js 自动发现，排除 API 参考（Doxygen 噪音大、体积大）；
- 本地目录镜像官网路径，避免文件名冲突，新增页面无需手工登记；
- 已镜像页面之间的链接改成相对 .md，图片下载到 assets/，其余保持官网地址；
- 每页写入来源 URL、抓取日期和许可说明；
- 不镜像 OMG 规范原文（版权受限）。

用法：
    python scripts/fetch_official_docs.py            # 全部
    python scripts/fetch_official_docs.py --only fastdds/dds_layer/core/status
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "docs" / "official" / "fastdds"
ASSET_DIR = OUT_DIR / "assets"
BASE = "https://fast-dds.docs.eprosima.com/en/latest"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) RoboticsLabDocMirror/1.0"

# 学习中会优先读到的主线页面：(docname, 标签)
CURATED: list[tuple[str, str]] = [
    ("fastdds/getting_started/simple_app/simple_app", "00 官方 HelloWorld"),
    ("installation/binaries/binaries_windows", "00 Windows 安装"),
    ("installation/binaries/binaries_linux", "00 Linux 安装"),
    ("fastdds/dds_layer/domain/domainParticipant/domainParticipant", "A1 Domain 与参与者"),
    ("fastdds/dds_layer/topic/topic/topic", "A1 Topic"),
    ("fastdds/dds_layer/topic/typeSupport/typeSupport", "A1 数据类型定义"),
    ("fastdds/dds_layer/core/policy/standardQosPolicies", "A1 QoS 策略全表"),
    ("fastdds/dds_layer/core/status/status", "A1 状态"),
    ("fastdds/discovery/simple", "A2 SIMPLE 发现"),
    ("fastdds/discovery/disc_callbacks", "A2 发现回调"),
    ("fastdds/logging/logging_configuration", "A2 日志配置"),
    ("fastdds/dds_layer/publisher/dataWriter/publishingData", "A3 发布数据"),
    ("fastdds/dds_layer/subscriber/dataReader/readingData", "A3 读取数据"),
    ("fastdds/dds_layer/subscriber/sampleInfo/sampleInfo", "A3 SampleInfo"),
    ("fastdds/troubleshooting/troubleshooting", "A4 排障"),
    ("fastdds/env_vars/env_vars", "A4 环境变量"),
    ("fastdds/statistics/statistics", "A4 统计模块"),
    ("fastdds/dds_layer/topic/fastddsgen/fastddsgen", "A5 Fast DDS-Gen"),
    ("fastdds/api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy", "A5 类型一致性"),
    ("fastdds/xtypes/discovery_matching", "A5 XTypes 类型发现"),
    ("fastdds/discovery/static", "B 静态发现"),
    ("fastdds/transport/shared_memory/shared_memory", "B 共享内存"),
    ("fastdds/transport/datasharing", "B 数据共享"),
    ("fastdds/transport/intraprocess", "B 进程内交付"),
    ("fastdds/xml_configuration/xml_configuration", "B XML Profile"),
    ("fastdds/xml_configuration/example", "B XML 示例"),
    ("fastdds/transport/interfaces", "B 网卡接口"),
    ("fastdds/transport/whitelist", "B 网卡白名单"),
    ("fastdds/transport/listening_locators", "B 监听地址"),
    ("fastdds/rtps_layer/rtps_layer", "C RTPS 层"),
    ("fastdds/discovery/discovery_server", "C Discovery Server"),
    ("fastdds/transport/transport", "C 传输层"),
]
CURATED_NAMES = {name for name, _ in CURATED}

# 不镜像的目录：API 参考（Doxygen / Python 绑定）、发布说明、容器部署等
EXCLUDE_PREFIXES = (
    "fastdds/api_reference/",
    "fastdds/python_api_reference/",
    "notes/",
    "docker/",
    "02-formalia/",
    "04-common/",
)
EXCLUDE_EXACT = {"index", "fastdds/api_reference", "fastdds/python_api_reference"}

# 个别 API 参考页在学习主线上，单独放行
FORCE_INCLUDE = {
    "fastdds/api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy",
}

SKIP_TAGS = {"script", "style", "nav", "svg", "form", "button", "input", "footer"}
SKIP_CLASSES = {"headerlink", "sidebar-toggle", "overlay", "related-pages", "prev-next-area"}

# 运行时状态
_url_to_out: dict[str, Path] = {}
_page_url = ""
_out_rel = Path("index.md")
_img_cache: dict[str, str] = {}
_basename_owner: dict[str, str] = {}


def out_rel(docname: str) -> Path:
    """docname -> 本地相对路径。去掉统一前缀 fastdds/，其余镜像官网目录。"""
    prefix = "fastdds/"
    name = docname[len(prefix):] if docname.startswith(prefix) else docname
    if not name:
        name = "index"
    return Path(name + ".md")


def curl(url: str, attempts: int = 3, binary: Path | None = None) -> str:
    last = ""
    for i in range(attempts):
        cmd = ["curl.exe", "-sSL", "--max-time", "60", "-A", UA, url]
        if binary is not None:
            cmd += ["-o", str(binary)]
        result = subprocess.run(cmd, capture_output=True)
        if result.returncode == 0:
            if binary is None:
                return result.stdout.decode("utf-8", "replace")
            if binary.exists() and binary.stat().st_size > 0:
                return ""
        last = result.stderr.decode("utf-8", "replace")[:200]
        if i + 1 < attempts:
            time.sleep(1.2)
    raise RuntimeError(f"curl 失败 {url}: {last}")


def discover() -> list[str]:
    """从官网搜索索引枚举所有页面，排除 API 参考等非讲解目录。"""
    raw = curl(f"{BASE}/searchindex.js")
    data = json.loads(raw[raw.index("{"): raw.rindex("}") + 1])
    names: list[str] = data["docnames"]
    keep = [
        n for n in names
        if not n.startswith(EXCLUDE_PREFIXES) and n not in EXCLUDE_EXACT
    ]
    for forced in FORCE_INCLUDE:
        if forced in names and forced not in keep:
            keep.append(forced)
    return sorted(keep)


def should_skip(tag: Tag) -> bool:
    if tag.name in SKIP_TAGS:
        return True
    return bool(set(tag.get("class") or []) & SKIP_CLASSES)


def abs_url(href: str, page_url: str) -> str:
    if not href:
        return ""
    if href.startswith("mailto:"):
        return href
    if href.startswith("#"):
        return href
    full = urllib.parse.urljoin(page_url, href)
    base, sep, anchor = full.partition("#")
    target = _url_to_out.get(base)
    if target is not None:
        if target == _out_rel:
            return f"#{anchor}" if sep else "#"
        return os.path.relpath(OUT_DIR / target, (OUT_DIR / _out_rel).parent).replace("\\", "/")
    return full


def image_url(src: str, page_url: str) -> str:
    full = urllib.parse.urljoin(page_url, src)
    if not full.startswith(("http://", "https://")):
        return full
    cached = _img_cache.get(full)
    if cached:
        return cached
    base_name = Path(urllib.parse.urlparse(full).path).name or "image.bin"
    owner = _basename_owner.get(base_name)
    if owner is not None and owner != full:
        name = f"{abs(hash(full)) % 0xFFFFFF:06x}-{base_name}"
    else:
        name = base_name
    _basename_owner.setdefault(name, full)
    target = ASSET_DIR / name
    ASSET_DIR.mkdir(parents=True, exist_ok=True)
    try:
        curl(full, attempts=2, binary=target)
    except RuntimeError:
        return full
    rel = os.path.relpath(target, (OUT_DIR / _out_rel).parent).replace("\\", "/")
    _img_cache[full] = rel
    return rel


def inline(node: Tag | NavigableString, page_url: str) -> str:
    if isinstance(node, NavigableString):
        return esc(str(node).replace("\n", " "))
    if not isinstance(node, Tag) or should_skip(node):
        return ""
    name = node.name
    if name == "span" and node.get("id"):
        return f'<a id="{node.get("id")}"></a>' + "".join(
            inline(c, page_url) for c in node.children
        )
    if name == "a":
        text = "".join(inline(c, page_url) for c in node.children).strip()
        href = abs_url(node.get("href", ""), page_url)
        return f"[{text}]({href})" if text and href else text
    if name in ("strong", "b"):
        return f"**{''.join(inline(c, page_url) for c in node.children).strip()}**"
    if name in ("em", "i"):
        return f"*{''.join(inline(c, page_url) for c in node.children).strip()}*"
    if name == "code":
        return f"`{node.get_text()}`"
    if name == "img":
        src = image_url(node.get("src", ""), page_url)
        alt = node.get("alt", "") or ""
        if "/" in alt or "\\" in alt:
            alt = Path(alt).name
        return f"![{alt}]({src})" if src else ""
    return "".join(inline(c, page_url) for c in node.children)


def clean(text: str) -> str:
    text = text.replace("\u00b6", "").replace("\xa0", " ")
    return re.sub(r"[ \t]+", " ", text).strip()


def esc(text: str) -> str:
    """转义纯文本里的方括号，避免散文中的 [..](..) 被当成链接。"""
    return text.replace("[", "\\[").replace("]", "\\]")


def table_md(tag: Tag, page_url: str) -> str:
    rows: list[list[str]] = []
    for tr in tag.find_all("tr"):
        cells = [
            clean("".join(inline(c, page_url) for c in cell.children)).replace("|", "\\|")
            for cell in tr.find_all(["th", "td"])
        ]
        if cells:
            rows.append(cells)
    if not rows:
        return ""
    width = max(len(r) for r in rows)
    rows = [r + [""] * (width - len(r)) for r in rows]
    lines = ["| " + " | ".join(rows[0]) + " |", "|" + "---|" * width]
    for r in rows[1:]:
        lines.append("| " + " | ".join(r) + " |")
    return "\n".join(lines)


def block(tag: Tag, page_url: str, depth: int = 0) -> list[str]:
    out: list[str] = []
    for child in tag.children:
        if isinstance(child, NavigableString):
            text = clean(esc(str(child)))
            if text:
                out.append(text)
            continue
        if not isinstance(child, Tag) or should_skip(child):
            continue
        name = child.name
        if name in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(name[1])
            if level == 1:
                continue
            title = clean("".join(inline(c, page_url) for c in child.children))
            out.extend(["", "#" * level + " " + title, ""])
        elif name == "pre":
            code = child.get_text().rstrip("\n")
            lang = ""
            code_tag = child.find("code")
            if code_tag:
                for c in code_tag.get("class") or []:
                    if c.startswith("language-"):
                        lang = c[len("language-"):]
                        break
            out.extend(["", f"```{lang}", code, "```", ""])
        elif name in ("ul", "ol"):
            out.append("")
            for i, li in enumerate(child.find_all("li", recursive=False), 1):
                marker = f"{i}." if name == "ol" else "-"
                body = clean(" ".join(inline(c, page_url) for c in li.children))
                if body:
                    out.append(f"{'  ' * depth}{marker} {body}")
                for sub in li.find_all(["ul", "ol"], recursive=False):
                    out.extend(block(sub, page_url, depth + 1))
            out.append("")
        elif name == "table":
            md = table_md(child, page_url)
            if md:
                out.extend(["", md, ""])
        elif name == "blockquote":
            for line in block(child, page_url, depth):
                out.append(f"> {line}" if line else ">")
        elif name in ("dl", "dt", "dd"):
            if name == "dl":
                out.extend(block(child, page_url, depth))
            elif name == "dt":
                out.extend(["", f"**{clean(''.join(inline(c, page_url) for c in child.children))}**", ""])
            else:
                out.extend(block(child, page_url, depth))
        elif name == "section":
            sid = child.get("id")
            if sid:
                out.append(f'<a id="{sid}"></a>')
            out.extend(block(child, page_url, depth))
        elif name == "span" and child.get("id"):
            out.append(f'<a id="{child.get("id")}"></a>')
            out.extend(block(child, page_url, depth))
        elif name in ("div", "article", "main", "span", "p", "figure"):
            if name == "p":
                text = clean("".join(inline(c, page_url) for c in child.children))
                out.extend(["", text, ""] if text else [])
            else:
                out.extend(block(child, page_url, depth))
        else:
            text = clean("".join(inline(c, page_url) for c in child.children))
            if text:
                out.extend(["", text, ""])
    return out


def convert(html: str, page_url: str, rel: Path) -> tuple[str, str]:
    global _page_url, _out_rel
    _page_url, _out_rel = page_url, rel
    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.find("h1")
    title = clean(title_tag.get_text()) if title_tag else ""
    article = soup.find("article") or soup.find("main")
    if article is None:
        raise RuntimeError(f"找不到正文容器: {page_url}")
    for tag in article.find_all(class_="headerlink"):
        tag.decompose()
    lines = block(article, page_url)
    text: list[str] = []
    blank = 0
    for line in lines:
        if line == "":
            blank += 1
            if blank > 1:
                continue
        else:
            blank = 0
        text.append(line)
    return title, "\n".join(text).strip() + "\n"


def page_title(docname: str) -> str:
    path = OUT_DIR / out_rel(docname)
    if path.exists():
        first = path.read_text(encoding="utf-8").splitlines()
        if first and first[0].startswith("# "):
            return first[0][2:].strip()
    label = docname.rsplit("/", 1)[-1].replace("_", " ").replace("-", " ").title()
    return label


def write_index(docnames: list[str], today: str) -> None:
    curated_rows: list[str] = []
    for name, label in CURATED:
        url = f"{BASE}/{name}.html"
        if url not in _url_to_out:
            continue
        target = _url_to_out[url]
        rel = target.as_posix()
        curated_rows.append(
            f"| {label} | [`{rel}`]({rel}) | [原文]({BASE}/{name}.html) |"
        )

    rest = [n for n in docnames if n not in CURATED_NAMES]
    groups: dict[str, list[str]] = {}
    for name in rest:
        rel = out_rel(name).as_posix()
        top = rel.split("/")[0] if "/" in rel else "（根）"
        groups.setdefault(top, []).append(name)

    sections: list[str] = []
    for top in sorted(groups):
        rows = []
        for name in sorted(groups[top]):
            rel = out_rel(name).as_posix()
            rows.append(f"| [`{rel}`]({rel}) | {page_title(name)} |")
        sections.append(
            f"### {top}/\n\n| 本地文件 | 标题 |\n|---|---|\n" + "\n".join(rows) + "\n"
        )

    content = (
        "# Fast DDS 官方文档离线快照\n\n"
        f"> 抓取日期：{today}　来源：<https://fast-dds.docs.eprosima.com/en/latest/>\n>\n"
        "> 内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。\n"
        "> 已镜像页面之间的链接和文中图片都已本地化，可离线跳转和查看。\n"
        "> **未镜像**：API 参考（`api_reference/`、`python_api_reference/`）以及发布说明、容器部署页，"
        "这些链接仍指向官网。\n"
        "> 重新生成：`python scripts/fetch_official_docs.py`\n\n"
        f"共 {len(_url_to_out)} 页。\n\n"
        "## 主线页面（按 A/B/C 学习顺序）\n\n"
        "| 用途 | 本地文件 | 官方原文 |\n|---|---|---|\n"
        + "\n".join(curated_rows)
        + "\n\n## 其余讲解页（按官网目录）\n\n"
        + "\n".join(sections)
    )
    (OUT_DIR / "README.md").write_text(content, encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", nargs="*", help="只抓取指定 docname")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()

    docnames = discover()
    for name in docnames:
        _url_to_out[f"{BASE}/{name}.html"] = out_rel(name)
    print(f"发现 {len(docnames)} 个讲解页（已排除 API 参考）")

    targets = [n for n in docnames if not args.only or n in args.only]
    ok, failed = 0, []
    for name in targets:
        rel = out_rel(name)
        url = f"{BASE}/{name}.html"
        try:
            html = curl(url)
            title, body = convert(html, url, rel)
        except Exception as exc:  # noqa: BLE001
            failed.append(f"{name}: {exc}")
            print(f"FAIL {name}: {exc}", file=sys.stderr)
            continue
        header = (
            f"# {title}\n\n"
            f"> 来源：{url}\n"
            f"> 抓取日期：{today}\n"
            f"> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。"
            f"本文件是离线快照，仅供本地阅读，以官网为准。\n"
            f"> 离线处理：已镜像页面之间的链接为本地相对链接，图片已下载到 `assets/`；"
            f"指向未镜像页面的链接仍为官网地址。\n\n---\n\n"
        )
        (OUT_DIR / rel).parent.mkdir(parents=True, exist_ok=True)
        (OUT_DIR / rel).write_text(header + body, encoding="utf-8")
        ok += 1
        print(f"ok   {rel}  ({len(body)} chars)")

    write_index(docnames, today)
    print(f"\n完成 {ok} 页，失败 {len(failed)} 页")
    for item in failed:
        print(f"  - {item}", file=sys.stderr)
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
