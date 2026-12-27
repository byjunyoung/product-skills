#!/usr/bin/env python3
"""The page of rough sketches: it is written, stays inside, says no size, and comes out the same twice.

    python3 tools/test/rough.test.py
"""
import re
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "plugins/product/_common/scripts/lib"))
from rough import Sheet

bad = []
def c(name, ok):
    if not ok:
        bad.append(name)

def draw(path):
    s = Sheet("A <lamp>", cols=2)
    for i in range(3):
        k = s.cell(f"Idea {i}", "a & b")
        k.around([(40, 20), (330, 20), (330, 120), (40, 120)])
        k.prism([(0, 0), (0, 10), (45, 10), (45, 24), (70, 24), (70, 0)], 130, at=(60, 200))
        k.glow(k.at3(5, 45, 17), k.at3(125, 45, 17))
        k.round(300, 200, 30, 12)
        k.arrow([(200, 40), (240, 60), (250, 100)])
        k.curve([(20, 250), (60, 230), (90, 255)])
    return s.save(path)

with tempfile.TemporaryDirectory() as d:
    w, h = draw(f"{d}/a.html"); draw(f"{d}/b.html")
    a, b = (Path(d, n).read_text(encoding="utf-8") for n in ("a.html", "b.html"))
c("the same page twice", a == b)
c("words are escaped", "A &lt;lamp&gt;" in a and "a &amp; b" in a)
c("two columns and two rows", w == 870 and h == 880)
xy = [(float(x), float(y)) for p in re.findall(r' d="M([^"]*?)Z?"', a) for x, y in (q.split() for q in p.split("L"))]
c("everything is on the page", xy and all(0 <= x <= w and 0 <= y <= h for x, y in xy))
c("a narrow window shows all of it", "max-width:100%" in a)
c("it says that nothing has a size", "Nothing here has a size yet." in a)
print("\n".join("FAILED " + x for x in bad) or "rough sketches: 6 checks pass")
sys.exit(bool(bad))
