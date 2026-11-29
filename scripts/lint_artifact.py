#!/usr/bin/env python3
"""learn-anything 产物机检。

用法：
    python3 scripts/lint_artifact.py learn-<slug>/*.html
    python3 scripts/lint_artifact.py --quiet learn-<slug>/02-intuition.html

退出码：0 全部通过；1 有错误（必须修）；2 参数问题。
警告不改变退出码。
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

MAX_BYTES = 300 * 1024
# 只禁"会自动发起请求"的引用；<a href> 指出去是引用来源，允许。
EXTERNAL = [
    (re.compile(r"""\bsrc\s*=\s*["'](?:https?:)?//""", re.I), "外部 src（会自动加载）"),
    (re.compile(r"""<link\b[^>]*\bhref\s*=\s*["'](?:https?:)?//""", re.I), "外部 <link>（会自动加载）"),
    (re.compile(r"""@import\s+(?:url\()?["']?(?:https?:)?//""", re.I), "外部 CSS @import"),
    (re.compile(r"""url\(\s*["']?(?:https?:)?//""", re.I), "CSS 内外部 url()"),
    (re.compile(r"fonts\.googleapis|cdn\.jsdelivr|unpkg\.com|cdnjs", re.I), "CDN 域名"),
]
ANCHOR = re.compile(r"<a\b[^>]*>.*?</a>", re.S | re.I)
HREF = re.compile(r"""<a\b[^>]*\bhref\s*=\s*["'](https?://[^"']+)""", re.I)
REQUIRED = [
    (re.compile(r"<html[^>]*\blang\s*=\s*[\"'][a-zA-Z-]+", re.I), "缺少 html lang 属性"),
    (re.compile(r"""<meta[^>]+name\s*=\s*["']viewport["']""", re.I), "缺少 viewport meta"),
    (re.compile(r"<title>\s*[^<\s]", re.I), "title 为空"),
]
PLACEHOLDER = re.compile(r"\{\{[^}]{1,40}\}\}")


def check(path: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warns: list[str] = []
    raw = path.read_bytes()
    if len(raw) > MAX_BYTES:
        errors.append(f"体积 {len(raw) / 1024:.0f}KB 超过 300KB")
    text = raw.decode("utf-8", errors="replace")

    if text.lower().count("<html") != 1:
        errors.append(f"<html> 出现 {text.lower().count('<html')} 次（应为 1 次）")
    for pattern, msg in REQUIRED:
        if not pattern.search(text):
            errors.append(msg)
    # 剥离 <a> 引用链接后再查自动加载型外部引用
    stripped = ANCHOR.sub("<a></a>", text)
    for pattern, msg in EXTERNAL:
        m = pattern.search(stripped)
        if m:
            errors.append(f"{msg}：{m.group(0)[:60]}")

    sources = HREF.findall(text)
    if len(sources) > 40:
        warns.append(f"外链 {len(sources)} 条，确认都是引文来源而不是资源依赖")

    leftovers = PLACEHOLDER.findall(text)
    if leftovers:
        errors.append(f"占位符未替换：{', '.join(sorted(set(leftovers))[:5])}")

    if "prefers-reduced-motion" not in text:
        warns.append("未处理 prefers-reduced-motion")
    if "aria-" not in text and ("<button" in text.lower() or "<a " in text.lower()):
        warns.append("有交互元素但没有任何 aria 属性，读屏可用性存疑")
    if text.count("<section") and "id=" not in text:
        warns.append("有 section 但无 id，分幕导航可能失效")
    if re.search(r"<script[^>]*>\s*</script>", text, re.I):
        warns.append("存在空的 <script> 标签")

    return errors, warns


def main(argv: list[str]) -> int:
    quiet = "--quiet" in argv
    files = [a for a in argv[1:] if not a.startswith("-")]
    if not files:
        print("用法: python3 scripts/lint_artifact.py [--quiet] <file.html> [...]", file=sys.stderr)
        return 2

    failed = 0
    for name in files:
        path = Path(name)
        if not path.is_file():
            print(f"✗ {name}: 文件不存在")
            failed += 1
            continue
        errors, warns = check(path)
        if errors:
            failed += 1
            print(f"✗ {path.name}")
            for e in errors:
                print(f"    · {e}")
            if not quiet:
                for w in warns:
                    print(f"    ~ {w}")
        else:
            print(f"✓ {path.name}" + ("" if quiet else f"（{path.stat().st_size / 1024:.0f}KB）"))
            if not quiet:
                for w in warns:
                    print(f"    ~ {w}")

    print(f"\n{'全部通过' if not failed else f'{failed} 个文件未通过'}（共 {len(files)} 个）")
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
