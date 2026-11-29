#!/usr/bin/env python3
"""Redraws the art for levels 1-3 (house / park / river): backdrops and tiles only.

Usage:  python3 tools/gen_level_art.py          (needs Pillow)
Output: backdrop/{house,park,river}.png (720x144), ground/road tiles for all three, water and bridge for the river

Drawn at 2x (24 px tiles, 360x72 backdrops) so the detail matches the boss arenas. Touches nothing else.
"""
import math
import os
import random
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "main", "resources", "assets", "textures")
K = 2
T = 24
BAYER = ((0, 2), (3, 1))


def hx(s, a=255):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), a)


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


def shade(c, f):
    return tuple(max(0, min(255, int(c[i] * f))) for i in range(3)) + (255,)


def save(name, im):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    im.resize((im.width * K, im.height * K), Image.NEAREST).save(path)


def new(w, h, fill=(0, 0, 0, 0)):
    im = Image.new("RGBA", (w, h), fill)
    return im, im.load(), ImageDraw.Draw(im)


def dgrad(px, w, y0, y1, top, bottom, steps=7):
    """Vertical gradient in a few bands with ordered dithering between them."""
    for y in range(y0, y1):
        t = (y - y0) / max(1, y1 - y0 - 1) * (steps - 1)
        lo = int(t)
        frac = t - lo
        for x in range(w):
            hi = frac > (BAYER[y % 2][x % 2] + 0.5) / 4
            px[x, y] = mix(top, bottom, min(steps - 1, lo + (1 if hi else 0)) / (steps - 1))


def noise(px, w, h, base, seed, n, y0=0, spread=(0.9, 1.1)):
    rnd = random.Random(seed)
    for _ in range(n):
        x, y = rnd.randrange(w), y0 + rnd.randrange(max(1, h - y0))
        px[x, y] = shade(base, spread[0] if rnd.random() < .5 else spread[1])


# ----------------------------------------------------------------------------- shared scenery pieces

def cloud(d, x, y, w, top="#ffffff", under="#e4daf2"):
    for dx, dy, rx, ry in ((0, 3, w * .32, 4), (w * .28, 0, w * .3, 5), (w * .55, 2, w * .32, 4), (w * .2, 4, w * .6, 3)):
        d.ellipse([x + dx - rx + w * .2, y + dy - ry + 3, x + dx + rx + w * .2, y + dy + ry + 3], fill=hx(under))
    for dx, dy, rx, ry in ((0, 2, w * .32, 4), (w * .28, -1, w * .3, 5), (w * .55, 1, w * .32, 4)):
        d.ellipse([x + dx - rx + w * .2, y + dy - ry + 2, x + dx + rx + w * .2, y + dy + ry + 2], fill=hx(top))


def hills(px, w, base, amp, per, phase, col, hi=None, floor=48):
    for x in range(w):
        y = int(base + amp * math.sin(x / per + phase) + amp * .5 * math.sin(x / (per * .43) + phase * 2))
        for yy in range(y, floor):
            px[x, yy] = col
        if hi:
            px[x, y] = hi


def skyline(d, w, base, seed, col, lit, tall=14):
    rnd = random.Random(seed)
    x = 0
    while x < w:
        bw, bh = rnd.randrange(5, 10), rnd.randrange(6, tall)
        d.rectangle([x, base - bh, x + bw, base], fill=col)
        d.line([(x, base - bh), (x + bw, base - bh)], fill=shade(col, 1.12))
        for wy in range(base - bh + 2, base - 1, 3):
            for wx in range(x + 1, x + bw - 1, 3):
                if rnd.random() < .45:
                    d.point((wx, wy), fill=lit)
        x += bw + rnd.randrange(0, 3)


def canopy(d, x, y, r, pal):
    """Round cluster of lobes: outline, dark base, light body, shine (like the boss-arena trees)."""
    fill, out, hi = pal
    dark = shade(fill, .82)
    lobes = [(-.62 * r, .1 * r, .78 * r), (.62 * r, .1 * r, .78 * r), (0, -.5 * r, .95 * r), (-.2 * r, .45 * r, .8 * r), (.25 * r, .4 * r, .7 * r)]
    for dx, dy, rr in lobes:
        d.ellipse([x + dx - rr - 1, y + dy - rr - 1, x + dx + rr + 1, y + dy + rr + 1], fill=out)
    for dx, dy, rr in lobes:
        d.ellipse([x + dx - rr, y + dy - rr, x + dx + rr, y + dy + rr], fill=dark)
    for dx, dy, rr in lobes:
        d.ellipse([x + dx - rr, y + dy - rr, x + dx + rr - 2, y + dy + rr - 2], fill=fill)
    for dx, dy, rr in lobes[:3]:
        d.ellipse([x + dx - rr * .5, y + dy - rr * .6, x + dx - rr * .1, y + dy - rr * .2], fill=hi)
    d.point((int(x + .5 * r), int(y - .1 * r)), fill=hi)


