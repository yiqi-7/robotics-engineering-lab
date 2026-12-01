#!/usr/bin/env python3
"""把官方文档正文抓成本地 Markdown，供离线阅读。

设计取舍：
- 只取 <article> 正文，丢掉导航/侧栏/页脚，避免整站镜像的冗余；
- 所有链接和图片改成绝对 URL，保证本地文件里没有死链；
- 每页写入来源 URL 与抓取日期，方便核对版本；
- 不镜像 OMG 规范原文（版权受限），只镜像 Apache-2.0 的 eProsima 文档。

用法：
    python scripts/fetch_official_docs.py [--only ID ...]
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import subprocess
import sys
import time
import urllib.parse
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag

ROOT = Path(__file__).resolve().parents[1]
OUT_DIR = ROOT / "docs" / "official" / "fastdds"
BASE = "https://fast-dds.docs.eprosima.com/en/latest"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) RoboticsLabDocMirror/1.0"

# (文件名, 标题, 相对路径)
PAGES: list[tuple[str, str, str]] = [
    ("00-simple-app", "编写简单的 C++ 发布者和订阅者", "fastdds/getting_started/simple_app/simple_app.html"),
    ("00-install-windows", "Windows 二进制安装", "installation/binaries/binaries_windows.html"),
    ("00-install-linux", "Linux 二进制安装", "installation/binaries/binaries_linux.html"),
    ("01-domain-participant", "Domain 与 DomainParticipant", "fastdds/dds_layer/domain/domainParticipant/domainParticipant.html"),
    ("02-topic", "Topic", "fastdds/dds_layer/topic/topic/topic.html"),
    ("03-typesupport", "数据类型的定义", "fastdds/dds_layer/topic/typeSupport/typeSupport.html"),
    ("04-qos-policies", "标准 QoS 策略", "fastdds/dds_layer/core/policy/standardQosPolicies.html"),
    ("05-status", "状态", "fastdds/dds_layer/core/status/status.html"),
    ("06-simple-discovery", "SIMPLE 发现协议", "fastdds/discovery/simple.html"),
    ("07-discovery-callbacks", "发现回调", "fastdds/discovery/disc_callbacks.html"),
    ("08-logging-config", "日志配置", "fastdds/logging/logging_configuration.html"),
    ("09-publishing-data", "发布数据", "fastdds/dds_layer/publisher/dataWriter/publishingData.html"),
    ("10-reading-data", "读取数据", "fastdds/dds_layer/subscriber/dataReader/readingData.html"),
    ("11-sample-info", "SampleInfo", "fastdds/dds_layer/subscriber/sampleInfo/sampleInfo.html"),
    ("12-troubleshooting", "排障", "fastdds/troubleshooting/troubleshooting.html"),
    ("13-env-vars", "环境变量", "fastdds/env_vars/env_vars.html"),
    ("14-statistics", "统计模块", "fastdds/statistics/statistics.html"),
    ("15-fastddsgen", "Fast DDS-Gen 代码生成", "fastdds/dds_layer/topic/fastddsgen/fastddsgen.html"),
    ("16-type-consistency", "TypeConsistencyEnforcementQosPolicy", "fastdds/api_reference/dds_pim/core/policy/typeconsistencyenforcementqospolicy.html"),
    ("17-xtypes-discovery", "XTypes 类型发现与匹配", "fastdds/xtypes/discovery_matching.html"),
    ("18-static-discovery", "STATIC 发现", "fastdds/discovery/static.html"),
    ("19-shared-memory", "共享内存传输", "fastdds/transport/shared_memory/shared_memory.html"),
    ("20-data-sharing", "数据共享", "fastdds/transport/datasharing.html"),
    ("21-intraprocess", "进程内交付", "fastdds/transport/intraprocess.html"),
    ("22-xml-profiles", "XML Profile 配置", "fastdds/xml_configuration/xml_configuration.html"),
    ("23-xml-example", "XML 配置示例", "fastdds/xml_configuration/example.html"),
    ("24-interfaces", "网卡接口配置", "fastdds/transport/interfaces.html"),
    ("25-whitelist", "网卡白名单", "fastdds/transport/whitelist.html"),
    ("26-listening-locators", "监听地址", "fastdds/transport/listening_locators.html"),
    ("27-rtps-layer", "RTPS 层", "fastdds/rtps_layer/rtps_layer.html"),
    ("28-discovery-server", "Discovery Server", "fastdds/discovery/discovery_server.html"),
    ("29-transport", "传输层", "fastdds/transport/transport.html"),
]

SKIP_TAGS = {"script", "style", "nav", "svg", "form", "button", "input", "footer"}
SKIP_CLASSES = {"headerlink", "sidebar-toggle", "overlay", "related-pages", "prev-next-area"}

URL_TO_SLUG = {f"{BASE}/{rel}": slug for slug, _title, rel in PAGES}
IMG_DIR = OUT_DIR / "assets"

# 当前正在处理的页面，供链接/图片解析使用
_page_url = ""
_slug = ""
_img_cache: dict[str, str] = {}


def abs_url(href: str, page_url: str) -> str:
    """把链接解析成离线可用的形式。

    - 指向本次已镜像页面的链接 -> 站内相对 .md，保证离线可跳转；
    - 同页锚点 -> 保留 #anchor；
    - 其余（未镜像的 API 参考等）-> 保持绝对 URL。
    """
    if not href:
        return ""
    if href.startswith("mailto:"):
        return href
    if href.startswith("#"):
        return href
    full = urllib.parse.urljoin(page_url, href)
    base, sep, anchor = full.partition("#")
    target_slug = URL_TO_SLUG.get(base)
    if target_slug:
        if target_slug == _slug:
            return f"#{anchor}" if sep else "#"
        return f"{target_slug}.md"
    return full


def image_url(src: str, page_url: str) -> str:
    """下载图片到本地 assets 目录，返回相对路径；失败则回退为绝对 URL。"""
    full = urllib.parse.urljoin(page_url, src)
    if not full.startswith(("http://", "https://")):
        return full
    cached = _img_cache.get(full)
    if cached:
        return cached
    name = Path(urllib.parse.urlparse(full).path).name or "image.bin"
    target = IMG_DIR / f"{_slug}-{name}"
    IMG_DIR.mkdir(parents=True, exist_ok=True)
    result = subprocess.run(
        ["curl.exe", "-sSL", "--max-time", "60", "-A", UA, "-o", str(target), full],
        capture_output=True,
    )
    if result.returncode != 0 or not target.exists() or target.stat().st_size == 0:
        return full
    rel = f"assets/{target.name}"
    _img_cache[full] = rel
    return rel


def fetch(url: str, attempts: int = 3) -> str:
    last = ""
    for i in range(attempts):
        result = subprocess.run(
            ["curl.exe", "-sSL", "--max-time", "60", "-A", UA, url],
            capture_output=True,
        )
        if result.returncode == 0:
            return result.stdout.decode("utf-8", "replace")
        last = result.stderr.decode("utf-8", "replace")[:200]
        if i + 1 < attempts:
            time.sleep(1.5)
    raise RuntimeError(f"curl 失败 {url}: {last}")


def should_skip(tag: Tag) -> bool:
    if tag.name in SKIP_TAGS:
        return True
    classes = set(tag.get("class") or [])
    return bool(classes & SKIP_CLASSES)


def inline(node: Tag | NavigableString, page_url: str) -> str:
    if isinstance(node, NavigableString):
        return str(node).replace("\n", " ")
    if not isinstance(node, Tag) or should_skip(node):
        return ""
    name = node.name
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


def table_md(tag: Tag, page_url: str) -> str:
    rows: list[list[str]] = []
    for tr in tag.find_all("tr"):
        cells = [clean("".join(inline(c, page_url) for c in cell.children)).replace("|", "\\|")
                 for cell in tr.find_all(["th", "td"])]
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
            text = clean(str(child))
            if text:
                out.append(text)
            continue
        if not isinstance(child, Tag) or should_skip(child):
            continue
        name = child.name
        if name in ("h1", "h2", "h3", "h4", "h5", "h6"):
            level = int(name[1])
            if level == 1:
                continue  # 标题已在文件头写入
            title = clean("".join(inline(c, page_url) for c in child.children))
            out.extend(["", "#" * level + " " + title, ""])
        elif name == "pre":
            code = child.get_text().rstrip("\n")
            cls = " ".join(child.get("class") or [])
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
        elif name in ("section", "div", "article", "main", "span", "p", "figure"):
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


def convert(html: str, page_url: str, slug: str) -> tuple[str, str]:
    global _page_url, _slug
    _page_url, _slug = page_url, slug
    soup = BeautifulSoup(html, "html.parser")
    title_tag = soup.find("h1")
    title = clean(title_tag.get_text()) if title_tag else ""
    article = soup.find("article") or soup.find("main")
    if article is None:
        raise RuntimeError(f"找不到正文容器: {page_url}")
    for tag in article.find_all(class_="headerlink"):
        tag.decompose()

    lines = block(article, page_url)
    # 压缩连续空行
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


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--only", nargs="*", help="只抓取指定 id")
    args = parser.parse_args()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    today = dt.date.today().isoformat()
    ok, failed = 0, []

    for slug, title, rel in PAGES:
        if args.only and slug not in args.only:
            continue
        url = f"{BASE}/{rel}"
        try:
            html = fetch(url)
            page_title, body = convert(html, url, slug)
        except Exception as exc:  # noqa: BLE001
            failed.append(f"{slug}: {exc}")
            print(f"FAIL {slug}: {exc}", file=sys.stderr)
            continue
        header = (
            f"# {page_title or title}\n\n"
            f"> 来源：{url}\n"
            f"> 抓取日期：{today}\n"
            f"> 版权：内容版权归 eProsima / Fast DDS 文档项目所有，采用 Apache-2.0 许可。"
            f"本文件是离线快照，仅供本地阅读，以官网为准。\n"
            f"> 离线处理：指向本次已镜像页面的链接已改为本地文件，图片已下载到 `assets/`；"
            f"指向未镜像页面的链接仍为官网地址。\n\n---\n\n"
        )
        (OUT_DIR / f"{slug}.md").write_text(header + body, encoding="utf-8")
        ok += 1
        print(f"ok   {slug}  ({len(body)} chars)")

    write_index(today)
    print(f"\n完成 {ok} 页，失败 {len(failed)} 页")
    for item in failed:
        print(f"  - {item}", file=sys.stderr)
    return 1 if failed else 0


def write_index(today: str) -> None:
    rows: list[str] = []
    for slug, title, rel in PAGES:
        if (OUT_DIR / f"{slug}.md").exists():
            rows.append(f"| [`{slug}.md`]({slug}.md) | {title} | [原文]({BASE}/{rel}) |")
    content = (
        "# Fast DDS 官方文档离线快照\n\n"
        f"> 抓取日期：{today}　来源：<https://fast-dds.docs.eprosima.com/en/latest/>\n>\n"
        "> 内容版权归 eProsima / Fast DDS 文档项目所有，Apache-2.0 许可。\n"
        "> 这里是正文快照，**不是**完整站点；导航、搜索和版本切换请回官网。\n"
        "> 已镜像页面之间的链接、以及文中图片，都已本地化，可离线跳转和查看。\n"
        "> 重新生成：`python scripts/fetch_official_docs.py`\n\n"
        "| 本地文件 | 主题 | 官方原文 |\n|---|---|---|\n" + "\n".join(rows) + "\n"
    )
    (OUT_DIR / "README.md").write_text(content, encoding="utf-8")


if __name__ == "__main__":
    raise SystemExit(main())
