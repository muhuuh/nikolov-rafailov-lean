"""Recreate the two pictures. Python 3 and Pillow. No Lean dependency."""
from functools import lru_cache
import cmath
import math
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
W, H = 1152, 744
BG, PANEL, INK, SOFT, GRID = "#0e1728", "#152238", "#f0f5ff", "#adbed7", "#2a3c56"
GREEN, ORANGE, BLUE = "#1fa88f", "#d0812a", "#5b8def"
ROOT = [cmath.exp(2j * math.pi * k / 3) for k in range(3)]
EQUAL = ROOT
MOVED = [cmath.exp(1j * math.pi / 12), ROOT[1], ROOT[2]]      # one corner moved by 15 degrees


def fourth(points, angle, radius=2):
    """Sum of the fourth powers of the distances from a point of the test circle to the three points."""
    z = radius * cmath.exp(1j * angle)
    return sum(abs(z - a) ** 4 for a in points)


assert all(abs(fourth(EQUAL, t / 10) - 99) < 1e-9 for t in range(63))


@lru_cache(None)
def font(size, bold):
    for name in (os.getenv("FONT_BOLD" if bold else "FONT_REGULAR"),
                 "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf",
                 "segoeuib.ttf" if bold else "segoeui.ttf"):
        if name:
            try:
                return ImageFont.truetype(name, size)
            except OSError:
                pass
    raise RuntimeError("Set FONT_REGULAR and FONT_BOLD to TrueType font paths.")


class Canvas:
    k = 2                                      # draw at double size, then reduce

    def __init__(self, title, subtitle):
        self.im = Image.new("RGB", (self.k * W, self.k * H), BG)
        self.d = ImageDraw.Draw(self.im)
        self.label(46, 51, title, 34, INK, True)
        self.label(47, 99, subtitle, 20, SOFT)
        k = self.k
        self.d.rounded_rectangle((k * 28, k * 134, k * (W - 28), k * (H - 22)), radius=k * 18, fill=PANEL, outline=GRID, width=k * 2)

    def label(self, x, y, msg, size, color=INK, bold=False, anchor="lm"):
        self.d.text((self.k * x, self.k * y), msg, font=font(self.k * size, bold), anchor=anchor, fill=color)

    def line(self, points, color, width):
        self.d.line([(self.k * x, self.k * y) for x, y in points], fill=color, width=round(self.k * width), joint="curve")

    def dot(self, x, y, r, color, outline=PANEL):
        k = self.k
        self.d.ellipse((k * (x - r), k * (y - r), k * (x + r), k * (y + r)), fill=color, outline=outline, width=k * 2)

    def ring(self, x, y, r, color, width=2):
        k = self.k
        self.d.ellipse((k * (x - r), k * (y - r), k * (x + r), k * (y + r)), outline=color, width=k * width)

    def done(self):
        return self.im.resize((W, H), Image.LANCZOS)


def walk(t, whole=False):
    """One frame: a point walks around the circle, t between 0 and 1. With whole=True the curves are drawn to the end."""
    c = Canvas("Walk around the circle and add up fourth powers",
               "Sum of the fourth powers of the distances to three points")
    angle = 2 * math.pi * t
    left, right, up, down, lo, hi = 500, 1080, 190, 640, 80, 120
    xpos = lambda s: left + s * (right - left)
    ypos = lambda v: down - (v - lo) / (hi - lo) * (down - up)
    for points, color, name, cy in ((EQUAL, GREEN, "equilateral|triangle", 284), (MOVED, ORANGE, "one corner|moved by 15°", 566)):
        cx, unit = 176, 52
        put = lambda z: (cx + unit * z.real, cy - unit * z.imag)
        c.ring(cx, cy, 2 * unit, "#6d82a3")
        z = put(2 * cmath.exp(1j * angle))
        c.line([put(p) for p in points] + [put(points[0])], color, 3)
        for p in points:
            c.line([z, put(p)], "#8ea3c2", 1.5)
        for p in points:
            c.dot(*put(p), 7, color)
        c.dot(cx, cy, 3, "#6d82a3")
        c.dot(*z, 9, INK)
        c.label(306, cy - 28, f"{fourth(points, angle):.1f}", 34, color, True)
        for i, part in enumerate(name.split("|")):
            c.label(306, cy + 10 + 25 * i, part, 18, SOFT)
    for v in range(lo, hi + 1, 10):
        c.line([(left, ypos(v)), (right, ypos(v))], GRID, 1)
        c.label(left - 12, ypos(v), str(v), 18, SOFT, anchor="rm")
    for q in range(0, 361, 90):
        c.label(xpos(q / 360), down + 26, f"{q}°", 18, SOFT, anchor="mm")
    c.label((left + right) / 2, down + 56, "position on the circle", 18, SOFT, anchor="mm")
    c.label(left, up - 28, "sum of the fourth powers", 18, SOFT)
    c.line([(xpos(t), up), (xpos(t), down)], "#556983", 1)
    end = 1 if whole else t
    n = max(1, round(end * 360))
    for points, color in ((MOVED, ORANGE), (EQUAL, GREEN)):
        c.line([(xpos(end * i / n), ypos(fourth(points, 2 * math.pi * end * i / n))) for i in range(n + 1)], color, 4)
        c.dot(xpos(t), ypos(fourth(points, angle)), 8, color)
    return c.done()