def trunk(d, x, y0, y1, w=2, col="#8a6a7a"):
    d.rectangle([x - w // 2, y0, x + w // 2, y1], fill=hx(col), outline=hx("#5a4470"))
    d.line([(x - w // 2 + 1, y0), (x - w // 2 + 1, y1)], fill=shade(hx(col), 1.2))


def tree(d, x, y, r, pal, tall=7):
    trunk(d, x, y + int(r * .5), y + int(r * .5) + tall)
    canopy(d, x, y, r, pal)


def bush(d, x, y, r, pal):
    canopy(d, x, y, r, pal)


def fence(d, x0, x1, y, h=6, col="#fbf9ff", sh="#cfc6e4", line="#9a8cb8"):
    d.line([(x0, y - h + 2), (x1, y - h + 2)], fill=hx(sh))
    d.line([(x0, y - 2), (x1, y - 2)], fill=hx(sh))
    for x in range(x0, x1, 4):
        d.rectangle([x, y - h + 1, x + 2, y], fill=hx(col), outline=hx(line))
        d.point((x + 1, y - h), fill=hx(col))
        d.line([(x + 2, y - h + 2), (x + 2, y - 1)], fill=hx(sh))


def lamp(d, x, y, glow=True):
    d.rectangle([x, y - 14, x + 1, y], fill=hx("#5a4470"))
    d.rectangle([x - 2, y - 18, x + 3, y - 14], fill=hx("#fff2a8"), outline=hx("#5a4470"))
    d.line([(x - 1, y - 17), (x + 2, y - 17)], fill=hx("#ffffff"))
    d.rectangle([x - 3, y - 20, x + 4, y - 19], fill=hx("#5a4470"))
    d.rectangle([x - 1, y, x + 2, y + 1], fill=hx("#3a2a50"))


def flowers(d, x, y, n, seed, cols=("#ff9ec8", "#fff2a8", "#ffffff", "#c8a8ff")):
    rnd = random.Random(seed)
    for _ in range(n):
        fx, fy = x + rnd.randrange(-6, 7), y + rnd.randrange(-2, 3)
        d.point((fx, fy + 1), fill=hx("#4cae6a"))
        d.point((fx, fy), fill=hx(rnd.choice(cols)))


def puff(d, x, y, r, cols):
    d.ellipse([x - r, y - r + 1, x + r, y + r + 1], fill=cols[2])
    d.ellipse([x - r, y - r, x + r - 1, y + r - 1], fill=cols[0])
    d.ellipse([x - r + 1, y - r + 1, x - 1, y - 1], fill=cols[1])


# ----------------------------------------------------------------------------- level 1: houses

def home(d, x, base, w, h, wall, roof, kind=0):
    OL = hx("#6a5a8a")
    wl = hx(wall)
    top = base - h
    d.rectangle([x, top, x + w, base], fill=wl, outline=OL)
    d.rectangle([x + w - 3, top + 1, x + w - 1, base - 1], fill=shade(wl, .88))
    for yy in range(top + 3, base - 1, 3):
        d.line([(x + 1, yy), (x + w - 4, yy)], fill=shade(wl, 1.06))
    rf = hx(roof)
    d.polygon([(x - 3, top + 1), (x + w // 2, top - w // 2 - 1), (x + w + 3, top + 1)], fill=OL)
    d.polygon([(x - 2, top), (x + w // 2, top - w // 2), (x + w + 2, top)], fill=rf)
    apex = top - w // 2
    for yy in range(apex + 3, top, 3):
        hw = (w / 2 + 2) * (yy - apex) / (w / 2) - 2
        d.line([(x + w // 2 - hw, yy), (x + w // 2 + hw, yy)], fill=shade(rf, .82))
    d.line([(x + w // 2 - 1, top - w // 2 + 1), (x - 1, top - 1)], fill=shade(rf, 1.18))
    d.line([(x - 1, top), (x + w + 1, top)], fill=shade(rf, .7))
    if kind == 0:
        cx = x + w - 5
        d.rectangle([cx, top - w // 2 + 1, cx + 3, top - 2], fill=hx("#b87a6a"), outline=OL)
        d.rectangle([cx - 1, top - w // 2, cx + 4, top - w // 2 + 1], fill=hx("#8a5a58"), outline=OL)
        puff(d, cx + 5, top - w // 2 - 4, 2, (hx("#ffffff"), hx("#f4eefa"), hx("#d8cce8")))
        puff(d, cx + 8, top - w // 2 - 8, 3, (hx("#ffffff"), hx("#f4eefa"), hx("#d8cce8")))
    glass, glass_hi = hx("#9ad1f2"), hx("#d8f0ff")
    wins = [x + 3, x + w - 8] if w >= 20 else [x + 2]
    wy = top + 5 if h < 20 else top + 4
    for wx in wins:
        d.rectangle([wx - 1, wy - 1, wx + 5, wy + 6], fill=hx("#fbf9ff"), outline=OL)
        d.rectangle([wx, wy, wx + 4, wy + 5], fill=glass)
        d.line([(wx, wy), (wx + 3, wy)], fill=glass_hi)
        d.line([(wx + 2, wy), (wx + 2, wy + 5)], fill=hx("#fbf9ff"))
        d.line([(wx, wy + 2), (wx + 4, wy + 2)], fill=hx("#fbf9ff"))
        d.rectangle([wx - 1, wy + 7, wx + 5, wy + 8], fill=hx("#9b6a7a"), outline=OL)
        for fx, c in ((wx, "#ff9ec8"), (wx + 2, "#fff2a8"), (wx + 4, "#ff9ec8")):
            d.point((fx, wy + 7), fill=hx(c))
    if h >= 20:
        for wx in wins:
            d.rectangle([wx - 1, base - 9, wx + 5, base - 3], fill=hx("#fbf9ff"), outline=OL)
            d.rectangle([wx, base - 8, wx + 4, base - 4], fill=glass)
    dx = x + w // 2 - 2
    if h >= 20:
        dx = x + w // 2 - 2
    d.rectangle([dx - 1, base - 9, dx + 5, base], fill=OL)
    d.rectangle([dx, base - 8, dx + 4, base], fill=hx("#9b5a6a"))
    d.line([(dx + 1, base - 7), (dx + 1, base)], fill=hx("#b8707e"))
    d.point((dx + 3, base - 4), fill=hx("#ffe28a"))
    d.rectangle([dx - 2, base, dx + 6, base + 1], fill=hx("#cfc6e4"))


def mailbox(d, x, y):
    d.rectangle([x, y - 6, x + 1, y], fill=hx("#8a6a7a"))
    d.rectangle([x - 2, y - 10, x + 3, y - 6], fill=hx("#e8808a"), outline=hx("#6a5a8a"))
    d.line([(x - 1, y - 9), (x + 2, y - 9)], fill=hx("#ffc2c8"))
    d.rectangle([x + 3, y - 12, x + 3, y - 9], fill=hx("#fff2a8"))


def backdrop_house():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 46, hx("#b4dcff"), hx("#fdeef6"))
    d.ellipse([262, 6, 280, 24], fill=hx("#fff6d8"))
    d.ellipse([264, 8, 278, 22], fill=hx("#fffbe8"))
    for cx, cy, cw in ((22, 8, 30), (96, 16, 24), (178, 6, 34), (300, 14, 26)):
        cloud(d, cx, cy, cw)
    skyline(d, W, 40, 11, hx("#c2b8dc"), hx("#fbefb8"), 14)
    hills(px, W, 40, 2, 22, .8, hx("#cdeccf"), hx("#e0f6e0"), 52)
    TEAL = (hx("#63d3d0"), hx("#3aa5ae"), hx("#b4f4f0"))
    for x in range(-2, W + 8, 17):
        canopy(d, x, 44 + (x * 7) % 3, 8, (hx("#58c3c8"), hx("#3a9aa6"), hx("#a8ece8")))
    d.rectangle([0, 52, W, 72], fill=hx("#d4f2d8"))
    noise(px, W, H, hx("#d4f2d8"), 4, 160, y0=52)
    specs = [(10, 62, 24, 16, "#fbe6c4", "#e8808a", 0), (58, 62, 22, 14, "#d6ecfb", "#7aa8e0", 1),
             (104, 62, 26, 22, "#fde0e8", "#c8a8ff", 0), (152, 62, 22, 15, "#fff2c8", "#e8808a", 1),
             (198, 62, 26, 16, "#dcf4dc", "#7aa8e0", 0), (246, 62, 22, 14, "#fbe6c4", "#c8a8ff", 1),
             (292, 62, 26, 20, "#fde0e8", "#e8808a", 0)]
    for x, base, w, h, wall, roof, kind in specs:
        home(d, x, base, w, h, wall, roof, kind)
    for x in (6, 100, 148, 242, 332):
        bush(d, x + 2, 61, 4, (hx("#6ed39a"), hx("#3a9a6e"), hx("#b8f4d0")))
    gaps = [(x + w // 2 - 8, x + w // 2 + 9) for x, _, w, _, _, _, _ in specs]
    edges = [0] + [v for g in gaps for v in g] + [W]
    for i in range(0, len(edges), 2):
        if edges[i + 1] - edges[i] > 4:
            fence(d, edges[i] + 1, edges[i + 1] - 1, 69)
    for (g0, g1), (x, base, w, h, _, _, _) in zip(gaps, specs):  # front walks, so every door is reachable
        dx = x + w // 2 - 2  # same column as the house door (dx-1..dx+5, brown dx..dx+4)
        d.rectangle([dx - 1, base + 2, dx + 5, 71], fill=hx("#e4d8dc"))
        d.line([(dx - 1, base + 2), (dx - 1, 71)], fill=hx("#cfc4d4"))
        d.line([(dx + 5, base + 2), (dx + 5, 71)], fill=hx("#cfc4d4"))
        for yy in range(base + 4, 71, 3):
            d.line([(dx, yy), (dx + 4, yy)], fill=hx("#cfc4d4"))
        for gx in (g0, g1 - 1):
            d.rectangle([gx - 1, 64, gx, 70], fill=hx("#fbf9ff"), outline=hx("#9a8cb8"))
    mailbox(d, 82, 69)
    mailbox(d, 268, 69)
    lamp(d, 140, 70)
    lamp(d, 238, 70)
    flowers(d, 30, 70, 8, 1)
    flowers(d, 190, 70, 8, 2)
    flowers(d, 320, 70, 8, 3)
    return im


# ----------------------------------------------------------------------------- level 2: park without trees

def stump(d, x, y, r=5):
    OL = hx("#5a4470")
    d.rectangle([x - r, y - 6, x + r, y], fill=hx("#a07a82"), outline=OL)
    d.line([(x - r + 1, y - 5), (x - r + 1, y - 1)], fill=hx("#c49aa0"))
    d.line([(x + r - 1, y - 5), (x + r - 1, y - 1)], fill=hx("#7a5a64"))
    for rx in (x - 2, x + 1):
        d.line([(rx, y - 4), (rx, y - 1)], fill=hx("#8a6a72"))
    d.ellipse([x - r - 1, y - 9, x + r + 1, y - 4], fill=OL)
    d.ellipse([x - r, y - 8, x + r, y - 5], fill=hx("#f0d2a8"))
    d.ellipse([x - r + 2, y - 7, x + r - 2, y - 6], fill=hx("#dcb888"))
    d.point((x, y - 7), fill=hx("#b8926a"))
    d.line([(x - r - 1, y), (x - r - 3, y + 1)], fill=OL)
    d.line([(x + r + 1, y), (x + r + 3, y + 1)], fill=OL)


def bench(d, x, y):
    OL = hx("#5a4470")
    d.rectangle([x, y - 7, x + 13, y - 5], fill=hx("#d9a08a"), outline=OL)
    d.rectangle([x, y - 4, x + 13, y - 2], fill=hx("#e8b89a"), outline=OL)
    d.line([(x + 1, y - 4), (x + 12, y - 4)], fill=hx("#f6d4b8"))
    for lx in (x + 1, x + 11):
        d.rectangle([lx, y - 1, lx + 1, y + 1], fill=OL)


def pond(d, x, y, w, h):
    OL = hx("#5a7aa8")
    d.ellipse([x - 1, y - 1, x + w + 1, y + h + 1], fill=hx("#e8d4b8"))
    d.ellipse([x, y, x + w, y + h], fill=OL)
    d.ellipse([x + 1, y + 1, x + w - 1, y + h - 1], fill=hx("#8fd0e8"))
    d.ellipse([x + 3, y + 2, x + w - 4, y + h - 3], fill=hx("#a8e0f4"))
    for rx, ry in ((x + 6, y + 4), (x + w - 12, y + h - 5)):
        d.line([(rx, ry), (rx + 4, ry)], fill=hx("#e8f8ff"))
    for lx, ly in ((x + w // 2 - 6, y + 3), (x + w // 2 + 5, y + h - 6)):
        d.ellipse([lx, ly, lx + 4, ly + 2], fill=hx("#5ac88a"), outline=hx("#3a9a6e"))
        d.point((lx + 2, ly), fill=hx("#ff9ec8"))
    for ex, ey in ((x + w - 12, y + 3),):
        d.ellipse([ex, ey, ex + 4, ey + 3], fill=hx("#fff2a8"), outline=hx("#d8a850"))
        d.point((ex + 4, ey + 1), fill=hx("#ff9a58"))


def swings(d, x, y):
    OL = hx("#5a4470")
    for sx in (x, x + 18):
        d.line([(sx, y - 14), (sx + 3, y)], fill=OL, width=1)
        d.line([(sx + 6, y - 14), (sx + 3, y)], fill=OL, width=1)
    d.rectangle([x, y - 15, x + 24, y - 14], fill=hx("#e8808a"), outline=OL)
    for sx in (x + 8, x + 15):
        d.line([(sx, y - 13), (sx, y - 4)], fill=hx("#9a8cb8"))
        d.line([(sx + 3, y - 13), (sx + 3, y - 4)], fill=hx("#9a8cb8"))
        d.rectangle([sx - 1, y - 4, sx + 4, y - 3], fill=hx("#ffd86a"), outline=OL)


def sign(d, x, y):
    OL = hx("#5a4470")
    d.rectangle([x + 4, y - 8, x + 5, y], fill=hx("#8a6a7a"))
    d.rectangle([x - 2, y - 15, x + 11, y - 8], fill=hx("#f0d2a8"), outline=OL)
    d.line([(x - 1, y - 14), (x + 10, y - 14)], fill=hx("#fff0d8"))
    d.ellipse([x + 3, y - 13, x + 6, y - 10], fill=hx("#6ed39a"))
    d.point((x + 4, y - 11), fill=hx("#3a9a6e"))
    d.point((x + 8, y - 11), fill=hx("#c49aa0"))


def gazebo(d, x, y, w=30):
    OL = hx("#5a4470")
    d.rectangle([x + 2, y - 2, x + w - 2, y], fill=hx("#e8dcc8"), outline=OL)
    d.rectangle([x + 4, y - 7, x + w - 4, y - 4], fill=hx("#f6e0e0"))
    for px_ in (x + 4, x + w - 6):
        d.rectangle([px_, y - 17, px_ + 1, y - 2], fill=hx("#fbf9ff"), outline=OL)
    for rx in range(x + 7, x + w - 6, 3):
        d.line([(rx, y - 8), (rx, y - 4)], fill=hx("#cfc6e4"))
    d.line([(x + 5, y - 8), (x + w - 5, y - 8)], fill=hx("#cfc6e4"))
    d.rectangle([x + w // 2 - 4, y - 7, x + w // 2 + 4, y - 5], fill=hx("#d9a08a"), outline=OL)
    d.polygon([(x - 3, y - 16), (x + w // 2, y - 27), (x + w + 3, y - 16)], fill=OL)
    d.polygon([(x - 2, y - 17), (x + w // 2, y - 26), (x + w + 2, y - 17)], fill=hx("#e8808a"))
    for rx in range(x + 1, x + w, 5):
        d.line([(rx, y - 17), (x + w // 2, y - 25)], fill=hx("#f4a0aa"))
    for sx in range(x - 1, x + w + 2, 4):
        d.ellipse([sx, y - 18, sx + 3, y - 15], fill=hx("#c8586a"))
    d.ellipse([x + w // 2 - 1, y - 29, x + w // 2 + 1, y - 27], fill=hx("#ffe28a"), outline=OL)


def picnic(d, x, y):
    OL = hx("#5a4470")
    d.polygon([(x, y), (x + 3, y - 4), (x + 17, y - 4), (x + 20, y)], fill=hx("#fbf9ff"), outline=OL)
    for i in range(0, 5):
        d.rectangle([x + 3 + i * 3, y - 4, x + 4 + i * 3, y - 1], fill=hx("#f4a0aa"))
    d.rectangle([x + 6, y - 8, x + 12, y - 4], fill=hx("#d9a08a"), outline=OL)
    d.line([(x + 6, y - 8), (x + 12, y - 8)], fill=hx("#f6d4b8"))
    d.arc([x + 6, y - 12, x + 12, y - 5], 180, 360, fill=OL)


def slide(d, x, y):
    OL = hx("#5a4470")
    d.rectangle([x, y - 14, x + 1, y], fill=OL)
    d.rectangle([x + 6, y - 14, x + 7, y], fill=OL)
    for ry in range(y - 11, y - 1, 3):
        d.line([(x, ry), (x + 7, ry)], fill=hx("#e8808a"))
    d.rectangle([x - 1, y - 16, x + 8, y - 14], fill=hx("#ffd86a"), outline=OL)
    d.polygon([(x + 8, y - 14), (x + 11, y - 14), (x + 20, y - 1), (x + 16, y - 1)], fill=hx("#8fd0e8"), outline=OL)
    d.line([(x + 10, y - 13), (x + 17, y - 3)], fill=hx("#d8f0ff"))


def bird(d, x, y):
    d.line([(x - 2, y), (x, y + 1)], fill=hx("#6a5a8a"))
    d.line([(x, y + 1), (x + 2, y)], fill=hx("#6a5a8a"))


def butterfly(d, x, y, c):
    d.point((x - 1, y), fill=hx(c)); d.point((x + 1, y), fill=hx(c))
    d.point((x - 1, y - 1), fill=hx("#ffffff")); d.point((x + 1, y - 1), fill=hx("#ffffff"))
    d.point((x, y), fill=hx("#6a5a8a"))


def backdrop_park():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 46, hx("#b4dcff"), hx("#fdeef6"))
    d.ellipse([60, 6, 78, 24], fill=hx("#fff6d8"))
    d.ellipse([62, 8, 76, 22], fill=hx("#fffbe8"))
    for cx, cy, cw in ((10, 12, 28), (120, 6, 34), (214, 14, 26), (292, 5, 32)):
        cloud(d, cx, cy, cw)
    skyline(d, W, 40, 29, hx("#c8c0e0"), hx("#fbefb8"), 12)
    hills(px, W, 38, 3, 26, 1.7, hx("#c4e8cc"), hx("#d8f2dc"), 52)
    hills(px, W, 43, 2, 18, .3, hx("#b4e0c0"), hx("#cdeccf"), 52)
    pal = (hx("#63d3d0"), hx("#3aa5ae"), hx("#b4f4f0"))
    for x, y, r in ((18, 42, 9), (96, 40, 10), (150, 43, 8), (262, 41, 10), (332, 42, 9)):
        tree(d, x, y, r, pal, 8)
    for x in (44, 128, 196, 232, 300):
        bush(d, x, 50, 5, (hx("#6ed39a"), hx("#3a9a6e"), hx("#b8f4d0")))
    d.rectangle([0, 52, W, 72], fill=hx("#cdf0d0"))
    noise(px, W, H, hx("#cdf0d0"), 6, 180, y0=52)
    for sx, sy in ((72, 68), (242, 68), (330, 66)):
        stump(d, sx, sy)
    bench(d, 24, 69)
    bench(d, 268, 69)
    pond(d, 94, 56, 40, 12)
    swings(d, 214, 70)
    sign(d, 3, 70)
    gazebo(d, 148, 70)
    picnic(d, 44, 69)
    slide(d, 292, 70)
    for bx_, by_ in ((130, 20), (142, 25), (212, 14), (225, 19), (60, 26)):
        bird(d, bx_, by_)
    butterfly(d, 90, 60, "#ff9ec8")
    butterfly(d, 236, 58, "#ffe28a")
    butterfly(d, 118, 66, "#c8a8ff")
    for bx, bw in ((186, 14), (204, 10)):  # flowerbeds
        d.rectangle([bx, 64, bx + bw, 68], fill=hx("#b8926a"), outline=hx("#5a4470"))
        d.line([(bx + 1, 65), (bx + bw - 1, 65)], fill=hx("#d8b890"))
        for fx in range(bx + 2, bx + bw - 1, 3):
            d.point((fx, 66), fill=hx("#ff9ec8" if fx % 2 else "#fff2a8"))
            d.point((fx, 67), fill=hx("#4cae6a"))
    for x, y in ((84, 66), (140, 68), (200, 63), (262, 63), (346, 66)):  # saplings: the replanting job ahead
        d.line([(x, y), (x, y - 4)], fill=hx("#8a6a7a"))
        d.ellipse([x - 2, y - 7, x + 2, y - 3], fill=hx("#6ed39a"), outline=hx("#3a9a6e"))
    lamp(d, 12, 70)
    lamp(d, 354, 70)
    for x in (80, 144, 218, 258, 296):
        flowers(d, x, 70, 6, x)
    return im


# ----------------------------------------------------------------------------- level 3: river + factories

SMOKE = (hx("#b4acc6"), hx("#cfc8de"), hx("#948cac"))


def factory(d, x, base, w, h, seed):
    OL = hx("#4a4466")
    rnd = random.Random(seed)
    wall = hx("#8a8aa4")
    d.rectangle([x, base - h, x + w, base], fill=wall, outline=OL)
    d.rectangle([x + w - 4, base - h + 1, x + w - 1, base - 1], fill=shade(wall, .82))
    d.line([(x + 1, base - h + 1), (x + w - 5, base - h + 1)], fill=shade(wall, 1.2))
    for yy in range(base - h + 4, base - 3, 4):
        d.line([(x + 1, yy), (x + w - 5, yy)], fill=shade(wall, .92))
    for wx in range(x + 3, x + w - 8, 6):
        lit = rnd.random() < .6
        d.rectangle([wx, base - h + 4, wx + 3, base - h + 7], fill=hx("#ffe28a" if lit else "#6a6a88"), outline=OL)
        if lit:
            d.point((wx + 1, base - h + 5), fill=hx("#fff6c8"))
    for sx in range(x + 1, x + w - 6, 10):  # sawtooth roof
        d.polygon([(sx, base - h), (sx + 8, base - h), (sx, base - h - 5)], fill=hx("#6a6a88"), outline=OL)
    d.rectangle([x + w // 2 - 3, base - 8, x + w // 2 + 3, base], fill=hx("#4a4a68"), outline=OL)
    d.line([(x + w // 2, base - 7), (x + w // 2, base - 1)], fill=hx("#6a6a88"))
    ch = x + 4
    d.rectangle([ch, base - h - 16, ch + 5, base - h], fill=hx("#a8566a"), outline=OL)
    for yy in (base - h - 13, base - h - 9):
        d.rectangle([ch, yy, ch + 5, yy + 1], fill=hx("#f4eefa"))
    d.rectangle([ch - 1, base - h - 18, ch + 6, base - h - 16], fill=hx("#6a6a88"), outline=OL)
    for i, (dx, dy, r) in enumerate(((3, -24, 3), (6, -30, 4), (11, -36, 5))):
        puff(d, ch + dx, base - h + dy, r, SMOKE)


def tank(d, x, base, w, h):
    OL = hx("#4a4466")
    d.rectangle([x, base - h, x + w, base], fill=hx("#a8b4c8"), outline=OL)
    d.rectangle([x + w - 3, base - h + 1, x + w - 1, base - 1], fill=hx("#8894ac"))
    d.line([(x + 1, base - h + 1), (x + 1, base - 1)], fill=hx("#d4dcea"))
    d.ellipse([x, base - h - 3, x + w, base - h + 3], fill=hx("#c4ccdc"), outline=OL)
    for yy in (base - h + 6, base - 5):
        d.line([(x + 1, yy), (x + w - 1, yy)], fill=hx("#7884a0"))


def pipe_leak(d, x, y):
    OL = hx("#4a4466")
    d.rectangle([x, y - 6, x + 7, y - 2], fill=hx("#8a8aa4"), outline=OL)
    d.rectangle([x + 3, y - 2, x + 7, y], fill=hx("#6a6a88"), outline=OL)
    d.line([(x + 5, y + 1), (x + 5, y + 6)], fill=hx("#b4c850"))
    d.ellipse([x + 3, y + 6, x + 8, y + 8], fill=hx("#98b040"))


def pylon(d, x, base):
    OL = hx("#6a5a8a")
    d.line([(x, base), (x + 4, base - 24)], fill=OL)
    d.line([(x + 10, base), (x + 6, base - 24)], fill=OL)
    for i, yy in enumerate(range(base - 4, base - 24, -5)):
        d.line([(x + 1 + i * 0.8, yy), (x + 9 - i * 0.8, yy - 4)], fill=OL)
    d.line([(x - 4, base - 20), (x + 14, base - 20)], fill=OL)


def barrels(d, x, y):
    OL = hx("#4a4466")
    for dx, c in ((0, "#c8d848"), (6, "#e8808a")):
        d.rectangle([x + dx, y - 7, x + dx + 4, y], fill=hx(c), outline=OL)
        d.line([(x + dx + 1, y - 5), (x + dx + 3, y - 5)], fill=OL)
        d.point((x + dx + 2, y - 3), fill=hx("#fbf9ff"))


def backdrop_river():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 46, hx("#a4b8dc"), hx("#f6dcd8"))
    d.ellipse([268, 8, 284, 24], fill=hx("#f6e0b8"))
    d.ellipse([270, 10, 282, 22], fill=hx("#fbeccc"))
    for cx, cy, cw in ((14, 12, 30), (110, 20, 26), (210, 8, 34)):
        cloud(d, cx, cy, cw, "#e8e0f0", "#c8bcd8")
    skyline(d, W, 42, 3, hx("#9a94bc"), hx("#e8dca0"), 16)
    hills(px, W, 42, 2, 24, 2.2, hx("#b8dcc4"), hx("#cde8d2"), 52)
    for x in range(-2, W + 8, 18):
        canopy(d, x, 46 + (x * 5) % 3, 7, (hx("#78bcc0"), hx("#4a8a98"), hx("#b0e0dc")))
    d.rectangle([0, 52, W, 72], fill=hx("#d0f0d6"))
    noise(px, W, H, hx("#d0f0d6"), 8, 160, y0=52)
    factory(d, 8, 66, 40, 20, 1)
    factory(d, 60, 66, 30, 15, 2)
    tank(d, 96, 66, 10, 14)
    pylon(d, 126, 66)
    pylon(d, 184, 66)
    tank(d, 232, 66, 10, 14)
    factory(d, 248, 66, 34, 18, 3)
    factory(d, 300, 66, 44, 22, 4)
    d.line([(130, 46), (190, 46)], fill=hx("#6a5a8a"))
    pipe_leak(d, 108, 69)
    pipe_leak(d, 214, 69)
    barrels(d, 52, 71)
    barrels(d, 286, 71)
    for x0, x1 in ((0, 46), (150, 210), (284, 360)):
        for x in range(x0, x1, 5):
            d.line([(x, 70), (x, 64)], fill=hx("#9a8cb8"))
        d.line([(x0, 64), (x1, 64)], fill=hx("#9a8cb8"))
    return im


# ----------------------------------------------------------------------------- tiles (24x24 logical)

def blades(px, rnd, base, n, ys=(2, 21)):
    dark, light = shade(base, .8), shade(base, 1.14)
    for _ in range(n):
        x, y = rnd.randrange(1, T - 1), rnd.randrange(ys[0], ys[1])
        px[x, y] = dark
        px[x, y - 1] = light if rnd.random() < .6 else dark
        if rnd.random() < .4:
            px[x + 1, y - 1] = light


def ground(sc, base_hex, variant, seed):
    im, px, d = new(T, T, hx(base_hex))
    base = hx(base_hex)
    rnd = random.Random(seed)
    noise(px, T, T, base, seed, 26, spread=(.94, 1.06))
    for _ in range(3):  # soft mottling
        mx, my = rnd.randrange(2, T - 5), rnd.randrange(2, T - 5)
        for dx in range(4):
            for dy in range(2):
                if rnd.random() < .6:
                    px[mx + dx, my + dy] = shade(base, 1.05)
    blades(px, rnd, base, 7)
    if sc == "park" and variant == "a":  # clover patch
        for ox, oy in ((14, 14), (15, 14), (14, 15), (15, 13), (8, 5), (9, 5), (9, 6)):
            px[ox, oy] = shade(base, .78)
        px[15, 14] = hx("#8fd8a0"); px[9, 5] = hx("#8fd8a0")
    if variant == "b":
        spots = [(5, 6, "#ffc2dc"), (16, 15, "#fff2a8"), (18, 5, "#ffffff")]
        for fx, fy, pc in spots:
            for ox, oy in ((0, -1), (0, 1), (-1, 0), (1, 0)):
                px[fx + ox, fy + oy] = hx(pc)
            px[fx, fy] = hx("#ffe28a" if pc == "#ffffff" else "#ffffff")
        px[9, 17], px[10, 17], px[9, 18] = hx("#4cae6a"), hx("#6ed39a"), hx("#4cae6a")
    return im


def asphalt(base_hex, edge, seed, dingy=False):
    """Returns (single, top, bottom): single keeps the old one-row look for story scenes."""
    base = hx(base_hex)

    def body():
        im, px, d = new(T, T, base)
        rnd = random.Random(seed)
        noise(px, T, T, base, seed, 60, spread=(.93, 1.07))
        for _ in range(2):
            cx, cy = rnd.randrange(3, 18), rnd.randrange(4, 18)
            for i in range(5):
                px[cx + i, cy + (i % 2)] = shade(base, .86)
        if dingy:
            for ox, oy in ((5, 8), (6, 8), (7, 9), (6, 9), (5, 9), (16, 15), (17, 15), (17, 16)):
                px[ox, oy] = mix(base, hx("#8a7aa8"), .5)
        return im, px, d

    def dashes(d, y):
        for x0 in (2, 14):
            d.rectangle([x0, y, x0 + 7, y + 1], fill=hx("#fbf9ff"))

    top, ptop, dt = body()
    dt.rectangle([0, 0, T - 1, 3], fill=hx(edge))
    dt.line([(0, 3), (T - 1, 3)], fill=shade(hx(edge), .78))
    dt.line([(0, 0), (T - 1, 0)], fill=shade(hx(edge), 1.12))
    dt.line([(0, 4), (T - 1, 4)], fill=shade(base, .86))
    dashes(dt, T - 2)
    bot, pbot, db = body()
    db.rectangle([0, T - 4, T - 1, T - 1], fill=hx(edge))
    db.line([(0, T - 4), (T - 1, T - 4)], fill=shade(hx(edge), 1.12))
    db.line([(0, T - 1), (T - 1, T - 1)], fill=shade(hx(edge), .78))
    db.line([(0, T - 5), (T - 1, T - 5)], fill=shade(base, .86))
    dashes(db, 0)
    single, _, ds = body()
    dashes(ds, 11)
    return single, top, bot


def cobble(seed, edge_rows=None):
    """Footpath: offset bricks in warm lilac tones with grout, edged by a lighter stone border."""
    im, px, d = new(T, T, hx("#bfb4cc"))
    rnd = random.Random(seed)
    tones = ["#e4d8dc", "#d8cad4", "#ece0e0", "#d0c4d4"]
    for row in range(4):
        y0 = row * 6
        off = 4 if row % 2 else 0
        for bx in range(-8, T, 8):
            x0 = bx + off
            c = hx(rnd.choice(tones))
            d.rectangle([x0 + 1, y0 + 1, x0 + 6, y0 + 4], fill=c)
            d.line([(x0 + 1, y0 + 1), (x0 + 6, y0 + 1)], fill=shade(c, 1.1))
            d.line([(x0 + 1, y0 + 4), (x0 + 6, y0 + 4)], fill=shade(c, .88))
    po = im.load()
    for _ in range(9):  # moss and a fallen leaf in the grout
        mx, my = rnd.randrange(T), rnd.randrange(T)
        if po[mx, my][:3] == (0xbf, 0xb4, 0xcc):
            po[mx, my] = hx("#9ad8a8")
    po[17, 9] = hx("#f4a86a"); po[18, 9] = hx("#e8885a")
    out = Image.new("RGBA", (T, T), hx("#bfb4cc"))
    # tile horizontally seamlessly: paste wrapped copy so partial bricks at the edges match
    out.paste(im, (0, 0))
    return out


def path_tile(kind, seed):
    im = cobble(seed)
    px, d = im.load(), ImageDraw.Draw(im)
    rnd = random.Random(seed + 5)
    if kind in ("top", "bot"):
        ys = range(0, 4) if kind == "top" else range(T - 4, T)
        for y in ys:
            for x in range(T):
                px[x, y] = hx("#8fcf9a") if (y == (0 if kind == "top" else T - 1)) else hx("#a8e0b0")
        edge_y = 4 if kind == "top" else T - 5
        for x in range(T):
            px[x, edge_y] = hx("#9a8cb8")
        gy = 0 if kind == "top" else T - 1
        for x in range(0, T, 3):
            px[x, gy + (1 if kind == "top" else -1)] = hx("#6ed39a")
    return im


def water(sc, base_hex, frame, kind, seed, murky=False):
    base = hx(base_hex)
    im, px, d = new(T, T, base)
    deep = shade(base, .9)
    for y in range(T):
        t = y / (T - 1)
        c = mix(shade(base, .94), shade(base, 1.04), t) if kind != "bot" else mix(shade(base, 1.0), shade(base, .88), t)
        for x in range(T):
            px[x, y] = c
    rnd = random.Random(seed)
    for (x, y, l) in ((2, 5, 6), (13, 9, 5), (6, 14, 7), (17, 19, 5), (1, 21, 4)):
        xx = (x + frame * 12) % T
        for i in range(l):
            px[(xx + i) % T, y] = shade(base, 1.2)
        for i in range(l - 2):
            px[(xx + i + 1) % T, y + 1] = shade(base, .9)
    for (x, y) in ([(5, 2), (14, 8), (2, 15), (19, 18)] if frame == 0 else [(11, 3), (4, 10), (16, 14), (8, 20)]):
        px[x, y] = hx("#ffffff")
        px[(x + 1) % T, y] = hx("#e8f8ff")
    if murky:
        for (x, y, c) in (((4 + frame * 3) % T, 12, "#b8a0d8"), ((5 + frame * 3) % T, 12, "#a0c8e8"), ((6 + frame * 3) % T, 13, "#c8e8b0"),
                          ((15 - frame * 2) % T, 6, "#a0c8e8"), ((16 - frame * 2) % T, 6, "#b8a0d8")):
            px[x, y] = hx(c)
    if kind == "top":  # shadow under the curb and a foam line that tiles
        for x in range(T):
            px[x, 0] = shade(base, .68)
            px[x, 1] = shade(base, .8)
            px[x, 2] = shade(base, .9) if (x + frame) % 2 else px[x, 2]
            if int(2.2 + 1.2 * math.sin((x + frame * 6) * math.pi / 6)) >= 3:
                px[x, 3] = hx("#f4fcff")
    if kind == "bot":  # thin muddy edge with a foam line, still clearly water
        for x in range(T):
            px[x, T - 1] = hx("#7a6a5e")
            px[x, T - 2] = hx("#a8967e")
            px[x, T - 3] = hx("#c8b89e") if x % 4 != 1 else hx("#b0a088")
            if int(1.5 + 1.2 * math.sin((x + frame * 6) * math.pi / 6)) >= 2:
                px[x, T - 4] = hx("#f4fcff")
    return im


def bridge(seed):
    im, px, d = new(T, T, hx("#e4bf94"))
    OL = hx("#5a4470")
    rnd = random.Random(seed)
    for row in range(4):
        y0 = row * 6
        c = hx(rnd.choice(["#e8c49a", "#dcb488", "#ecca9e"]))
        d.rectangle([0, y0, T - 1, y0 + 4], fill=c)
        d.line([(0, y0), (T - 1, y0)], fill=shade(c, 1.12))
        d.line([(0, y0 + 5), (T - 1, y0 + 5)], fill=hx("#a07850"))
        for gx in range(rnd.randrange(2, 8), T - 2, 9):
            d.line([(gx, y0 + 2), (gx + 3, y0 + 2)], fill=shade(c, .9))
        for nx in (4, T - 5):
            d.point((nx, y0 + 2), fill=hx("#8a6a58"))
    for x0, x1, rim in ((0, 3, True), (T - 4, T - 1, False)):
        d.rectangle([x0, 0, x1, T - 1], fill=hx("#9a7a9a"))
        d.line([(x0 + 1 if rim else x1 - 1, 0), (x0 + 1 if rim else x1 - 1, T - 1)], fill=hx("#c4a8c4"))
        d.line([(x1 if rim else x0, 0), (x1 if rim else x0, T - 1)], fill=OL)
        d.line([(x0 if rim else x1, 0), (x0 if rim else x1, T - 1)], fill=OL)
    for y in (1, 13):
        for x0 in (0, T - 5):
            d.rectangle([x0, y, x0 + 4, y + 4], fill=hx("#6a5488"), outline=OL)
            d.line([(x0 + 1, y + 1), (x0 + 3, y + 1)], fill=hx("#a88cc8"))
    return im


# ----------------------------------------------------------------------------- main

def tiles():
    # the river's grass and road are saved as play_* so the Muck Mound story scene, which reuses the old river tiles, stays as it was
    for sc, pre, ga, seed in (("house", "", "#d4f2d8", 11), ("park", "", "#cdf0d0", 23), ("river", "play_", "#d0f0d6", 37)):
        save("tiles/%sground_%s_a.png" % (pre, sc), ground(sc, ga, "a", seed))
        save("tiles/%sground_%s_b.png" % (pre, sc), ground(sc, ga, "b", seed + 1))
    single, top, bot = asphalt("#cbc7da", "#e4e0ee", 3, False)
    save("tiles/road_house.png", single)
    save("tiles/road_house_top.png", top)
    save("tiles/road_house_bot.png", bot)
    _, top, bot = asphalt("#c4c2d4", "#dcd2b0", 5, True)
    save("tiles/play_road_river_top.png", top)
    save("tiles/play_road_river_bot.png", bot)
    save("tiles/road_park.png", path_tile("mid", 7))
    save("tiles/road_park_top.png", path_tile("top", 7))
    save("tiles/road_park_bot.png", path_tile("bot", 7))
    for f in (0, 1):  # only the river level has water
        save("tiles/water_river_%d.png" % f, water("river", "#7fc4e0", f, "mid", 3, True))
        save("tiles/water_river_top_%d.png" % f, water("river", "#7fc4e0", f, "top", 3, True))
        save("tiles/water_river_bot_%d.png" % f, water("river", "#7fc4e0", f, "bot", 3, True))
    save("tiles/bridge_river.png", bridge(3))


def backdrops():
    for sc, fn in (("house", backdrop_house), ("park", backdrop_park), ("river", backdrop_river)):
        save("backdrop/%s.png" % sc, fn())


if __name__ == "__main__":
    tiles()
    backdrops()
    print("level 1-3 art written to", os.path.normpath(OUT))
