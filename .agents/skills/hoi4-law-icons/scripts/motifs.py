"""Reusable bronze motifs shared by the law designs.

Every motif is drawn around (0, 0) and spans roughly -50..50 on its long side
unless its comment says otherwise. Put one on the canvas with
at(motif, x, y, scale, rotation, *args, flip=False).
"""

from math import atan2, cos, degrees, hypot, pi, radians, sin

import numpy as np
from bronze import P, bead, line, mark, mask, oval, place, star


# --- helpers ---------------------------------------------------------------
def at(fn, x, y, s=1.0, rot=0, *a, flip=False, **k):
    with place(x, y, rot, -s if flip else s, s):
        return fn(*a, **k)


def frame(s, cx=64, cy=64):
    """Decorator that scales a whole design and recentres (cx, cy) on the canvas."""

    def wrap(draw):
        def framed():
            with place(64, 64, 0, s, s, cx, cy):
                draw()

        framed.__name__ = draw.__name__
        return framed

    return wrap


def box(x0, y0, x1, y1):
    return [x0, y0, x1, y0, x1, y1, x0, y1]


def rbox(x0, y0, x1, y1, r):
    return (
        f"M {x0 + r} {y0} L {x1 - r} {y0} Q {x1} {y0} {x1} {y0 + r} L {x1} {y1 - r} "
        f"Q {x1} {y1} {x1 - r} {y1} L {x0 + r} {y1} Q {x0} {y1} {x0} {y1 - r} "
        f"L {x0} {y0 + r} Q {x0} {y0} {x0 + r} {y0} Z"
    )


def caps(x0, y0, x1, y1, r0, r1=None):
    """Tapered capsule, for limbs, fingers and handles."""
    r1 = r0 if r1 is None else r1
    a = atan2(y1 - y0, x1 - x0)
    pts = []
    for j in range(13):
        q = a + pi / 2 + pi * j / 12
        pts += [x0 + r0 * cos(q), y0 + r0 * sin(q)]
    for j in range(13):
        q = a - pi / 2 + pi * j / 12
        pts += [x1 + r1 * cos(q), y1 + r1 * sin(q)]
    return pts


def cut(outer, *holes, w=0):
    """Mask of outer minus holes. The holes stay transparent."""
    m = mask(outer, w)
    for h in holes:
        m = m & ~mask(h)
    return m


def cyl(cx=0, w=10, a=34):
    """Vertical cylinder shading of half width w around cx."""
    return lambda x, y: a * np.cos((x - cx) / w * 1.9 + 0.75)


def cylh(cy=0, w=10, a=34):
    return lambda x, y: a * np.cos((y - cy) / w * 1.9 + 0.75)


def arc(x, y, r, a0, a1, n=24, ry=None):
    ry = ry or r
    pts = [
        (x + r * cos(radians(a0 + (a1 - a0) * j / n)), y + ry * sin(radians(a0 + (a1 - a0) * j / n)))
        for j in range(n + 1)
    ]
    return "M " + " L ".join(f"{a:.3f} {b:.3f}" for a, b in pts)


# --- marks and overlays ----------------------------------------------------
def prohibit(r=51, w=7):
    line(oval(0, 0, r), w, 160, b=1.6, edge=0.9, bulge=12, shadow=1.4)
    q = r * 0.707
    line(f"M {-q} {-q} L {q} {q}", w, 172, b=1.6, edge=0.9, bulge=12, shadow=1.4)


def check(t=205, w=13):
    line("M -34 2 L -10 28 L 36 -28", w, t, b=1.8, edge=0.9, shadow=1.2)


def xmark(t=195, w=12):
    line("M -26 -26 L 26 26", w, t, b=1.8, edge=0.9)
    line("M 26 -26 L -26 26", w, t, b=1.8, edge=0.9)


def arrow(t=185, w=9, head=20):
    """Points right."""
    P([-46, -w, 46 - head * 1.2, -w, 46 - head * 1.2, -head, 50, 0, 46 - head * 1.2, head, 46 - head * 1.2, w, -46, w],
      t, 1.7, 0.9, shadow=1.3, bulge=8)


def cycle(n=2, r=42, w=9, t=175, gap=34, phase=-70):
    """Ring of n clockwise arrows."""
    for j in range(n):
        a0 = phase + 360 * j / n
        a1 = a0 + 360 / n - gap
        line(arc(0, 0, r, a0, a1), w, t, b=1.6, edge=0.8, bulge=10, shadow=1.1)
        with place(r * cos(radians(a1)), r * sin(radians(a1)), a1 + 90):
            P([-3, -w * 1.35, w * 1.9, 0, -3, w * 1.35], t + 15, 1.5, 0.8, shadow=1)


def bolt(t=205):
    P([8, -50, -26, 8, -4, 8, -14, 50, 28, -12, 5, -12, 22, -50], t, 1.8, 1, shadow=1.6)
    mark([8, -48, -22, 6, -14, 6, 14, -48], 235)


def pound(t=205, b=1.6):
    line("M 16 -14 Q 14 -27 2 -27 Q -10 -27 -10 -13 Q -10 -6 -7 2 Q -3 15 -15 23.5 L 18 23.5", 7.5, t, b=b, edge=0.6)
    line("M -17 1 L 9 1", 6, t, b=b, edge=0.45)


def percent(t=205):
    line("M 17 -25 L -17 25", 6.5, t, b=1.4, edge=0.7)
    for s in (-1, 1):
        line(oval(15 * s, 14 * s, 8), 6, t, b=1.4, edge=0.7)


def cross(t=185, a=14, r=44):
    P([-a, -r, a, -r, a, -a, r, -a, r, a, a, a, a, r, -a, r, -a, a, -r, a, -r, -a, -a, -a], t, 2.2, 0.9, shadow=1.4, bulge=8)


def heart(t=185):
    P("M 0 44 C -20 24 -48 8 -48 -16 C -48 -42 -12 -48 0 -20 C 12 -48 48 -42 48 -16 C 48 8 20 24 0 44 Z", t, 2.6, 0.9, bulge=24, shadow=1.5)


def laurel(r=50, t=172, a0=100, a1=215, n=7, s=0.6):
    """Open wreath around the origin."""
    for f in (-1, 1):
        with place(0, 0, 0, f, 1):
            line(arc(0, 0, r - 4, a0 - 8, a1), 2.6, 150, b=0.8, edge=0.5)
            for j in range(n):
                a = a0 + (a1 - a0) * j / (n - 1)
                x, y = (r - 4) * cos(radians(a)), (r - 4) * sin(radians(a))
                for k in (28, -34):
                    with place(x, y, a + 180 + k, s):
                        P("M 0 0 Q -12 -14 0 -30 Q 12 -12 0 0Z", t, 1, 0.45, bulge=18, shadow=0.5)


def gear(r=46, n=10, hole=15, t=160, web=True):
    pts = []
    for j in range(n):
        for da, q in ((-0.29, 0.8), (-0.19, 1), (0.19, 1), (0.29, 0.8)):
            a = 2 * pi * (j + da) / n
            pts += [r * q * cos(a), r * q * sin(a)]
    holes = [oval(0, 0, hole)] if hole else []
    P(cut(pts, *holes), t, 2, 0.9, shadow=1.5, shade=lambda x, y: 18 * np.cos((x + y) * 0.08))
    if web:
        line(oval(0, 0, r * 0.68), 1.6, 105, b=0.4, edge=0.1, shadow=0.1)


# --- money -----------------------------------------------------------------
def coin(sym=pound, t=150, k=1.0):
    P(oval(0, 0, 47), t + 12, 2.2, 1, bulge=12, shadow=1.6)
    P(oval(0, 0, 38), t - 40, 1, 0.45, metal=0.8)
    if sym:
        with place(0, 0, 0, k):
            sym()


def slab(w=26, h=8, t=138, sym=None):
    """One lying coin, top face centred on the origin."""
    P(f"M {-w} 0 L {-w} {h} C {-w} {h + w * 0.42} {w} {h + w * 0.42} {w} {h} L {w} 0 Z", t, 1, 0.7, shade=cyl(0, w, 30))
    P(oval(0, 0, w, w * 0.32), 190, 1.2, 0.5)
    line(oval(0, 0, w * 0.68, w * 0.2), 1.3, 120, b=0.3, edge=0.1, shadow=0.1)


def stack(n=4, w=26, h=8):
    """Coins piled up from y=0."""
    for j in range(n):
        with place((1.6 if j % 2 else -0.8), -j * (h + 1.4) - h):
            slab(w, h)


def bag(sym=pound):
    P("M -12 -24 C -40 -4 -48 38 -26 45 Q 0 52 26 45 C 48 38 40 -4 12 -24 Z", 156, 2.4, 1, bulge=20, shadow=1.5,
      shade=lambda x, y: 20 * np.cos(x * 0.1 + 0.6))
    P("M -11 -26 L -22 -44 Q -12 -40 -6 -49 Q 1 -41 9 -49 Q 14 -41 23 -43 L 11 -26 Z", 150, 1.4, 0.8, shade=lambda x, y: 26 * np.sin(x * 0.5))
    line("M -15 -26 Q 0 -20 15 -26", 5.5, 198, b=1.4, edge=0.6, bulge=10)
    if sym:
        with place(0, 13, 0, 0.86):
            sym(66, 0.7)


def note(sym=pound, t=170):
    P(box(-50, -28, 50, 28), 140, 1.4, 0.9, shadow=1.4)
    P(box(-45, -23, 45, 23), t, 0.8, 0.3)
    P(oval(0, 0, 17, 19), 112, 1, 0.4)
    if sym:
        with place(0, 0, 0, 0.52):
            sym()
    for x in (-34, 34):
        for y in (-13, 0, 13):
            mark(box(x - 7, y - 1.6, x + 7, y + 1.6), 100)


def ingot(t=172):
    """Gold bar, 90 wide and 40 high."""
    P([-30, -20, 30, -20, 44, 20, -44, 20], t - 14, 1.6, 0.9, shadow=1.4)
    P([-30, -20, 30, -20, 26, -11, -26, -11], 212, 1, 0.4)
    P([-24, -4, 24, -4, 29, 12, -29, 12], t - 48, 0.9, 0.3)


def tag(sym=pound):
    """Price tag with its string hole at the left."""
    P(cut([-50, 0, -28, -26, 50, -26, 50, 26, -28, 26], oval(-32, 0, 5)), 162, 1.8, 0.95, shadow=1.4)
    line(oval(-32, 0, 7), 2.6, 200, b=0.7, edge=0.4)
    line("M -33 0 Q -48 -12 -50 -28 Q -48 -42 -36 -44", 2.6, 160, b=0.7, edge=0.5)
    if sym:
        with place(13, 1, 0, 0.74):
            sym(70, 0.7) if sym is pound else sym()


def chest():
    P(box(-48, -4, 48, 38), 132, 1.6, 0.9, shadow=1.4, shade=lambda x, y: 10 * np.cos(y * 0.5))
    for x in range(-34, 40, 14):
        with place(x, -8 - 5 * cos(x * 0.05)):
            P(oval(0, 0, 11), 185, 1.6, 0.6, bulge=12)
            line(oval(0, 0, 7), 1.2, 125, b=0.3, edge=0.1, shadow=0.1)
    P("M -48 -18 C -48 -52 48 -52 48 -18 L 48 -26 C 44 -60 -44 -60 -48 -26 Z", 150, 1.6, 0.9)
    P("M -48 -20 C -46 -48 46 -48 48 -20 L 40 -22 C 34 -40 -34 -40 -40 -22 Z", 90, 1, 0.4)
    P(box(-50, -4, 50, 4), 178, 1.2, 0.6)
    for x in (-40, 30):
        P(box(x, -4, x + 10, 38), 172, 1.1, 0.5)
    P(rbox(-9, -2, 9, 18, 3), 196, 1.4, 0.6)
    P(oval(0, 7, 3.2), 40, 0.4, 0.2)


def purse(t=150):
    P("M -22 -22 C -52 0 -46 42 0 42 C 46 42 52 0 22 -22 Z", t, 2.2, 1, bulge=20, shadow=1.4)
    P(rbox(-28, -32, 28, -20, 5), 190, 1.5, 0.7)
    bead(-6, -36, 6)
    bead(6, -36, 6)


# --- paper, books, writing -------------------------------------------------
def rows(x0, x1, y0, n, dy, t=96, w=1.6, last=0.6):
    for j in range(n):
        mark(box(x0, y0 + j * dy - w, x0 + (x1 - x0) * (last if j == n - 1 else 1), y0 + j * dy + w), t)


def seal(r=11):
    P([-7, 2, -10, 24, -3, 19, 1, 25, 2, 4], 130, 0.9, 0.5)
    P([0, 4, 3, 25, 6, 18, 12, 22, 7, 2], 142, 0.9, 0.5)
    P(star(0, 0, r, 12, 0.84), 180, 1.6, 0.6, bulge=12)
    P(oval(0, 0, r * 0.52), 128, 0.8, 0.3)


def doc(n=5, sealed=False, t=178):
    """Sheet of paper, 68 wide and 92 high."""
    P([-34, -46, 18, -46, 34, -30, 34, 46, -34, 46], t, 1.5, 0.95, shadow=1.5, metal=0.7)
    P([18, -46, 34, -30, 18, -30], 125, 0.8, 0.4)
    if n:
        rows(-25, 25, -20, n, 11)
        mark(box(-25, -35, 8, -30), 84)
    if sealed:
        with place(17, 26):
            seal()


def scroll(n=4, t=176):
    P(box(-34, -38, 34, 38), t, 1.2, 0.8, shade=lambda x, y: 16 * np.cos(y * 0.08), metal=0.7)
    for y in (-40, 40):
        P(rbox(-42, y - 8, 42, y + 8, 7), 160, 1.8, 0.9, shade=cylh(y, 8), shadow=1.3)
        for s in (-1, 1):
            bead(43 * s, y, 5.5)
    rows(-24, 24, -20, n, 13)


def book_open(t=186, text=True):
    P("M 0 36 Q -24 22 -53 32 L -53 -20 L 53 -20 L 53 32 Q 24 22 0 36 Z", 105, 1.5, 0.95, shadow=1.5)
    for s in (-1, 1):
        with place(0, 0, 0, s, 1):
            P("M 0 -18 Q 20 -36 48 -26 L 48 25 Q 20 14 0 30 Z", t, 1.3, 0.5, metal=0.6,
              shade=lambda x, y: -34 * np.exp(-np.abs(x) / 7))
            if text:
                for j in range(4):
                    y = -13 + j * 9.5
                    line(f"M 9 {y - 1} Q 24 {y - 11} 40 {y - 6}", 2.1, 104, b=0.3, edge=0, shadow=0)
    line("M 0 -18 L 0 30", 2, 80, b=0.4, edge=0.2)


def book(em=None, k=0.4, t=140):
    """Closed book, 66 wide and 88 high, with an optional emblem on the cover."""
    P([-28, 36, 34, 36, 34, 44, -28, 44], 205, 0.8, 0.8, shade=lambda x, y: 14 * np.sin(y * 3))
    P(box(-32, -44, 34, 37), t, 1.8, 0.95, shadow=1.5)
    P(box(-32, -44, -21, 44), t - 22, 1.3, 0.5, shade=cyl(-26, 6))
    line(box_path(-15, -37, 28, 30), 1.6, 195, b=0.5, edge=0.25)
    if em:
        with place(6.5, -3.5, 0, k):
            em()


def box_path(x0, y0, x1, y1):
    return f"M {x0} {y0} L {x1} {y0} L {x1} {y1} L {x0} {y1} Z"


def books(n=3):
    """Pile of books lying flat."""
    for j in range(n):
        x = (-3, 5, -1, 4)[j % 4]
        y = 36 - j * 18
        P(rbox(x - 42, y - 8.5, x + 40, y + 8.5, 3), (135, 160, 120, 150)[j % 4], 1.4, 0.8, shadow=1.1)
        P(box(x - 36, y - 5, x + 42, y + 5), 205, 0.7, 0.35, shade=lambda x, y: 16 * np.sin(y * 2.6))
        for k in (-34, -26):
            P(box(x + k - 4, y - 8.5, x + k, y + 8.5), 185, 0.6, 0.2)


def quill(t=190):
    """Nib at the bottom, plume at the top."""
    m = P("M -2 26 C -16 12 -17 -18 2 -52 C 17 -30 15 6 3 26 Z", t, 1.2, 0.85, shade=lambda x, y: 14 * np.sin(y * 0.55 + abs(x) * 0.5), bulge=9)
    for y in (-26, -8, 10):
        mark([-18, y - 5, -6, y + 3, -18, y - 1], 70, clip=m)
        mark([18, y - 9, 5, y + 1, 18, y - 5], 70, clip=m)
    line("M 2 -46 Q 0 0 0 36", 2, 120, b=0.6, edge=0.2)
    P([-2.6, 32, 2.6, 32, 2, 42, 0, 52, -2, 42], 150, 0.8, 0.5)


def pencil(t=175):
    P(box(-6, -40, 6, 30), t, 1.2, 0.8, shade=cyl(0, 6, 30))
    P(rbox(-6, -51, 6, -40, 3), 125, 1.2, 0.6)
    P([-6, 30, 6, 30, 0, 50], 205, 0.8, 0.7)
    P([-2.2, 43, 2.2, 43, 0, 50], 60, 0.4, 0.1)


