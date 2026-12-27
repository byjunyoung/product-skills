#!/usr/bin/env python3
"""Puts the parts of a 3D model into a copy of skills/prototype/body.html.

    python3 body-mesh.py <body.html> <out.html> dial=dial.stl:#c0562f shell=shell.stl:#e8e2d6
    python3 body-mesh.py <body.html> <out.html> --built built.json [--leave screws battery]

STL files are binary, in mm, z up, each part where it sits in the whole. --built is the file 3D Builds'
command writes with --built. --leave names parts nobody sees, to keep the page small.
Exit 1: something cannot be used, said in one line.
"""
import argparse, base64, json, re, struct, sys
from array import array
from pathlib import Path

ONE = [1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
LINE = "const BODIES=[];"


def stop(why):
    sys.exit(why)


def rgb(text):
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", text):
        stop(f"{text}: a colour is written #rrggbb")
    return [round(int(text[i:i + 2], 16) / 255, 3) for i in (1, 3, 5)]


def pack(kind, values):
    a = array(kind, values)
    if sys.byteorder == "big":
        a.byteswap()
    return base64.b64encode(a.tobytes()).decode()


def from_stl(path):
    raw = Path(path).read_bytes()
    n = struct.unpack_from("<I", raw, 80)[0] if len(raw) >= 84 else -1
    if len(raw) != 84 + 50 * n:
        stop(f"{path}: not a binary STL — export it again as binary")
    p, d = [], []
    for i in range(n):
        v = struct.unpack_from("<12f", raw, 84 + 50 * i)
        p += v[3:]
        d += v[:3] * 3
    return pack("f", p), pack("f", d), pack("I", range(3 * n))


def main():
    ap = argparse.ArgumentParser(description="Put a model's parts into a page.")
    ap.add_argument("page"); ap.add_argument("out"); ap.add_argument("parts", nargs="*")
    ap.add_argument("--built"); ap.add_argument("--leave", nargs="+", default=[])
    a = ap.parse_args()
    out = []
    try:
        if a.built:
            d = json.loads(Path(a.built).read_text(encoding="utf-8"))
            if d.get("format") != "built 1":
                stop(f"{a.built}: `{d.get('format')}` is not a format this script knows — use STL files instead")
            for b in d["bodies"]:
                name = b["id"].split("#")[-1]
                if name.split("[")[0] not in a.leave:
                    s = d["shapes"][b["shape"]]
                    out.append({"name": name, "p": s["positions"], "n": s["normals"], "i": s["indices"],
                                "m": b["matrix"], "c": rgb(b.get("color") or "#cccccc")})
        for part in a.parts:
            m = re.fullmatch(r"([\w-]+)=(.+?)(?::(#\w+))?", part)
            if not m:
                stop(f"{part}: write each part as name=file.stl:#rrggbb")
            p, n, i = from_stl(m[2])
            out.append({"name": m[1], "p": p, "n": n, "i": i, "m": ONE, "c": rgb(m[3] or "#cccccc")})
        page = Path(a.page).read_text(encoding="utf-8")
    except OSError as e:
        stop(f"{e.filename}: {e.strerror}")
    except (ValueError, KeyError) as e:
        stop(f"{a.built}: cannot be read — {type(e).__name__} {e}")
    if not out:
        stop("no parts given")
    if page.count(LINE) != 1:
        stop(f"{a.page}: has no line `{LINE}` — start from body.html as it ships")
    Path(a.out).write_text(page.replace(LINE, f"const BODIES={json.dumps(out)};"), encoding="utf-8")
    print(f"{a.out}: {len(out)} parts — " + ", ".join(b["name"] for b in out))


if __name__ == "__main__":
    main()
