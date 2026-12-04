#!/usr/bin/env python3
"""Check every Memento quote in 2.0 chapters against the pinned commit.

A quote is a <pre><code> block followed by a <div class="src"> holding a GitHub link of the form
  https://github.com/malikpeace/memento/blob/<sha>/<path>#L<a>-L<b>
Every quoted line (ignoring "..." elision lines and leading/trailing spaces) must appear, in order, inside lines a..b of
<path> at <sha>. Memento is read with `git show <sha>:<path>` only.

Usage: python3 tools/cite-check-2.py v2/chapters/*.html
Exit 1 if any quote fails. MEMENTO_ROOT overrides ~/Downloads/MEMENTO.
"""
from __future__ import annotations

import html
import os
import re
import subprocess
import sys
from pathlib import Path

MEMENTO = Path(os.environ.get("MEMENTO_ROOT", str(Path.home() / "Downloads" / "MEMENTO")))
LINK = re.compile(r"https://github\.com/malikpeace/memento/blob/([0-9a-f]{40})/([^#\"]+)#L(\d+)(?:-L(\d+))?")
BLOCK = re.compile(r"<pre><code>(.*?)</code></pre>\s*<div class=\"src\">(.*?)</div>", re.DOTALL)
TAG = re.compile(r"<[^>]+>")

cache: dict[tuple[str, str], list[str]] = {}


def lines_at(sha: str, path: str) -> list[str]:
    key = (sha, path)
    if key not in cache:
        out = subprocess.run(["git", "-C", str(MEMENTO), "show", f"{sha}:{path}"], capture_output=True, text=True)
        if out.returncode != 0:
            raise FileNotFoundError(f"{path} not at {sha[:9]}")
        cache[key] = out.stdout.splitlines()
    return cache[key]


def is_elision(line: str) -> bool:
    s = line.strip()
    return s in {"...", "…"} or s.startswith("// ...") or s.startswith("-- ...")


def check(page: Path) -> list[str]:
    text = page.read_text(encoding="utf-8")
    problems: list[str] = []
    count = 0
    for code, src in BLOCK.findall(text):
        m = LINK.search(src)
        if not m:
            continue
        count += 1
        sha, path, a, b = m.group(1), html.unescape(m.group(2)), int(m.group(3)), int(m.group(4) or m.group(3))
        label = f"{page.name}: {path}#L{a}-L{b}"
        try:
            source = [l.strip() for l in lines_at(sha, path)[a - 1:b]]
        except FileNotFoundError as e:
            problems.append(f"{label}: {e}")
            continue
        quoted = [html.unescape(TAG.sub("", l)).strip() for l in code.strip("\n").splitlines()]
        at = 0
        for q in quoted:
            if not q or is_elision(q):
                continue
            while at < len(source) and source[at] != q:
                at += 1
            if at == len(source):
                problems.append(f"{label}: quoted line not found in order: {q[:90]}")
                break
            at += 1
    print(f"{page.name}: {count} quotes checked, {len(problems)} problems")
    return problems


def main() -> int:
    pages = [Path(p) for p in sys.argv[1:]]
    if not pages:
        print(__doc__)
        return 2
    problems = [p for page in pages for p in check(page)]
    for p in problems:
        print("FAIL", p)
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())
