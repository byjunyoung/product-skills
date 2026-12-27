#!/usr/bin/env python3
"""Fixtures for body-mesh.py — a model's parts put into a page that turns them.

    python3 tools/test/body-mesh.test.py
"""
import base64, json, re, struct, subprocess, sys, tempfile
from pathlib import Path

P = Path(__file__).resolve().parents[2] / "plugins/product"
SCRIPT = P / "_common/scripts/body-mesh.py"
PAGE = P / "skills/prototype/body.html"
failures = []


def check(label, cond, detail=""):
    print(("PASS  " if cond else "FAIL  ") + label + (f"  — {detail}" if detail and not cond else ""))
    if not cond:
        failures.append(label)


def run(*a):
    return subprocess.run([sys.executable, str(SCRIPT), *map(str, a)], capture_output=True, text=True)


def bodies(page):
    return json.loads(re.search(r"^const BODIES=(.*);$", page.read_text(encoding="utf-8"), re.M)[1])


def b64(fmt, vals):
    return base64.b64encode(struct.pack(f"<{len(vals)}{fmt}", *vals)).decode()


TRI = [(0, 0, 0), (10, 0, 0), (0, 10, 0)]
with tempfile.TemporaryDirectory() as t:
    t = Path(t)
    stl = b"\0" * 80 + struct.pack("<I", 1) + struct.pack("<12fH", 0, 0, 1, *[v for p in TRI for v in p], 0)
    (t / "dial.stl").write_bytes(stl)
    out = t / "out.html"
    r = run(PAGE, out, f"dial={t/'dial.stl'}:#c0562f")
    check("an STL goes in", r.returncode == 0, r.stderr)
    b = bodies(out)[0]
    check("with its name and colour", b["name"] == "dial" and b["c"] == [0.753, 0.337, 0.184], str(b.get("c")))
    pts = struct.unpack("<9f", base64.b64decode(b["p"]))
    check("its corners, in the same place", pts == tuple(float(v) for p in TRI for v in p), str(pts))
    check("a direction for the light at each corner", struct.unpack("<9f", base64.b64decode(b["n"])) == (0, 0, 1) * 3)
    check("the template is not written over", "const BODIES=[];" in PAGE.read_text(encoding="utf-8"))

    built = {"format": "built 1", "up": "z",
             "bodies": [{"id": "main.asm#lid", "shape": "s", "matrix": [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 5, 1], "color": "#ffffff"},
                        {"id": "main.asm#screws[0]", "shape": "s", "matrix": [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1], "color": "#000000"}],
             "shapes": {"s": {"positions": b64("f", [v for p in TRI for v in p]), "normals": b64("f", [0, 0, 1] * 3), "indices": b64("I", [0, 1, 2])}}}
    (t / "built.json").write_text(json.dumps(built))
    r = run(PAGE, out, "--built", t / "built.json", "--leave", "screws")
    check("a 3D Builds file goes in, without the parts left out", r.returncode == 0 and [x["name"] for x in bodies(out)] == ["lid"], r.stderr)
    check("each part keeps its place", bodies(out)[0]["m"][14] == 5)
    (t / "built.json").write_text(json.dumps({**built, "format": "built 2"}))
    r = run(PAGE, out, "--built", t / "built.json")
    check("a format it does not know is refused in one line", r.returncode == 1 and len(r.stderr.splitlines()) == 1 and "format" in r.stderr, r.stderr)
    (t / "text.stl").write_text("solid x\nfacet normal 0 0 1\n")
    r = run(PAGE, out, f"a={t/'text.stl'}")
    check("an STL saved as text is refused, saying what to do", r.returncode == 1 and "binary" in r.stderr and "Traceback" not in r.stderr, r.stderr)
    r = run(PAGE, out, f"a={t/'none.stl'}")
    check("a file that is not there is named", r.returncode == 1 and "none.stl" in r.stderr and "Traceback" not in r.stderr, r.stderr)

page = PAGE.read_text(encoding="utf-8") if PAGE.exists() else ""
check("the page loads nothing from outside", page and not re.search(r"https?://|import\(|fetch\(", page))

print()
if failures:
    sys.exit(f"{len(failures)} failed — " + ", ".join(failures))
print("body-mesh · PASS")
