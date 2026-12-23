#!/usr/bin/env python3
"""把 zh/*.md 合成为单个 HTML，再用 Calibre 的 ebook-convert 生成 EPUB、AZW3 和 MOBI。

用法（在项目根目录执行）：
    uv run --with markdown --with pillow python zh/build_ebook.py
"""
import re
import shutil
import subprocess
import sys
from pathlib import Path

import markdown
from PIL import Image

ZH = Path(__file__).resolve().parent
ROOT = ZH.parent
BUILD = ROOT / "build"
OUT_NAME = "Site-Reliability-Engineering-2e-zh"

TITLE = "站点可靠性工程（第 2 版）"
AUTHORS = "Betsy Beyer & Chris Jones & Christof Leng & David Huska & Jennifer Petoff & Niall Richard Murphy"
PUBLISHER = "O'Reilly Media, Inc."

CSS = """
body { font-family: "Songti SC", "Noto Serif CJK SC", serif; line-height: 1.75; margin: 0 0.6em; }
h1 { font-size: 1.5em; margin: 2.2em 0 0.8em; page-break-before: always; text-align: center; }
h2 { font-size: 1.25em; margin: 1.6em 0 0.6em; }
h3 { font-size: 1.1em; margin: 1.3em 0 0.5em; }
h4, h5 { font-size: 1.02em; margin: 1.1em 0 0.4em; }
p { margin: 0 0 0.75em; text-indent: 2em; text-align: justify; }
li p, blockquote p, td p, th p, .footnote p { text-indent: 0; }
blockquote { margin: 1em; padding: 0.4em 0.8em; border-left: 3px solid #888; background: #f6f6f6; }
img { max-width: 100%; height: auto; }
p > img:only-child { display: block; margin: 0.6em auto; }
img.inline-eq { display: inline; vertical-align: middle; height: 1.1em; width: auto; margin: 0; }
table { border-collapse: collapse; width: 100%; margin: 1em 0; font-size: 0.9em; }
th, td { border: 1px solid #999; padding: 0.3em 0.45em; vertical-align: top; }
th { background: #eee; }
caption { font-weight: bold; text-align: left; margin-bottom: 0.4em; }
pre { white-space: pre-wrap; font-size: 0.85em; background: #f4f4f4; padding: 0.6em; }
code { font-family: "Menlo", monospace; }
sup a { text-decoration: none; }
.footnote { font-size: 0.9em; }
"""


def chapter_files() -> list[Path]:
    files = sorted(p for p in ZH.glob("[0-9][0-9]-*.md"))
    if not files:
        sys.exit("zh/ 下没有找到章节文件")
    return files


def strip_source_note(text: str) -> str:
    """去掉每章开头指向 O'Reilly 在线版的来源引用块。"""
    return re.sub(r"^> 来源：<[^>]+>\n>\n> \*Site Reliability Engineering[^\n]*\n\n", "", text, flags=re.M)


def collect_anchors(files: list[Path]) -> dict[str, set[str]]:
    return {p.name: set(re.findall(r'id="([^"]+)"', p.read_text(encoding="utf-8"))) for p in files}


def convert_chapter(path: Path, file_ids: dict[str, str], anchors: dict[str, set[str]]) -> str:
    stem = path.stem
    text = strip_source_note(path.read_text(encoding="utf-8"))
    html = markdown.markdown(text, extensions=["extra", "sane_lists", "footnotes"])

    # 每章脚注编号都从 1 开始，合并成一个文件前给脚注 id 加上章节前缀以免冲突
    html = re.sub(r'(id|href)="(#?)fn(ref)?:', lambda m: f'{m.group(1)}="{m.group(2)}{stem}-fn{m.group(3) or ""}:', html)

    # 跨文件链接改为书内锚点：x.md#anchor -> #anchor；x.md 或章级锚点（如 #ch04，译文中没有）-> 该章起始位置
    def relink(m: re.Match) -> str:
        target, anchor = m.group(1), m.group(2)
        if anchor and anchor in anchors.get(target, ()):
            return f'href="#{anchor}"'
        return f'href="#{file_ids.get(target, target)}"'

    html = re.sub(r'href="([0-9]{2}-[a-z0-9]+\.md)(?:#([^"]+))?"', relink, html)

    # 行内公式图片（images/eq-*-iN.png、images/meq-a6-1..3.png）与正文同高显示
    html = re.sub(r'<img alt="" src="(images/(?:eq-[^"]+-i\d+|meq-a6-[123])\.png)"', r'<img class="inline-eq" alt="" src="\1"', html)

    return f'<div id="{file_ids[path.name]}"></div>\n{html}'


def prepare_assets() -> Path:
    if BUILD.exists():
        shutil.rmtree(BUILD)
    images = BUILD / "images"
    images.mkdir(parents=True)
    for src_dir in (ROOT / "images", ZH / "images"):
        for img in src_dir.glob("*.png"):
            shutil.copy2(img, images / img.name)

    # images/cover.jpeg 实际是 WebP 编码，Kindle 不认 WebP 封面，这里转成真正的 JPEG
    cover = BUILD / "cover.jpg"
    with Image.open(ROOT / "images" / "cover.jpeg") as im:
        im.convert("RGB").save(cover, "JPEG", quality=95)
    return cover


def build_html(cover: Path) -> Path:
    files = chapter_files()
    file_ids = {p.name: f"file-{p.stem}" for p in files}
    anchors = collect_anchors(files)
    body = "\n".join(convert_chapter(p, file_ids, anchors) for p in files)
    html = f"""<!DOCTYPE html>
<html xmlns="http://www.w3.org/1999/xhtml" lang="zh-CN" xml:lang="zh-CN">
<head>
<meta charset="utf-8"/>
<title>{TITLE}</title>
<style>{CSS}</style>
</head>
<body>
{body}
</body>
</html>
"""
    path = BUILD / "book_zh.html"
    path.write_text(html, encoding="utf-8")
    return path


def run(cmd: list[str]) -> None:
    print("running:", " ".join(cmd[:3]), "...")
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout[-4000:])
        print(r.stderr[-4000:], file=sys.stderr)
        sys.exit(f"ebook-convert 失败，退出码 {r.returncode}")


def main() -> int:
    cover = prepare_assets()
    html = build_html(cover)
    meta = [
        "--title", TITLE,
        "--authors", AUTHORS,
        "--publisher", PUBLISHER,
        "--language", "zh-CN",
        "--cover", str(cover),
    ]
    epub = ROOT / f"{OUT_NAME}.epub"
    run([
        "ebook-convert", str(html), str(epub), *meta,
        "--level1-toc", "//h:h1",
        "--level2-toc", "//h:h2",
        "--chapter", "//h:h1",
        "--chapter-mark", "pagebreak",
        "--max-toc-links", "0",
        "--disable-font-rescaling",
        "--preserve-cover-aspect-ratio",
        "--epub-version", "3",
    ])
    for ext in ("azw3", "mobi"):
        extra = ["--mobi-file-type", "old"] if ext == "mobi" else []
        run(["ebook-convert", str(epub), str(ROOT / f"{OUT_NAME}.{ext}"), *meta, *extra])
    for ext in ("epub", "azw3", "mobi"):
        p = ROOT / f"{OUT_NAME}.{ext}"
        print(f"{p.name}: {p.stat().st_size / 1e6:.1f} MB")
    return 0


if __name__ == "__main__":
    sys.exit(main())
