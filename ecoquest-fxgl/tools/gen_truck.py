#!/usr/bin/env python3
"""Draws world/truck.png: a glamorous pink dumpster truck with Queen Bijou's laughing face on the bin.

Usage:  python3 tools/gen_truck.py          (needs Pillow)
The sprite is 3 x 2 tiles (144 x 96), drawn on a 72 x 48 grid at 2 px per pixel like the road tiles, and its wheels
and roof sit inside the asphalt of every road (rows 4 and 5 keep an 8 px kerb at the top and bottom).
"""
import os
import random
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "main", "resources", "assets", "textures", "world", "truck.png")
W, H = 72, 48


def hx(s, a=255):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), a)


INK = hx("#2a1b3d")
PINK_HI, PINK, PINK_MID, PINK_DK, PINK_SH = hx("#ff8cba"), hx("#e8306f"), hx("#c01c64"), hx("#98285a"), hx("#74204a")
GOLD_HI, GOLD, GOLD_DK = hx("#fff0a8"), hx("#f6c84a"), hx("#b8862a")
SILVER_HI, SILVER, SILVER_DK = hx("#f6f6ff"), hx("#e2e2ee"), hx("#8c8ca4")
SKIN, SKIN_SH, BLUSH = hx("#f9d9bd"), hx("#efc09c"), hx("#ff9ec0")
HAIR, HAIR_HI, HAIR_DK = hx("#74204a"), hx("#98285a"), hx("#3c1028")
GLASS, GLASS_HI = hx("#bfe6ff"), hx("#ffffff")
WHITE = hx("#ffffff")

im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
d = ImageDraw.Draw(im)


def px(x, y, c):
    if 0 <= x < W and 0 <= y < H:
        d.point((x, y), fill=c)


def rect(x0, y0, x1, y1, c):
    d.rectangle([x0, y0, x1, y1], fill=c)


def hline(x0, x1, y, c):
    d.line([(x0, y), (x1, y)], fill=c)


def vline(x, y0, y1, c):
    d.line([(x, y0), (x, y1)], fill=c)


def star(x, y, c=WHITE, big=True):
    px(x, y, c)
    if big:
        px(x - 1, y, c); px(x + 1, y, c); px(x, y - 1, c); px(x, y + 1, c)


def banded(x0, y0, x1, y1, tones):
    n = len(tones)
    h = y1 - y0 + 1
    for i, c in enumerate(tones):
        rect(x0, y0 + h * i // n, x1, y0 + h * (i + 1) // n - 1, c)


def wheel(cx, cy):
    d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=hx("#3a2a4e"), outline=INK)
    d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=GOLD, outline=GOLD_DK)
    d.ellipse([cx - 2, cy - 2, cx + 1, cy + 1], fill=GOLD_HI)
    px(cx, cy, PINK)
    px(cx - 3, cy - 4, hx("#6a5a86")); px(cx - 4, cy - 3, hx("#6a5a86"))


# ground shadow and a faint pink underglow
d.ellipse([3, 42, 69, 44], fill=(60, 40, 90, 55))
d.ellipse([9, 43, 63, 44], fill=(255, 120, 190, 40))

# chassis rail behind the wheels
rect(1, 33, 70, 36, PINK_SH)
hline(1, 70, 33, INK)
hline(2, 69, 36, GOLD_DK)

# ---------------------------------------------------------------- the dumpster bin
BX0, BY0, BX1, BY1 = 1, 8, 46, 34
rect(BX0, BY0, BX1, BY1, INK)
banded(BX0 + 1, BY0 + 1, BX1 - 1, BY1 - 1, [PINK_HI, PINK, PINK, PINK_MID, PINK_MID, PINK_DK])
d.rectangle([BX0, BY0, BX1, BY1], outline=INK)
px(BX0, BY0, (0, 0, 0, 0)); px(BX1, BY0, (0, 0, 0, 0))
rect(BX0 + 1, BY0 + 1, BX1 - 1, BY0 + 2, GOLD)
hline(BX0 + 2, BX1 - 2, BY0 + 1, GOLD_HI)
hline(BX0 + 1, BX1 - 1, BY0 + 2, GOLD_DK)
hline(BX0, BX1, BY0 + 3, INK)
for x in range(BX0 + 4, BX1 - 2, 6):
    px(x, BY0 + 1, GOLD_DK)
for x in (BX0 + 6, BX1 - 6):
    vline(x, BY0 + 4, BY1 - 5, PINK_SH)
    vline(x + 1, BY0 + 4, BY1 - 5, PINK_HI)
rect(BX0 + 1, BY0 + 4, BX0 + 4, BY1 - 5, PINK_MID)
vline(BX0 + 4, BY0 + 4, BY1 - 5, PINK_SH)
rect(BX0 + 2, 19, BX0 + 3, 21, GOLD)
px(BX0 + 2, 19, GOLD_HI)
rect(BX0 + 1, BY1 - 3, BX1 - 1, BY1 - 2, GOLD)
hline(BX0 + 1, BX1 - 1, BY1 - 3, GOLD_HI)
hline(BX0 + 1, BX1 - 1, BY1 - 2, GOLD_DK)
for x in range(BX0 + 5, BX1 - 3, 8):
    px(x, BY1 - 3, PINK); px(x + 1, BY1 - 3, PINK_HI)
hline(BX0, BX1, BY1 - 1, INK)

ARCH = hx("#3a1a3a")
for cx in (13, 26):
    d.ellipse([cx - 6, 32, cx + 6, 45], fill=ARCH, outline=INK)

