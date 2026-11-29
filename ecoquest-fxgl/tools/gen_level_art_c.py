#!/usr/bin/env python3
"""Redraws the art for levels 7-10: Landfill (dump), Arctic, Jungle and the Final City.

Usage:  python3 tools/gen_level_art_c.py        (needs Pillow; reuses the helpers of gen_level_art.py)
Output: backdrop/{dump,arctic,jungle}.png, backdrop/play_city.png and the tiles of those scenes.

The city is shared with the Queen's Knight, Grove and boss scenes (StoryFx.scene("city")), so the playable city uses
play_* copies of its backdrop, grass and road; the original city art is not touched.
"""
import math
import random

from gen_level_art import (T, hx, mix, shade, save, new, dgrad, noise, cloud, hills, skyline, canopy, puff, bird, blades, lamp, fence)

OL = hx("#5a4470")


def pts_wave(x, per, amp, ph=0):
    return amp * math.sin((x + ph) * 2 * math.pi / per)


# ----------------------------------------------------------------------------- level 7: landfill

def junk(d, x, y, kind):
    D = hx("#3a3448")
    if kind == 0:  # tyre
        d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=D)
        d.ellipse([x - 1, y - 1, x + 1, y + 1], fill=hx("#8a8498"))
        d.point((x - 2, y - 2), fill=hx("#6a6478"))
    elif kind == 1:  # fridge
        d.rectangle([x - 3, y - 9, x + 3, y], fill=hx("#eceaf4"), outline=OL)
        d.line([(x - 3, y - 5), (x + 3, y - 5)], fill=hx("#b8b4cc"))
        d.point((x + 2, y - 7), fill=hx("#8a86a8"))
        d.point((x + 2, y - 3), fill=hx("#8a86a8"))
    elif kind == 2:  # bag
        c = hx(["#4a7ab8", "#3a3448", "#6a9a58"][(x + y) % 3])
        d.ellipse([x - 3, y - 5, x + 3, y], fill=c, outline=OL)
        d.point((x, y - 6), fill=OL)
        d.point((x - 1, y - 4), fill=shade(c, 1.4))
    elif kind == 3:  # crate
        d.rectangle([x - 3, y - 6, x + 3, y], fill=hx("#c49a6a"), outline=OL)
        d.line([(x - 2, y - 3), (x + 2, y - 3)], fill=hx("#9a7448"))
    elif kind == 4:  # bottle
        d.rectangle([x, y - 4, x + 1, y], fill=hx("#6ad898"))
        d.point((x, y - 5), fill=hx("#6ad898"))
    else:  # can / box
        d.rectangle([x, y - 3, x + 2, y], fill=hx("#d8d4e4"), outline=OL)
        d.point((x + 1, y - 2), fill=hx("#f08a8a"))


def heap(d, px, x0, x1, base, peak, seed, col, items=1.0):
    rnd = random.Random(seed)
    xp = (x0 + x1) // 2 + rnd.randrange(-8, 9)
    pts = [(x0, base)]
    n = 7
    for i in range(1, n):
        t = i / n
        x = x0 + (x1 - x0) * t
        h = peak * (1 - abs((x - xp) / max(xp - x0, x1 - xp))) ** 0.8
        pts.append((x, base - h + rnd.randrange(-3, 4)))
    pts.append((x1, base))
    d.polygon([(a, b + 1) for a, b in pts], fill=OL)
    d.polygon(pts, fill=col)
    x0c, x1c = max(0, int(x0)), min(359, int(x1))
    for x in range(x0c, x1c):
        top = None
        for y in range(base - peak - 6, base):
            if px[x, y] == col or px[x, y][:3] == col[:3]:
                top = y
                break
        if top is not None:
            px[x, top] = shade(col, 1.25)
            if (x + seed) % 3 == 0 and top + 1 < base:
                px[x, top + 1] = shade(col, 1.1)
    for _ in range(int((x1 - x0) * peak / 18 * items)):
        x = rnd.randrange(max(4, int(x0) + 4), min(356, int(x1) - 4))
        for y in range(base - peak - 6, base - 3):
            if px[x, y][:3] == col[:3]:
                junk(d, x, y + rnd.randrange(2, 6), rnd.randrange(6))
                break


def flame(d, x, y):
    d.polygon([(x, y - 6), (x - 2, y), (x + 2, y)], fill=hx("#ff9a58"))
    d.polygon([(x, y - 3), (x - 1, y), (x + 1, y)], fill=hx("#ffe28a"))


def bulldozer(d, x, base):
    d.rectangle([x + 3, base - 8, x + 15, base - 3], fill=hx("#f4c84a"), outline=OL)
    d.rectangle([x + 9, base - 14, x + 15, base - 8], fill=hx("#f4c84a"), outline=OL)
    d.rectangle([x + 11, base - 13, x + 14, base - 9], fill=hx("#9ad1f2"))
    d.rectangle([x + 1, base - 4, x + 17, base], fill=hx("#3a3448"), outline=OL)
    for tx in range(x + 3, x + 17, 3):
        d.point((tx, base - 2), fill=hx("#8a8498"))
    d.rectangle([x - 4, base - 10, x - 2, base - 1], fill=hx("#c8c4d8"), outline=OL)
    d.line([(x - 2, base - 6), (x + 3, base - 6)], fill=OL)
    d.line([(x + 5, base - 14), (x + 5, base - 8)], fill=OL)