def clipboard(n=4, checks=True):
    P(rbox(-36, -42, 36, 48, 5), 118, 1.7, 1, shadow=1.5)
    P(box(-29, -34, 29, 41), 186, 0.8, 0.4, metal=0.6)
    P(rbox(-16, -49, 16, -34, 4), 170, 1.6, 0.7, bulge=10)
    for j in range(n):
        y = -20 + j * 16
        mark(box(-5, y - 1.8, 23, y + 1.8), 98)
        if checks:
            line(f"M -23 {y} L -18 {y + 5} L -10 {y - 6}", 3.2, 90, b=0.5, edge=0.15, shadow=0.1)


def envelope():
    P(box(-48, -31, 48, 31), 170, 1.6, 0.95, shadow=1.4)
    line("M -47 30 L -8 -2 M 47 30 L 8 -2", 1.6, 100, b=0.4, edge=0.1)
    P([-48, -31, 48, -31, 0, 9], 190, 1.4, 0.7, shadow=1)
    with place(0, 5):
        P(star(0, 0, 11, 12, 0.85), 125, 1.6, 0.6, bulge=12)
        P(star(0, 0, 5.5), 190, 0.7, 0.3)


def newspaper():
    P(box(-38, -46, 38, 46), 176, 1.5, 0.95, shadow=1.5, metal=0.7)
    mark(box(-31, -39, 31, -29), 74)
    mark(box(-31, -24, 31, -21.5), 100)
    P(box(-31, -16, -2, 10), 112, 0.8, 0.3)
    P([-27, 7, -18, -7, -12, 1, -8, -4, -5, 7], 180, 0.6, 0.2)
    rows(4, 31, -13, 4, 7.5, last=1)
    rows(-31, -2, 18, 4, 7, last=0.7)
    rows(4, 31, 18, 4, 7, last=0.8)


def calendar(days=True, t=182):
    """Wall calendar, 90 wide and 84 high."""
    P(box(-45, -34, 45, 47), 129, 1.8, 0.95, shadow=1.4)
    P(box(-40, -15, 40, 42), t, 1, 0.4, metal=0.7)
    for x in (-25, 25):
        line(f"M {x} -45 L {x} -26", 9, 179, b=1.8, bulge=18)
    if days:
        for r in range(3):
            for c in range(5):
                mark(box(-34 + c * 14.5, -8 + r * 17, -24 + c * 14.5, 3 + r * 17), 108)


# --- law, locks and restraint ---------------------------------------------
def gavel(t=158):
    """Head at the top, handle down."""
    P(caps(0, -14, 0, 48, 4, 5.4), 140, 1.6, 0.9, shade=cyl(0, 5))
    P(rbox(-27, -44, 27, -14, 4), t, 1.8, 0.95, shade=cylh(-29, 15, 40), shadow=1.5)
    for s in (-1, 1):
        P(rbox(32 * s - 7, -48, 32 * s + 7, -10, 4), t + 14, 1.7, 0.7, shade=cylh(-29, 19, 40))
        P(box(18 * s - 2, -44.5, 18 * s + 2, -13.5), 200, 0.8, 0.3)


def sound_block(t=140):
    """Striking block, top face at the origin."""
    P("M -34 4 L -38 16 Q 0 26 38 16 L 34 4 Z", t - 15, 1.4, 0.9)
    P(oval(0, 3, 34, 8), t + 38, 1.4, 0.7)


def scales(tilt=0, left=None, right=None, k=0.4, base=True):
    """Balance scales. tilt lowers the right pan."""
    if base:
        P("M -5 -34 L 5 -34 L 4 34 L -4 34 Z", 165, 1.4, 0.9, shade=cyl(0, 5))
        P("M -24 46 Q -20 34 0 32 Q 20 34 24 46 Z", 160, 1.6, 0.9, bulge=10)
    dy = 36 * sin(radians(tilt))
    dx = 36 * cos(radians(tilt))
    for s, em in ((-1, left), (1, right)):
        x, y = s * dx, -34 + s * dy
        line(f"M {x - 15} {y + 40} L {x} {y} L {x + 15} {y + 40}", 1.7, 160, b=0.5, edge=0.4)
        if em:
            with place(x, y + 27, 0, k):
                em()
        P(f"M {x - 18} {y + 38} Q {x} {y + 43} {x + 18} {y + 38} Q {x + 12} {y + 53} {x} {y + 53} Q {x - 12} {y + 53} {x - 18} {y + 38} Z", 172, 1.3, 0.75, bulge=12)
    with place(0, -34, tilt):
        P([-38, -3, 0, -5.5, 38, -3, 38, 2, 0, 4.5, -38, 2], 186, 1.3, 0.8, shadow=1)
        bead(-37, 0, 4)
        bead(37, 0, 4)
    bead(0, -36, 7.5)


def key(t=175):
    """Bow at the top, bit at the lower right."""
    P(cut(oval(0, -31, 19), oval(0, -31, 9)), t, 2.2, 0.95, bulge=14, shadow=1.3)
    P(rbox(-5, -14, 5, 50, 3), t - 8, 1.5, 0.9, shade=cyl(0, 5))
    P(rbox(-8.5, -14, 8.5, -7, 3), t + 12, 1.3, 0.6)
    P([4, 24, 22, 24, 22, 32, 14, 32, 14, 37, 22, 37, 22, 46, 4, 46], t, 1.4, 0.8)


def padlock(opened=False, t=165):
    if opened:
        with place(-20, -4, -24, 1, 1, -20, -4):
            line("M -20 0 L -20 -20 C -20 -50 20 -50 20 -20 L 20 -10", 9, 178, b=2, edge=0.9, bulge=16)
    else:
        line("M -20 2 L -20 -20 C -20 -48 20 -48 20 -20 L 20 2", 9, 178, b=2, edge=0.9, bulge=16)
    P(rbox(-34, -5, 34, 47, 7), t, 2.3, 1, shadow=1.6, shade=lambda x, y: 18 * np.cos(x * 0.09 + 0.6))
    line(box_path(-28, 1, 28, 41), 1.3, 108, b=0.3, edge=0.1, shadow=0.1)
    P(oval(0, 15, 7), 42, 0.7, 0.4)
    P([-3.6, 17, 3.6, 17, 5.5, 34, -5.5, 34], 42, 0.7, 0.2)


def chain(x0, y0, x1, y1, n=5, w=3.6, t=172):
    """Straight run of n face-on links joined edge-on."""
    d = hypot(x1 - x0, y1 - y0) / n
    with place(x0, y0, degrees(atan2(y1 - y0, x1 - x0))):
        for j in range(n):
            line(oval((j + 0.5) * d, 0, d * 0.46, d * 0.33), w, t, b=1.1, edge=0.7, bulge=12, shadow=0.8)
        for j in range(1, n):
            P(caps(j * d - d * 0.2, 0, j * d + d * 0.2, 0, w * 0.55), t + 18, 0.9, 0.6)


def cuff(t=165):
    line(oval(0, 0, 17, 18), 9, t, b=2, edge=0.95, bulge=18, shadow=1.3)
    P(rbox(-6, -26, 6, -14, 2), t + 18, 1.3, 0.7)
    bead(0, -20, 2.6, 90)


def shackles(broken=False):
    """Pair of cuffs, 100 wide and 70 high."""
    if broken:
        chain(-29, -22, -8, -36, 2, 4)
        chain(29, -22, 8, -36, 2, 4)
        for x, y, r in ((-3, -46, -70), (3, -38, -110), (0, -52, -90)):
            with place(x, y, r):
                P(caps(-3, 0, 4, 0, 1.6), 215, 0.7, 0.5)
    else:
        chain(-29, -20, 0, -32, 2, 4)
        chain(0, -32, 29, -20, 2, 4)
    for s in (-1, 1):
        with place(31 * s, 10, 14 * s, 1.08):
            cuff()


def ball_chain():
    P(oval(18, 20, 28), 138, 3, 1, bulge=30, shadow=1.6, shade=lambda x, y: 60 * np.exp(-((x - 8) ** 2 + (y - 9) ** 2) / 130) - 0.5 * (y - 20))
    P(rbox(11, -14, 25, -4, 3), 165, 1.4, 0.7)
    chain(16, -14, -22, -28, 3, 4.4)
    with place(-34, -22, 0, 0.8):
        cuff()


def bars(n=4, border=True, t=172, rails=(-16, 16)):
    """Barred window, 84 wide and 92 high. Leaves gaps transparent."""
    if border:
        P(cut(box(-46, -48, 46, 48), box(-34, -36, 34, 36)), 132, 2, 1, shadow=1.4)
        line(box_path(-34, -36, 34, 36), 2, 185, b=0.6, edge=0.3)
    for j in range(n):
        x = -34 + 68 * (j + 0.5) / n
        P(box(x - 3.6, -37, x + 3.6, 37), t, 1.4, 0.9, shade=cyl(x, 3.6))
    for y in rails:
        P(box(-34, y - 3, 34, y + 3), t - 12, 1.1, 0.7)


# --- arms and regalia ------------------------------------------------------
def shield(em=None, k=0.6, t=138):
    s = "M 0 -48 Q 16 -39 41 -38 C 42 0 40 32 0 54 C -40 32 -42 0 -41 -38 Q -16 -39 0 -48 Z"
    P(s, 172, 2.1, 1, shadow=1.8, shade=lambda x, y: 26 * np.cos(x * 0.1 + 0.7))
    with place(0, 0, 0, 0.88):
        P(s, 96, 0.9, 0.4)
    with place(0, 0, 0, 0.81):
        P(s, t, 1.3, 0.4, metal=0.7, shade=lambda x, y: 32 * np.cos(x * 0.08 + 0.75))
    if em:
        with place(0, 0, 0, k):
            em()


def starm(t=205, r=48):
    P(star(0, 3, r), t, 2.2, 0.9, bulge=8, shadow=1.3)
    for i in range(5):
        with place(0, 3, 72 * i):
            mark([0, 0, 0, -r * 0.96, r * 0.255, -r * 0.355], t - 60)


def sword(t=196):
    P("M -5 20 L -5 -42 L 0 -56 L 5 -42 L 5 20 Z", t, 1.1, 0.9, shadow=1.2)
    mark([0, -54, 4.4, -42, 4.4, 20, 0, 20], t - 64)
    P(rbox(-20, 18, 20, 25, 3), 168, 1.4, 0.8)
    bead(-20, 21.5, 4.4)
    bead(20, 21.5, 4.4)
    P(box(-3.8, 25, 3.8, 43), 118, 1.2, 0.7, shade=lambda x, y: 24 * np.sin(y * 1.6))
    bead(0, 47, 6)


def sabre(t=194):
    P("M -4 22 C -4 -6 0 -34 14 -56 C 12 -30 8 -4 5 22 Z", t, 1.1, 0.9, shadow=1.2)
    mark("M 13 -52 C 10 -30 6 -4 4 22 L 1 22 C 3 -8 6 -32 13 -52 Z", t - 60)
    P(box(-4, 24, 4, 46), 116, 1.2, 0.7, shade=lambda x, y: 24 * np.sin(y * 1.6))
    line("M -13 24 Q -20 42 0 50", 3.4, 180, b=1, edge=0.6)
    P(rbox(-15, 19, 12, 26, 3), 180, 1.3, 0.7)
    bead(0, 49, 4.6)


def rifle():
    """Musket, muzzle up, -56 to 56."""
    P(box(-2.2, -56, 2.2, 10), 168, 0.9, 0.8, bulge=12)
    P("M -5 -40 L 0 -43 L 1 10 L 4 16 Q 4 28 6 33 L 8 56 L -8 56 L -10 38 Q -5 30 -5 22 Z", 124, 1.5, 0.9, bulge=12, shadow=1.2)
    line("M 3 17 Q 12 19 8 27 Q 6 30 2 29", 2.2, 172, b=0.6, edge=0.6)
    P([-5, 16, -10, 11, -8, 6, -4, 6, -1, 14, 0, 24, -4, 24], 175, 0.8, 0.5)
    for y in (-37, -20, -2):
        P(box(-6, y, 3.4, y + 4), 194, 0.9, 0.4)
    P(box(-9, 53, 9, 57), 178, 1, 0.5)


def spear(t=190):
    P(caps(0, -30, 0, 54, 2.8), 138, 1.2, 0.8)
    P("M 0 -58 Q 11 -40 4 -26 L -4 -26 Q -11 -40 0 -58 Z", t, 1.3, 0.85)
    mark("M 0 -56 Q 10 -40 4 -27 L 0 -27 Z", t - 60)
    P(box(-5, -27, 5, -21), 168, 1, 0.5)


def pitchfork():
    P(caps(0, -10, 0, 54, 3), 138, 1.2, 0.85)
    line("M -15 -54 L -14 -28 Q -12 -14 0 -14 Q 12 -14 14 -28 L 15 -54", 4.4, 182, b=1.2, edge=0.8)
    line("M 0 -54 L 0 -12", 4.4, 182, b=1.2, edge=0.8)


def pistol(t=160):
    """Revolver pointing left."""
    P("M 22 -8 Q 36 -6 38 4 C 40 20 46 32 50 42 Q 42 52 28 48 C 24 34 18 24 14 12 Z", 118, 2, 1, bulge=16, shadow=1.4)
    line("M 12 8 Q 12 26 -2 24 Q -10 20 -8 8", 3.6, 172, b=1, edge=0.7)
    line("M 4 10 Q 2 16 6 20", 3, 180, b=0.8, edge=0.5)
    P(rbox(-52, -21, -4, -9, 2), t + 12, 1.6, 0.95, shade=cylh(-15, 6), shadow=1.2)
    P(rbox(-46, -9, -8, -3, 2), t - 25, 1.1, 0.7)
    P([-49, -21, -46, -27, -42, -21], t, 0.8, 0.6)
    P("M -10 -22 L 24 -22 Q 34 -18 36 -4 L 30 12 L -10 12 Z", t, 1.8, 0.9)
    P(rbox(-8, -18, 18, 7, 4), t + 22, 1.7, 0.6, shade=cylh(-5, 12, 38))
    for y in (-11, 0):
        mark(rbox(-4, y - 2.4, 11, y + 2.4, 2), 92)
    P([26, -20, 32, -32, 40, -32, 36, -14], t + 15, 1.2, 0.8)


def cannon():
    with place(4, -10, -14):
        P("M -28 -11 L 48 -7 L 48 7 L -28 11 Q -38 8 -38 0 Q -38 -8 -28 -11 Z", 150, 2, 1, shade=cylh(0, 11, 42), shadow=1.4)
        P(rbox(43, -10, 52, 10, 2), 180, 1.4, 0.6, shade=cylh(0, 11))
        for x in (-20, 8):
            P(box(x, -11, x + 5, 11), 188, 0.9, 0.4)
        bead(-42, 0, 5)
    P([-50, 42, -42, 44, 12, 12, 2, 2], 125, 1.6, 0.9)
    wheel_spoked(-2, 20, 25)


def wheel_spoked(x, y, r, n=8, t=160):
    with place(x, y):
        for j in range(n):
            with place(0, 0, 360 * j / n):
                P(box(-1.9, -r, 1.9, 0), t, 0.8, 0.6)
        line(oval(0, 0, r), max(3.6, r * 0.18), t + 8, b=1.4, edge=0.9, bulge=12, shadow=1.1)
        bead(0, 0, r * 0.22)


def kepi(t=145):
    """Soldier's cap with peak, 92 wide and 66 high."""
    P("M -34 18 L -30 -26 Q -2 -38 28 -28 L 36 18 Q 0 6 -34 18 Z", t, 2, 1, shadow=1.4, shade=cyl(-2, 34, 34))
    P(oval(-1, -28, 30, 8), t + 32, 1.5, 0.7)
    P("M -36 4 Q 0 -10 36 4 L 38 20 Q 0 6 -36 20 Z", t - 32, 1.2, 0.6)
    P("M -36 15 Q 0 3 36 15 Q 44 34 0 36 Q -44 34 -36 15 Z", 84, 2.2, 0.9, bulge=26, shade=lambda x, y: 70 * np.exp(-(((x + 10) / 9) ** 2)))
    line("M -35 15 Q 0 3 35 15", 3.4, 200, b=1, edge=0.5)
    P(star(0, -10, 11), 212, 1.2, 0.5)


def peaked(t=145, em=True):
    """Officer's peaked cap, 100 wide and 62 high."""
    P("M -50 -12 C -46 -34 -20 -38 0 -38 C 20 -38 46 -34 50 -12 Q 44 0 32 6 L -32 6 Q -44 0 -50 -12 Z", t + 10, 2.2, 1, bulge=12, shadow=1.4, shade=lambda x, y: -0.8 * (y + 14))
    P("M -32 0 Q 0 -8 32 0 L 34 15 Q 0 8 -34 15 Z", t - 36, 1.2, 0.6)
    P("M -36 13 Q 0 2 36 13 Q 40 28 0 30 Q -40 28 -36 13 Z", 80, 2.2, 0.9, bulge=26, shade=lambda x, y: 70 * np.exp(-(((x + 10) / 9) ** 2)))
    line("M -34 12 Q 0 2 34 12", 3.4, 200, b=1, edge=0.5)
    if em:
        P(star(0, -14, 12), 212, 1.3, 0.55)


