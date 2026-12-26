"""Embossed EoaNBR bronze material and 5x antialiased drawing primitives."""

import re
from contextlib import contextmanager
from math import cos, pi, radians, sin

import aggdraw
import numpy as np
from PIL import Image, ImageFilter
from scipy.ndimage import distance_transform_edt as edt
from scipy.ndimage import gaussian_filter as blur

S = 5
D = 128 * S
Y, X = (np.indices((D, D), dtype="f") + 0.5) / S
rng = np.random.default_rng(6001)


def noise(x, y):
    a = rng.normal(size=(max(2, round(128 / y)), max(2, round(128 / x)))).astype("f")
    return np.array(Image.fromarray(a).resize((D, D), 3))


grit = (
    noise(0.29, 0.29) * 4
    + noise(0.86, 0.7) * 3
    + noise(2, 1.6) * 3.8
    + noise(4, 4) * 4.5
    + noise(8, 8) * 4
    + noise(0.32, 3) * 2
)
smear = noise(0.82, 6) * 2.3 + noise(2.3, 14) * 3 + noise(6, 24) * 5
T = np.eye(3)


@contextmanager
def place(x=0, y=0, rot=0, sx=1, sy=None, ox=0, oy=0):
    global T
    if sy is None:
        sy = sx
    old = T
    c, s = cos(radians(rot)), sin(radians(rot))
    T = (
        T
        @ np.array([[sx * c, -sy * s, x], [sx * s, sy * c, y], [0, 0, 1]])
        @ np.array([[1, 0, -ox], [0, 1, -oy], [0, 0, 1]])
    )
    try:
        yield
    finally:
        T = old


def point(x, y):
    a, b, _ = T @ [x, y, 1]
    return a * S, b * S


def mask(path, w=0):
    im = Image.new("L", (D, D))
    g = aggdraw.Draw(im)
    p = aggdraw.Path()
    if not isinstance(path, str):
        path = "M " + " ".join(f"{v:.6f}" for v in path) + " Z"
    # Reject unsupported commands instead of silently changing the silhouette.
    pattern = r"[MLCQZ]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?"
    tok = re.findall(pattern, path)
    if re.sub(pattern, "", path).replace(",", "").strip() or tok[:1] != ["M"]:
        raise ValueError(f"Expected an absolute M/L/Q/C/Z path: {path}")
    k = 0
    while k < len(tok):
        if tok[k].isalpha():
            mode = tok[k]
            k += 1
        if mode == "Z":
            if k < len(tok) and tok[k] != "M":
                raise ValueError("Start the next subpath with M")
            p.close()
            continue

        def pair():
            nonlocal k
            k += 2
            return point(float(tok[k - 2]), float(tok[k - 1]))

        if mode == "M":
            last = pair()
            p.moveto(*last)
            mode = "L"
        elif mode == "L":
            last = pair()
            p.lineto(*last)
        elif mode == "C":
            q, r, last = pair(), pair(), pair()
            p.curveto(*q, *r, *last)
        elif mode == "Q":
            q, r = np.array(pair()), np.array(pair())
            p.curveto(*((last + 2 * q) / 3), *((r + 2 * q) / 3), *r)
            last = r
    if w:
        g.path(p, aggdraw.Pen("white", w * S * abs(np.linalg.det(T)) ** 0.5))
    else:
        g.path(p, aggdraw.Brush("white"))
    g.flush()
    return np.array(im) > 112


def oval(x, y, a, b=None):
    if b is None:
        b = a
    u, v = a * 0.552285, b * 0.552285
    return f"M {x + a} {y} C {x + a} {y + v} {x + u} {y + b} {x} {y + b} {x - u} {y + b} {x - a} {y + v} {x - a} {y} {x - a} {y - v} {x - u} {y - b} {x} {y - b} {x + u} {y - b} {x + a} {y - v} {x + a} {y} Z"


def star(x, y, r, n=5, ratio=0.44, phase=-90):
    return [
        k
        for j in range(n * 2)
        for k in (
            x + r * (ratio if j % 2 else 1) * cos(radians(phase) + pi * j / n),
            y + r * (ratio if j % 2 else 1) * sin(radians(phase) + pi * j / n),
        )
    ]


