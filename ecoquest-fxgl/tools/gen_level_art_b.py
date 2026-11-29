#!/usr/bin/env python3
"""Redraws the art for levels 4-6: Industrial Zone (ind), Market Rush (market), Sunny Beach (beach).

Usage:  python3 tools/gen_level_art_b.py        (needs Pillow; reuses the helpers of gen_level_art.py)
Output: backdrop/{ind,market,beach}.png and the ground, road, water and bridge tiles of those three scenes.

Boss scenes (city, river_story, mound_arena, palace...) are not touched.
"""
import math
import random

from gen_level_art import (T, hx, mix, shade, save, new, dgrad, noise, cloud, hills, skyline, puff, factory, tank, pylon, pipe_leak,
                           barrels, bird, blades, fence, lamp, canopy)

OL = hx("#5a4470")


# ----------------------------------------------------------------------------- level 4: industrial zone

def cooling_tower(d, x, base, w, h):
    for y in range(h + 1):
        t = y / h
        hw = w / 2 * (0.72 + 0.28 * (2 * t - 1) ** 2)
        yy = base - h + y
        d.line([(x + w / 2 - hw - 1, yy), (x + w / 2 + hw + 1, yy)], fill=OL)
    for y in range(h + 1):
        t = y / h
        hw = w / 2 * (0.72 + 0.28 * (2 * t - 1) ** 2)
        yy = base - h + y
        d.line([(x + w / 2 - hw, yy), (x + w / 2 + hw, yy)], fill=hx("#c4c0d4"))
        d.line([(x + w / 2 + hw - 4, yy), (x + w / 2 + hw, yy)], fill=hx("#9c98b4"))
        d.line([(x + w / 2 - hw, yy), (x + w / 2 - hw + 1, yy)], fill=hx("#e4e0f0"))
    for yy in range(base - h + 6, base - 2, 6):
        d.line([(x + 2, yy), (x + w - 2, yy)], fill=hx("#aeaac4"))
    S = (hx("#f4eefa"), hx("#ffffff"), hx("#d8d0e8"))
    for dx, dy, r in ((w // 2, -4, 4), (w // 2 + 5, -10, 5), (w // 2 - 3, -17, 6), (w // 2 + 7, -25, 6)):
        puff(d, x + dx, base - h + dy, r, S)


def flare(d, x, base, h):
    d.line([(x, base), (x + 3, base - h)], fill=OL)
    d.line([(x + 8, base), (x + 5, base - h)], fill=OL)
    for yy in range(base - 4, base - h, -5):
        d.line([(x + 1, yy), (x + 7, yy - 3)], fill=hx("#8a86a8"))
        d.line([(x + 7, yy), (x + 1, yy - 3)], fill=hx("#8a86a8"))
    d.rectangle([x + 2, base - h - 2, x + 6, base - h], fill=hx("#6a6688"), outline=OL)
    d.polygon([(x + 4, base - h - 12), (x + 1, base - h - 4), (x + 7, base - h - 4)], fill=hx("#ff9a58"))
    d.polygon([(x + 4, base - h - 9), (x + 2, base - h - 4), (x + 6, base - h - 4)], fill=hx("#ffe28a"))
    d.point((x + 4, base - h - 6), fill=hx("#ffffff"))


def pipes(d, x0, x1, y):
    d.rectangle([x0, y - 2, x1, y + 1], fill=hx("#9aa4b8"), outline=OL)
    d.line([(x0 + 1, y - 1), (x1 - 1, y - 1)], fill=hx("#d4dcea"))
    for x in range(x0 + 6, x1 - 2, 12):
        d.rectangle([x, y - 3, x + 1, y + 2], fill=hx("#6a6688"))
        d.rectangle([x, y + 2, x + 1, y + 7], fill=OL)


def smokestack(d, x, base, h):
    d.polygon([(x, base), (x + 2, base - h), (x + 6, base - h), (x + 8, base)], fill=hx("#a8566a"), outline=OL)
    for yy in range(base - h + 4, base - 4, 9):
        d.line([(x + 2 + (base - yy) // 12, yy), (x + 6 - (base - yy) // 12 + 2, yy)], fill=hx("#f4eefa"))
    S = (hx("#a8a0bc"), hx("#c4bcd4"), hx("#8a82a4"))
    for dx, dy, r in ((4, -4, 3), (7, -10, 4), (12, -17, 5), (18, -23, 6)):
        puff(d, x + dx, base - h + dy, r, S)


def backdrop_ind():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 46, hx("#a4acc8"), hx("#f0d8d0"))
    d.ellipse([300, 10, 314, 24], fill=hx("#ecd8b8"))
    d.ellipse([302, 12, 312, 22], fill=hx("#f6e8cc"))
    for cx, cy, cw in ((30, 12, 34), (150, 6, 30), (240, 16, 28)):
        cloud(d, cx, cy, cw, "#dcd4e8", "#b8aece")
    skyline(d, W, 42, 17, hx("#8a84ac"), hx("#e8dca0"), 18)
    hills(px, W, 42, 2, 24, 3.1, hx("#b4d0bc"), hx("#c8e0cc"), 52)
    for x in range(-2, W + 8, 20):
        canopy(d, x, 47 + (x * 5) % 3, 7, (hx("#78b4b0"), hx("#4a8890"), hx("#aedcd4")))
    d.rectangle([0, 52, W, 72], fill=hx("#cfe0c8"))
    noise(px, W, H, hx("#cfe0c8"), 9, 170, y0=52)
    cooling_tower(d, 16, 67, 30, 32)
    cooling_tower(d, 52, 67, 26, 26)
    smokestack(d, 90, 67, 36)
    factory(d, 104, 67, 36, 18, 5)
    pipes(d, 140, 200, 62)
    tank(d, 150, 67, 12, 16)
    tank(d, 168, 67, 12, 12)
    flare(d, 190, 67, 34)
    factory(d, 208, 67, 40, 22, 6)
    smokestack(d, 254, 67, 30)
    tank(d, 270, 67, 12, 18)
    pylon(d, 292, 67)
    factory(d, 312, 67, 40, 16, 7)
    d.line([(296, 46), (360, 46)], fill=OL)
    pipe_leak(d, 82, 69)
    pipe_leak(d, 284, 69)
    barrels(d, 98, 71)
    barrels(d, 246, 71)
    for x0, x1 in ((0, 100), (140, 260), (300, 360)):
        for x in range(x0, x1, 5):
            d.line([(x, 70), (x, 64)], fill=hx("#9a8cb8"))
        d.line([(x0, 64), (x1, 64)], fill=hx("#9a8cb8"))
        for x in range(x0 + 3, x1 - 3, 22):
            d.rectangle([x, 62, x + 6, 66], fill=hx("#f4d85a"), outline=OL)
            d.line([(x + 1, 66), (x + 5, 62)], fill=OL)
    return im


# ----------------------------------------------------------------------------- level 5: market

AWN = (("#f08a8a", "#ffe8e8"), ("#f7d88a", "#fff6d8"), ("#8fb8f0", "#e4f0ff"), ("#9ad8a8", "#e4f8e8"), ("#c8a8ff", "#f0e8ff"), ("#ffb878", "#fff0e0"))


def stall(d, x, base, w, i):
    c1, c2 = AWN[i % len(AWN)]
    d.rectangle([x + 1, base - 16, x + 2, base], fill=OL)
    d.rectangle([x + w - 3, base - 16, x + w - 2, base], fill=OL)
    d.rectangle([x + 2, base - 7, x + w - 3, base], fill=hx("#c49a7a"), outline=OL)
    d.line([(x + 3, base - 6), (x + w - 4, base - 6)], fill=hx("#e4bc9a"))
    d.rectangle([x, base - 18, x + w, base - 12], fill=hx(c1), outline=OL)
    for sx in range(x + 1, x + w, 6):
        d.rectangle([sx, base - 17, sx + 2, base - 12], fill=hx(c2))
    for sx in range(x, x + w, 3):
        d.ellipse([sx, base - 13, sx + 3, base - 10], fill=hx(c1 if (sx - x) % 6 == 0 else c2), outline=OL)
    kind = i % 3
    for k, sx in enumerate(range(x + 4, x + w - 5, 4)):
        col = [("#ff6a6a", "#ffb84a", "#9ad87a"), ("#ffe28a", "#ffb84a", "#ff9ec8"), ("#9ad87a", "#ffb84a", "#ff6a6a")][kind][k % 3]
        d.ellipse([sx, base - 10, sx + 3, base - 7], fill=hx(col), outline=OL)
        d.point((sx + 1, base - 10), fill=hx("#ffffff"))


def crate(d, x, y, fruit=None):
    d.rectangle([x, y - 7, x + 8, y], fill=hx("#d9b08a"), outline=OL)
    d.line([(x + 1, y - 4), (x + 7, y - 4)], fill=hx("#b88a62"))
    if fruit:
        for k in range(3):
            d.ellipse([x + 1 + k * 2, y - 10, x + 3 + k * 2, y - 8], fill=hx(fruit), outline=OL)


def facade(d, x, base, w, h, wall, roof, seed):
    rnd = random.Random(seed)
    top = base - h
    wl = hx(wall)
    d.rectangle([x, top, x + w, base], fill=wl, outline=OL)
    d.rectangle([x + w - 3, top + 1, x + w - 1, base - 1], fill=shade(wl, .9))
    d.rectangle([x - 1, top - 3, x + w + 1, top], fill=hx(roof), outline=OL)
    d.line([(x, top - 2), (x + w, top - 2)], fill=shade(hx(roof), 1.2))
    for wy in range(top + 4, base - 14, 9):
        for wx in range(x + 3, x + w - 6, 8):
            d.rectangle([wx - 1, wy - 1, wx + 4, wy + 5], fill=hx("#fbf9ff"), outline=OL)
            d.rectangle([wx, wy, wx + 3, wy + 4], fill=hx("#9ad1f2"))
            d.line([(wx, wy), (wx + 2, wy)], fill=hx("#d8f0ff"))
            d.rectangle([wx - 2, wy, wx - 2, wy + 4], fill=hx("#9b6a7a"))
            d.rectangle([wx + 5, wy, wx + 5, wy + 4], fill=hx("#9b6a7a"))


def clock_tower(d, x, base, h):
    d.rectangle([x, base - h, x + 14, base], fill=hx("#e8d4c4"), outline=OL)
    d.rectangle([x + 11, base - h + 1, x + 13, base - 1], fill=hx("#cdb4a4"))
    for yy in range(base - h + 18, base - 3, 4):
        d.line([(x + 1, yy), (x + 10, yy)], fill=hx("#d8c0b0"))
    d.ellipse([x + 2, base - h + 4, x + 12, base - h + 14], fill=hx("#fbf9ff"), outline=OL)
    d.line([(x + 7, base - h + 9), (x + 7, base - h + 6)], fill=OL)
    d.line([(x + 7, base - h + 9), (x + 10, base - h + 9)], fill=OL)
    d.polygon([(x - 2, base - h), (x + 7, base - h - 12), (x + 16, base - h)], fill=OL)
    d.polygon([(x - 1, base - h - 1), (x + 7, base - h - 11), (x + 15, base - h - 1)], fill=hx("#e8808a"))
    d.line([(x + 7, base - h - 12), (x + 7, base - h - 16)], fill=OL)
    d.point((x + 7, base - h - 17), fill=hx("#ffe28a"))


def bunting(d, x0, x1, y, sag, seed):
    cols = ["#f08a8a", "#f7d88a", "#8fb8f0", "#9ad8a8", "#c8a8ff"]
    pts = [(x, y + int(sag * math.sin((x - x0) / (x1 - x0) * math.pi))) for x in range(x0, x1 + 1)]
    for x, yy in pts:
        d.point((x, yy), fill=OL)
    for i, (x, yy) in enumerate(pts[3::6]):
        d.polygon([(x, yy), (x + 4, yy), (x + 2, yy + 4)], fill=hx(cols[i % len(cols)]), outline=OL)


def balloon(d, x, y, c):
    d.ellipse([x - 3, y - 4, x + 3, y + 3], fill=hx(c), outline=OL)
    d.point((x - 1, y - 2), fill=hx("#ffffff"))
    d.line([(x, y + 4), (x + 1, y + 12)], fill=hx("#9a8cb8"))


def backdrop_market():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 52, hx("#b4dcff"), hx("#fdeef6"))
    d.ellipse([24, 6, 42, 24], fill=hx("#fff6d8"))
    d.ellipse([26, 8, 40, 22], fill=hx("#fffbe8"))
    for cx, cy, cw in ((90, 8, 30), (200, 14, 26), (290, 6, 34)):
        cloud(d, cx, cy, cw)
    skyline(d, W, 40, 41, hx("#c8c0e0"), hx("#fbefb8"), 13)
    d.rectangle([0, 52, W, 72], fill=hx("#ecd9bf"))
    for yy in range(53, 72, 4):
        for xx in range((yy // 4 % 2) * 4, W, 8):
            d.rectangle([xx, yy, xx + 6, yy + 2], fill=hx("#f4e4cc"))
    noise(px, W, H, hx("#ecd9bf"), 12, 120, y0=52)
    fac = [(4, 28, 30, "#fde0e8", "#c8586a"), (40, 26, 26, "#fff2c8", "#6a8ad0"), (72, 30, 28, "#dcf4dc", "#c8586a"), (176, 24, 28, "#d6ecfb", "#8a6ad0"),
           (210, 30, 30, "#fde0e8", "#6a8ad0"), (246, 26, 26, "#fff2c8", "#c8586a"), (278, 30, 28, "#dcf4dc", "#8a6ad0"), (312, 24, 30, "#fbe6c4", "#6a8ad0")]
    for i, (x, h, w, wall, roof) in enumerate(fac):
        facade(d, x, 58, w, h, wall, roof, i)
    clock_tower(d, 112, 60, 40)
    bunting(d, 4, 110, 30, 6, 1)
    bunting(d, 126, 250, 28, 7, 2)
    bunting(d, 250, 358, 32, 6, 3)
    for i, x in enumerate((2, 62, 122, 182, 242, 302)):
        stall(d, x, 70, 30, i)
    crate(d, 36, 71, "#ff6a6a")
    crate(d, 156, 71, "#ffb84a")
    crate(d, 276, 71, "#9ad87a")
    balloon(d, 60, 38, "#f08a8a")
    balloon(d, 66, 34, "#8fb8f0")
    balloon(d, 270, 36, "#f7d88a")
    lamp(d, 98, 70)
    lamp(d, 342, 70)
    return im


# ----------------------------------------------------------------------------- level 6: beach

def palm(d, x, base, h, lean=1):
    pts = [(x + lean * int(4 * (t / h) ** 2), base - t) for t in range(h + 1)]
    for px_, py in pts:
        d.rectangle([px_ - 1, py, px_ + 1, py], fill=OL)
    for i, (px_, py) in enumerate(pts):
        d.rectangle([px_, py, px_ + 1 - 1, py], fill=hx("#c49a7a" if i % 3 else "#a87a5e"))
    tx, ty = pts[-1]
    fronds = [(-11, 1), (-8, -4), (-3, -7), (4, -7), (9, -4), (12, 1), (-9, 6), (10, 6)]
    for dx, dy in fronds:
        for k in range(1, 7):
            fx, fy = tx + dx * k / 6, ty + dy * k / 6 + (k * k / 14 if dy >= -4 else 0)
            d.ellipse([fx - 1, fy - 1, fx + 1, fy + 1], fill=hx("#3a9a6e" if k % 2 else "#58c890"))
    d.ellipse([tx - 2, ty, tx + 1, ty + 3], fill=hx("#8a5a3a"), outline=OL)
    d.ellipse([tx + 1, ty + 1, tx + 4, ty + 4], fill=hx("#8a5a3a"), outline=OL)


def umbrella(d, x, base, c1, c2, w=14):
    d.line([(x, base - 14), (x, base)], fill=OL)
    d.pieslice([x - w // 2, base - 22, x + w // 2, base - 8], 180, 360, fill=hx(c1), outline=OL)
    for k, sx in enumerate(range(x - w // 2 + 1, x + w // 2, 3)):
        d.line([(sx, base - 15), (x, base - 22)], fill=hx(c2))
    d.point((x, base - 23), fill=OL)
    d.rectangle([x - 8, base - 1, x + 8, base + 1], fill=hx("#f08a8a"), outline=OL)
    d.line([(x - 6, base), (x + 6, base)], fill=hx("#fbf9ff"))


def sandcastle(d, x, base):
    OLs = hx("#b8946a")
    d.rectangle([x, base - 8, x + 18, base], fill=hx("#ecd098"), outline=OLs)
    d.rectangle([x + 6, base - 14, x + 12, base - 8], fill=hx("#f0d8a4"), outline=OLs)
    for tx in (x - 2, x + 16):
        d.rectangle([tx, base - 14, tx + 4, base], fill=hx("#ecd098"), outline=OLs)
        for kx in (tx, tx + 2, tx + 4):
            d.rectangle([kx, base - 16, kx, base - 14], fill=hx("#ecd098"), outline=OLs)
    d.rectangle([x + 8, base - 5, x + 10, base], fill=hx("#9a7a5a"))
    d.line([(x + 9, base - 14), (x + 9, base - 20)], fill=OL)
    d.polygon([(x + 9, base - 20), (x + 14, base - 18), (x + 9, base - 16)], fill=hx("#f08a8a"))


def lifeguard(d, x, base):
    d.line([(x + 2, base), (x + 4, base - 10)], fill=OL)
    d.line([(x + 14, base), (x + 12, base - 10)], fill=OL)
    d.rectangle([x, base - 20, x + 16, base - 10], fill=hx("#fbf9ff"), outline=OL)
    d.rectangle([x + 3, base - 18, x + 13, base - 13], fill=hx("#9ad1f2"), outline=OL)
    d.polygon([(x - 2, base - 20), (x + 8, base - 27), (x + 18, base - 20)], fill=hx("#f08a8a"), outline=OL)
    d.line([(x + 1, base - 10), (x + 15, base - 10)], fill=hx("#f08a8a"))
    d.rectangle([x + 6, base - 4, x + 10, base], fill=hx("#fbf9ff"), outline=OL)


def sailboat(d, x, y):
    d.polygon([(x, y), (x + 14, y), (x + 11, y + 4), (x + 3, y + 4)], fill=hx("#e8808a"), outline=OL)
    d.line([(x + 7, y), (x + 7, y - 14)], fill=OL)
    d.polygon([(x + 8, y - 13), (x + 8, y - 1), (x + 14, y - 1)], fill=hx("#fbf9ff"), outline=OL)
    d.polygon([(x + 6, y - 11), (x + 6, y - 1), (x + 1, y - 1)], fill=hx("#ffe8e8"), outline=OL)


def backdrop_beach():
    W, H = 360, 72
    im, px, d = new(W, H)
    dgrad(px, W, 0, 34, hx("#8fd8ff"), hx("#e8f8ff"))
    d.ellipse([290, 6, 308, 24], fill=hx("#fff6d8"))
    d.ellipse([292, 8, 306, 22], fill=hx("#fffbe8"))
    for cx, cy, cw in ((18, 10, 32), (110, 4, 30), (190, 14, 26), (250, 6, 34)):
        cloud(d, cx, cy, cw)
    d.polygon([(310, 34), (330, 26), (350, 34)], fill=hx("#9cc8b0"))
    d.polygon([(318, 34), (334, 28), (346, 34)], fill=hx("#b4dcc4"))
    dgrad(px, W, 34, 52, hx("#6ac8e8"), hx("#9ae8ee"), 5)
    for yy in (37, 41, 44, 47, 50):
        for xx in range((yy * 7) % 11, W, 11):
            d.line([(xx, yy), (xx + 3, yy)], fill=hx("#e8fcff"))
    d.line([(0, 34), (W, 34)], fill=hx("#c8f0f8"))
    sailboat(d, 224, 40)
    sailboat(d, 60, 38)
    for x in range(W):
        wave = int(2 + 1.4 * math.sin(x / 5.0))
        d.point((x, 52 - wave), fill=hx("#f4fcff"))
        d.point((x, 52 - wave + 1), fill=hx("#c8f0f8"))
    d.rectangle([0, 53, W, 72], fill=hx("#f8ecc4"))
    noise(px, W, H, hx("#f8ecc4"), 14, 170, y0=53)
    for yy in (56, 60, 64, 68):
        for xx in range((yy * 5) % 17, W, 17):
            d.line([(xx, yy), (xx + 5, yy)], fill=hx("#e8d4a0"))
    palm(d, 24, 70, 34, 1)
    palm(d, 118, 70, 28, -1)
    palm(d, 262, 70, 32, 1)
    palm(d, 340, 70, 26, -1)
    umbrella(d, 70, 69, "#f08a8a", "#fbf9ff")
    umbrella(d, 204, 69, "#8fb8f0", "#fbf9ff")
    sandcastle(d, 158, 69)
    lifeguard(d, 296, 69)
    for bx, by in ((120, 14), (132, 19), (44, 22), (260, 12)):
        bird(d, bx, by)
    d.ellipse([100, 66, 105, 71], fill=hx("#ff9ec8"), outline=OL)
    d.line([(100, 68), (105, 68)], fill=hx("#fbf9ff"))
    return im


# ----------------------------------------------------------------------------- tiles (24x24 logical)

def ground_ind(variant, seed):
    base = hx("#cfe0c8")
    im, px, d = new(T, T, base)
    rnd = random.Random(seed)
    noise(px, T, T, base, seed, 30, spread=(.93, 1.06))
    dirt = hx("#b8b49c")
    for _ in range(3):
        mx, my = rnd.randrange(2, T - 6), rnd.randrange(2, T - 5)
        for dx in range(rnd.randrange(3, 6)):
            for dy in range(2):
                px[mx + dx, my + dy] = dirt if rnd.random() < .8 else shade(dirt, .86)
    for _ in range(6):
        px[rnd.randrange(T), rnd.randrange(T)] = hx("#9a96a8")
    blades(px, rnd, base, 5)
    if variant == "b":
        for (x, y) in ((6, 15), (7, 15), (8, 16), (7, 16), (6, 16)):
            px[x, y] = hx("#6a6688") if (x + y) % 2 else hx("#8a86a8")
        for (x, y) in ((16, 6), (17, 6)):
            px[x, y] = hx("#c8b84a")
        px[16, 5] = hx("#a8d8a0")
    return im


def pavers(seed, tones, grout, edge=0):
    im, px, d = new(T, T, hx(grout))
    rnd = random.Random(seed)
    for row in range(3):
        y0 = row * 8
        off = 6 if row % 2 else 0
        for bx in range(-12, T, 12):
            x0 = bx + off
            c = hx(rnd.choice(tones))
            d.rectangle([x0 + 1, y0 + 1, x0 + 10, y0 + 6], fill=c)
            d.line([(x0 + 1, y0 + 1), (x0 + 10, y0 + 1)], fill=shade(c, 1.04))
            d.line([(x0 + 1, y0 + 6), (x0 + 10, y0 + 6)], fill=shade(c, .95))
    return im


def ground_market(variant, seed):
    im = pavers(seed, ["#f6ecd8", "#f2e6d0", "#f8f0de", "#f0e2cc"], "#e0d0b8")
    px = im.load()
    if variant == "b":
        for (x, y) in ((5, 7), (6, 7), (14, 15), (15, 15), (6, 6), (14, 14)):
            px[x, y] = hx("#b4e0b4")
        px[10, 23] = hx("#ff9ec8")
    return im


def ground_beach(variant, seed):
    base = hx("#f8ecc4")
    im, px, d = new(T, T, base)
    rnd = random.Random(seed)
    noise(px, T, T, base, seed, 40, spread=(.93, 1.05))
    for (x, y, l) in ((2, 5, 7), (13, 11, 6), (5, 18, 8)):
        for i in range(l):
            px[(x + i) % T, y + (1 if i in (0, l - 1) else 0)] = hx("#e8d4a0")
            px[(x + i) % T, y - 1 if i not in (0, l - 1) else y] = hx("#fdf4d8")
    for _ in range(8):
        px[rnd.randrange(T), rnd.randrange(T)] = hx("#d8c08c")
    if variant == "b":
        for (x, y) in ((6, 7), (7, 6), (8, 7), (7, 8)):
            px[x, y] = hx("#ff9ec8") if (x, y) != (7, 7) else hx("#ffd4e4")
        px[7, 7] = hx("#ffd4e4")
        px[16, 15], px[17, 15], px[16, 16] = hx("#ffb878"), hx("#ffd8a8"), hx("#ffb878")
        for (x, y) in ((19, 6), (20, 5), (21, 6), (20, 4)):
            px[x, y] = hx("#8fcf9a")
    return im


def hazard_road(seed):
    base = hx("#b4b4c8")

    def body():
        im, px, d = new(T, T, base)
        noise(px, T, T, base, seed, 70, spread=(.9, 1.07))
        for (cx, cy) in ((4, 8), (15, 13)):
            for i in range(6):
                px[cx + i, cy + (i % 2)] = shade(base, .82)
        for (x, y) in ((8, 4), (9, 4), (9, 5), (18, 18), (19, 18)):
            px[x, y] = hx("#8a82a4")
        return im, px, d

    def dashes(d, y):
        for x0 in (2, 14):
            d.rectangle([x0, y, x0 + 7, y + 1], fill=hx("#f4d85a"))

    def stripe(px, ys):
        for y in ys:
            for x in range(T):
                px[x, y] = hx("#f4d85a") if ((x + y) // 3) % 2 == 0 else hx("#4a4466")

    top, ptop, dt = body()
    stripe(ptop, range(0, 4))
    dt.line([(0, 4), (T - 1, 4)], fill=shade(base, .8))
    dashes(dt, T - 2)
    bot, pbot, db = body()
    stripe(pbot, range(T - 4, T))
    db.line([(0, T - 5), (T - 1, T - 5)], fill=shade(base, .8))
    dashes(db, 0)
    single, _, ds = body()
    dashes(ds, 11)
    return single, top, bot


def market_lane(kind, seed):
    im = pavers(seed, ["#e2caa6", "#d9c09a", "#e8d2b0", "#d4ba92"], "#b89c78")
    px = im.load()
    for x in range(T):  # cart tracks
        if kind != "top":
            px[x, 5 if kind == "mid" else 5] = shade(hx("#d8c0a0"), .95) if x % 2 else px[x, 5]
    if kind in ("top", "bot"):
        ys = range(0, 4) if kind == "top" else range(T - 4, T)
        for y in ys:
            for x in range(T):
                px[x, y] = hx("#d8c8b0")
        edge = 3 if kind == "top" else T - 4
        for x in range(T):
            px[x, edge] = hx("#b8a488")
            px[x, 0 if kind == "top" else T - 1] = hx("#eadcc6")
        for x in range(0, T, 8):
            for y in ys:
                px[x, y] = hx("#c4b498")
    return im


def boardwalk(kind, seed):
    im, px, d = new(T, T, hx("#e8c89c"))
    rnd = random.Random(seed)
    for row in range(4):
        y0 = row * 6
        c = hx(rnd.choice(["#ecd0a4", "#e4c094", "#f0d4a8"]))
        d.rectangle([0, y0, T - 1, y0 + 4], fill=c)
        d.line([(0, y0), (T - 1, y0)], fill=shade(c, 1.1))
        d.line([(0, y0 + 5), (T - 1, y0 + 5)], fill=hx("#b8946a"))
        jx = (row * 9 + 5) % T
        d.line([(jx, y0), (jx, y0 + 4)], fill=hx("#b8946a"))
        for gx in range(rnd.randrange(1, 6), T, 11):
            d.line([(gx, y0 + 2), (gx + 3, y0 + 2)], fill=shade(c, .92))
        d.point(((jx + 3) % T, y0 + 2), fill=hx("#8a6a58"))
        d.point(((jx - 3) % T, y0 + 2), fill=hx("#8a6a58"))
    if kind in ("top", "bot"):
        ys = range(0, 4) if kind == "top" else range(T - 4, T)
        for y in ys:
            for x in range(T):
                px[x, y] = hx("#c49a7a")
        e = 0 if kind == "top" else T - 1
        for x in range(T):
            px[x, e] = hx("#e4bc9a")
            px[x, 3 if kind == "top" else T - 4] = hx("#9a7a5e")
        for x in (3, 15):
            for y in ys:
                px[x, y] = hx("#a07a5e")
                px[x + 1, y] = hx("#8a6a52")
    return im


def water_ex(base_hex, frame, kind, seed, bank, murky=False):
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
    if murky:
        for (x, y, c) in (((4 + frame * 3) % T, 12, "#b8a0d8"), ((5 + frame * 3) % T, 12, "#a0c8e8"), ((6 + frame * 3) % T, 13, "#c8e8b0"),
                          ((15 - frame * 2) % T, 6, "#a0c8e8"), ((16 - frame * 2) % T, 6, "#b8a0d8")):
            px[x, y] = hx(c)
    foam = lambda x, thr, amp: int(thr + amp * math.sin((x + frame * 6) * math.pi / 6))
    if bank == "concrete":
        if kind == "top":
            for x in range(T):
                px[x, 0], px[x, 1], px[x, 2] = hx("#d4d0e0"), hx("#b4b0c8"), hx("#8a86a8")
                px[x, 3] = shade(base, .7)
                px[x, 4] = shade(base, .84)
                if foam(x, 2.2, 1.2) >= 3:
                    px[x, 5] = hx("#e8f4f8")
            for x in range(0, T, 8):
                px[x, 1] = hx("#8a86a8")
        else:
            for x in range(T):
                px[x, T - 1] = hx("#6a6688")
                px[x, T - 2] = hx("#9a96b0")
                px[x, T - 3] = hx("#b4b0c8")
                if foam(x, 1.5, 1.2) >= 2:
                    px[x, T - 4] = hx("#e8f4f8")
    else:  # sand
        if kind == "top":
            for x in range(T):
                px[x, 0], px[x, 1], px[x, 2] = hx("#e6c9a0"), hx("#d8b888"), hx("#c4a478")
                px[x, 3] = shade(base, .8)
                if foam(x, 2.2, 1.2) >= 3:
                    px[x, 4] = hx("#f4fcff")
        else:
            for x in range(T):
                px[x, T - 1], px[x, T - 2], px[x, T - 3] = hx("#d8b888"), hx("#e6c9a0"), hx("#f0dcb8")
                if foam(x, 1.6, 1.3) >= 2:
                    px[x, T - 4] = hx("#f4fcff")
    return im


def bridge_ex(style, seed):
    im, px, d = new(T, T, hx("#e4bf94"))
    rnd = random.Random(seed)
    if style == "steel":
        d.rectangle([0, 0, T - 1, T - 1], fill=hx("#8a86a8"))
        for y in range(0, T, 3):
            d.line([(0, y), (T - 1, y)], fill=hx("#aaa6c4"))
            d.line([(0, y + 1), (T - 1, y + 1)], fill=hx("#6a6688"))
        for x in range(2, T - 2, 4):
            d.line([(x, 0), (x, T - 1)], fill=hx("#9a96b4"))
        rail, post = hx("#f4d85a"), hx("#4a4466")
        for x0, x1 in ((0, 3), (T - 4, T - 1)):
            d.rectangle([x0, 0, x1, T - 1], fill=rail)
            for y in range(0, T, 4):
                d.rectangle([x0, y, x1, y + 1], fill=post)
        return im
    for row in range(4):  # wooden pier with rope rails
        y0 = row * 6
        c = hx(rnd.choice(["#ecd0a4", "#e4c094", "#f0d4a8"]))
        d.rectangle([0, y0, T - 1, y0 + 4], fill=c)
        d.line([(0, y0), (T - 1, y0)], fill=shade(c, 1.1))
        d.line([(0, y0 + 5), (T - 1, y0 + 5)], fill=hx("#b8946a"))
        for nx in (4, T - 5):
            d.point((nx, y0 + 2), fill=hx("#8a6a58"))
    for x0, x1 in ((0, 3), (T - 4, T - 1)):
        d.rectangle([x0, 0, x1, T - 1], fill=hx("#c49a7a"))
        d.line([(x0 + 1, 0), (x0 + 1, T - 1)], fill=hx("#e4bc9a"))
    for y in (1, 13):
        for x0 in (0, T - 5):
            d.rectangle([x0, y, x0 + 4, y + 4], fill=hx("#9a7a5e"), outline=OL)
            d.line([(x0 + 1, y + 1), (x0 + 3, y + 1)], fill=hx("#e4bc9a"))
    for x in (1, T - 3):
        for y in range(5, T, 12):
            d.line([(x, y), (x, y + 7)], fill=hx("#fbf9ff"))
    return im


# ----------------------------------------------------------------------------- main

def tiles():
    for sc, fn, seed in (("ind", ground_ind, 51), ("market", ground_market, 61), ("beach", ground_beach, 71)):
        save("tiles/ground_%s_a.png" % sc, fn("a", seed))
        save("tiles/ground_%s_b.png" % sc, fn("b", seed + 1))
    single, top, bot = hazard_road(8)
    save("tiles/road_ind.png", single)
    save("tiles/road_ind_top.png", top)
    save("tiles/road_ind_bot.png", bot)
    for kind, suf in (("mid", ""), ("top", "_top"), ("bot", "_bot")):
        save("tiles/road_market%s.png" % suf, market_lane(kind, 9))
        save("tiles/road_beach%s.png" % suf, boardwalk(kind, 10))
    for sc, wt, bank, murky in (("ind", "#8aaec4", "concrete", True), ("beach", "#6ad8e4", "sand", False)):
        for f in (0, 1):
            save("tiles/water_%s_%d.png" % (sc, f), water_ex(wt, f, "mid", 4, bank, murky))
            save("tiles/water_%s_top_%d.png" % (sc, f), water_ex(wt, f, "top", 4, bank, murky))
            save("tiles/water_%s_bot_%d.png" % (sc, f), water_ex(wt, f, "bot", 4, bank, murky))
    save("tiles/bridge_ind.png", bridge_ex("steel", 1))
    save("tiles/bridge_beach.png", bridge_ex("pier", 2))


def backdrops():
    for sc, fn in (("ind", backdrop_ind), ("market", backdrop_market), ("beach", backdrop_beach)):
        save("backdrop/%s.png" % sc, fn())


if __name__ == "__main__":
    tiles()
    backdrops()
    print("level 4-6 art written")