def helmet(t=150):
    """Steel helmet from the side, 92 wide and 56 high."""
    P("M -36 14 C -38 -34 34 -40 38 12 Q 40 18 48 24 Q 0 14 -46 24 Q -38 20 -36 14 Z", t, 2.4, 1, bulge=20, shadow=1.5, shade=lambda x, y: 40 * np.exp(-(((x + 12) / 13) ** 2)) - 0.5 * y)
    line("M -46 23 Q 0 13 48 23", 3.6, 190, b=1, edge=0.5)
    bead(-22, 6, 2.6)
    bead(26, 5, 2.6)


def epaulette(t=160):
    """Shoulder board with fringe, 60 wide and 100 high."""
    for j in range(11):
        a = -62 + j * 12.4
        with place(0, 16, -a):
            P(caps(0, 18, 0, 37, 3.1, 3.4), 172 - (j % 2) * 34, 1.1, 0.6, bulge=8)
    P("M -15 -44 Q 0 -54 15 -44 L 17 8 L -17 8 Z", t, 1.8, 0.95, shadow=1.2)
    line("M -10 -40 L -11 4 M 10 -40 L 11 4", 2, 200, b=0.6, edge=0.3)
    bead(0, -40, 4.6)
    P(cut(oval(0, 17, 27, 21), oval(0, 17, 15, 11)), 186, 2, 0.8, bulge=16)
    P(oval(0, 17, 16, 12), t - 20, 1.2, 0.5)


def medal(em=starm, k=0.32):
    P([-20, -50, 20, -50, 20, -14, 0, 0, -20, -14], 140, 1.4, 0.9, shade=lambda x, y: 0 * x + 30 * (np.abs(x) < 6))
    line("M -7 -50 L -7 -9 M 7 -50 L 7 -9", 1.6, 90, b=0.3, edge=0.1, shadow=0.1)
    line(oval(0, 0, 5), 2.6, 190, b=0.7, edge=0.5)
    P(oval(0, 25, 25), 168, 2.2, 0.95, bulge=14, shadow=1.4)
    P(oval(0, 25, 19), 118, 0.9, 0.4)
    if em:
        with place(0, 25, 0, k):
            em()


def crown(t=165):
    """Arched royal crown, 92 wide and 90 high."""
    P("M -34 24 C -58 -16 -34 -34 0 -22 C 34 -34 58 -16 34 24 Z", t - 45, 1.6, 1, shadow=1.5)
    for d in ("M -34 24 C -58 -16 -34 -36 0 -22", "M 34 24 C 58 -16 34 -36 0 -22", "M 0 24 L 0 -22"):
        line(d, 7.5, t + 10, b=1.8, edge=0.8, bulge=14)
    for x, y in ((-40, 0), (-39, -14), (-26, -25), (40, 0), (39, -14), (26, -25), (0, -4), (0, 10)):
        bead(x, y, 3.2, 205)
    P("M -36 20 Q 0 30 36 20 L 34 41 Q 0 52 -34 41 Z", t + 8, 1.8, 0.8, shade=cyl(0, 36, 26))
    for x, y in ((-24, 33), (-8, 37), (8, 37), (24, 33)):
        with place(x, y):
            P([0, -5, 5, 0, 0, 5, -5, 0], 208, 1, 0.4)
    bead(0, -26, 6.4)
    P([-2.4, -49, 2.4, -49, 2.4, -44, 7, -44, 7, -39, 2.4, -39, 2.4, -31, -2.4, -31, -2.4, -39, -7, -39, -7, -44, -2.4, -44], 200, 1, 0.7)


def coronet(t=172):
    """Open pointed crown, 96 wide and 66 high."""
    P([-38, 30, -46, -16, -24, 6, 0, -30, 24, 6, 46, -16, 38, 30], t, 2, 1, shadow=1.5, shade=cyl(0, 40, 26))
    for x, y in ((-46, -18), (0, -33), (46, -18)):
        bead(x, y, 5.8, 200)
    P("M -39 20 Q 0 28 39 20 L 38 32 Q 0 41 -38 32 Z", t - 34, 1.3, 0.6)
    for x, y in ((-22, 28), (0, 31), (22, 28)):
        bead(x, y, 3.2, 205)


def mitre(t=170):
    P("M -26 40 C -40 4 -24 -28 0 -50 C 24 -28 40 4 26 40 Q 0 48 -26 40 Z", t, 2, 1, bulge=12, shadow=1.4)
    line("M 0 -40 L 0 26", 6, t - 55, b=1, edge=0.3)
    P("M -29 24 Q 0 32 29 24 L 27 40 Q 0 48 -27 40 Z", t - 40, 1.2, 0.6)
    P([-3.5, -18, 3.5, -18, 3.5, -9, 12, -9, 12, -2, 3.5, -2, 3.5, 14, -3.5, 14, -3.5, -2, -12, -2, -12, -9, -3.5, -9], 212, 1.2, 0.5)


def tophat(t=120):
    """Top hat, 84 wide and 62 high."""
    P("M -25 22 Q -21 -6 -27 -34 L 27 -34 Q 21 -6 25 22 Z", t, 2, 1, shade=cyl(0, 25, 44), shadow=1.3)
    P(oval(0, -34, 27, 5.5), t + 48, 1.2, 0.6)
    P("M -25 8 Q 0 15 25 8 L 25 20 Q 0 28 -25 20 Z", 185, 1.1, 0.5)
    P("M -42 18 Q 0 34 42 18 Q 40 32 0 33 Q -40 32 -42 18 Z", t + 26, 1.7, 0.9, bulge=12)


def flag(t=165, em=None, pole=True):
    """Pole on the left, cloth to the right."""
    if pole:
        P(box(-42, -46, -37, 52), 150, 1.2, 0.9, shade=cyl(-39.5, 3))
        bead(-39.5, -48, 4.6)
    P("M -37 -42 C -14 -56 8 -30 48 -44 L 48 6 C 10 20 -12 -6 -37 8 Z", t, 1.6, 0.95, shadow=1.5, metal=0.5,
      shade=lambda x, y: 34 * np.cos(x * 0.115 + 0.4))
    if em:
        with place(4, -18, 0, 0.32):
            em()


# --- tools and work --------------------------------------------------------
def hammer(t=170):
    P(caps(0, -28, 0, 50, 3.8, 5), 132, 1.6, 0.9, shade=cyl(0, 5))
    P("M -26 -48 L 12 -48 Q 26 -46 32 -30 Q 20 -36 12 -28 L -26 -28 Z", t, 2, 1, shadow=1.4)
    P(rbox(-31, -51, -20, -25, 3), t + 20, 1.6, 0.7)


def sledge(t=165):
    P(caps(0, -24, 0, 52, 3.8, 4.8), 132, 1.6, 0.9, shade=cyl(0, 5))
    P(rbox(-28, -50, 28, -22, 3), t, 2.2, 1, shadow=1.4, shade=cylh(-36, 16, 24))
    P(box(-7, -50, 7, -22), t - 40, 1, 0.4)


def pickaxe(t=182):
    P(caps(0, -36, 0, 52, 3.6, 4.8), 132, 1.6, 0.9, shade=cyl(0, 5))
    P("M -50 -16 Q -30 -44 0 -46 Q 30 -44 50 -16 Q 26 -32 0 -33 Q -26 -32 -50 -16 Z", t, 1.6, 1, shadow=1.4)
    P(rbox(-7, -49, 7, -29, 2), t - 24, 1.3, 0.7)


def shovel(t=178):
    P(caps(0, -40, 0, 14, 3.4), 132, 1.5, 0.9, shade=cyl(0, 4))
    P(rbox(-13, -52, 13, -44, 4), 160, 1.4, 0.8)
    P("M -17 8 L 17 8 L 17 30 Q 14 46 0 54 Q -14 46 -17 30 Z", t, 1.8, 0.95, shadow=1.2, shade=cyl(0, 17, 30))


def sickle(t=188):
    P("M -3 26 C -26 12 -34 -34 6 -52 C 26 -56 42 -40 44 -20 C 34 -38 18 -42 6 -34 C -12 -22 -4 8 6 20 Z", t, 1.5, 0.95, shadow=1.4)
    P(caps(3, 26, 12, 50, 5.4, 6.4), 128, 1.7, 0.9, bulge=10)


def axe(t=182):
    P(caps(0, -46, 0, 52, 3.8, 4.8), 132, 1.6, 0.9, shade=cyl(0, 5))
    P("M -4 -42 Q 18 -40 34 -54 Q 46 -28 34 -2 Q 18 -18 -4 -20 Z", t, 1.8, 1, shadow=1.4)
    P("M 34 -54 Q 46 -28 34 -2 Q 38 -28 34 -54 Z", 220, 0.7, 0.2)
    P(rbox(-9, -43, 6, -19, 2), t - 28, 1.3, 0.6)


def wrench(t=175):
    P(caps(0, -20, 0, 26, 6.4), t - 15, 1.6, 0.9, bulge=8)
    P(cut(oval(0, -32, 18), box(-7, -54, 7, -31)), t, 2, 0.95, bulge=10)
    P(cut(oval(0, 34, 14), oval(0, 34, 6.5)), t, 2, 0.95, bulge=10)


def anvil(t=150):
    """Anvil with its horn to the left, 100 wide and 66 high."""
    P("M -50 -22 Q -34 -8 -14 -6 L 46 -6 L 46 -26 L -14 -26 L -14 -22 Z", t + 14, 2, 1, shadow=1.4)
    P([-14, -26, 46, -26, 46, -19, -14, -19], 206, 0.9, 0.4)
    P("M -10 -6 L 34 -6 Q 22 10 28 22 L -8 22 Q 2 8 -10 -6 Z", t - 24, 1.7, 0.9)
    P([-20, 20, 40, 20, 46, 36, -26, 36], t, 1.8, 0.95)


def plough():
    P("M -52 -28 Q -30 -26 -18 -2 L 6 20 L 48 6 L 48 13 L 8 31 L -6 26 L -28 4 Q -38 -16 -52 -20 Z", 135, 1.6, 0.95, shadow=1.3)
    P("M -20 24 Q -6 -2 26 6 Q 14 22 24 42 Q -2 48 -20 24 Z", 182, 1.8, 0.95, bulge=14, shade=lambda x, y: 26 * np.cos(x * 0.16))
    wheel_spoked(42, 26, 13, 6)
    P(caps(-52, -26, -42, -10, 3.4), 170, 1.2, 0.8)


def anchor(t=172):
    line(oval(0, -40, 9), 5, t + 8, b=1.4, edge=0.8, bulge=12)
    P(rbox(-24, -28, 24, -20, 4), t, 1.6, 0.9, shade=cylh(-24, 4))
    P(box(-4.6, -32, 4.6, 42), t, 1.6, 0.9, shade=cyl(0, 5), shadow=1.2)
    line("M -38 10 Q -34 42 0 44 Q 34 42 38 10", 9, t, b=2, edge=0.95, bulge=14, shadow=1.3)
    for s in (-1, 1):
        P([38 * s, -4, 50 * s, 18, 26 * s, 18], t + 18, 1.5, 0.9)


def helm(t=165, hub=None):
    """Ship's wheel."""
    for j in range(8):
        with place(0, 0, 45 * j):
            P(caps(0, -10, 0, -47, 2.8, 4.2), t - 12, 1.2, 0.8, bulge=8)
    line(oval(0, 0, 30), 9, t, b=2, edge=0.95, bulge=14, shadow=1.3)
    line(oval(0, 0, 30), 1.6, 100, b=0.3, edge=0.1, shadow=0.1)
    P(oval(0, 0, 14), t + 10, 2, 0.8, bulge=14)
    if hub:
        with place(0, 0, 0, 0.26):
            hub()


def barrel(t=138):
    """Upright cask, 66 wide and 88 high."""
    P("M -26 -40 Q -42 0 -26 40 Q 0 50 26 40 Q 42 0 26 -40 Z", t, 2, 1, shade=cyl(0, 34, 40), shadow=1.5)
    for x in (-19, -7, 7, 19):
        line(f"M {x} -36 Q {x * 1.5} 0 {x} 42", 1.2, 80, b=0.2, edge=0.1, shadow=0.1)
    for y, w in ((-22, 34), (22, 34)):
        P(f"M {-w} {y - 4} Q 0 {y + 6} {w} {y - 4} L {w} {y + 4} Q 0 {y + 14} {-w} {y + 4} Z", 188, 1.2, 0.6, shade=cyl(0, 34, 28))
    P(oval(0, -40, 26, 7.5), t + 42, 1.3, 0.7)
    P(oval(0, -40, 21, 5), t - 34, 0.8, 0.3)


def crate(em=None, k=0.4, t=150):
    """Wooden case, 84 square."""
    P(box(-42, -42, 42, 42), t - 34, 1.6, 1, shadow=1.5)
    for y in (-28, -9.5, 9.5, 28):
        P(box(-38, y - 8, 38, y + 8), t, 0.9, 0.4, shade=lambda x, y: 7 * np.sin(y * 1.7 + np.sin(x * 0.1)))
    for q in (box(-42, -42, -31, 42), box(31, -42, 42, 42), box(-42, -42, 42, -32), box(-42, 32, 42, 42)):
        P(q, t + 26, 1.4, 0.55)
    if em:
        with place(0, 0, 0, k):
            em()
    else:
        P([-31, 24, 24, -32, 31, -32, 31, -24, -24, 32, -31, 32], t + 18, 1.2, 0.5)


def sack(em=None):
    P("M -22 -38 C -44 -14 -42 40 -30 46 Q 0 52 30 46 C 42 40 44 -14 22 -38 Z", 158, 2.4, 1, bulge=18, shadow=1.4, shade=lambda x, y: 10 * np.sin(x * 0.8) * np.sin(y * 0.8))
    P("M -22 -36 Q -34 -50 -18 -48 Q 0 -42 18 -48 Q 34 -50 22 -36 Q 0 -28 -22 -36 Z", 178, 1.6, 0.8)
    if em:
        with place(0, 8, 0, 0.42):
            em()


def minecart(t=140, load=True):
    if load:
        for x, y, r in ((-24, -14, 13), (0, -20, 15), (22, -14, 13), (-10, -8, 12), (12, -8, 12)):
            P(star(x, y, r, 7, 0.86, x * 3), 172, 2, 0.8, bulge=14)
    P([-46, -8, 46, -8, 34, 28, -34, 28], t, 2, 1, shadow=1.4)
    P(rbox(-49, -13, 49, -4, 3), 180, 1.4, 0.7)
    for x in (-20, 0, 20):
        P([x - 2, -4, x + 2, -4, x * 0.86 + 2, 28, x * 0.86 - 2, 28], 172, 0.8, 0.4)
    for x in (-21, 21):
        wheel_spoked(x, 34, 11, 6)
    P(box(-52, 45, 52, 49), 160, 1, 0.7)


def derrick(t=160):
    """Lattice tower over a well, -50 to 48."""
    line("M -28 46 L -7 -42 M 28 46 L 7 -42", 5.4, t, b=1.4, edge=0.9)
    pts = [(28, 46), (21.5, 20), (16, -4), (11, -24), (7, -42)]
    for (a, y), (b, z) in zip(pts, pts[1:]):
        line(f"M {-a} {y} L {b} {z} M {a} {y} L {-b} {z}", 2.6, t - 15, b=0.7, edge=0.5)
        line(f"M {-b} {z} L {b} {z}", 3, t + 10, b=0.8, edge=0.5)
    P(rbox(-12, -50, 12, -41, 2), t + 20, 1.4, 0.8)
    P(rbox(-38, 42, 38, 50, 2), t - 20, 1.4, 0.8)


def spool(t=150):
    P(rbox(-30, -46, 30, -34, 4), 175, 1.7, 0.95, shade=cyl(0, 30, 26))
    P(rbox(-30, 34, 30, 46, 4), 165, 1.7, 0.95, shade=cyl(0, 30, 26))
    P("M -21 -34 Q -28 0 -21 34 L 21 34 Q 28 0 21 -34 Z", t, 1.4, 0.8, shade=lambda x, y: 34 * np.cos(x / 24 * 1.9 + 0.75) + 20 * np.sin(y * 1.35 + x * 0.05))


def cart_wagon():
    """Covered settler wagon facing left."""
    P("M -40 6 C -52 -24 -48 -40 -34 -42 Q 6 -52 40 -42 C 52 -38 50 -20 42 6 Z", 182, 2, 1, shadow=1.4,
      shade=lambda x, y: 28 * np.cos(x * 0.21))
    P("M -40 6 C -50 -20 -48 -38 -36 -41 C -26 -36 -24 -14 -28 6 Z", 92, 1.2, 0.5)
    P([-46, 4, 46, 4, 40, 22, -40, 22], 135, 1.6, 0.9)
    line("M -40 20 L -54 26", 3.6, 150, b=1, edge=0.6)
    wheel_spoked(-24, 30, 16)
    wheel_spoked(24, 28, 19)