def paint(
    p,
    t=156,
    b=1.1,
    edge=0.55,
    w=0,
    shade=None,
    clip=None,
    shadow=0.65,
    metal=1,
    bulge=0,
):
    """Layer a face or stroke. Return its high-resolution boolean mask for clipping."""
    m = mask(p, w) if not isinstance(p, np.ndarray) else p
    if clip is not None:
        m = m & clip
    box = Image.fromarray(m).getbbox()
    if not box:
        return m
    a, k, c, bottom = box
    sl = np.s_[max(0, k - 22) : bottom + 22, max(0, a - 22) : c + 22]
    z = m[sl]
    dst = base[sl]
    d = edt(z).astype("f") / S - 0.09
    if shadow or edge:
        ds = edt(~z).astype("f") / S
    if shadow:
        cast = np.roll(
            np.exp(-ds / (shadow + 0.15)),
            (round(shadow * S), round(shadow * S * 0.28)),
            axis=(0, 1),
        )
        dst *= 1 - 0.43 * cast
        dst[(ds < edge) & (dst > 0)] *= 0.38
    if edge:
        dst[(dst == 0) & (ds <= edge * 0.58)] = 6
    # Custom shading uses local coordinates. Reflections stay in screen space.
    R = np.linalg.inv(T)
    x = R[0, 0] * X[sl] + R[0, 1] * Y[sl] + R[0, 2]
    y = R[1, 0] * X[sl] + R[1, 1] * Y[sl] + R[1, 2]
    u = X[sl] + 0.28 * Y[sl] + smear[sl] * 0.075
    gloss = (
        12 * np.cos(u * 0.176)
        + 9 * np.sin(u * 0.32)
        + 19 * np.maximum(0, np.cos(u * 0.32)) ** 8
        + smear[sl] * 0.65
    )
    light = t + (60 - Y[sl]) * 0.34 + (64 - X[sl]) * 0.17 + metal * gloss + grit[sl]
    if shade is not None:
        light += shade(x, y)
    if b:
        # The gradient of the interior distance field gives the bevel normal.
        dd = blur(d, 0.45 * S)
        gy, gx = np.gradient(dd * S)
        direct = gx * 0.62 + gy * 0.82
        rim = np.clip(1.4 - d / max(b, 0.01), 0, 1)
        light += rim * (direct * 63 + 6) + np.maximum(0, direct) ** 4 * rim * 25
        if bulge:
            light += bulge * direct
        light -= np.clip(1 - (d - 0.05) / 0.26, 0, 1) * 33
    dst[z] = np.clip(light[z], 10, 275)
    return m


P = paint


def line(p, width, t=173, **kw):
    return P(p, t, w=width, **kw)


def mark(p, t=183, clip=None, w=0):
    return P(p, t, 0.18, 0, w, clip=clip, shadow=0, metal=0.55)


def bead(x, y, r, t=182):
    P(oval(x, y, r), t, r * 0.56, 0.32, bulge=24, shadow=r * 0.24)


def render(draw):
    """Rasterize one design on a fresh canvas. Drawing calls share canvas state."""
    global base
    base = np.zeros((D, D), "f")
    draw()
    if not np.any(base):
        raise ValueError(f"{draw.__name__} drew an empty canvas")
    a = base > 0
    outline = edt(~a) / S
    op = np.where(a, 1, np.clip((0.86 - outline) * 2, 0, 1) * 0.87)
    op = np.maximum(op, 0.68 * np.roll(blur(a.astype("f"), S * 1.48), S, axis=0))
    v = base
    pal = np.array(
        [
            [0, 0, 0, 0],
            [8, 21, 15, 12],
            [34, 60, 36, 23],
            [73, 102, 68, 47],
            [110, 141, 101, 75],
            [145, 175, 139, 109],
            [175, 201, 170, 138],
            [200, 221, 197, 163],
            [223, 238, 222, 189],
            [241, 253, 242, 213],
            [265, 255, 254, 235],
        ]
    )
    rgb = np.stack([np.interp(v, pal[:, 0], channel) for channel in pal.T[1:]], axis=-1)
    fire = (
        np.clip((Y - 76) / 49, 0, 1)
        * np.clip((v - 50) / 86, 0, 1)
        * np.maximum(0, np.sin(0.08 * X + Y * 0.03)) ** 2
    )
    rgb += fire[:, :, None] * [22, 6, -9]
    im = Image.fromarray(np.dstack([rgb, op * 255]).clip(0, 255).astype("uint8"))
    im = im.resize((128, 128), Image.Resampling.LANCZOS)
    r, g, b, a = im.split()
    im = Image.merge(
        "RGBA", (*(c.filter(ImageFilter.UnsharpMask(1, 49, 3)) for c in (r, g, b)), a)
    )
    return im