def Q(N, k, x):
    m = N - 1
    return sum(math.comb(m, p) * math.comb(m, p + k) * x ** p for p in range(m - k + 1))


def pair(N, a, b):
    """The function P of the proof, for two points with squared distances exp(a) < exp(b) from the centre."""
    m, tau = N - 1, b - a
    Y = [m / 2] + [((k - m) / 2 * tau + math.log(Q(N, k, math.exp(b))) - math.log(Q(N, k, math.exp(a)))) / tau if tau else 0
                   for k in range(1, N)]
    return lambda t: N * math.cosh(tau * m / 2) + 2 * sum((N - k) * math.cosh(tau * Y[k]) * math.cos(k * t) for k in range(1, N))


def pairs():
    """Still picture: the contribution of one pair of points as a function of the angle between them, N = 12."""
    c = Canvas("Two points at different distances never cancel",
               "Contribution P of one pair of points, for every angle between them (n = 12, nearer point on the circle)")
    N, left, right, up, down, hi = 12, 120, 800, 190, 640, 30
    xpos = lambda q: left + q / 180 * (right - left)
    ypos = lambda v: down - v / hi * (down - up)
    for v in range(0, hi + 1, 10):
        c.line([(left, ypos(v)), (right, ypos(v))], GRID if v else "#8ea3c2", 1 if v else 2)
        c.label(left - 12, ypos(v), str(v), 18, SOFT, anchor="rm")
    for q in range(0, 181, 30):
        c.label(xpos(q), down + 26, f"{q}°", 18, SOFT, anchor="mm")
    c.label((left + right) / 2, down + 56, "angle between the two points, seen from the centre", 18, SOFT, anchor="mm")
    lowest = []
    for ratio, color, name in ((1, BLUE, "equal distances"), (1.1, GREEN, "10 % farther out"), (1.15, ORANGE, "15 % farther out")):
        f = pair(N, 0, 2 * math.log(ratio))
        pts, seg = [(q / 4, f(math.radians(q / 4))) for q in range(721)], []
        lowest.append(min(v for _, v in pts))
        for q, v in pts:
            if v <= hi:
                seg.append((xpos(q), ypos(max(v, 0))))
        c.line(seg, color, 3.5)
        y = {1: 520, 1.1: 400, 1.15: 280}[ratio]
        c.d.rounded_rectangle((2 * 842, 2 * (y - 26), 2 * 848, 2 * (y + 30)), radius=6, fill=color)
        c.label(862, y - 12, name, 20, INK, True)
        c.label(862, y + 16, "touches zero" if ratio == 1 else f"never below {math.floor(10 * lowest[-1]) / 10:g}", 18, SOFT)
    print("smallest values", lowest)
    return c.done()


if __name__ == "__main__":
    pairs().save(HERE / "pairs.png")
    last = walk(1)
    walk(250 / 360, whole=True).save(HERE / "walk.png")
    count = 96
    frames = [walk(i / count) for i in range(1, count)] + [last]
    palette = last.quantize(128, dither=Image.Dither.NONE)
    frames = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in frames]
    frames[0].save(HERE / "walk.gif", save_all=True, append_images=frames[1:],
                   duration=[70] * (count - 1) + [2600], loop=0, optimize=False)