# --- plants, food, nature --------------------------------------------------
def leaf(t=172):
    """Broad leaf, stem at the bottom."""
    P("M 0 40 C -36 24 -34 -20 0 -50 C 34 -20 36 24 0 40 Z", t, 1.8, 0.95, bulge=12, shadow=1.2, shade=lambda x, y: -14 * (x > 0))
    line("M 0 -40 L 0 52", 2.8, 118, b=0.6, edge=0.3)
    for y in (-14, 4, 22):
        w = 17 if y < 20 else 12
        line(f"M 0 {y + 8} L {w} {y - 6} M 0 {y + 8} L {-w} {y - 6}", 1.7, 112, b=0.3, edge=0.1, shadow=0.1)


def wheat(t=186):
    """One ear of grain."""
    line("M 0 -30 Q 2 10 0 54", 3.2, 160, b=0.9, edge=0.7)
    for j in range(5):
        y = 6 - j * 11
        for s in (-1, 1):
            with place(0, y, 34 * s, 0.95):
                P("M 0 2 Q -8 -8 0 -22 Q 8 -8 0 2 Z", t, 1.1, 0.6, bulge=16)
                line("M 0 -20 L 0 -32", 1.1, t, b=0.3, edge=0.35, shadow=0.2)
    with place(0, -42):
        P("M 0 2 Q -7 -6 0 -18 Q 7 -6 0 2 Z", t + 8, 1.1, 0.6, bulge=16)
    for s in (-1, 1):
        P(f"M 0 40 Q {14 * s} 34 {22 * s} 14 Q {4 * s} 20 0 34 Z", 150, 1, 0.6)


def sheaf():
    for a in (-34, 34, -20, 20, -7, 7):
        with place(0, 44, a, 0.92, 0.92, 0, 48):
            wheat(172 + abs(a) * 0.5)
    for a in range(-24, 25, 8):
        with place(0, 26, -a):
            P(caps(0, 0, 0, 24, 2.4), 158, 0.8, 0.5)
    P("M -15 14 Q 0 22 15 14 L 15 26 Q 0 34 -15 26 Z", 198, 1.4, 0.7, shade=cyl(0, 15))


def pine(t=140):
    P(box(-5, 30, 5, 50), 112, 1.3, 0.9)
    for y, w in ((34, 32), (12, 26), (-10, 19)):
        P(f"M 0 {y - 40} Q {w * 0.35} {y - 14} {w} {y} Q {w * 0.5} {y + 1} {w * 0.35} {y + 4} Q 0 {y - 2} {-w * 0.35} {y + 4} Q {-w * 0.5} {y + 1} {-w} {y} Q {-w * 0.35} {y - 14} 0 {y - 40} Z", t + 20, 1.9, 0.9, bulge=16, shadow=1.3)


def oak(t=152):
    P("M -7 48 Q -4 24 -6 8 L 6 8 Q 4 24 8 48 Q 14 52 20 52 L -20 52 Q -14 52 -7 48 Z", 118, 1.5, 0.9)
    line("M 0 20 L -20 0 M 0 14 L 18 -4", 5, 118, b=1.2, edge=0.6)
    for x, y, r in ((-28, -8, 17), (28, -8, 17), (-16, -26, 18), (17, -27, 18), (0, -34, 17), (0, -10, 20)):
        P(oval(x, y, r), t, 2.6, 0.7, bulge=26, shadow=1)


def palmtree(t=165):
    P("M -6 52 Q -10 10 6 -22 L 12 -20 Q 0 12 6 52 Z", 132, 1.4, 0.9, shade=lambda x, y: 22 * np.sin(y * 0.8))
    for a, s in ((-105, 0.86), (-62, 1), (-20, 0.95), (28, 0.95), (70, 1), (112, 0.86)):
        with place(9, -22, a, s):
            P("M 0 2 Q -14 -20 -2 -42 Q 12 -22 0 2 Z", t, 1.2, 0.8, bulge=10, shade=lambda x, y: 16 * np.sin(y * 0.9 + abs(x) * 0.5))
            line("M 0 0 Q -1 -20 -2 -38", 1.3, 105, b=0.3, edge=0.1, shadow=0.1)
    bead(5, -18, 4)
    bead(13, -17, 4)


def sprout(t=182):
    line("M 0 50 Q -2 20 0 -4", 5, 160, b=1.4, edge=0.8)
    P("M 0 4 C -8 -24 -30 -34 -48 -30 C -46 -6 -24 8 0 4 Z", t, 1.8, 0.95, bulge=14, shadow=1.1)
    P("M 0 -4 C 4 -34 26 -48 46 -46 C 48 -20 26 0 0 -4 Z", t + 6, 1.8, 0.95, bulge=14, shadow=1.1)
    line("M 0 3 Q -20 -10 -36 -22 M 0 -4 Q 18 -22 36 -36", 1.8, 115, b=0.4, edge=0.1, shadow=0.1)


def flame(t=175):
    P("M 0 40 C -36 34 -30 2 -12 -16 C -10 -4 -4 -4 -4 -10 C -8 -28 2 -42 14 -50 C 10 -30 34 -18 30 12 C 28 32 16 40 0 40 Z", t, 2, 0.9, bulge=18, shadow=1)
    P("M 2 38 C -18 34 -14 14 -2 2 C 2 10 8 6 8 -4 C 22 10 22 34 2 38 Z", 216, 1.4, 0.3, bulge=10, shadow=0.3)


def drop(t=178):
    P("M 0 -48 C 10 -20 32 -2 32 18 C 32 38 16 48 0 48 C -16 48 -32 38 -32 18 C -32 -2 -10 -20 0 -48 Z", t, 2.6, 0.95, bulge=24, shadow=1.3)
    line("M -20 20 Q -18 34 -4 38", 4, 226, b=0.8, edge=0, shadow=0)


def puffs(t=140):
    """Smoke rising from the origin, up and to the right."""
    for x, y, r in ((34, -31, 11), (22, -26, 12), (10, -17, 9), (2, -8, 6)):
        P(oval(x, y, r), t, 2.2, 0.6, bulge=24, shadow=0.7)


def waves(n=2, w=50, t=170):
    """Water lines starting at y=0 and running down."""
    for j in range(n):
        y = j * 10
        d = f"M {-w} {y}"
        step = w / 3
        for k in range(6):
            d += f" Q {-w + step * (k + 0.5)} {y + (-8 if k % 2 else 8)} {-w + step * (k + 1)} {y}"
        line(d, 5, t - j * 18, b=1.4, edge=0.8, bulge=8)


def sun(t=190, rays=12):
    for j in range(rays):
        with place(0, 0, 360 * j / rays):
            P([-4.4, -28, 0, -50 if j % 2 == 0 else -43, 4.4, -28], t, 1.1, 0.7)
    P(oval(0, 0, 23), t + 8, 2.2, 0.9, bulge=18)


def moon(t=185):
    P(cut(oval(0, 0, 36), oval(17, -9, 31)), t, 2.2, 0.95, bulge=14, shadow=1.2)


def bread(t=165):
    P("M -46 18 C -52 -20 -20 -30 0 -30 C 20 -30 52 -20 46 18 Q 0 28 -46 18 Z", t, 2.4, 1, bulge=22, shadow=1.4)
    for x in (-24, 0, 24):
        line(f"M {x - 7} 4 Q {x} -12 {x + 9} -20", 4.4, 112, b=0.9, edge=0.2, shadow=0.2)


def bowl(steam=True, t=155):
    P("M -46 0 C -44 30 -22 40 0 40 C 22 40 44 30 46 0 Z", t, 2.2, 1, shadow=1.4, shade=cyl(0, 46, 36))
    P(rbox(-18, 37, 18, 46, 3), t + 5, 1.4, 0.7)
    P(oval(0, 0, 46, 10), 190, 1.5, 0.8)
    P(oval(0, 1, 39, 6.6), 100, 0.9, 0.4)
    if steam:
        for x in (-18, 0, 18):
            line(f"M {x} -12 Q {x - 9} -20 {x} -28 Q {x + 9} -36 {x} -46", 3.8, 170, b=1, edge=0.6)


# --- buildings -------------------------------------------------------------
def windows(x0, y0, nx, ny, dx, dy, w=5, h=7, t=62):
    for r in range(ny):
        for c in range(nx):
            P(box(x0 + c * dx, y0 + r * dy, x0 + c * dx + w, y0 + r * dy + h), t, 0.6, 0.25)


def temple(em=None, t=165):
    """Columned public building or bank, 100 wide and 84 high."""
    P(box(-38, -12, 38, 28), 72, 0.8, 0.6)
    for x in (-33, -11, 11, 33):
        P(box(x - 5.4, -10, x + 5.4, 28), t + 12, 1.3, 0.7, shade=cyl(x, 5.4, 36))
        P(box(x - 7.4, -12, x + 7.4, -7), t + 20, 0.9, 0.4)
        P(box(x - 7.4, 24, x + 7.4, 29), t + 14, 0.9, 0.4)
    P(box(-44, -20, 44, -11), t + 6, 1.2, 0.8)
    P([-48, -19, 0, -46, 48, -19], t + 4, 1.8, 0.95, shadow=1.3)
    P([-30, -22, 0, -39, 30, -22], t - 50, 0.9, 0.35)
    if em:
        with place(0, -27.5, 0, 0.13):
            em()
    else:
        bead(0, -27, 4)
    for j, w in enumerate((42, 46, 50)):
        P(box(-w, 28 + j * 5, w, 33.5 + j * 5), t + 10 - j * 10, 0.9, 0.6)


def house(t=160, door=True):
    """Gabled cottage, 92 wide and 84 high."""
    P(box(18, -40, 30, -14), t - 22, 1.3, 0.8)
    P(box(-34, -10, 34, 42), t, 1.7, 0.95, shadow=1.4)
    P([-48, -4, 0, -44, 48, -4, 42, 3, 0, -32, -42, 3], t + 28, 1.7, 0.95, shadow=1.4)
    if door:
        P(box(-8, 14, 9, 42), 80, 1.1, 0.5)
        bead(5, 28, 1.6)
        for x in (-26, 16):
            P(box(x, 8, x + 11, 21), 70, 0.8, 0.45)
            line(f"M {x + 5.5} 8 L {x + 5.5} 21 M {x} 14.5 L {x + 11} 14.5", 1.4, 195, b=0.3, edge=0.1, shadow=0.1)


def hut(t=150):
    P("M -32 4 L 32 4 L 30 42 L -30 42 Z", t, 1.6, 0.9, shade=lambda x, y: 34 * np.cos(x / 32 * 1.9 + 0.75) + 12 * np.sin(x * 1.3))
    P("M -10 42 L -9 18 Q 0 8 9 18 L 10 42 Z", 60, 1, 0.45)
    P("M -48 12 Q -14 -18 0 -46 Q 14 -18 48 12 Q 0 22 -48 12 Z", t + 28, 1.8, 0.95, shadow=1.4, shade=lambda x, y: 18 * np.sin(np.arctan2(x, y + 60) * 38))
    P(rbox(-6, -50, 6, -40, 3), t, 1.2, 0.6)


def factory(chimneys=2, smoke=True, t=152):
    """Saw-tooth works with stacks, 100 wide and 90 high."""
    for j in range(chimneys):
        x = -38 + j * 18
        if smoke:
            with place(x + 1, -27 + j * 7, 0, 0.62):
                puffs()
        P([x - 5, -26 + j * 7, x + 5, -26 + j * 7, x + 6.5, 40, x - 6.5, 40], t + 10, 1.4, 0.9, shade=cyl(x, 6, 34))
        P(rbox(x - 6.6, -29 + j * 7, x + 6.6, -23 + j * 7, 2), t + 30, 1, 0.6)
    P([-50, 42, -50, 6, -14, 6, -14, -10, 7, 6, 7, -10, 28, 6, 28, -10, 50, 6, 50, 42], t, 1.8, 0.95, shadow=1.4)
    windows(-44, 15, 7, 1, 13.4, 1, 8, 9)
    P(box(-6, 28, 8, 42), 74, 0.9, 0.4)
    P(box(-52, 41, 52, 46), t + 22, 1, 0.7)


def flats(cols=3, floors=5, t=158, w=30):
    """Apartment block, 60 wide and 96 high."""
    P(box(-w, -44, w, 48), t, 1.8, 0.95, shadow=1.4)
    P(box(-w - 3, -49, w + 3, -42), t + 25, 1.2, 0.7)
    dx = 2 * w / cols
    dy = 74 / floors
    windows(-w + dx / 2 - 4.5, -36, cols, floors, dx, dy, 9, dy * 0.58)
    P(box(-6, 37, 6, 48), 66, 0.8, 0.4)


def skyscraper(t=160):
    """Stepped tower, 50 wide and 104 high."""
    P(box(-2, -56, 2, -40), t, 0.9, 0.7)
    for w, y in ((9, -44), (16, -32), (24, -12)):
        P(box(-w, y, w, 48), t, 1.6, 0.9, shade=cyl(0, w * 1.2, 24))
    for x in (-16, -8, 0, 8, 16):
        P(box(x - 1.8, (-6 if abs(x) > 12 else -26 if x else -38), x + 1.8, 44), 78, 0.6, 0.25)


def school(t=160):
    """Schoolhouse with a bell turret, 100 wide and 92 high."""
    P(box(-9, -34, 9, -10), t, 1.3, 0.85)
    P("M -5 -14 L -5 -24 Q 0 -31 5 -24 L 5 -14 Z", 55, 0.7, 0.35)
    P([-13, -33, 0, -48, 13, -33], t + 28, 1.4, 0.85)
    P(box(-48, 2, 48, 42), t, 1.7, 0.95, shadow=1.4)
    P([-54, 4, -44, -14, 44, -14, 54, 4], t - 28, 1.6, 0.9)
    P([-22, 4, 0, -18, 22, 4, 22, 42, -22, 42], t + 14, 1.7, 0.85)
    P(oval(0, 1, 6.5), 200, 1, 0.45)
    line("M 0 -3 L 0 1 L 3 3", 1.3, 60, b=0.2, edge=0, shadow=0)
    P("M -8 42 L -8 22 Q 0 12 8 22 L 8 42 Z", 68, 0.9, 0.45)
    for x in (-43, -33, 25, 35):
        P(box(x, 12, x + 7, 30), 66, 0.7, 0.35)
    P(box(-52, 41, 52, 46), t + 20, 1, 0.7)


def church(t=160):
    P([-2, 48, -2, 6, 22, -16, 46, 6, 46, 48], t, 1.7, 0.95, shadow=1.4)
    P(box(-32, -8, 0, 48), t + 10, 1.7, 0.95, shadow=1.3)
    P([-36, -6, -16, -40, 4, -6], t + 30, 1.6, 0.9)
    P([-17.8, -56, -14.2, -56, -14.2, -51, -9, -51, -9, -47, -14.2, -47, -14.2, -36, -17.8, -36, -17.8, -47, -23, -47, -23, -51, -17.8, -51], 200, 0.8, 0.7)
    P("M -22 48 L -22 30 Q -16 20 -10 30 L -10 48 Z", 66, 0.9, 0.45)
    P(oval(-16, 6, 5), 72, 0.7, 0.4)
    for x in (12, 28):
        P(f"M {x} 38 L {x} 20 Q {x + 4.5} 12 {x + 9} 20 L {x + 9} 38 Z", 70, 0.8, 0.4)


def tower(t=155):
    """Crenellated keep, 60 wide and 92 high."""
    P([-24, -22, 24, -22, 28, 46, -28, 46], t, 1.8, 0.95, shadow=1.4, shade=cyl(0, 28, 26))
    P([-31, -44, -19, -44, -19, -35, -7, -35, -7, -44, 7, -44, 7, -35, 19, -35, 19, -44, 31, -44, 31, -20, -31, -20], t + 20, 1.6, 0.9)
    P("M -9 46 L -9 22 Q 0 8 9 22 L 9 46 Z", 64, 1, 0.45)
    P(box(-2.6, -10, 2.6, 6), 56, 0.6, 0.35)
    for x, y in ((-19, 2), (13, -4), (-20, 26), (16, 20), (14, 34)):
        mark(box(x - 5, y, x + 5, y + 2), 100)


def wall(nx=5, ny=4, t=150):
    """Brick wall, 100 wide and 56 high."""
    h = 56 / ny
    w = 100 / nx
    P(box(-50, -28, 50, 28), 72, 1, 0.95, shadow=1.4)
    for r in range(ny):
        off = -w / 2 if r % 2 else 0
        for c in range(nx + 1):
            x0 = max(-49, -50 + off + c * w + 1)
            x1 = min(49, -50 + off + (c + 1) * w - 1)
            if x1 - x0 > 3:
                P(box(x0, -28 + r * h + 1, x1, -28 + (r + 1) * h - 1), t + (c * 7 + r * 13) % 24, 1.2, 0.2)