def backdrop_dump():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 52, hx("#9c8ca4"), hx("#f0cfa8"))
    d.ellipse([296, 12, 314, 30], fill=hx("#f6b878"))
    d.ellipse([298, 14, 312, 28], fill=hx("#fbd09a"))
    for cx, cy, cw in ((20, 12, 34), (150, 8, 30), (230, 18, 28)):
        cloud(d, cx, cy, cw, "#d8c4c8", "#b4a0b0")
    hills(px, W, 40, 3, 20, 1.2, hx("#9c8878"), hx("#b8a290"), 56)
    for i, (sx, sy) in enumerate(((60, 30), (174, 26), (260, 32))):  # fire smoke
        for dx, dy, r in ((0, 0, 3), (3, -6, 4), (8, -13, 5), (14, -20, 6)):
            puff(d, sx + dx, sy + dy + 8, r, (hx("#a8949c"), hx("#c4b0b4"), hx("#8a7684")))
    heap(d, px, -6, 120, 62, 34, 3, hx("#a4896f"), 1.1)
    heap(d, px, 100, 250, 62, 40, 7, hx("#9c8068"), 1.2)
    heap(d, px, 230, 366, 62, 32, 11, hx("#a88e74"), 1.1)
    d.rectangle([0, 56, W, 72], fill=hx("#d2c4a4"))
    noise(px, W, H, hx("#d2c4a4"), 5, 160, y0=56)
    flame(d, 62, 44)
    flame(d, 176, 38)
    flame(d, 262, 46)
    bulldozer(d, 140, 69)
    for x in (20, 214, 300):
        d.rectangle([x, 52, x + 20, 66], fill=hx("#8aa8b8"), outline=OL)
        for gx in range(x + 2, x + 20, 3):
            d.line([(gx, 53), (gx, 65)], fill=hx("#7a98a8"))
        d.rectangle([x + 4, 56, x + 8, 66], fill=hx("#6a8898"))
    for x0, x1 in ((0, 134), (170, 360)):  # barbed fence
        for x in range(x0, x1, 8):
            d.line([(x, 70), (x, 62)], fill=OL)
        d.line([(x0, 64), (x1, 64)], fill=hx("#8a86a8"))
        for x in range(x0 + 2, x1, 6):
            d.point((x, 63), fill=OL)
            d.point((x + 1, 65), fill=OL)
    for bx, by in ((46, 28), (120, 22), (218, 24), (284, 18)):
        d.line([(bx - 2, by), (bx, by + 1)], fill=OL)
        d.line([(bx, by + 1), (bx + 2, by)], fill=OL)
    return im


# ----------------------------------------------------------------------------- level 8: arctic

