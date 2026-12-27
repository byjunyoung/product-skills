#!/usr/bin/env python3
"""Draws a page of rough idea sketches: loose lines, three-quarter views, no sizes.

    import sys; sys.path.insert(0, "<this folder>")
    from rough import Sheet
    s = Sheet("A lamp that ...", cols=3)
    c = s.cell("Leaning stone", "It lies there, its front edge lights up")
    c.prism([(0, 0), (0, 8), (60, 30), (78, 30), (78, 0)], 130, at=(70, 200), scale=1.7)
    c.glow(c.at3(6, 0, 4), c.at3(124, 0, 4))
    s.save("sketch.html")

A cell is 380 wide and 280 high, (0, 0) at its top left. Draw what lies behind first.
`prism` takes a side profile as (depth, height) points, from the front of the floor over the top
to the back of the floor, and a width. `at3(width, depth, height)` is a point on the last prism.

The chosen idea, larger, above the first ones: draw it first, then `s.part("The first ideas", cols=4)`.
`Sheet(..., size=1.35)` or `part(..., size=1.35)` makes the cells larger, the drawing in them with it,
and `cell(..., mark="3a")` puts that in place of the number.
"""
import html
import math
import random

INK, SOFT, SHADE, PAPER, LIGHT, MOVE = "#2b2b2b", "#a3a3a3", "#d0d0d0", "#fbfaf6", "#f2b632", "#d2553d"
W, H, GAP = 380, 280, 30


class Cell:
    def __init__(self, sheet, x, y, size=1):
        self.s, self.x, self.y, self.size, self.origin, self.scale = sheet, x, y, size, (0, 0), 1

    def _put(self, pts, fill="none", ink="none", width=0, opacity=1, close=False):
        d = "M" + "L".join(f"{self.x + a * self.size:.1f} {self.y + b * self.size:.1f}" for a, b in pts) + ("Z" if close else "")
        self.s.out.append(f'<path d="{d}" fill="{fill}" stroke="{ink}" stroke-width="{width:.2f}" '
                          f'stroke-linecap="round" stroke-linejoin="round" opacity="{opacity}"/>')

    def line(self, a, b, ink=INK, width=1.8, times=2, over=5):
        """One stroke, drawn twice and a little too long, as a hand does."""
        r, length = self.s.r, math.dist(a, b) or 1
        ux, uy, bend = (b[0] - a[0]) / length, (b[1] - a[1]) / length, length * .012 + .8
        for _ in range(times):
            p, q, dx, dy = r.uniform(0, over), r.uniform(0, over), r.uniform(-bend, bend), r.uniform(-bend, bend)
            start = (a[0] - ux * p + r.uniform(-1, 1), a[1] - uy * p + r.uniform(-1, 1))
            end = (b[0] + ux * q + r.uniform(-1, 1), b[1] + uy * q + r.uniform(-1, 1))
            pts = [(start[0] + (end[0] - start[0]) * t + dx * 4 * t * (1 - t),
                    start[1] + (end[1] - start[1]) * t + dy * 4 * t * (1 - t)) for t in (i / 10 for i in range(11))]
            self._put(pts, ink=ink, width=width * r.uniform(.6, 1.1), opacity=.85)

    def shape(self, pts, fill=PAPER, ink=INK, close=True, width=1.8):
        """Straight edges through these points. The fill hides what was drawn before it."""
        if fill:
            self._put(pts, fill=fill, close=True)
        for a, b in zip(pts, pts[1:] + (pts[:1] if close else [])):
            self.line(a, b, ink, width)

    def around(self, pts):
        """What stands around it: a desk, a screen, a wall. Paler, so that it stays behind."""
        self.shape(pts, fill=None, ink=SOFT, width=1.5)

    def curve(self, pts, ink=INK, width=1.8, fill="none", times=2):
        """A soft line through these points: a hand, a cable, a round edge."""
        r, soft = self.s.r, []
        p = [pts[0], *pts, pts[-1]]
        for a, b, c, d in zip(p, p[1:], p[2:], p[3:]):
            for t in (i / 12 for i in range(12)):
                soft.append(tuple(.5 * (2 * b[k] + (c[k] - a[k]) * t + (2 * a[k] - 5 * b[k] + 4 * c[k] - d[k]) * t * t
                                        + (3 * b[k] - a[k] - 3 * c[k] + d[k]) * t ** 3) for k in (0, 1)))
        soft.append(pts[-1])
        for i in range(times):
            j = (r.uniform(-1.2, 1.2), r.uniform(-1.2, 1.2))
            self._put([(a + j[0], b + j[1]) for a, b in soft], fill=fill if i == 0 else "none", ink=ink,
                      width=width, opacity=1 if i == 0 and fill != "none" else .85)

    def round(self, cx, cy, rx, ry=None, fill=PAPER, ink=INK, start=0, end=360, width=1.8):
        ry = rx if ry is None else ry
        pts = [(cx + rx * math.cos(math.radians(start + (end - start) * i / 24)),
                cy + ry * math.sin(math.radians(start + (end - start) * i / 24))) for i in range(25)]
        self.curve(pts, ink, width, fill if abs(end - start) >= 360 else "none")

    def at3(self, width, depth, height):
        k = self.scale
        return (self.origin[0] + k * (width * .92 + depth * .55), self.origin[1] + k * (width * .22 - depth * .42 - height))

    def prism(self, profile, width, at, scale=1.5, shade=SHADE):
        self.origin, self.scale = at, scale
        near, far = ([self.at3(w, d, h) for d, h in profile] for w in (0, width))
        back = max(d for d, _ in profile)
        faces = [i for i in range(len(profile) - 1) if not profile[i][0] == profile[i + 1][0] == back]
        for i in reversed(faces):
            self.shape([near[i], far[i], far[i + 1], near[i + 1]])
        self.shape(near, fill=shade)

    def glow(self, a, b, rays=True):
        self.line(a, b, LIGHT, 7, over=0)
        if rays:
            mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            for i in range(6):
                t = math.radians(30 + 24 * i)
                self.line((mx + 16 * math.cos(t), my + 16 * math.sin(t)), (mx + 42 * math.cos(t), my + 42 * math.sin(t)), LIGHT, 1.6, 1, 2)

    def arrow(self, pts):
        """What moves, or what the hand does."""
        self.curve(pts, MOVE, 2.5, times=1)
        (a, b), (c, d) = pts[-2:]
        t = math.atan2(d - b, c - a)
        for turn in (2.6, -2.6):
            self.line((c, d), (c + 13 * math.cos(t + turn), d + 13 * math.sin(t + turn)), MOVE, 2.5, 1, 0)

    def word(self, x, y, text, size=14, ink=INK, anchor="start"):
        self.s.out.append(f'<text x="{self.x + x * self.size:g}" y="{self.y + y * self.size:g}" font-size="{size}" fill="{ink}" text-anchor="{anchor}">{html.escape(text)}</text>')