# ---------------------------------------------------------------- the portrait: Queen Bijou's own laugh sprite in a gold frame
CX0, CY0, CX1, CY1 = 11, 12, 37, 30
FX = (CX0 + CX1) // 2
d.rounded_rectangle([CX0, CY0, CX1, CY1], radius=5, fill=INK)
d.rounded_rectangle([CX0 + 1, CY0 + 1, CX1 - 1, CY1 - 1], radius=4, fill=GOLD)
d.rounded_rectangle([CX0 + 2, CY0 + 2, CX1 - 2, CY1 - 2], radius=3, fill=GOLD_HI)
d.rounded_rectangle([CX0 + 3, CY0 + 3, CX1 - 3, CY1 - 3], radius=2, fill=INK)
for y in range(CY0 + 4, CY1 - 3):
    t = (y - CY0 - 4) / (CY1 - CY0 - 8)
    hline(CX0 + 4, CX1 - 4, y, tuple(int(a + (b - a) * t) for a, b in zip(hx("#ffe0ee")[:3], hx("#ff9cc4")[:3])) + (255,))
for x, y in ((CX0 + 5, CY0 + 5), (CX1 - 5, CY0 + 9), (CX0 + 6, CY1 - 6)):
    star(x, y, WHITE, False)

SPRITE = os.path.join(os.path.dirname(__file__), "..", "src", "main", "resources", "assets", "textures", "boss", "queen_bijou_laugh.png")
queen = Image.open(SPRITE).convert("RGBA")
HEAD_ROWS = 14
for ay in range(HEAD_ROWS):
    for ax in range(16):
        c = queen.getpixel((ax * 3 + 1, ay * 3 + 1))
        if c[3] > 0:
            px(FX - 8 + ax, CY0 + 3 + ay, c)

rnd = random.Random(7)
for _ in range(70):
    x, y = rnd.randrange(BX0 + 2, BX1 - 1), rnd.randrange(BY0 + 4, BY1 - 4)
    if d.im.getpixel((x, y))[:3] in (PINK[:3], PINK_MID[:3], PINK_DK[:3], PINK_HI[:3]):
        px(x, y, rnd.choice((hx("#ffd0e4"), hx("#fff6a0"), hx("#ffffff"))))
star(BX0 + 5, BY0 + 8, WHITE)
star(BX1 - 4, BY0 + 8, WHITE)
star(BX1 - 5, BY1 - 8, GOLD_HI, False)

rect(14, 4, 17, 7, SILVER); d.rectangle([14, 4, 17, 7], outline=INK)
hline(15, 16, 5, SILVER_HI); px(16, 6, SILVER_DK)
d.polygon([(24, 7), (28, 4), (32, 7)], fill=hx("#ffe58a"), outline=INK)
px(28, 5, hx("#fff6c0")); px(26, 6, hx("#d9b84a"))
d.polygon([(34, 7), (36, 3), (39, 4), (40, 7)], fill=hx("#ffd0e4"), outline=INK)
px(37, 5, WHITE)
d.ellipse([20, 5, 23, 7], fill=hx("#e06070"), outline=INK)
px(21, 5, hx("#ff9aa8"))

# ---------------------------------------------------------------- the cab
CABX = 47
rect(CABX, 17, CABX + 2, 34, INK)                                # gap filler between bin and cab
d.polygon([(48, 15), (59, 15), (65, 23), (65, 34), (48, 34)], fill=PINK, outline=INK)
d.polygon([(63, 24), (71, 26), (71, 34), (63, 34)], fill=PINK_MID, outline=INK)
hline(49, 58, 16, PINK_HI)
vline(49, 17, 33, PINK_HI)
rect(49, 30, 70, 33, PINK_MID)
hline(49, 70, 30, GOLD)                                          # gold belt line
hline(49, 70, 31, GOLD_DK)
for x in range(52, 70, 5):
    px(x, 32, GOLD_HI)
# window with a glint and a tiny curtain tassel
d.polygon([(51, 18), (58, 18), (62, 24), (51, 24)], fill=GLASS, outline=INK)
hline(52, 56, 19, GLASS_HI); px(52, 20, GLASS_HI)
hline(52, 61, 23, hx("#8fc4e8"))
px(51, 25, GOLD); px(51, 26, GOLD_HI)
# door line, handle and a gold heart emblem
vline(56, 25, 30, PINK_DK)
rect(53, 27, 54, 27, GOLD_HI)
rect(58, 26, 60, 28, GOLD)
px(58, 25, GOLD_HI); px(60, 25, GOLD_HI); px(59, 26, PINK); px(59, 29, GOLD_DK)
# headlight, grille and chrome bumper
rect(68, 26, 70, 28, hx("#ffe9a8"))
px(70, 26, WHITE)
rect(66, 29, 69, 30, SILVER_DK)
hline(66, 69, 29, SILVER)
rect(65, 34, 71, 36, SILVER)
hline(65, 71, 34, SILVER_HI)
hline(65, 71, 36, SILVER_DK)
px(71, 35, GOLD)
# chrome exhaust stack
rect(49, 8, 50, 14, SILVER)
vline(49, 8, 14, SILVER_HI); vline(50, 8, 14, SILVER_DK)
hline(48, 51, 8, GOLD); px(48, 7, GOLD_HI)
star(66, 21, WHITE, False)

# ---------------------------------------------------------------- wheels (tandem rear axle, one front)
d.ellipse([53, 32, 65, 45], fill=ARCH, outline=INK)
for cx in (13, 26, 59):
    wheel(cx, 38)
rect(1, 36, 2, 38, PINK_DK)                                      # little heart mud flap behind the rear wheel
px(1, 37, PINK_HI)

im = im.resize((W * 2, H * 2), Image.NEAREST)
im.save(OUT)
print("truck written", im.size)