def crane(t=160, hook=True):
    """Tower crane with its jib to the right."""
    line("M -28 50 L -28 -44 M -16 50 L -16 -44", 3.6, t, b=1, edge=0.8)
    for y in range(-40, 50, 14):
        line(f"M -28 {y} L -16 {y + 12} M -16 {y} L -28 {y + 12}", 2, t - 15, b=0.5, edge=0.4)
    P([-46, -34, 50, -34, 50, -28, -46, -28], t + 15, 1.2, 0.9, shadow=1.1)
    line("M -22 -52 L 44 -33 M -22 -52 L -44 -33", 2.4, t, b=0.6, edge=0.6)
    P(box(-28, -52, -16, -26), t + 10, 1.4, 0.8)
    P(box(-50, -36, -36, -18), t - 25, 1.4, 0.85)
    P(rbox(-38, 45, -6, 52, 2), t - 10, 1.3, 0.8)
    if hook:
        line("M 34 -28 L 34 -6", 2, t, b=0.5, edge=0.5)


def lighthouse(t=165):
    for s in (-1, 1):
        P([6 * s, -36, 50 * s, -50, 50 * s, -26, 6 * s, -31], 205, 1, 0.5, metal=0.5)
    P([-10, -22, 10, -22, 16, 44, -16, 44], t, 1.7, 0.95, shade=cyl(0, 15, 36), shadow=1.3)
    for y0, y1, a, b in ((-8, 8, 11.6, 13), (24, 38, 14.4, 15.6)):
        P([-a, y0, a, y0, b, y1, -b, y1], 98, 0.9, 0.35, shade=cyl(0, 15, 30))
    P(box(-15, -26, 15, -20), t + 25, 1.1, 0.7)
    P(box(-8, -42, 8, -26), 215, 1.1, 0.7)
    line("M -3 -42 L -3 -26 M 3 -42 L 3 -26", 1.4, 90, b=0.3, edge=0.1)
    P("M -12 -41 Q 0 -58 12 -41 Z", t + 5, 1.4, 0.8)


# --- ships and travel ------------------------------------------------------
def sailship(t=180):
    P("M -46 18 Q -40 24 44 14 L 52 6 Q 48 36 32 42 L -28 42 Q -42 36 -46 18 Z", 128, 1.9, 1, shadow=1.4, shade=lambda x, y: 12 * np.sin(y * 0.9))
    line("M -44 20 Q -10 27 48 12", 3, 195, b=0.8, edge=0.4)
    line("M 44 10 L 54 -10", 2.4, 150, b=0.7, edge=0.5)
    for x, h, w in ((-26, 40, 15), (2, 54, 19), (29, 42, 14)):
        P(box(x - 1.6, -h, x + 1.6, 20), 135, 0.8, 0.6)
        for k in range(2):
            y0 = -h + 5 + k * (h * 0.55)
            y1 = y0 + h * 0.5
            q = w * (0.76 + 0.24 * k)
            P(f"M {x - q} {y0} Q {x} {y0 + 3} {x + q} {y0} Q {x + q + 7} {(y0 + y1) / 2} {x + q} {y1} Q {x} {y1 - 6} {x - q} {y1} Q {x - q + 7} {(y0 + y1) / 2} {x - q} {y0} Z", t, 1.4, 0.8, bulge=8, shade=cyl(x, w, 26))


def steamer(t=150, smoke=True):
    P(box(-30, 0, 26, 12), t + 25, 1.3, 0.8)
    windows(-25, 3, 6, 1, 8.4, 1, 4, 4)
    P(box(-22, -10, 14, 1), t + 15, 1.2, 0.8)
    for x in (-13, 4):
        if smoke:
            with place(x, -34, 0, 0.58):
                puffs()
        P([x - 5, -34, x + 5, -34, x + 5, -9, x - 5, -9], t + 10, 1.3, 0.85, shade=cyl(x, 5, 32))
        P(box(x - 5.4, -30, x + 5.4, -25), 200, 0.8, 0.35)
    line("M 36 14 L 36 -30 M -40 14 L -40 -22", 2.4, 150, b=0.6, edge=0.6)
    P("M -52 12 L 52 8 Q 46 26 42 38 L -40 38 Q -50 30 -52 12 Z", t - 18, 1.9, 1, shadow=1.4)
    line("M -51 14 L 51 10", 3, 200, b=0.8, edge=0.4)


def battleship(t=152):
    """Big-gun warship in profile, bow to the right."""
    for x, y, s in ((24, 4, 1), (-28, 4, -1)):
        line(f"M {x + 6 * s} {y} L {x + 26 * s} {y - 7} M {x + 6 * s} {y + 4} L {x + 26 * s} {y - 2}", 2.8, 185, b=0.8, edge=0.6)
        P(rbox(x - 9, y - 4, x + 9, y + 9, 3), t + 25, 1.4, 0.8)
    P([-18, 12, -15, -10, 12, -10, 15, 12], t + 10, 1.5, 0.85)
    P(box(2, -26, 11, -8), t + 25, 1.2, 0.75)
    P(box(-1, -30, 14, -24), t + 38, 1, 0.6)
    P([-12, -28, -3, -28, -3, -8, -12, -8], t, 1.3, 0.8, shade=cyl(-7.5, 5, 34))
    line("M 6 -28 L 6 -50 M -1 -42 L 13 -42", 2.4, 165, b=0.6, edge=0.6)
    P("M -52 12 L 54 8 Q 46 20 46 34 L -44 34 Q -50 26 -52 12 Z", t - 18, 1.9, 1, shadow=1.4)
    line("M -51 14 L 52 10", 3, 198, b=0.8, edge=0.4)
    for x in range(-34, 40, 12):
        bead(x, 23, 1.7)


def torpedo(t=165):
    """Points right."""
    P("M -34 -8 L 30 -8 Q 50 -6 50 0 Q 50 6 30 8 L -34 8 Q -42 4 -42 0 Q -42 -4 -34 -8 Z", t, 1.8, 0.95, shade=cylh(0, 8, 42), shadow=1.2)
    P([-42, -3, -50, -13, -32, -8], t + 15, 1, 0.7)
    P([-42, 3, -50, 13, -32, 8], t - 15, 1, 0.7)
    P(box(22, -8, 26, 8), 200, 0.7, 0.3)


def globe(t=150, stand=False):
    P(oval(0, 0, 46), t - 58, 2.4, 1, bulge=26, shadow=1.5, metal=0.5)
    m = mask(oval(0, 0, 44))
    for d in (
        "M -40 -22 Q -34 -40 -12 -43 Q 2 -40 -2 -30 Q -12 -24 -10 -14 Q -22 -10 -20 0 Q -30 2 -40 -22 Z",
        "M -18 4 Q -2 2 2 14 Q -2 32 -12 40 Q -18 24 -18 4 Z",
        "M 8 -36 Q 26 -42 42 -18 Q 46 0 38 8 Q 28 2 24 -8 Q 10 -4 6 -18 Q 12 -26 8 -36 Z",
        "M 12 0 Q 26 0 28 14 Q 26 30 16 34 Q 12 18 8 10 Z",
    ):
        P(d, t + 42, 1.4, 0.4, clip=m, bulge=8)
    line(oval(0, 0, 46), 3, 178, b=0.9, edge=0.4)
    if stand:
        line(arc(0, 0, 53, -60, 120), 4.4, 175, b=1.2, edge=0.7)


def suitcase(t=145, em=None):
    P(cut(rbox(-16, -40, 16, -18, 7), rbox(-9, -33, 9, -18, 4)), 170, 1.5, 0.9)
    P(rbox(-46, -26, 46, 36, 6), t, 2.1, 1, shadow=1.5, shade=lambda x, y: -0.35 * y)
    for x in (-29, 21):
        P(box(x, -26, x + 8, 36), t + 38, 1, 0.45)
        P(rbox(x - 1.5, -4, x + 9.5, 7, 2), 205, 1, 0.5)
    for x, y in ((-46, -26), (46, -26), (-46, 36), (46, 36)):
        sx, sy = (1 if x < 0 else -1), (1 if y < 0 else -1)
        P([x, y + 10 * sy, x, y + 3 * sy, x + 3 * sx, y, x + 10 * sx, y], 190, 0.9, 0.4)
    if em:
        with place(0, 5, 0, 0.24):
            em()


def briefcase(t=140):
    P(cut(rbox(-16, -38, 16, -16, 6), rbox(-10, -32, 10, -16, 3)), 172, 1.4, 0.9)
    P(rbox(-48, -24, 48, 38, 6), t, 2.1, 1, shadow=1.5, shade=lambda x, y: -0.4 * y)
    P("M -48 -18 Q -48 -24 -42 -24 L 42 -24 Q 48 -24 48 -18 L 48 6 Q 0 18 -48 6 Z", t + 26, 1.4, 0.6)
    P(rbox(-8, 4, 8, 20, 2), 205, 1.3, 0.6)
    P(oval(0, 11, 2.4), 50, 0.4, 0.15)


def passport(em=globe, k=0.4):
    P(rbox(-34, -46, 34, 46, 5), 118, 1.9, 1, shadow=1.5)
    line(box_path(-28, -40, 28, 40), 1.4, 190, b=0.4, edge=0.2)
    with place(0, -8, 0, k):
        em()
    mark(box(-18, 20, 18, 24), 205)
    mark(box(-12, 29, 12, 32), 205)


def barrier(up=False, t=170):
    """Striped border pole. Post at the left."""
    with place(-38, 4, -52 if up else 0):
        m = P(rbox(-10, -7, 92, 7, 3), 205, 1.6, 0.95, shadow=1.4)
        for x in range(4, 92, 22):
            P([x, 7, x + 10, -7, x + 20, -7, x + 10, 7], 84, 0.8, 0.1, clip=m, shadow=0.1)
        P(rbox(-16, -10, -2, 10, 3), 150, 1.5, 0.8)
    P(box(-46, -8, -30, 48), t - 20, 1.7, 0.95, shade=cyl(-38, 8, 32), shadow=1.3)
    bead(-38, 4, 5.4)
    P(rbox(-52, 44, -24, 51, 2), t, 1.2, 0.8)
    if not up:
        P(box(42, 8, 52, 48), t - 20, 1.5, 0.9)


def boot(t=135):
    """Tall boot with the toe to the right."""
    P("M -26 -48 L 8 -48 Q 6 -10 14 6 Q 40 12 46 28 L 46 38 L -24 38 Q -28 10 -26 -48 Z", t, 2.4, 1, bulge=16, shadow=1.5, shade=lambda x, y: 40 * np.exp(-(((x + 14) / 7) ** 2)))
    P([-26, 36, 48, 36, 48, 44, 6, 44, 4, 48, -26, 48], 80, 1.2, 0.8)
    P(rbox(-29, -52, 11, -41, 3), t + 40, 1.4, 0.8)


# --- hands -----------------------------------------------------------------
def palm(t=172, cuffed=True):
    """Raised open hand."""
    for x0, y0, x1, y1, r in ((-15, 0, -21, -31, 5.6), (-5, -4, -7, -44, 6), (6, -4, 8, -42, 6), (16, 0, 22, -29, 5.2)):
        P(caps(x0, y0, x1, y1, r + 0.6, r - 0.4), t, 2.2, 0.8, bulge=20, shadow=1)
    P(caps(-16, 20, -38, -4, 7.4, 5.4), t, 2.2, 0.8, bulge=20, shadow=1)
    P("M -21 -3 Q 0 -10 22 -3 Q 24 20 14 36 L -14 36 Q -24 20 -21 -3 Z", t, 2.4, 0.6, bulge=14, shadow=0.8)
    line("M -14 10 Q 0 2 17 6 M -8 32 Q -10 16 -16 12", 1.6, 110, b=0.3, edge=0, shadow=0)
    if cuffed:
        P(rbox(-19, 33, 19, 50, 3), 140, 1.7, 0.9, shade=cyl(0, 19, 30))


def fist(t=168, arm=True):
    """Raised clenched fist."""
    if arm:
        P("M -16 14 L 17 14 L 20 52 L -19 52 Z", t - 8, 2, 0.95, shade=cyl(0, 19, 32), shadow=1.2)
    P("M -26 -20 Q -30 12 -16 22 L 18 22 Q 30 10 27 -20 Z", t, 2.2, 0.95, bulge=14, shadow=1.2)
    for j, x in enumerate((-19.5, -6.5, 6.5, 19.5)):
        P(caps(x, -30 + abs(j - 1.4) * 2, x, -8, 6.9, 6.6), t + 6, 2.3, 0.8, bulge=22, shadow=0.9)
    P(caps(-25, 4, 8, 3, 7.4, 6.4), t + 12, 2.3, 0.8, bulge=22, shadow=1.2)


def hand_out(t=172):
    """Open hand from the left, palm up, for holding or giving."""
    P("M -28 0 Q -14 -10 2 -10 L 16 -12 Q 24 -10 18 -4 L 6 0 L 42 -4 Q 52 -4 50 3 Q 48 8 40 10 Q 22 22 0 24 L -28 24 Z", t, 2.2, 1, bulge=18, shadow=1.4)
    line("M 6 1 Q 24 2 44 1 M 2 9 Q 24 11 40 7", 1.5, 108, b=0.3, edge=0, shadow=0)
    P([-50, -8, -28, -4, -28, 28, -50, 32], 128, 1.7, 0.95, shadow=1.2)
    P(box(-30, -5, -24, 29), 200, 1.1, 0.6)


def handshake(t=172):
    P([-52, -8, -30, -14, -22, 14, -46, 22], 128, 1.7, 0.95)
    P([52, -8, 30, -14, 22, 14, 46, 22], 128, 1.7, 0.95)
    P([-31, -14, -25, -16, -16, 13, -23, 16], 200, 1.1, 0.6)
    P([31, -14, 25, -16, 16, 13, 23, 16], 200, 1.1, 0.6)
    P("M -26 -14 Q -10 -22 4 -18 L 24 6 Q 20 18 10 20 L -4 24 L -18 12 Z", t - 14, 2, 0.9, bulge=14)
    P("M 26 -14 Q 12 -24 -2 -18 L -14 -4 Q -10 4 0 -2 L 6 -4 L 18 14 L 20 12 Z", t + 8, 2, 0.9, bulge=16, shadow=1.2)
    for j, (x, y) in enumerate(((13, 13), (5, 18), (-4, 20), (-12, 16))):
        P(caps(x, y, x - 7 + j, y - 9 + j, 5, 4.4), t + 10, 1.8, 0.7, bulge=20, shadow=0.8)


# --- people ----------------------------------------------------------------
def bust(kind="", t=158, body=None):
    """Head and shoulders, 68 wide, about -50 to 42."""
    b = t - 14 if body is None else body
    if kind == "woman":
        P("M -17 -26 C -20 -52 20 -52 17 -26 Q 20 -6 12 0 L -12 0 Q -20 -6 -17 -26 Z", t - 48, 1.8, 0.9, bulge=12)
        P(oval(0, -46, 8, 7), t - 40, 1.6, 0.8, bulge=14)
    P("M -34 42 C -34 14 -18 8 -7 6 L 7 6 C 18 8 34 14 34 42 Z", b, 2.2, 1, bulge=14, shadow=1.4)
    P([-7, -8, 7, -8, 8, 9, 0, 14, -8, 9], t - 12, 1.3, 0.4)
    P("M -13.5 -24 C -13 -42 13 -42 13.5 -24 C 14 -12 7 -2 0 -2 C -7 -2 -14 -12 -13.5 -24 Z", t + 14, 2.2, 0.8, bulge=20, shadow=1)
    if kind == "woman":
        P("M -14 -24 Q -12 -42 0 -42 Q 12 -42 14 -24 Q 8 -34 0 -35 Q -8 -34 -14 -24 Z", t - 44, 1.4, 0.4, bulge=10)
        P([-12, 8, 0, 18, 12, 8, 8, 6, 0, 12, -8, 6], 205, 0.9, 0.4)
    elif kind in ("top", "bowler", "fedora", "guard"):
        P([-9, 7, 0, 30, 9, 7, 4, 10, 0, 14, -4, 10], 205, 0.9, 0.4)
        P([-2.6, 14, 2.6, 14, 3.4, 34, 0, 38, -3.4, 34], 80, 0.7, 0.3)
        if kind == "top":
            at(tophat, 0, -47, 0.5)
        elif kind == "bowler":
            P("M -14 -30 C -14 -54 14 -54 14 -30 Z", 100, 2, 0.9, bulge=20)
            P("M -22 -33 Q 0 -24 22 -33 Q 18 -25 0 -25 Q -18 -25 -22 -33 Z", 145, 1.3, 0.8)
        elif kind == "fedora":
            P("M -14 -29 L -12 -48 Q -4 -52 0 -47 Q 4 -52 12 -48 L 14 -29 Z", 105, 1.8, 0.9, bulge=12)
            P("M -14 -35 Q 0 -31 14 -35 L 14 -29 Q 0 -25 -14 -29 Z", 55, 0.8, 0.3)
            P("M -26 -31 Q 0 -20 26 -31 Q 20 -21 0 -21 Q -20 -21 -26 -31 Z", 140, 1.4, 0.8)
        else:
            at(peaked, 0, -36, 0.36)
    elif kind == "cap":
        P("M -15 -28 C -18 -46 18 -48 16 -30 Q 24 -28 24 -24 Q 10 -30 -15 -28 Z", 108, 1.8, 0.9, bulge=16)
    elif kind == "worker":
        P("M -16 -26 C -16 -50 16 -50 16 -26 Z", 190, 2, 0.9, bulge=18)
        P(rbox(-20, -29, 20, -24, 2), 175, 1, 0.6)
        line("M 0 -45 L 0 -29", 4, 205, b=1, edge=0.4)
    elif kind == "crown":
        at(coronet, 0, -40, 0.38)
    elif kind == "mitre":
        at(mitre, 0, -47, 0.42)
    elif kind == "soldier":
        at(kepi, 0, -38, 0.42)
        for s in (-1, 1):
            P(rbox(26 * s - 7, 14, 26 * s + 7, 20, 2), 200, 1, 0.5)
        for y in (18, 27, 36):
            bead(0, y, 1.9)
    elif kind == "officer":
        at(peaked, 0, -38, 0.42)
        for s in (-1, 1):
            P(oval(27 * s, 17, 8, 4.4), 200, 1.2, 0.5)
        for y in (18, 27, 36):
            bead(0, y, 1.9)
    elif kind == "grad":
        at(gradcap, 0, -38, 0.44)
    elif kind == "judge":
        P("M -15 -22 C -20 -50 20 -50 15 -22 Q 21 -8 18 4 L 11 4 Q 14 -14 10 -28 Q 0 -36 -10 -28 Q -14 -14 -11 4 L -18 4 Q -21 -8 -15 -22 Z", 205, 1.6, 0.8, shade=lambda x, y: 18 * np.sin(y * 1.1))
        P([-7, 8, 7, 8, 5, 26, -5, 26], 212, 1, 0.4)