class Sheet:
    def __init__(self, title, cols=3, seed=1, note="Nothing here has a size yet.", size=1):
        self.title, self.note, self.r, self.out = title, note, random.Random(seed), []
        self.cols, self.size, self.n, self.top, self.wide = cols, size, 0, 100, 0

    def _end(self):
        """Where the rows of this part end; the width it takes is kept."""
        self.wide = max(self.wide, 80 + self.cols * W * self.size + (self.cols - 1) * GAP)
        return self.top + -(-self.n // self.cols) * (H * self.size + 90)

    def part(self, title, cols=3, size=1):
        """Another set of cells under these, with a heading and numbers of its own."""
        y = self._end() + 40
        self.out.append(f'<text x="40" y="{y:g}" font-size="26" fill="{INK}">{html.escape(title)}</text>')
        self.cols, self.size, self.n, self.top = cols, size, 0, y + 44

    def cell(self, name, line="", mark=None):
        i, self.n = self.n, self.n + 1
        c = Cell(self, 40 + i % self.cols * (W * self.size + GAP), self.top + i // self.cols * (H * self.size + 90), self.size)
        c.word(0, H + 14 / self.size, f"{mark or i + 1}. {name}", 21)
        c.word(0, H + 38 / self.size, line, 15, "#666")
        return c

    def save(self, path):
        h = round(self._end() + 40)
        w = round(self.wide)
        page = (f'<!doctype html><meta charset="utf-8"><title>{html.escape(self.title)}</title><body style="margin:0;background:{PAPER}">'
                f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" style="max-width:100%;height:auto" font-family="system-ui, sans-serif">'
                f'<text x="40" y="56" font-size="26" fill="{INK}">{html.escape(self.title)}</text>{"".join(self.out)}'
                f'<text x="40" y="{h - 24}" font-size="15" fill="#666">{html.escape(self.note)}</text></svg>')
        with open(path, "w", encoding="utf-8") as f:
            f.write(page)
        return w, h
