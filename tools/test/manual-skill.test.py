#!/usr/bin/env python3
"""What /product:manual promises: a GIF for every task, or its absence said, and no page nobody can reach."""
import os, re, site, struct, subprocess, sys, tempfile
from pathlib import Path
from skill_docs import P, Skill

k = Skill("manual")
k.common([])
k.check("a GIF is a condition", "**Every task has a GIF" in k.text and "GIF missing:" in k.text)
k.check("it records as whats-new does", "skills/whats-new/recording.md" in k.text)
k.check("a preview and a go come before a write", "then a go" in k.text)
quiet = [x for x in k.keys("manual") if x not in k.all]
k.check("every setting is named", not quiet, str(quiet))
k.check("whats-new hands over what the manual still says", "/product:manual" in (P / "skills/whats-new/SKILL.md").read_text(encoding="utf-8"))

CHECK = P / "_common/scripts/lib/manual.py"


def gif(n, cs=200):
    frame = b"\x21\xf9\x04\x04" + struct.pack("<H", cs) + b"\x00\x00" + b"\x2c" + struct.pack("<4HB", 0, 0, 1, 1, 0) + b"\x02\x02\x44\x01\x00"
    return b"GIF89a" + struct.pack("<2H3B", 1, 1, 0x80, 0, 0) + b"\0" * 6 + frame * n + b"\x3b"


FIRST = "# Manual\n\n- [Items](items.md)\n"
PAGE = "# Items\n\n## 1. Find an item\n\n![It is found](gifs/1.gif)\n\n1. Type.\n\n## 2. Add an item\n\n![It is added](gifs/2.gif)\n\n1. Press.\n\n[First page](index.md)\n"

with tempfile.TemporaryDirectory() as t:
    t = Path(t)

    def run(files, *more):
        d = Path(tempfile.mkdtemp(dir=t))
        (d / "gifs").mkdir()
        for name, data in (("1", gif(3)), ("2", gif(2)), ("still", gif(1)), ("long", gif(3, 1900))):
            (d / "gifs" / f"{name}.gif").write_bytes(data)
        for name, text in files.items():
            (d / name).write_text(text, encoding="utf-8")
        env = dict(os.environ, HOME=str(t), PYTHONUSERBASE=site.getuserbase())
        r = subprocess.run([sys.executable, str(CHECK), str(d), *more], capture_output=True, text=True, cwd=t, env=env)
        return r.returncode, r.stdout + r.stderr

    code, out = run({"index.md": FIRST, "items.md": PAGE})
    k.check("a finished manual passes", code == 0 and "2 tasks" in out, out)
    said = PAGE.replace("![It is added](gifs/2.gif)", "<!-- GIF missing: no request is waiting -->")
    code, out = run({"index.md": FIRST, "items.md": said})
    k.check("a GIF that cannot be made is named, and is no failure", code == 0 and "look:" in out and "no request is waiting" in out, out)
    code, out = run({"index.md": FIRST, "items.md": PAGE.replace("(gifs/2.gif)", "(<gifs/2.gif>)")})
    k.check("a path in angle brackets is read", code == 0, out)
    for what, page, first, says in (
        ("a task with no GIF", PAGE.replace("![It is added](gifs/2.gif)", ""), FIRST, "2. Add an item: no GIF"),
        ("a reason left empty", PAGE.replace("![It is added](gifs/2.gif)", "<!-- GIF missing: -->"), FIRST, "no GIF"),
        ("a GIF that is not there", PAGE.replace("2.gif", "gone.gif"), FIRST, "not there"),
        ("a GIF that does not move", PAGE.replace("2.gif", "still.gif"), FIRST, "does not move"),
        ("a GIF that is too long", PAGE.replace("2.gif", "long.gif"), FIRST, "runs 57.0 seconds"),
        ("one GIF for two tasks", PAGE.replace("2.gif", "1.gif"), FIRST, "as well"),
        ("a GIF with nothing said about it", PAGE.replace("It is added", ""), FIRST, "no text"),
        ("a link to no page", PAGE.replace("index.md", "home.md"), FIRST, "home.md is not there"),
        ("a page the first page does not lead to", PAGE, "# Manual\n", "does not lead to items.md"),
        ("a page with no task", "# Items\n\nText.\n", FIRST, "no task"),
        ("numbers that skip", PAGE.replace("## 2.", "## 3."), FIRST, "numbered 1, 3"),
    ):
        code, out = run({"index.md": first, "items.md": page})
        k.check(f"refused: {what}", code == 1 and says in out, out)
    code, out = run({"items.md": PAGE})
    k.check("refused: no first page", code == 1 and "index.md" in out, out)
k.done()