def figure(kind="man", t=160):
    """Full standing person, 100 high, feet at 50."""
    if kind == "woman":
        P("M -9 -24 Q 0 -29 9 -24 L 8 -4 Q 22 26 21 48 L -21 48 Q -22 26 -8 -4 Z", t - 8, 1.9, 0.95, bulge=10, shadow=1.2, shade=lambda x, y: 16 * np.sin(x * 0.8) * (y > 0))
        for s in (-1, 1):
            P(caps(9 * s, -21, 16 * s, 6, 3.8, 3), t, 1.4, 0.8, bulge=12)
        P(oval(0, -36, 9.4, 10.4), t - 50, 1.6, 0.8, bulge=10)
        P(oval(0, -46, 5.5), t - 46, 1.4, 0.7, bulge=10)
        P(oval(0, -35, 7, 8.6), t + 20, 1.7, 0.4, bulge=16)
        return
    if kind == "child":
        P(caps(-5, 18, -6, 44, 4.6, 3.8), t - 34, 1.4, 0.9)
        P(caps(5, 18, 6, 44, 4.6, 3.8), t - 34, 1.4, 0.9)
        P("M -10 -14 Q 0 -19 10 -14 L 12 24 L -12 24 Z", t, 1.8, 0.9, bulge=10)
        for s in (-1, 1):
            P(caps(10 * s, -10, 16 * s, 14, 4, 3.2), t + 5, 1.4, 0.8, bulge=12)
            P(caps(6 * s, 46, 9 * s, 47, 3.6), 90, 1, 0.7)
        P(oval(0, -28, 10.5, 11.5), t + 18, 2, 0.8, bulge=18)
        P("M -11 -29 C -12 -46 12 -46 11 -29 Q 0 -36 -11 -29 Z", t - 48, 1.5, 0.5, bulge=10)
        return
    P(caps(-6, 6, -8, 44, 6, 4.4), t - 40, 1.5, 0.9, shade=cyl(-7, 6, 20))
    P(caps(6, 6, 8, 44, 6, 4.4), t - 40, 1.5, 0.9, shade=cyl(7, 6, 20))
    for s in (-1, 1):
        P(caps(8 * s, 47, 13 * s, 48, 3.8), 80, 1, 0.7)
        P(caps(13 * s, -19, 18 * s, 10, 5, 3.8), t - 6, 1.6, 0.9, bulge=12)
    P("M -14 -22 Q 0 -29 14 -22 L 13 16 L -13 16 Z", t, 2, 0.9, bulge=10, shadow=1.2)
    P(oval(0, -37, 8, 9.6), t + 20, 1.9, 0.8, bulge=18)
    if kind == "soldier":
        at(kepi, 0, -45, 0.26)
        line("M -12 -20 L 12 10", 3.2, 200, b=0.8, edge=0.4)
        P(box(-13.5, 8, 13.5, 13), 90, 0.8, 0.3)
    elif kind == "worker":
        P("M -10 -38 C -10 -54 10 -54 10 -38 Z", 195, 1.5, 0.8, bulge=14)
        P(rbox(-12, -40, 12, -37, 1), 180, 0.8, 0.5)
    elif kind == "top":
        at(tophat, 0, -51, 0.27)
        line("M 0 -22 L 0 14", 1.4, 95, b=0.3, edge=0.1)
    elif kind == "old":
        P("M -7 -34 Q 0 -16 7 -34 Q 0 -29 -7 -34 Z", 212, 1, 0.4)


def gradcap(t=140):
    """Mortarboard, 100 wide and 62 high."""
    P("M -25 -2 L 25 -2 L 25 20 Q 0 32 -25 20 Z", t - 22, 1.8, 0.95, shade=cyl(0, 25, 30))
    P([0, -30, 50, -8, 0, 14, -50, -8], t + 24, 1.8, 1, shadow=1.5)
    bead(0, -9, 3.6)
    line("M 0 -9 Q 30 -6 36 0 L 36 18", 2.6, 200, b=0.7, edge=0.5)
    P([33, 16, 39, 16, 41, 33, 31, 33], 200, 1, 0.6)


def cane(t=165):
    line("M 14 -28 C 14 -52 -18 -52 -16 -28", 8, t + 8, b=1.8, edge=0.9, bulge=14)
    P([10, -29, 18, -29, 16.5, 52, 11.5, 52], t - 10, 1.4, 0.9, shade=cyl(14, 4))


# --- time, sight, speech ---------------------------------------------------
def clock(h=-60, m=0, t=150, sector=None):
    """Hands are given in degrees clockwise from twelve."""
    P(oval(0, 0, 47), t + 15, 2.4, 1, bulge=14, shadow=1.6)
    f = P(oval(0, 0, 38), 192, 1, 0.5, metal=0.5)
    if sector:
        a0, a1 = sector
        P(arc(0, 0, 37, a0 - 90, a1 - 90) + " L 0 0 Z", 108, 0.7, 0.2, clip=f)
    for j in range(12):
        with place(0, 0, 30 * j):
            mark(box(-1.7 if j % 3 else -2.6, -35, 1.7 if j % 3 else 2.6, -28 if j % 3 else -25), 70)
    with place(0, 0, h):
        P([-3, 5, -3.4, -16, 0, -23, 3.4, -16, 3, 5], 78, 0.9, 0.3, shadow=0.7)
    with place(0, 0, m):
        P([-2.2, 6, -2.4, -25, 0, -33, 2.4, -25, 2.2, 6], 78, 0.9, 0.3, shadow=0.7)
    bead(0, 0, 4.2, 150)


def hourglass(t=160):
    P("M -24 -40 C -24 -16 -5 -8 -5 0 C -5 8 -24 16 -24 40 L 24 40 C 24 16 5 8 5 0 C 5 -8 24 -16 24 -40 Z", 116, 1.6, 0.95, shade=cyl(0, 24, 26))
    P("M -17 -22 Q 0 -17 17 -22 Q 10 -10 1.5 -1 L 1.5 26 L -1.5 26 L -1.5 -1 Q -10 -10 -17 -22 Z", 210, 0.9, 0.2)
    P("M -21 39 Q -14 26 0 22 Q 14 26 21 39 Z", 210, 1, 0.2)
    for x in (-29, 29):
        P(box(x - 2.8, -40, x + 2.8, 40), t, 1.2, 0.8, shade=cyl(x, 3))
    for y in (-44, 44):
        P(rbox(-36, y - 6, 36, y + 6, 4), t + 15, 1.8, 0.95, shadow=1.2)


def bell(t=165):
    P(rbox(-6, -52, 6, -40, 4), t - 10, 1.4, 0.85)
    bead(0, 42, 7.5)
    P("M -40 34 C -24 22 -28 -8 -20 -26 Q -12 -42 0 -42 Q 12 -42 20 -26 C 28 -8 24 22 40 34 Q 0 44 -40 34 Z", t, 2.4, 1, bulge=12, shadow=1.5, shade=cyl(0, 30, 40))
    line("M -25 6 Q 0 13 25 6", 2.6, 105, b=0.6, edge=0.2, shadow=0.2)
    line("M -39 33 Q 0 43 39 33", 4, 205, b=1.1, edge=0.5)


def eye(t=175):
    P("M -50 0 Q 0 -46 50 0 Q 0 46 -50 0 Z", t, 2.2, 1, shadow=1.5)
    P("M -40 0 Q 0 -34 40 0 Q 0 34 -40 0 Z", 214, 1, 0.45, metal=0.5)
    P(oval(0, 0, 16.5), 112, 2, 0.6, bulge=12)
    P(oval(0, 0, 7.5), 30, 0.8, 0.2)
    mark(oval(-5, -6, 3.6), 250)


def magnifier(inner=None, k=0.5, t=172):
    """Lens centred at (-10, -10), handle to the lower right."""
    P(caps(16, 16, 42, 42, 5, 7), 124, 1.9, 0.95, bulge=14, shadow=1.3)
    P(caps(14, 14, 22, 22, 6), 196, 1.4, 0.7)
    if inner:
        P(oval(-10, -10, 29), 92, 1, 0.3, metal=0.6)
        with place(-10, -10, 0, k):
            inner()
    line(oval(-10, -10, 31), 7.5, t, b=2, edge=0.95, bulge=14, shadow=1.3)


def megaphone(t=165):
    """Horn opening to the right."""
    P("M -20 12 L -8 12 L -2 38 Q -8 44 -16 38 Z", 130, 1.6, 0.9)
    P("M -34 -12 L -8 -14 L 36 -38 L 36 36 L -8 14 L -34 12 Z", t, 2, 1, shade=cylh(0, 28, 40), shadow=1.4)
    P(rbox(-46, -13, -30, 13, 5), t + 20, 1.7, 0.85, shade=cylh(0, 13))
    P(oval(37, -1, 8.6, 38), t + 28, 1.7, 0.8)
    P(oval(38, -1, 5.4, 31), 78, 1, 0.4)
    P(box(-13, -15, -8, 15), 200, 0.9, 0.4)


def bubble(dots=True, t=178):
    """Speech bubble with its tail at the lower left."""
    P("M -28 -36 L 28 -36 Q 46 -36 46 -18 L 46 4 Q 46 22 28 22 L -8 22 L -30 44 L -26 22 L -28 22 Q -46 22 -46 4 L -46 -18 Q -46 -36 -28 -36 Z", t, 2.1, 1, shadow=1.5, metal=0.7)
    if dots:
        rows(-32, 32, -21, 3, 14, 98, 2.4, 0.6)


def placard(em=None, k=0.4, t=176):
    P(box(-3.6, 8, 3.6, 54), 128, 1.3, 0.9, shade=cyl(0, 4))
    P(rbox(-42, -46, 42, 14, 3), t, 1.8, 1, shadow=1.5, metal=0.7)
    if em:
        with place(0, -16, 0, k):
            em()
    else:
        rows(-30, 30, -30, 3, 14, 90, 3, 0.7)


def ballot_box(em=None, k=0.3, slip=True, t=160):
    """Matches the existing ballot artwork, 88 wide and 100 high."""
    if slip:
        P([-14, -24, -22, -44, 14, -54, 26, -24], 200, 1.3, 0.85)
    P(box(-38, -10, 38, 48), t, 1.9, 1, shadow=1.5, shade=lambda x, y: 18 * np.cos(x * 0.09 + 0.6))
    P(box(-44, -24, 44, -10), t + 24, 1.6, 0.85, shadow=1.2)
    P(box(-20, -20, 20, -15.5), 52, 0.7, 0.3)
    if em:
        with place(0, 19, 0, k):
            em()


def warning(t=175):
    P([0, -48, 52, 42, -52, 42], t, 2.4, 1, shadow=1.6)
    P([0, -30, 36, 33, -36, 33], 96, 1, 0.4)
    P([-5, -14, 5, -14, 3.4, 13, -3.4, 13], 212, 1.2, 0.4)
    bead(0, 22, 4.6, 212)


# --- science, medicine, substances ----------------------------------------
def flask(t=165):
    P("M -10 -44 L 10 -44 L 10 -12 L 38 38 Q 40 48 30 48 L -30 48 Q -40 48 -38 38 L -10 -12 Z", 122, 2, 1, shadow=1.5, shade=lambda x, y: 30 * np.cos(x * 0.1 + 0.8))
    P("M -21 12 Q -10 7 0 12 Q 10 17 21 12 L 33 37 Q 35 43 28 43 L -28 43 Q -35 43 -33 37 Z", t + 38, 1.4, 0.35)
    P(rbox(-14, -50, 14, -42, 3), t + 25, 1.4, 0.8)
    for x, y, r in ((-8, 26, 4.4), (9, 32, 3.4), (5, 20, 2.6)):
        P(oval(x, y, r), 130, 0.8, 0.2)


def microscope(t=160):
    P("M -36 50 Q -34 40 -18 40 L 34 40 Q 42 42 42 50 Z", t + 5, 1.8, 0.95, shadow=1.2)
    line("M 2 -26 C 44 -20 44 28 12 40", 9, t - 10, b=2, edge=0.95, bulge=14)
    P(rbox(-34, 20, 16, 27, 2), t + 25, 1.4, 0.85)
    with place(-8, -12, 22):
        P(rbox(-9, -30, 9, 8, 3), t, 1.8, 0.95, shade=cyl(0, 9, 38), shadow=1.2)
        P(rbox(-6.5, -42, 6.5, -28, 2), t + 25, 1.4, 0.8, shade=cyl(0, 7))
        P([-6, 8, 6, 8, 4, 23, -4, 23], t + 30, 1.2, 0.8)
        P(box(-10, -8, 10, -3), 205, 0.8, 0.35)
    bead(28, 6, 6.4)


def bulb(t=195):
    P("M -13 24 C -14 12 -34 4 -34 -16 C -34 -38 -18 -50 0 -50 C 18 -50 34 -38 34 -16 C 34 4 14 12 13 24 Z", t, 2.4, 1, bulge=20, shadow=1.5)
    line("M -7 22 L -11 -8 L -4 -16 L 0 -8 L 4 -16 L 11 -8 L 7 22", 2.4, 95, b=0.5, edge=0.2, shadow=0.2)
    for j in range(3):
        P(rbox(-13 + j, 24 + j * 7.4, 13 - j, 31 + j * 7.4, 3), 145, 1.4, 0.7, shade=cyl(0, 13, 34))
    P("M -7 46 L 7 46 Q 5 53 0 53 Q -5 53 -7 46 Z", 100, 1, 0.6)


def atom(t=175):
    for a in (0, 60, 120):
        with place(0, 0, a):
            line(oval(0, 0, 48, 18), 4, t, b=1.2, edge=0.8, bulge=8)
    bead(0, 0, 9, 195)
    for a in (20, 140, 262):
        with place(0, 0, a):
            bead(38, 0, 5)


def telescope(t=160):
    line("M -2 8 L -22 52 M -2 8 L 20 52 M -2 8 L -2 48", 4.6, 138, b=1.3, edge=0.8)
    with place(0, -4, -24):
        P([8, -13, 46, -15, 46, 15, 8, 13], t, 1.8, 1, shade=cylh(0, 15, 40), shadow=1.3)
        P([-24, -9, 10, -10, 10, 10, -24, 9], t + 10, 1.6, 0.9, shade=cylh(0, 10, 40))
        P([-46, -6, -22, -6.6, -22, 6.6, -46, 6], t + 20, 1.4, 0.85, shade=cylh(0, 6, 36))
        P(rbox(43, -17, 51, 17, 3), 200, 1.4, 0.7, shade=cylh(0, 17))
        P(rbox(6, -14, 12, 14, 2), 200, 1, 0.5, shade=cylh(0, 14))
    bead(-1, 4, 5)


def syringe(t=165):
    """Needle at the bottom."""
    P(box(-1.2, 32, 1.2, 56), 205, 0.5, 0.6)
    P([-5, 26, 5, 26, 2.6, 35, -2.6, 35], t, 1, 0.7)
    P(box(-3, -46, 3, -18), t - 10, 1, 0.8)
    P(rbox(-11, -53, 11, -46, 3), t + 25, 1.4, 0.85)
    P(rbox(-11, -20, 11, 28, 3), 118, 1.7, 0.95, shade=cyl(0, 11, 36), shadow=1.2)
    P(rbox(-7.5, 0, 7.5, 24, 2), 208, 1.1, 0.25)
    P(rbox(-19, -24, 19, -17, 3), t + 20, 1.4, 0.85)
    for y in (-10, -3, 4, 11, 18):
        mark(box(2, y, 8, y + 1.5), 60)


