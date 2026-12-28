#!/usr/bin/env python3
"""Is this manual whole? Every task has its GIF or says why not, and every page can be reached.

    python3 manual.py <folder>

The folder holds index.md and a page for each menu. A task is a heading `## <number>. <title>` and what
stands under it. How long a GIF may run is read from the settings. A line that starts with `look:` is no
failure. Prints one line per problem; exit 1 with any, 0 with none.
"""
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("whats_new", HERE / "whats-new.py")
whats_new = importlib.util.module_from_spec(spec)
spec.loader.exec_module(whats_new)

LINK = r"(!?)\[([^\]]*)\]\(<?([^)>]+?)>?\)"


def problems(root, seconds=None):
    out, look, used, leads, tasks = [], [], {}, {}, 0
    pages = sorted(root.glob("*.md"))
    if root / "index.md" not in pages:
        return ["index.md is not there: the first page leads to the others"], look, 0
    for page in pages:
        raw = page.read_text(encoding="utf-8")
        leads[page.name] = set()
        for pic, _, to in re.findall(LINK, re.sub(r"<!--.*?-->", "", raw, flags=re.S)):
            to = unquote(to.split("#")[0])
            if pic or not to or re.match(r"[a-z]+:", to):
                continue
            leads[page.name].add(to)
            if not (root / to).exists():
                out.append(f"{page.name}: {to} is not there")
        if page.name == "index.md":
            continue
        parts = re.split(r"^## (\d+)\. +(.+)$", raw, flags=re.M)
        numbers = [int(n) for n in parts[1::3]]
        if not numbers:
            out.append(f"{page.name}: no task: a heading reads `## 1. <what somebody does>`")
        elif numbers != list(range(1, len(numbers) + 1)):
            out.append(f"{page.name}: its tasks are numbered {', '.join(map(str, numbers))}")
        for n, title, body in zip(parts[1::3], parts[2::3], parts[3::3]):
            tasks += 1
            name = f"{page.name}, {n}. {title.strip()}"
            why = re.search(r"<!-- *GIF missing: *(.*?) *-->", body, re.S)
            shown = [(alt, src) for pic, alt, src in re.findall(LINK, re.sub(r"<!--.*?-->", "", body, flags=re.S)) if pic and src.lower().endswith(".gif")]
            if not shown and why and why[1]:
                look.append(f"look: {name}: no GIF, {why[1]}")
            elif not shown:
                out.append(f"{name}: no GIF, and no line saying why")
            for alt, src in shown:
                f = root / unquote(src)
                if not alt.strip():
                    out.append(f"{name}: {src} has no text saying what it shows")
                if not f.is_file():
                    out.append(f"{name}: {src} is not there")
                    continue
                k = whats_new.frames(f.read_bytes())
                if k is None:
                    out.append(f"{name}: {src} is not a whole GIF")
                elif k[0] < 2:
                    out.append(f"{name}: {src} does not move")
                elif seconds and not seconds[0] <= k[1] <= seconds[1]:
                    out.append(f"{name}: {src} runs {k[1]:.1f} seconds, and manual.recording_seconds says {seconds[0]} to {seconds[1]}")
                if used.setdefault(f.resolve(), name) != name:
                    out.append(f"{name}: {src} is the GIF of {used[f.resolve()]} as well")
    for page in leads:
        if page != "index.md" and page not in leads["index.md"]:
            out.append(f"index.md does not lead to {page}")
    return out, look, tasks


def main():
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    root = Path(sys.argv[1])
    if not root.is_dir():
        sys.exit(f"no such folder: {root}")
    r = subprocess.run([sys.executable, str(HERE / "resolve-config.py")], capture_output=True, text=True)
    if r.returncode:
        sys.exit(r.stderr.strip() or "the settings cannot be read")
    found, look, n = problems(root, (json.loads(r.stdout).get("manual") or {}).get("recording_seconds"))
    for line in found + look:
        print(line)
    print(f"{n} tasks, {len(found)} to put right" if found else f"{n} tasks, all in order")
    sys.exit(1 if found else 0)


if __name__ == "__main__":
    main()