def peak(d, x, base, w, h, body, cap, sh):
    d.polygon([(x - w, base), (x, base - h), (x + w, base)], fill=hx(body))
    d.polygon([(x, base - h), (x + w, base), (x + w // 3, base)], fill=hx(sh))
    c = h // 3
    d.polygon([(x, base - h), (x - w * c // h, base - h + c), (x - w * c // (2 * h), base - h + c - 2), (x, base - h + c + 1),
               (x + w * c // (2 * h), base - h + c - 2), (x + w * c // h, base - h + c)], fill=hx(cap))


def pine(d, x, base, h, snowy=True):
    d.rectangle([x - 1, base - 3, x + 1, base], fill=hx("#6a5058"))
    for i, (wd, yy) in enumerate(((7, base - 3), (5, base - 3 - h // 3), (3, base - 3 - 2 * h // 3))):
        d.polygon([(x - wd, yy), (x, yy - h // 3 - 2), (x + wd, yy)], fill=hx("#2f8a78"), outline=hx("#1f5a60"))
        if snowy:
            d.polygon([(x - wd + 2, yy - 1), (x, yy - h // 3 - 1), (x + wd - 2, yy - 1), (x + 1, yy - 3), (x - 2, yy - 2)], fill=hx("#f4fcff"))
            d.line([(x - wd, yy), (x + wd, yy)], fill=hx("#d4eaf6"))


def igloo(d, x, base):
    d.pieslice([x - 12, base - 16, x + 12, base + 8], 180, 360, fill=hx("#eaf6ff"), outline=hx("#7aa8c8"))
    for yy in (base - 12, base - 8, base - 4):
        d.line([(x - 10 + (base - yy) // 3, yy), (x + 10 - (base - yy) // 3, yy)], fill=hx("#b4d4ea"))
    for xx in (x - 5, x, x + 5):
        d.line([(xx, base - 15), (xx, base - 11)], fill=hx("#b4d4ea"))
    d.rectangle([x - 3, base - 6, x + 3, base], fill=hx("#4a6a98"), outline=hx("#7aa8c8"))
    d.rectangle([x - 4, base - 8, x + 4, base - 6], fill=hx("#eaf6ff"), outline=hx("#7aa8c8"))


def penguin(d, x, base):
    d.ellipse([x - 3, base - 9, x + 3, base], fill=hx("#3a3a58"), outline=OL)
    d.ellipse([x - 2, base - 6, x + 2, base - 1], fill=hx("#fbf9ff"))
    d.point((x - 1, base - 7), fill=hx("#fbf9ff"))
    d.point((x + 1, base - 7), fill=hx("#fbf9ff"))
    d.rectangle([x - 1, base - 6, x + 1, base - 5], fill=hx("#ffb84a"))
    d.line([(x - 2, base), (x - 3, base + 1)], fill=hx("#ffb84a"))
    d.line([(x + 2, base), (x + 3, base + 1)], fill=hx("#ffb84a"))


def backdrop_arctic():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 52, hx("#6ab4ec"), hx("#eaf8ff"))
    for band, (c1, c2, y0, amp) in enumerate((("#7affc8", "#b8ffe4", 10, 5), ("#b890ff", "#d8c0ff", 18, 4))):
        for x in range(W):
            yc = y0 + pts_wave(x, 140 + band * 40, amp, band * 30) + pts_wave(x, 50, 1.5)
            for dy in range(-5, 6):
                y = int(yc + dy)
                if 0 <= y < 52:
                    strength = 1 - abs(dy) / 6
                    if strength > (((x + y) % 2) * 2 + ((x // 2 + y) % 2) + .5) / 4 * .9:
                        px[x, y] = hx(c1 if abs(dy) < 3 else c2)
    for i in range(40):
        rnd = random.Random(i)
        px[rnd.randrange(W), rnd.randrange(24)] = hx("#ffffff")
    d.ellipse([56, 22, 70, 36], fill=hx("#fffbe8"))
    d.ellipse([58, 24, 68, 34], fill=hx("#ffffff"))
    for cx, cy, cw in ((120, 20, 28), (240, 14, 32), (320, 24, 24)):
        cloud(d, cx, cy, cw, "#ffffff", "#cfe4f4")
    peak(d, 30, 50, 34, 30, "#9cbcdc", "#f4fcff", "#7a9cc4")
    peak(d, 96, 50, 40, 38, "#a8c8e4", "#ffffff", "#84a6cc")
    peak(d, 190, 50, 36, 28, "#9cbcdc", "#f4fcff", "#7a9cc4")
    peak(d, 270, 50, 44, 40, "#a8c8e4", "#ffffff", "#84a6cc")
    peak(d, 342, 50, 32, 26, "#9cbcdc", "#f4fcff", "#7a9cc4")
    d.rectangle([0, 50, W, 72], fill=hx("#eaf4fc"))
    noise(px, W, H, hx("#eaf4fc"), 6, 120, y0=50)
    for x in range(W):  # soft snow drifts
        y = 52 + int(2 + 1.5 * math.sin(x / 9.0))
        px[x, y] = hx("#ffffff")
        px[x, y + 1] = hx("#d4e6f4")
    for x, h in ((8, 18), (42, 14), (66, 20), (150, 15), (222, 18), (296, 14), (334, 20)):
        pine(d, x, 66, h)
    igloo(d, 114, 68)
    igloo(d, 252, 68)
    for x in (140, 176, 182, 312):
        penguin(d, x, 69)
    for x0 in (12, 190):  # ice-block fence
        for x in range(x0, x0 + 28, 7):
            d.rectangle([x, 64, x + 5, 69], fill=hx("#cfe8f8"), outline=hx("#7aa8c8"))
            d.line([(x + 1, 65), (x + 3, 65)], fill=hx("#ffffff"))
    for bx, by in ((200, 24), (212, 28), (80, 20)):
        bird(d, bx, by)
    return im


# ----------------------------------------------------------------------------- level 9: jungle

JG = (hx("#3fae6a"), hx("#1f6a48"), hx("#8ae8a4"))


def big_tree(d, x, base, h, r, seed):
    rnd = random.Random(seed)
    d.polygon([(x - 6, base), (x - 2, base - 12), (x + 2, base - 12), (x + 6, base)], fill=hx("#7a5a58"), outline=OL)
    d.rectangle([x - 2, base - h, x + 2, base - 11], fill=hx("#8a6a64"), outline=OL)
    d.line([(x - 1, base - h), (x - 1, base - 11)], fill=hx("#a8847a"))
    canopy(d, x, base - h, r, JG)
    canopy(d, x - r + 2, base - h + 5, r // 2 + 2, JG)
    canopy(d, x + r - 2, base - h + 4, r // 2 + 2, JG)
    for k in range(3):  # hanging vines
        vx = x - r + 3 + k * (r * 2 - 6) // 2
        d.line([(vx, base - h + r // 2), (vx + rnd.randrange(-1, 2), base - h + r // 2 + rnd.randrange(8, 16))], fill=hx("#2a8a58"))


def leaf(d, x, y, w, c="#58c890", dark="#2a8a58"):
    d.polygon([(x, y), (x + w, y - w // 2), (x + w * 2, y), (x + w, y + w // 3)], fill=hx(c), outline=hx(dark))
    d.line([(x + 1, y), (x + w * 2 - 2, y)], fill=hx(dark))


def parrot(d, x, y):
    d.ellipse([x - 2, y - 3, x + 2, y + 3], fill=hx("#e8505a"), outline=OL)
    d.rectangle([x - 1, y - 5, x + 1, y - 3], fill=hx("#e8505a"))
    d.point((x + 1, y - 4), fill=hx("#ffe28a"))
    d.line([(x, y + 3), (x - 1, y + 7)], fill=hx("#4a8ad8"))
    d.line([(x - 2, y), (x - 3, y + 3)], fill=hx("#4a8ad8"))


def ruin(d, x, base):
    OLs = hx("#4a5a50")
    for i, (w, yy) in enumerate(((22, base), (16, base - 6), (10, base - 12))):
        d.rectangle([x - w // 2, yy - 6, x + w // 2, yy], fill=hx("#a8b8a8"), outline=OLs)
        for sx in range(x - w // 2 + 2, x + w // 2 - 1, 4):
            d.line([(sx, yy - 5), (sx, yy - 1)], fill=hx("#8a9c8c"))
        d.line([(x - w // 2 + 1, yy - 5), (x + w // 2 - 1, yy - 5)], fill=hx("#c4d4c4"))
        for mx in range(x - w // 2 + 1, x + w // 2, 3):
            d.point((mx, yy - 6), fill=hx("#58c890"))
    d.rectangle([x - 2, base - 22, x + 2, base - 18], fill=hx("#8a9c8c"), outline=OLs)
    d.rectangle([x - 2, base - 5, x + 2, base], fill=hx("#3a4a48"))


def backdrop_jungle():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 52, hx("#b4e4cc"), hx("#f6ffe8"))
    d.ellipse([40, 8, 56, 24], fill=hx("#fffbe0"))
    for cx, cy, cw in ((100, 10, 30), (200, 6, 34), (300, 16, 26)):
        cloud(d, cx, cy, cw, "#ffffff", "#d4ecdc")
    hills(px, W, 38, 4, 18, 0.7, hx("#8ad4a4"), hx("#a8e8bc"), 56)
    hills(px, W, 44, 3, 14, 2.1, hx("#6ac48c"), hx("#8ad4a4"), 56)
    for x in range(-4, W + 10, 15):  # a second, darker layer of canopy for depth
        canopy(d, x, 47 + (x * 3) % 4, 8, (hx("#2f9a5e"), hx("#17603f"), hx("#6ad894")))
    ruin(d, 306, 62)
    for x, h, r, sd in ((18, 30, 12, 1), (84, 34, 13, 2), (150, 28, 11, 3), (214, 32, 12, 4), (276, 30, 12, 5), (344, 34, 13, 6)):
        big_tree(d, x, 64, h, r, sd)
    d.rectangle([0, 56, W, 72], fill=hx("#a8dca0"))
    noise(px, W, H, hx("#a8dca0"), 7, 150, y0=56)
    for x, w, c in ((4, 6, "#58c890"), (46, 5, "#3fae6a"), (118, 6, "#58c890"), (178, 5, "#3fae6a"), (250, 6, "#58c890"), (330, 5, "#3fae6a")):
        leaf(d, x, 68, w, c)
        leaf(d, x + w * 2 - 2, 66, w - 1, c)
    for fx, fy, c in ((34, 69, "#ff7a8a"), (96, 70, "#ffb84a"), (162, 69, "#ff7a8a"), (200, 70, "#c890ff"), (268, 69, "#ffb84a"), (318, 70, "#ff7a8a")):
        d.point((fx, fy + 1), fill=hx("#2a8a58"))
        for ox, oy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
            d.point((fx + ox, fy + oy), fill=hx(c))
        d.point((fx, fy), fill=hx("#ffe28a"))
    for bx, by in ((130, 18), (260, 14)):
        bird(d, bx, by)
    return im


# ----------------------------------------------------------------------------- level 10: city (playable copy)

def tower(d, x, base, w, h, body, seed, lit_p=.5):
    rnd = random.Random(seed)
    OLc = hx("#2a2048")
    b = hx(body)
    top = base - h
    d.rectangle([x, top, x + w, base], fill=b, outline=OLc)
    d.rectangle([x + w - 3, top + 1, x + w - 1, base - 1], fill=shade(b, .82))
    d.line([(x + 1, top + 1), (x + w - 4, top + 1)], fill=shade(b, 1.3))
    for wy in range(top + 4, base - 3, 4):
        for wx in range(x + 2, x + w - 4, 4):
            if rnd.random() < lit_p:
                d.rectangle([wx, wy, wx + 1, wy + 1], fill=hx(rnd.choice(["#ffe28a", "#ffe28a", "#9ae8ff", "#ffb8d8"])))
            else:
                d.point((wx, wy), fill=shade(b, .7))
    kind = seed % 3
    if kind == 0:
        d.line([(x + w // 2, top), (x + w // 2, top - 8)], fill=OLc)
        d.point((x + w // 2, top - 9), fill=hx("#ff5a6a"))
    elif kind == 1:
        d.rectangle([x + 2, top - 5, x + 6, top], fill=shade(b, .9), outline=OLc)
        d.line([(x + 3, top - 5), (x + 5, top - 7)], fill=OLc)
    else:
        d.rectangle([x + w // 2 - 3, top - 3, x + w // 2 + 3, top], fill=shade(b, 1.1), outline=OLc)
        d.point((x + w // 2, top - 4), fill=hx("#ff5a6a"))


def billboard(d, x, y, c1, c2):
    OLc = hx("#2a2048")
    d.rectangle([x + 6, y + 8, x + 7, y + 22], fill=OLc)
    d.rectangle([x, y, x + 14, y + 8], fill=hx("#1a1438"), outline=OLc)
    d.rectangle([x + 2, y + 2, x + 12, y + 6], fill=hx(c1))
    d.line([(x + 3, y + 4), (x + 11, y + 4)], fill=hx(c2))


def backdrop_city():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 52, hx("#4a3a88"), hx("#f4a8b8"), 8)
    for i in range(46):
        rnd = random.Random(i + 90)
        px[rnd.randrange(W), rnd.randrange(26)] = hx("#fff2c8")
    d.ellipse([300, 8, 316, 24], fill=hx("#fff6d8"))
    d.ellipse([304, 8, 318, 22], fill=hx("#4a3a88") if False else hx("#fffbe8"))
    for cx, cy, cw in ((30, 18, 28), (160, 12, 32), (240, 26, 26)):
        cloud(d, cx, cy, cw, "#c8a8d8", "#8a68b0")
    x = 0
    rnd = random.Random(5)
    while x < W:
        w, h = rnd.randrange(10, 18), rnd.randrange(14, 34)
        tower(d, x, 56, w, h, "#7a68a8", x + 1, .35)
        x += w + rnd.randrange(0, 3)
    x = -4
    rnd = random.Random(9)
    near = []
    while x < W:
        w, h = rnd.randrange(14, 24), rnd.randrange(22, 44)
        near.append((x, w, h))
        x += w + rnd.randrange(2, 7)
    for i, (x, w, h) in enumerate(near):
        tower(d, x, 66, w, h, "#4a4078", i + 3, .5)
    d.rectangle([0, 60, W, 72], fill=hx("#cfcbe0"))
    noise(px, W, H, hx("#cfcbe0"), 8, 120, y0=60)
    d.line([(0, 60), (W, 60)], fill=hx("#e8e4f4"))
    for x in range(0, W, 24):
        d.line([(x, 61), (x, 71)], fill=hx("#b8b4cc"))
    for lx in (30, 120, 210, 300):
        lamp(d, lx, 70)
    for bx in (74, 262):  # bus stop shelters
        d.rectangle([bx, 58, bx + 18, 60], fill=hx("#8a86a8"), outline=OL)
        d.rectangle([bx + 1, 60, bx + 2, 69], fill=OL)
        d.rectangle([bx + 16, 60, bx + 17, 69], fill=OL)
        d.rectangle([bx + 3, 60, bx + 15, 67], fill=hx("#a8e0f4"))
        d.line([(bx + 4, 61), (bx + 8, 61)], fill=hx("#ffffff"))
        d.rectangle([bx + 5, 65, bx + 13, 66], fill=hx("#d9a08a"))
    return im


# ----------------------------------------------------------------------------- ground tiles

def ground_dump(variant, seed):
    base = hx("#d2c4a4")
    im, px, d = new(T, T, base)
    rnd = random.Random(seed)
    noise(px, T, T, base, seed, 40, spread=(.9, 1.06))
    for _ in range(3):
        mx, my = rnd.randrange(2, T - 6), rnd.randrange(2, T - 4)
        for dx in range(rnd.randrange(3, 6)):
            px[mx + dx, my] = hx("#b8a888")
            px[mx + dx, my + 1] = hx("#c4b494") if rnd.random() < .7 else hx("#b8a888")
    for c in ("#c8584a", "#4a7ab8", "#f4e8c8", "#3a3a48", "#6a9a58", "#e8c84a"):
        px[rnd.randrange(1, T - 1), rnd.randrange(1, T - 1)] = hx(c)
    blades(px, rnd, hx("#b8c48a"), 2)
    if variant == "b":
        d.ellipse([6, 12, 17, 18], fill=hx("#9a8468"))
        d.ellipse([7, 13, 16, 17], fill=hx("#7a8a78"))
        d.line([(8, 14), (11, 14)], fill=hx("#a8b8a4"))
        d.point((15, 5), fill=hx("#d8d4e4"))
        d.point((16, 5), fill=hx("#d8d4e4"))
    return im


def ground_arctic(variant, seed):
    base = hx("#eaf4fc")
    im, px, d = new(T, T, base)
    rnd = random.Random(seed)
    noise(px, T, T, base, seed, 30, spread=(.95, 1.03))
    for _ in range(3):
        mx, my = rnd.randrange(1, T - 8), rnd.randrange(3, T - 3)
        for dx in range(rnd.randrange(5, 9)):
            px[mx + dx, my] = hx("#d4e6f4")
            px[mx + dx, my + 1] = hx("#c4dcee") if dx % 3 == 0 else hx("#d4e6f4")
    for _ in range(5):
        x, y = rnd.randrange(1, T - 1), rnd.randrange(1, T - 1)
        px[x, y] = hx("#ffffff")
        if rnd.random() < .5:
            px[x + 1, y] = hx("#ffffff")
            px[x, y + 1] = hx("#b8e8ff")
    if variant == "b":
        d.polygon([(4, 14), (11, 11), (18, 14), (16, 19), (7, 19)], fill=hx("#bfe4f4"), outline=hx("#9ac8e4"))
        d.line([(7, 15), (10, 13)], fill=hx("#ffffff"))
        d.line([(12, 17), (14, 15)], fill=hx("#e8f8ff"))
        for (x, y) in ((19, 5), (21, 7)):
            d.rectangle([x, y, x + 1, y + 2], fill=hx("#b4cce0"))
    return im


def ground_jungle(variant, seed):
    base = hx("#a8dca0")
    im, px, d = new(T, T, base)
    rnd = random.Random(seed)
    noise(px, T, T, base, seed, 40, spread=(.9, 1.08))
    for _ in range(3):
        fx, fy = rnd.randrange(3, T - 6), rnd.randrange(4, T - 3)
        for k in range(5):
            px[fx + k, fy - (k // 2)] = hx("#5fb070")
            px[fx + k, fy + 1 - (k // 2)] = hx("#7cc888")
        for k in range(1, 4):
            px[fx + k, fy - k // 2 - 1] = hx("#8ad898") if k % 2 else px[fx + k, fy - k // 2 - 1]
    blades(px, rnd, base, 7)
    if variant == "b":
        for (x, y, c) in ((6, 7, "#ff7a8a"), (17, 15, "#ffb84a")):
            for ox, oy in ((0, -1), (-1, 0), (1, 0), (0, 1)):
                px[x + ox, y + oy] = hx(c)
            px[x, y] = hx("#ffe28a")
        for k in range(6):
            px[12 + k, 18 - k // 2] = hx("#3fae6a")
            px[12 + k, 19 - k // 2] = hx("#58c890")
    return im


def ground_city(variant, seed):
    base = hx("#d4d0e0")
    im, px, d = new(T, T, base)
    noise(px, T, T, base, seed, 50, spread=(.94, 1.05))
    for y in range(0, T, 12):
        d.line([(0, y), (T - 1, y)], fill=hx("#b8b4cc"))
        d.line([(0, y + 1), (T - 1, y + 1)], fill=hx("#e8e4f4"))
    for x in range(0, T, 12):
        d.line([(x, 0), (x, T - 1)], fill=hx("#b8b4cc"))
        d.line([(x + 1, 0), (x + 1, T - 1)], fill=hx("#e8e4f4"))
    if variant == "b":
        for (x, y) in ((6, 14), (7, 15), (8, 15), (9, 16), (10, 16), (11, 17)):
            px[x, y] = hx("#a8a4c0")
        px[15, 6], px[16, 6] = hx("#bcb8d0"), hx("#c8c4d8")
    else:
        for (x, y) in ((4, 17), (5, 18), (6, 18), (7, 19)):
            px[x, y] = hx("#a8a4c0")
    return im


# ----------------------------------------------------------------------------- roads (single, top, bottom)

def road_set(body_fn, edge_top_fn, edge_bot_fn, dash_fn=None):
    def make(kind):
        im, px, d = new(T, T)
        body_fn(im, px, d)
        if kind == "top":
            edge_top_fn(im, px, d)
            if dash_fn:
                dash_fn(d, T - 2)
        elif kind == "bot":
            edge_bot_fn(im, px, d)
            if dash_fn:
                dash_fn(d, 0)
        elif dash_fn:
            dash_fn(d, 11)
        return im
    return make("mid"), make("top"), make("bot")


def dirt_road(seed):
    base = hx("#a89478")
    rnd = random.Random(seed)

    def body(im, px, d):
        d.rectangle([0, 0, T - 1, T - 1], fill=base)
        noise(px, T, T, base, seed, 70, spread=(.88, 1.1))
        for ty in (6, 17):  # tyre tracks
            for x in range(T):
                px[x, ty] = shade(base, .8)
                px[x, ty + 1] = shade(base, .9) if x % 2 else shade(base, .8)
        for (x, y) in ((5, 11), (6, 11), (6, 12), (16, 3), (17, 3), (13, 21), (14, 21)):
            px[x, y] = hx("#6a7a70")
        for c, (x, y) in zip(("#c8584a", "#4a7ab8", "#f4e8c8"), ((10, 9), (19, 14), (3, 20))):
            px[x, y] = hx(c)

    def top(im, px, d):
        for y in range(4):
            for x in range(T):
                px[x, y] = hx(["#8a7a68", "#9a8a76", "#a8988a", "#b4a490"][y]) if (x * 5 + y * 3) % 4 else hx("#7a6a5c")
        for x in range(T):
            px[x, 4] = shade(base, .78)

    def bot(im, px, d):
        for y in range(T - 4, T):
            for x in range(T):
                px[x, y] = hx(["#b4a490", "#a8988a", "#9a8a76", "#8a7a68"][y - (T - 4)]) if (x * 5 + y * 3) % 4 else hx("#7a6a5c")
        for x in range(T):
            px[x, T - 5] = shade(base, .78)
    return road_set(body, top, bot)


def snow_road(seed):
    base = hx("#cddcec")

    def body(im, px, d):
        d.rectangle([0, 0, T - 1, T - 1], fill=base)
        noise(px, T, T, base, seed, 60, spread=(.92, 1.04))
        for ty in (7, 16):
            for x in range(T):
                px[x, ty] = hx("#a4bcd4")
                px[x, ty + 1] = hx("#b8cce0")
        for (x, y) in ((4, 4), (12, 20), (19, 12)):
            px[x, y] = hx("#ffffff")

    def top(im, px, d):
        for x in range(T):
            h = 3 + int(1.5 + 1.2 * math.sin(x * math.pi / 6))
            for y in range(h + 1):
                px[x, y] = hx("#ffffff") if y < h - 1 else hx("#c4dcee")
            px[x, h] = hx("#9ac0dc")

    def bot(im, px, d):
        for x in range(T):
            h = 3 + int(1.5 + 1.2 * math.sin(x * math.pi / 6 + 2))
            for y in range(h + 1):
                px[x, T - 1 - y] = hx("#ffffff") if y < h - 1 else hx("#c4dcee")
            px[x, T - 1 - h] = hx("#9ac0dc")
    return road_set(body, top, bot)


def jungle_road(seed):
    base = hx("#c4a074")

    def body(im, px, d):
        d.rectangle([0, 0, T - 1, T - 1], fill=base)
        noise(px, T, T, base, seed, 70, spread=(.88, 1.1))
        for (x, y, c) in ((5, 8, "#58c890"), (6, 8, "#58c890"), (15, 14, "#f4a86a"), (16, 14, "#e8885a"), (10, 19, "#3fae6a"), (20, 5, "#f4a86a")):
            px[x, y] = hx(c)
        for k in range(8):  # a root across the path
            px[2 + k, 11 + (k // 3)] = hx("#8a6a58")
            px[2 + k, 12 + (k // 3)] = hx("#a8846a")

    def top(im, px, d):
        for x in range(T):
            h = 3 + int(1 + 1.4 * math.sin(x * math.pi / 3))
            for y in range(h + 1):
                px[x, y] = hx("#3fae6a") if y < h - 1 else hx("#2a8a58")
            if x % 6 == 0:
                px[x, h + 1] = hx("#2a8a58")
            px[x, 0] = hx("#58c890")

    def bot(im, px, d):
        for x in range(T):
            h = 3 + int(1 + 1.4 * math.sin(x * math.pi / 3 + 1.5))
            for y in range(h + 1):
                px[x, T - 1 - y] = hx("#3fae6a") if y < h - 1 else hx("#2a8a58")
            px[x, T - 1] = hx("#58c890")
    return road_set(body, top, bot)


def city_road(seed):
    base = hx("#8f8cae")

    def body(im, px, d):
        d.rectangle([0, 0, T - 1, T - 1], fill=base)
        noise(px, T, T, base, seed, 80, spread=(.9, 1.08))
        for (cx, cy) in ((4, 9), (15, 15)):
            for i in range(5):
                px[cx + i, cy + (i % 2)] = shade(base, .8)

    def top(im, px, d):
        d.rectangle([0, 0, T - 1, 3], fill=hx("#e4e0f0"))
        d.line([(0, 3), (T - 1, 3)], fill=hx("#aca8c4"))
        d.line([(0, 4), (T - 1, 4)], fill=shade(base, .8))
        for x in range(0, T, 12):
            d.line([(x, 0), (x, 3)], fill=hx("#c8c4dc"))

    def bot(im, px, d):
        d.rectangle([0, T - 4, T - 1, T - 1], fill=hx("#e4e0f0"))
        d.line([(0, T - 4), (T - 1, T - 4)], fill=hx("#f4f2fa"))
        d.line([(0, T - 5), (T - 1, T - 5)], fill=shade(base, .8))
        for x in range(0, T, 12):
            d.line([(x, T - 4), (x, T - 1)], fill=hx("#c8c4dc"))

    def dashes(d, y):
        d.line([(0, y), (T - 1, y)], fill=hx("#f4d85a"))
        d.line([(0, y + 2), (T - 1, y + 2)], fill=hx("#f4d85a"))
    return road_set(body, top, bot, dashes)


# ----------------------------------------------------------------------------- water + bridges

def water_gen(base_hex, frame, kind, top_rows, bot_rows, foam, deco=None, foam_row_top=5):
    base = hx(base_hex)
    im, px, d = new(T, T, base)
    for y in range(T):
        t = y / (T - 1)
        c = mix(shade(base, .94), shade(base, 1.05), t) if kind != "bot" else mix(shade(base, 1.0), shade(base, .88), t)
        for x in range(T):
            px[x, y] = c
    for (x, y, l) in ((2, 5, 6), (13, 9, 5), (6, 14, 7), (17, 19, 5), (1, 21, 4)):
        xx = (x + frame * 12) % T
        for i in range(l):
            px[(xx + i) % T, y] = shade(base, 1.2)
        for i in range(l - 2):
            px[(xx + i + 1) % T, y + 1] = shade(base, .9)
    for (x, y) in ([(5, 2), (14, 8), (2, 15), (19, 18)] if frame == 0 else [(11, 3), (4, 10), (16, 14), (8, 20)]):
        px[x, y] = hx("#ffffff")
        px[(x + 1) % T, y] = hx("#e8f8ff")
    if deco:
        deco(px, d, frame)
    fm = lambda x, thr, amp: int(thr + amp * math.sin((x + frame * 6) * math.pi / 6))
    if kind == "top":
        for x in range(T):
            for y, col in enumerate(top_rows):
                px[x, y] = hx(col) if not callable(col) else col(x)
            n = len(top_rows)
            px[x, n] = shade(base, .72)
            px[x, n + 1] = shade(base, .86)
            if foam and fm(x, 2.2, 1.2) >= 3:
                px[x, n + 2] = hx(foam)
    elif kind == "bot":
        for x in range(T):
            for y, col in enumerate(bot_rows):
                px[x, T - 1 - y] = hx(col) if not callable(col) else col(x)
            n = len(bot_rows)
            if foam and fm(x, 1.5, 1.2) >= 2:
                px[x, T - 1 - n] = hx(foam)
    return im


def deco_sludge(px, d, f):
    for (x, y, c) in (((5 + f * 4) % T, 10, "#b8c860"), ((6 + f * 4) % T, 10, "#d8e088"), ((16 - f * 3) % T, 16, "#a89060"), ((9 + f * 2) % T, 4, "#d8e088")):
        px[x, y] = hx(c)
    d.ellipse([(14 + f * 2) % 20, 12, (14 + f * 2) % 20 + 2, 14], outline=hx("#d8e088"))


def deco_floes(px, d, f):
    for (x, y, w) in ((3, 6, 7), (14, 15, 6), (8, 20, 5)):
        xx = (x + f * 12) % T
        for i in range(w):
            for j in range(2):
                px[(xx + i) % T, y + j] = hx("#f4fcff") if j == 0 else hx("#b4d8ec")
        px[(xx + 1) % T, y - 1] = hx("#ffffff")
        px[(xx + w) % T, y] = hx("#9ac0dc")


def deco_pads(px, d, f):
    for (x, y) in ((5, 8), (15, 17)):
        xx = (x + f * 2) % (T - 3)
        d.ellipse([xx, y, xx + 4, y + 2], fill=hx("#58c890"), outline=hx("#2a8a58"))
        px[xx + 2, y] = hx("#ff9ec8") if x == 5 else hx("#fff2a8")


def deco_neon(px, d, f):
    for (x, y, c) in (((3 + f * 5) % T, 7, "#ff8ac8"), ((4 + f * 5) % T, 7, "#ff8ac8"), ((14 - f * 4) % T, 13, "#8ae8ff"), ((15 - f * 4) % T, 13, "#8ae8ff"),
                      ((9 + f * 3) % T, 19, "#ffe28a")):
        px[x, y] = hx(c)


def bridge_gen(style, seed):
    im, px, d = new(T, T, hx("#e4bf94"))
    rnd = random.Random(seed)
    if style == "scrap":
        d.rectangle([0, 0, T - 1, T - 1], fill=hx("#8a8a98"))
        for row in range(4):
            y0 = row * 6
            c = hx(rnd.choice(["#a89a8a", "#9a8c7c", "#b0a290"]))
            d.rectangle([0, y0, T - 1, y0 + 4], fill=c)
            d.line([(0, y0), (T - 1, y0)], fill=shade(c, 1.15))
            d.line([(0, y0 + 5), (T - 1, y0 + 5)], fill=hx("#5a5060"))
            for rx in (rnd.randrange(3, 7), rnd.randrange(15, 20)):
                d.point((rx, y0 + 2), fill=hx("#c8584a"))
        rail, post = hx("#c8584a"), hx("#5a4050")
        for x0, x1 in ((0, 3), (T - 4, T - 1)):
            d.rectangle([x0, 0, x1, T - 1], fill=rail)
            for y in range(0, T, 6):
                d.rectangle([x0, y, x1, y + 1], fill=post)
        return im
    if style == "ice":
        for row in range(4):
            y0 = row * 6
            c = hx(rnd.choice(["#d8c4a4", "#cdb894", "#e0cdb0"]))
            d.rectangle([0, y0, T - 1, y0 + 4], fill=c)
            d.line([(0, y0), (T - 1, y0)], fill=hx("#ffffff"))
            d.line([(0, y0 + 5), (T - 1, y0 + 5)], fill=hx("#9a8870"))
            for sx in range(rnd.randrange(1, 5), T, 9):
                d.line([(sx, y0 + 1), (sx + 2, y0 + 1)], fill=hx("#f4fcff"))
        for x0, x1 in ((0, 3), (T - 4, T - 1)):
            d.rectangle([x0, 0, x1, T - 1], fill=hx("#b4d8ec"))
            d.line([(x0 + 1, 0), (x0 + 1, T - 1)], fill=hx("#f4fcff"))
            d.line([(x1, 0), (x1, T - 1)], fill=hx("#7aa8c8"))
            for y in range(2, T, 12):
                d.rectangle([x0, y, x1, y + 2], fill=hx("#ffffff"))
                d.line([(x0 + 1, y + 3), (x0 + 1, y + 5)], fill=hx("#cfe8f8"))
        return im
    if style == "vine":
        for row in range(4):
            y0 = row * 6
            c = hx(rnd.choice(["#a8744a", "#9a6840", "#b4805a"]))
            d.rectangle([0, y0, T - 1, y0 + 4], fill=c)
            d.line([(0, y0), (T - 1, y0)], fill=shade(c, 1.2))
            d.line([(0, y0 + 5), (T - 1, y0 + 5)], fill=hx("#5a3a28"))
            d.point((rnd.randrange(5, 18), y0 + 2), fill=hx("#58c890"))
        for x0, x1 in ((0, 3), (T - 4, T - 1)):
            d.rectangle([x0, 0, x1, T - 1], fill=hx("#6a4a30"))
            for y in range(0, T, 4):
                d.line([(x0, y), (x1, y + 2)], fill=hx("#58c890") if (y // 4) % 2 else hx("#2a8a58"))
        return im
    # city: a small stone bridge: running-bond slab deck, ashlar parapets and lamp-topped piers
    OLs = hx("#4a4668")
    d.rectangle([0, 0, T - 1, T - 1], fill=hx("#7a7698"))
    tones = ["#aca8c6", "#b8b4d2", "#a09cbc", "#b4b0cc"]
    for row in range(4):
        y0 = row * 6
        off = 6 if row % 2 else 0
        for bx in range(-12, T, 12):
            x0 = bx + off
            c = hx(rnd.choice(tones))
            d.rectangle([x0 + 1, y0 + 1, x0 + 10, y0 + 5], fill=c)
            d.line([(x0 + 1, y0 + 1), (x0 + 10, y0 + 1)], fill=shade(c, 1.12))
            d.line([(x0 + 1, y0 + 5), (x0 + 10, y0 + 5)], fill=shade(c, .88))
    for x0, x1, sx in ((0, 4, 5), (T - 5, T - 1, T - 6)):  # parapet walls with shadow cast onto the deck
        for y in range(T):
            px[sx, y] = shade(px[sx, y], .62)
        d.rectangle([x0, 0, x1, T - 1], fill=hx("#cfcbe4"), outline=OLs)
        for y in range(2, T, 6):
            d.line([(x0 + 1, y), (x1 - 1, y)], fill=hx("#a8a4c4"))
        for y in range(5, T, 6):
            d.line([(x0 + 2, y - 2), (x0 + 2, y)], fill=hx("#a8a4c4"))
        d.line([(x0 + 1, 0), (x0 + 1, T - 1)], fill=hx("#f4f2fa"))
    for y in (0, 12):  # piers with a lamp on top
        for x0 in (0, T - 6):
            d.rectangle([x0, y, x0 + 5, y + 5], fill=hx("#dedaf0"), outline=OLs)
            d.line([(x0 + 1, y + 1), (x0 + 4, y + 1)], fill=hx("#ffffff"))
            d.line([(x0 + 1, y + 4), (x0 + 4, y + 4)], fill=hx("#b4b0cc"))
            if y == 0:
                d.rectangle([x0 + 2, y + 2, x0 + 3, y + 3], fill=hx("#ffe28a"))
    return im


# ----------------------------------------------------------------------------- main

def tiles():
    for sc, pre, fn, seed in (("dump", "", ground_dump, 81), ("arctic", "", ground_arctic, 91), ("jungle", "", ground_jungle, 101), ("city", "play_", ground_city, 111)):
        save("tiles/%sground_%s_a.png" % (pre, sc), fn("a", seed))
        save("tiles/%sground_%s_b.png" % (pre, sc), fn("b", seed + 1))
    for sc, pre, fn, seed in (("dump", "", dirt_road, 3), ("arctic", "", snow_road, 4), ("jungle", "", jungle_road, 5), ("city", "play_", city_road, 6)):
        mid, top, bot = fn(seed)
        if not pre:
            save("tiles/road_%s.png" % sc, mid)
        save("tiles/%sroad_%s_top.png" % (pre, sc), top)
        save("tiles/%sroad_%s_bot.png" % (pre, sc), bot)
    cfg = {
        "dump": ("#8aa070", ["#8a7a68", "#9a8a76", "#a8988a", "#b4a490"], ["#b4a490", "#a8988a", "#8a7a68"], "#e8f0c8", deco_sludge),
        "arctic": ("#7ab8d8", ["#ffffff", "#e4f2fc", "#c4dcee", "#9ac0dc"], ["#9ac0dc", "#c4dcee", "#ffffff"], "#ffffff", deco_floes),
        "jungle": ("#5aa8a0", ["#58c890", "#3fae6a", "#2a8a58", "#2a6a48"], ["#2a6a48", "#3fae6a", "#58c890"], "#d4f4e4", deco_pads),
        "city": ("#5a78b0", ["#e4e0f0", "#c8c4dc", "#9a96b4", "#6a6688"], ["#6a6688", "#9a96b4", "#c8c4dc"], "#c8e0f4", deco_neon),
    }
    for sc, (wt, tr, br, foam, deco) in cfg.items():
        for f in (0, 1):
            save("tiles/water_%s_%d.png" % (sc, f), water_gen(wt, f, "mid", tr, br, foam, deco))
            save("tiles/water_%s_top_%d.png" % (sc, f), water_gen(wt, f, "top", tr, br, foam, deco))
            save("tiles/water_%s_bot_%d.png" % (sc, f), water_gen(wt, f, "bot", tr, br, foam, deco))
    for sc, style in (("dump", "scrap"), ("arctic", "ice"), ("jungle", "vine"), ("city", "city")):
        save("tiles/bridge_%s.png" % sc, bridge_gen(style, 7))


def backdrops():
    for name, fn in (("dump", backdrop_dump), ("arctic", backdrop_arctic), ("jungle", backdrop_jungle), ("play_city", backdrop_city)):
        save("backdrop/%s.png" % name, fn())


if __name__ == "__main__":
    tiles()
    backdrops()
    print("level 7-10 art written")