def bottle(t=125, em=None):
    P("M -7 -50 L 7 -50 L 7 -24 C 8 -14 20 -10 20 4 L 20 44 Q 20 50 14 50 L -14 50 Q -20 50 -20 44 L -20 4 C -20 -10 -8 -14 -7 -24 Z", t, 2.2, 1, shade=cyl(0, 20, 46), shadow=1.5)
    P(rbox(-8.6, -54, 8.6, -42, 2), 185, 1.3, 0.75)
    P(box(-20, 8, 20, 36), 192, 1, 0.45, shade=cyl(0, 20, 24))
    if em:
        with place(0, 22, 0, 0.24):
            em()
    else:
        rows(-11, 11, 17, 3, 6, 100, 1.2, 0.7)


def medjar(t=130, em=cross):
    """Pharmacy jar, 56 wide and 84 high."""
    P(rbox(-28, -24, 28, 46, 7), t, 2.2, 1, shade=cyl(0, 28, 40), shadow=1.5)
    P(rbox(-24, -42, 24, -23, 4), 180, 1.8, 0.95, shade=lambda x, y: 26 * np.sin(x * 0.9))
    P(box(-28, -8, 28, 32), 196, 1, 0.45, shade=cyl(0, 28, 20))
    if em:
        with place(0, 12, 0, 0.32):
            em(108)


def mug(t=145):
    line("M 24 -12 C 50 -16 50 32 24 28", 8, t + 20, b=1.8, edge=0.95, bulge=14)
    P("M -30 -22 L 26 -22 L 24 44 Q -2 52 -28 44 Z", t, 2.1, 1, shade=cyl(-2, 28, 42), shadow=1.5)
    for x in (-16, 0, 14):
        line(f"M {x} -14 L {x} 42", 1.8, 90, b=0.4, edge=0.1, shadow=0.1)
    for x, y, r in ((-24, -26, 10), (-10, -32, 12), (6, -31, 12), (20, -26, 10), (-2, -24, 11)):
        P(oval(x, y, r), 215, 1.8, 0.6, bulge=18, shadow=0.6)


def goblet(t=165):
    P("M -28 -44 L 28 -44 C 28 -12 16 0 4 4 L 4 34 Q 8 42 24 46 L -24 46 Q -8 42 -4 34 L -4 4 C -16 0 -28 -12 -28 -44 Z", t, 2, 1, shade=cyl(0, 26, 40), shadow=1.4)
    P(oval(0, -44, 28, 7), 195, 1.3, 0.7)
    P(oval(0, -43, 22, 4.4), 80, 0.8, 0.3)


def poppy(t=170):
    line("M 0 0 Q 4 28 -2 54", 4, 150, b=1.1, edge=0.75)
    P("M 0 36 Q 18 32 28 14 Q 8 14 0 28 Z", 150, 1.2, 0.7)
    for a in (-92, 92, -34, 34):
        with place(0, -14, a):
            P("M 0 4 C -26 -8 -24 -36 0 -34 C 24 -36 26 -8 0 4 Z", t, 1.9, 0.85, bulge=16, shade=lambda x, y: 12 * np.sin(x * 0.8), shadow=1)
    P(oval(0, -14, 10), 84, 1.8, 0.6, bulge=14)
    for j in range(8):
        with place(0, -14, 45 * j):
            bead(0, -12.5, 1.8)


def pipe(t=130):
    """Smoking pipe with the bowl at the left."""
    line("M -20 24 Q 6 26 22 0 Q 32 -14 50 -16", 7.4, t + 25, b=1.9, edge=0.95, bulge=14)
    P("M -48 -10 L -12 -10 Q -8 18 -16 30 Q -34 40 -44 26 Q -50 10 -48 -10 Z", t, 2.4, 1, bulge=16, shade=cyl(-30, 18, 36), shadow=1.4)
    P(oval(-30, -10, 18, 5.4), 180, 1.3, 0.7)
    P(oval(-30, -10, 13, 3.2), 50, 0.7, 0.3)
    P(box(18, -8, 26, 3), 205, 0.9, 0.4)
    line("M -30 -18 Q -40 -28 -28 -36 Q -18 -44 -28 -54", 4, 165, b=1, edge=0.6)


def mortar(t=155):
    with place(14, -20, 30):
        P(caps(0, -28, 0, 26, 4.8, 7.5), 185, 1.8, 0.95, bulge=14)
    P("M -38 -10 L 38 -10 C 36 20 20 28 12 32 L 22 44 L -22 44 L -12 32 C -20 28 -36 20 -38 -10 Z", t, 2.1, 1, shade=cyl(0, 38, 38), shadow=1.5)
    P(rbox(-43, -16, 43, -6, 4), t + 28, 1.6, 0.85, shade=cyl(0, 43, 26))


def asclepius(t=175):
    P(caps(0, -48, 0, 52, 4, 3), 140, 1.5, 0.95, shade=cyl(0, 4))
    bead(0, -48, 6.5)
    line("M 6 46 C -24 40 -22 26 0 22 C 26 18 24 2 0 -2 C -24 -6 -22 -20 0 -24 C 16 -28 18 -36 12 -40", 7.4, t, b=2, edge=0.95, bulge=18, shadow=1)
    P("M 20 -44 Q 10 -52 0 -42 Q 6 -32 16 -34 Z", t + 15, 1.5, 0.8, bulge=12)
    P(box(-3.2, 14, 3.2, 24), 150, 1, 0.3)
    P(box(-3.2, -30, 3.2, -20), 150, 1, 0.3)


def crutch(t=160):
    line("M -11 -40 Q -9 0 0 18 Q 9 0 11 -40", 4.8, t, b=1.4, edge=0.85, bulge=8)
    P(caps(0, 14, 0, 52, 3.6), t - 10, 1.4, 0.85)
    P(rbox(-18, -51, 18, -40, 5), t + 25, 1.7, 0.95, bulge=10)
    P(rbox(-10, -14, 10, -8, 2), t + 15, 1.1, 0.7)


def wheelchair(t=165):
    line("M -30 -46 L -20 -46 L -14 10 L 22 10 L 34 40 L 46 40", 5.6, t, b=1.6, edge=0.9, bulge=8)
    P(rbox(-19, 1, 24, 11, 3), t - 45, 1.6, 0.8)
    P([-22, -38, -13, -38, -9, 4, -17, 4], t - 45, 1.4, 0.7)
    line("M -16 -12 L 18 -12 L 20 6", 4, t + 15, b=1.1, edge=0.7)
    wheel_spoked(-8, 22, 26, 10)
    wheel_spoked(32, 41, 8, 4)


# --- family and symbols ----------------------------------------------------
def venus(t=180, w=10):
    line(oval(0, -18, 25), w, t, b=2.2, edge=0.95, bulge=16, shadow=1.3)
    P(box(-w / 2, 10, w / 2, 52), t, 2, 0.9, shade=cyl(0, 5, 24))
    P(box(-17, 24, 17, 24 + w), t, 2, 0.8, shade=cylh(29, 5, 24))


def mars(t=170, w=10):
    line(oval(-9, 12, 25), w, t, b=2.2, edge=0.95, bulge=16, shadow=1.3)
    line("M 10 -7 L 34 -31", w, t, b=2, edge=0.9)
    P([14, -46, 48, -46, 48, -12, 37, -23, 25, -35], t + 12, 1.9, 0.9)


def pram(t=150):
    P("M -40 -4 C -40 -48 6 -52 8 -4 Z", t + 22, 2, 1, shade=lambda x, y: 26 * np.sin(np.arctan2(x - 6, 6 - y) * 9), shadow=1.3)
    P("M -42 -6 L 40 -6 C 40 20 20 26 0 26 C -22 26 -42 20 -42 -6 Z", t, 2.2, 1, bulge=12, shadow=1.4)
    line("M -42 -5 L 40 -5", 4, 200, b=1.1, edge=0.5)
    line("M 38 -4 Q 46 -26 54 -28", 4.4, 165, b=1.2, edge=0.75)
    line("M -22 24 L -22 36 M 20 24 L 20 36", 3.4, 160, b=0.9, edge=0.6)
    for x in (-23, 21):
        wheel_spoked(x, 38, 13, 8)


def drum(t=155):
    for a in (-52, 52):
        with place(0, -26, a):
            P(caps(0, -34, 0, 10, 2.4), 185, 1, 0.75)
            bead(0, -34, 4.4)
    P("M -38 -12 L 38 -12 L 38 34 Q 0 48 -38 34 Z", t, 1.9, 1, shade=cyl(0, 38, 36), shadow=1.4)
    line("M -36 -4 L -24 36 L -12 -1 L 0 41 L 12 -1 L 24 36 L 36 -4", 2.4, 205, b=0.6, edge=0.4)
    P("M -40 28 Q 0 42 40 28 L 40 37 Q 0 51 -40 37 Z", 182, 1.4, 0.7, shade=cyl(0, 40, 26))
    P("M -40 -14 L 40 -14 L 40 -6 Q 0 8 -40 -6 Z", 182, 1.4, 0.7, shade=cyl(0, 40, 26))
    P(oval(0, -14, 40, 10), 205, 1.4, 0.7, metal=0.6)


def umbrella(t=160):
    line("M 0 -30 L 0 40 C 0 54 -17 54 -16 40", 5, 160, b=1.4, edge=0.85, bulge=8)
    P("M -52 2 C -48 -56 48 -56 52 2 Q 43 -8 35 2 Q 26 -8 17 2 Q 8 -8 0 2 Q -8 -8 -17 2 Q -26 -8 -35 2 Q -43 -8 -52 2 Z", t, 2.1, 1, bulge=10, shadow=1.6, shade=lambda x, y: 26 * np.cos(x * 0.2))
    line("M -17 1 Q -14 -28 0 -42 Q 14 -28 17 1", 1.6, 95, b=0.3, edge=0.1, shadow=0.1)
    bead(0, -44, 3.6)


# --- charts and structure --------------------------------------------------
def barchart(hs=(22, 38, 56, 78), t=165):
    n = len(hs)
    w = 80 / n
    for j, h in enumerate(hs):
        x = -40 + j * w
        P(box(x + 2, 42 - h, x + w - 2, 42), t + j * 8, 1.6, 0.85, shade=cyl(x + w / 2, w / 2, 24))
    P(box(-50, 41, 50, 47), 180, 1.2, 0.8)


def trend(down=False, t=200):
    """Jagged market line with an arrowhead."""
    if down:
        pts = [(-48, -30), (-24, -4), (-8, -16), (12, 12), (36, 28)]
    else:
        pts = [(-48, 30), (-24, 6), (-8, 18), (12, -10), (36, -28)]
    line("M " + " L ".join(f"{a} {b}" for a, b in pts), 8, t, b=1.8, edge=0.95, shadow=1.3)
    (a, b), (c, d) = pts[-2:]
    with place(c, d, degrees(atan2(d - b, c - a))):
        P([-4, -13, 19, 0, -4, 13], t + 5, 1.6, 0.9)


def ladder(t=160, rungs=7):
    for x in (-15, 15):
        P(box(x - 3.2, -52, x + 3.2, 52), t, 1.4, 0.9, shade=cyl(x, 3.4))
    for j in range(rungs):
        y = -44 + 88 * j / (rungs - 1)
        P(box(-13, y - 2.6, 13, y + 2.6), t + 20, 1.1, 0.7)


def target(t=165):
    for r, q in ((47, t + 10), (37, 90), (27, t + 15), (17, 90), (8, 205)):
        P(oval(0, 0, r), q, 1.7, 0.6 if r < 47 else 1, bulge=8, shadow=1.4 if r == 47 else 0.4)


def candle(t=200, holder=True):
    P(box(-9, -14, 9, 34), t, 1.7, 0.95, shade=cyl(0, 9, 28))
    P("M -9 -14 Q 0 -19 9 -14 L 9 -4 Q 6 4 4 -4 Q 0 -8 -2 0 Q -6 6 -9 -4 Z", 218, 1, 0.3)
    line("M 0 -16 L 0 -22", 2, 60, b=0.3, edge=0.2)
    at(flame, 0, -34, 0.34)
    if holder:
        P(rbox(-14, 30, 14, 38, 3), 170, 1.4, 0.8)
        P("M -34 38 L 34 38 Q 28 50 0 50 Q -28 50 -34 38 Z", 160, 1.8, 0.95, bulge=12)
        line(oval(38, 40, 7), 4, 170, b=1.1, edge=0.7)


def lantern(t=155):
    line("M -14 -34 C -14 -56 14 -56 14 -34", 3.8, 170, b=1, edge=0.8)
    P([-20, -26, -10, -38, 10, -38, 20, -26], t + 15, 1.6, 0.9)
    P(box(-19, -26, 19, 34), 86, 1, 0.8)
    at(flame, 0, 8, 0.46)
    for x in (-19, 0, 19):
        if x:
            P(box(x - 3, -26, x + 3, 34), t + 15, 1.2, 0.7)
    P(rbox(-25, -29, 25, -22, 2), t + 25, 1.2, 0.7)
    P(rbox(-25, 32, 25, 44, 3), t, 1.6, 0.9)


def net(t=175):
    """Sagging net hung between two posts, 100 wide."""
    for j in range(9):
        x = -44 + 11 * j
        d = 30 * (1 - (x / 46) ** 2)
        line(f"M {x} -4 Q {x * 0.95} {d * 0.6} {x * 0.62} {d + 8}", 2, t - 10, b=0.5, edge=0.4)
    for k in (0.0, 0.3, 0.62, 0.95):
        y = -4 + k * 14
        w = 45 * (1 - 0.16 * k)
        line(f"M {-w} {y} Q 0 {y + 58 * k + 14} {w} {y}", 2.2, t, b=0.6, edge=0.4)
    for s in (-1, 1):
        P(box(46 * s - 3.4, -18, 46 * s + 3.4, 46), 145, 1.4, 0.9, shade=cyl(46 * s, 3.5))
        bead(46 * s, -20, 5)


def strings(t=165):
    """Puppeteer's cross bar with strings ending at y=20."""
    line("M -34 -28 L -34 20 M 34 -28 L 34 20 M 0 -30 L 0 20", 1.8, 178, b=0.4, edge=0.5)
    P(rbox(-46, -36, 46, -26, 4), t, 1.7, 0.95, shadow=1.3, shade=cylh(-31, 5))
    P([-7, -48, 7, -48, 10, -16, -10, -16], t + 18, 1.6, 0.9)


def dice(n=5, t=195):
    """Cube face with pips plus its top and side."""
    P([-34, -14, -14, -34, 38, -34, 18, -14], t + 18, 1.3, 0.8)
    P([18, -14, 38, -34, 38, 18, 18, 38], t - 62, 1.3, 0.8)
    P(box(-34, -14, 18, 38), t - 10, 1.8, 0.7, shadow=1.3)
    pts = {1: [(0, 0)], 3: [(-1, -1), (0, 0), (1, 1)], 5: [(-1, -1), (1, -1), (0, 0), (-1, 1), (1, 1)], 6: [(-1, -1), (1, -1), (-1, 0), (1, 0), (-1, 1), (1, 1)]}[n]
    for x, y in pts:
        P(oval(-8 + 15 * x, 12 + 15 * y, 4.6), 45, 0.8, 0.2, shadow=0.1)
    for x, y in ((-10, -24), (14, -24)):
        P(oval(x, y, 4.6, 2.6), 60, 0.6, 0.2, shadow=0.1)


def octopus(t=150):
    for d in ("M -12 4 C -30 20 -46 8 -42 -8", "M 12 4 C 30 20 46 8 42 -8", "M -8 8 C -20 40 -46 26 -40 44",
              "M 8 8 C 20 40 46 26 40 44", "M -3 10 C -4 34 -22 34 -14 50", "M 3 10 C 4 34 22 34 14 50"):
        line(d, 8, t + 12, b=2.2, edge=0.95, bulge=22, shadow=1.2)
    P("M -20 -2 C -34 -52 34 -52 20 -2 Q 16 16 0 16 Q -16 16 -20 -2 Z", t, 2.8, 1, bulge=26, shadow=1.4)
    for s in (-1, 1):
        P(oval(8.5 * s, 0, 5), 220, 1, 0.5)
        P(oval(8.5 * s, 1, 2), 30, 0.4, 0.1)


def robotarm(t=160):
    P("M -42 50 L -38 36 L -8 36 L -4 50 Z", t - 15, 1.7, 0.95)
    P(caps(-23, 32, -30, -14, 7.4, 6.4), t, 1.8, 0.95, bulge=12, shadow=1.2)
    P(caps(-30, -14, 18, -36, 6.4, 5.2), t + 10, 1.8, 0.95, bulge=12, shadow=1.2)
    P(caps(18, -36, 32, -10, 5, 4), t, 1.6, 0.9, bulge=10)
    for x, y, r in ((-23, 30, 8.5), (-30, -14, 9.5), (18, -36, 8)):
        bead(x, y, r, 175)
        P(oval(x, y, r * 0.36), 60, 0.5, 0.2)
    P(rbox(24, -10, 42, -2, 2), t + 15, 1.2, 0.75)
    line("M 26 -3 Q 18 8 26 18 M 40 -3 Q 48 8 40 18", 5, 188, b=1.4, edge=0.8)


def signet(t=175):
    line(oval(0, 14, 28, 30), 10, t, b=2.4, edge=1, bulge=20, shadow=1.4)
    P([-24, -36, 24, -36, 32, -18, 18, 0, -18, 0, -32, -18], t + 10, 2.4, 0.95, shadow=1.2)
    P([-17, -31, 17, -31, 23, -18, 12, -6, -12, -6, -23, -18], 96, 1, 0.35)
    at(coronet, 0, -19, 0.26)


def stamp(t=150):
    """Rubber stamp or official seal press."""
    P("M -12 -24 C -20 -52 20 -52 12 -24 L 8 6 L -8 6 Z", t, 2.2, 1, bulge=14, shade=cyl(0, 13, 36))
    P(rbox(-30, 6, 30, 26, 4), t + 22, 2, 0.95, shadow=1.3)
    P(box(-33, 26, 33, 33), 90, 1.1, 0.7)


def boards(t=160):
    """Set square and ruler."""
    P(cut([-44, 44, -44, -44, 44, 44], [-28, 28, -28, -6, 6, 28]), t, 1.9, 1, shadow=1.4)
    for j in range(8):
        mark(box(-43, -26 + j * 8, -37 if j % 2 else -34, -24.6 + j * 8), 70)


def dividers(t=170):
    for s in (-1, 1):
        P([0, -36, 6 * s, -34, 27 * s, 36, 25 * s, 52, 19 * s, 38], t, 1.3, 0.9, shadow=1.1)
    line(arc(0, -30, 44, 62, 118), 3.4, t + 15, b=0.9, edge=0.6)
    P(rbox(-4, -54, 4, -40, 3), t, 1.2, 0.8)
    bead(0, -36, 8.4)


def scissors(t=185):
    """Blades up."""
    for s in (-1, 1):
        with place(0, 4, 16 * s, s, 1):
            P([-4, 4, -5, -30, 0, -56, 4, 4], t, 1.2, 0.85)
            P(caps(0, 0, 0, 24, 3.6), t - 20, 1.3, 0.8)
            line(oval(3, 36, 9, 12), 5, t - 25, b=1.4, edge=0.85, bulge=12)
    bead(0, 4, 4.4)


def pith(t=170):
    """Sun helmet, 100 wide and 62 high."""
    P("M -34 14 C -36 -40 36 -40 34 14 Z", t, 2.4, 1, bulge=14, shadow=1.4, shade=cyl(0, 34, 26))
    line("M 0 -28 Q -4 -10 0 12 M -20 -18 Q -26 0 -24 12 M 20 -18 Q 26 0 24 12", 1.4, 105, b=0.3, edge=0.1, shadow=0.1)
    P("M -36 6 Q 0 16 36 6 L 37 16 Q 0 28 -37 16 Z", t - 58, 1.2, 0.6)
    P("M -50 22 Q -40 12 -34 13 Q 0 26 34 13 Q 40 12 50 22 Q 24 34 0 34 Q -24 34 -50 22 Z", t + 16, 2, 0.95, bulge=14)
    P(rbox(-6, -36, 6, -27, 3), t + 10, 1.3, 0.8)


def hardhat(t=185):
    """Miner's or builder's helmet, 100 wide and 60 high."""
    P("M -36 16 C -38 -40 38 -40 36 16 Z", t, 2.4, 1, bulge=16, shadow=1.4, shade=cyl(0, 36, 26))
    P("M -8 -26 Q 0 -32 8 -26 L 9 14 L -9 14 Z", t + 14, 1.5, 0.6)
    P("M -50 20 Q -44 10 -36 12 Q 0 20 36 12 Q 44 10 50 20 Q 0 34 -50 20 Z", t - 20, 1.9, 0.95, bulge=12)
    P(oval(0, -2, 9), 215, 1.6, 0.6, bulge=12)


def badge(em=starm, k=0.36, t=165):
    """Police shield badge."""
    P("M -28 -40 Q -14 -34 0 -46 Q 14 -34 28 -40 L 40 -24 Q 32 -8 38 8 Q 34 36 0 50 Q -34 36 -38 8 Q -32 -8 -40 -24 Z", t, 2.4, 1, bulge=10, shadow=1.6)
    P(oval(0, 3, 23), 98, 1, 0.4)
    line(oval(0, 3, 24), 3.4, 200, b=1, edge=0.4)
    if em:
        with place(0, 3, 0, k):
            em()


def truncheon(t=125):
    P(caps(0, -46, 0, 18, 6.8, 5.4), t, 2.1, 1, bulge=14, shade=cyl(0, 7, 34), shadow=1.3)
    P(rbox(-7, 16, 7, 22, 2), 185, 1.1, 0.6)
    P(caps(0, 26, 0, 46, 5, 5.6), t - 20, 1.6, 0.8, shade=lambda x, y: 26 * np.sin(y * 1.3))


def gallows(t=140):
    P(box(-34, -48, -25, 46), t, 1.7, 0.95, shadow=1.2)
    P(box(-38, -50, 34, -41), t + 12, 1.7, 0.95, shadow=1.3)
    P([-27, -22, -8, -41, -1, -41, -27, -14], t - 10, 1.4, 0.8)
    line("M 20 -41 L 20 -12", 3.8, 190, b=1, edge=0.7, shade=lambda x, y: 20 * np.sin(y * 1.4))
    line(oval(20, 6, 11, 15), 4.6, 190, b=1.2, edge=0.8, bulge=8)
    P(rbox(15, -18, 25, -7, 2), 198, 1.3, 0.7, shade=lambda x, y: 26 * np.sin(y * 1.7))
    P(box(-48, 44, 46, 50), t + 15, 1.3, 0.9)


def watchtower(t=150):
    line("M -20 50 L -13 -2 M 20 50 L 13 -2", 5, t, b=1.4, edge=0.9)
    line("M -19 46 L 15 20 M 19 46 L -15 20 M -16 20 L 14 0 M 16 20 L -14 0 M -16.5 21 L 16.5 21", 2.6, t, b=0.7, edge=0.5)
    P(box(-21, -24, 21, 0), t + 10, 1.6, 0.95, shadow=1.2)
    P(box(-16, -20, 16, -9), 55, 0.8, 0.4)
    P([-28, -23, 0, -42, 28, -23], t + 28, 1.6, 0.95)
    P(rbox(-24, -2, 24, 4, 2), t + 25, 1.1, 0.7)
    bead(0, -14, 5, 225)


def cage(inner=None, k=0.5):
    """Birdcage, 72 wide and 104 high."""
    line(oval(0, -47, 5.5), 3, 180, b=0.8, edge=0.6)
    if inner:
        with place(0, 10, 0, k):
            inner()
    for d in ("M -33 38 L -33 -8 C -33 -32 -14 -42 0 -42", "M 33 38 L 33 -8 C 33 -32 14 -42 0 -42",
              "M -17 38 L -17 -10 C -17 -30 -8 -42 0 -42", "M 17 38 L 17 -10 C 17 -30 8 -42 0 -42", "M 0 38 L 0 -42"):
        line(d, 3, 182, b=0.8, edge=0.6)
    line("M -33 -8 Q 0 2 33 -8", 3.2, 175, b=0.9, edge=0.6)
    P(rbox(-39, 36, 39, 48, 4), 160, 1.8, 0.95, shadow=1.2)


def stag(t=160):
    """Deer head from the front."""
    for s in (-1, 1):
        with place(0, 0, 0, s, 1):
            line("M 6 -8 C 10 -22 36 -20 32 -50 M 14 -18 L 12 -38 M 27 -26 Q 40 -28 44 -40 M 20 -20 Q 24 -30 22 -42", 5, t + 22, b=1.5, edge=0.9, bulge=12)
            P("M 9 -2 Q 24 -12 34 -6 Q 26 6 12 6 Z", t, 1.6, 0.85, bulge=10)
    P("M -14 -8 Q 0 -16 14 -8 Q 17 10 9 28 Q 8 42 0 44 Q -8 42 -9 28 Q -17 10 -14 -8 Z", t, 2.4, 0.95, bulge=18, shadow=1.3)
    P(oval(0, 38, 6.4, 4.6), 55, 1, 0.4)
    for s in (-1, 1):
        P(oval(8.8 * s, 8, 2.6, 3.2), 35, 0.5, 0.25)


def owl(t=155):
    P("M -26 -26 L -30 -48 Q -14 -42 0 -40 Q 14 -42 30 -48 L 26 -26 C 36 0 32 40 0 46 C -32 40 -36 0 -26 -26 Z", t, 2.4, 1, bulge=16, shadow=1.4)
    P("M -18 2 Q 0 -8 18 2 Q 22 30 0 40 Q -22 30 -18 2 Z", t + 30, 1.2, 0.35, shade=lambda x, y: 24 * np.sin(y * 0.9) * np.cos(x * 0.6))
    for s in (-1, 1):
        P(f"M {24 * s} -10 Q {36 * s} 18 {16 * s} 42 Q {16 * s} 10 {24 * s} -10 Z", t - 28, 1.6, 0.7, bulge=10)
        P(oval(12 * s, -18, 12.4), 200, 1.6, 0.7, bulge=8)
        P(oval(12 * s, -18, 6.4), 40, 1, 0.3)
        mark(oval(12 * s - 2, -20.4, 1.8), 245)
    P([-4, -10, 4, -10, 0, 2], 210, 1, 0.6)
    line("M -8 45 L -8 51 M 8 45 L 8 51", 6, 190, b=1.2, edge=0.7)


def carrot(t=178):
    """Tip at the bottom."""
    for a in (-26, 0, 26):
        with place(0, -22, a):
            P("M 0 4 Q -9 -14 0 -30 Q 9 -14 0 4 Z", 145, 1.2, 0.8, bulge=12)
    P("M -15 -20 Q 0 -30 15 -20 Q 14 14 0 52 Q -14 14 -15 -20 Z", t, 2.2, 1, bulge=18, shadow=1.3)
    line("M -14 -10 L -4 -7 M 13 2 L 4 4 M -10 14 L -3 16 M 7 24 L 1 26", 2, 105, b=0.3, edge=0.1, shadow=0.1)


def gauge(a=40, t=160):
    """Dial with its needle a degrees clockwise of vertical."""
    P("M -50 24 C -50 -52 50 -52 50 24 L 50 32 L -50 32 Z", t + 10, 2.2, 1, shadow=1.6)
    f = P("M -40 22 C -40 -39 40 -39 40 22 Z", 196, 1, 0.45, metal=0.5)
    P("M 0 22 L 26 -17 Q 40 -4 40 22 Z", 110, 0.6, 0.15, clip=f)
    for j in range(7):
        with place(0, 20, -75 + 25 * j):
            mark(box(-1.6, -40, 1.6, -33), 70)
    with place(0, 20, a):
        P([-3.6, 2, 0, -35, 3.6, 2], 70, 0.9, 0.35, shadow=0.7)
    bead(0, 21, 6.6)


def stall(t=165):
    """Market stall with a striped awning."""
    for x in (-38, 38):
        P(box(x - 3, -16, x + 3, 48), 140, 1.3, 0.85)
    P(box(-44, 18, 44, 44), t - 25, 1.7, 0.95, shadow=1.3)
    P(box(-47, 13, 47, 21), t + 20, 1.2, 0.7)
    for j in range(6):
        x = -48 + 16 * j
        P(f"M {x * 0.84} -44 L {(x + 16) * 0.84} -44 L {x + 16} -14 Q {x + 8} 0 {x} -14 Z", 205 if j % 2 else 108, 1.4, 0.7, bulge=6)
    P(rbox(-43, -49, 43, -42, 2), t + 15, 1.2, 0.7)


def apple(t=165):
    P("M 0 -20 C -12 -32 -38 -26 -36 4 C -34 30 -16 44 0 38 C 16 44 34 30 36 4 C 38 -26 12 -32 0 -20 Z", t, 2.6, 1, bulge=26, shadow=1.4)
    line("M 0 -20 Q 0 -34 7 -42", 4, 110, b=1, edge=0.6)
    P("M 4 -28 Q 14 -46 32 -40 Q 24 -24 4 -28 Z", 185, 1.3, 0.75, bulge=10)


def slate(t=90):
    P(rbox(-48, -36, 48, 36, 4), 165, 2, 1, shadow=1.5)
    P(box(-40, -28, 40, 28), t, 1.1, 0.5, metal=0.4)


def basket(t=155):
    line("M -30 -8 C -28 -52 28 -52 30 -8", 6, t + 15, b=1.6, edge=0.9, bulge=10)
    for x, y, r in ((-20, -10, 11), (2, -14, 13), (22, -10, 10)):
        P(oval(x, y, r), 185, 2, 0.7, bulge=22)
    P("M -44 -6 L 44 -6 L 34 40 L -34 40 Z", t, 1.8, 1, shadow=1.4, shade=lambda x, y: 26 * np.sign(np.sin(x * 0.52) * np.sin(y * 0.52)))
    P(rbox(-47, -11, 47, -1, 4), t + 28, 1.5, 0.8)


def safe(t=145):
    """Vault door."""
    P(rbox(-46, -46, 46, 46, 6), t - 15, 2.2, 1, shadow=1.6)
    P(oval(0, 0, 38), t + 22, 2.4, 0.9, bulge=12)
    P(oval(0, 0, 28), t - 25, 1.2, 0.45)
    for j in range(8):
        with place(0, 0, 45 * j):
            bead(0, -33, 2.8)
    for j in range(4):
        with place(0, 0, 45 * j + 20):
            P(caps(0, -20, 0, 20, 2.6), 190, 1.1, 0.6)
            bead(0, -20, 3.4)
            bead(0, 20, 3.4)
    P(oval(0, 0, 8.4), 200, 1.8, 0.6, bulge=12)


def chair(t=150):
    """Rocking chair facing right."""
    line("M -50 34 Q 0 58 50 34", 5.6, t + 15, b=1.6, edge=0.9, bulge=8)
    line("M -26 44 L -20 6 M 24 44 L 20 6", 5, t, b=1.4, edge=0.85)
    line("M -20 8 L -34 -50", 6, t + 10, b=1.6, edge=0.9)
    P([-37, -48, -28, -50, -18, -4, -26, -2], t - 30, 1.3, 0.6)
    P(rbox(-26, 2, 26, 11, 3), t + 25, 1.6, 0.9)
    line("M -26 -18 L 18 -18 L 20 4", 5, t + 18, b=1.4, edge=0.85)


def tablets(t=170):
    for x in (-25, 25):
        P(f"M {x - 23} 46 L {x - 23} -22 C {x - 23} -52 {x + 23} -52 {x + 23} -22 L {x + 23} 46 Z", t, 2.2, 1, shadow=1.5, shade=lambda x, y: 8 * np.sin(x * 0.4 + y * 0.2))
        rows(x - 14, x + 14, -20, 5, 12.5, 84, 2.2, 0.75)


def pipe_valve(t=155):
    """Waste pipe with a hand wheel, open end to the right pointing down."""
    P("M -52 -12 L 12 -12 Q 38 -12 38 14 L 38 20 L 14 20 L 14 14 Q 14 12 10 12 L -52 12 Z", t, 2.1, 1, shade=lambda x, y: 34 * np.cos(np.where(x < 12, y, x - 26) / 12 * 1.9 + 0.75), shadow=1.4)
    P(rbox(10, 16, 42, 26, 3), t + 28, 1.5, 0.8)
    P(rbox(-34, -16, -24, 16, 3), t + 25, 1.4, 0.7)
    P(box(-10, -28, -4, -10), t + 5, 1.1, 0.7)
    P(rbox(-14, -15, 0, -9, 2), t + 25, 1, 0.5)
    line(oval(-7, -34, 19, 7), 4.8, 195, b=1.4, edge=0.85, bulge=10)
    line("M -24 -34 L 10 -34", 3, 185, b=0.8, edge=0.5)


def cloche(t=175):
    """Reception bell."""
    P(rbox(-46, 30, 46, 42, 5), 128, 1.9, 1, shadow=1.4)
    P("M -40 28 C -40 -32 40 -32 40 28 Z", t, 2.4, 1, bulge=20, shadow=1.4, shade=cyl(0, 40, 30))
    P(rbox(-43, 24, 43, 32, 3), t + 18, 1.4, 0.7)
    P(box(-3, -26, 3, -14), t - 10, 1, 0.7)
    P(rbox(-11, -33, 11, -24, 4), t + 22, 1.5, 0.85)
    for s in (-1, 1):
        for a in (30, 52):
            with place(0, 10, a * s):
                P(caps(0, -56, 0, -47, 2), 200, 0.8, 0.6)


def sewing(t=140):
    """Sewing machine facing left."""
    P(rbox(-48, 32, 48, 46, 3), t + 15, 1.8, 1, shadow=1.3)
    P("M -44 -26 L 26 -26 Q 40 -26 40 -10 L 40 34 L 18 34 Q 22 2 8 -2 L -26 -2 L -28 8 L -44 8 Z", t, 2.2, 1, bulge=10, shadow=1.4)
    line("M -36 8 L -36 32", 3, 205, b=0.8, edge=0.6)
    P(rbox(-42, 14, -30, 19, 2), 190, 1, 0.5)
    wheel_spoked(44, -12, 13, 6)
    at(spool, -6, -36, 0.22)
    line("M -36 -20 L 16 -20", 1.8, 200, b=0.5, edge=0.2, shadow=0.2)

