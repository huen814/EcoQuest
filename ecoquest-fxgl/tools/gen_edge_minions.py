#!/usr/bin/env python3
"""Draws the four edge minions of Queen Bijou's phase 2 in the style of the hall's sorting-room guards: sprout-mole in a tin-can helmet,
cardboard shoulder pads and belly plate, ragged cloth skirt. boss/minion_<colour>.png = miserable, minion_<colour>_happy.png = smiling.
Native 64x70 pixel art (the game shows it at 52 px wide). Usage: python3 tools/gen_edge_minions.py  (needs Pillow)"""
import os
from PIL import Image, ImageDraw
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "main", "resources", "assets", "textures", "boss")
K = (42, 27, 61, 255)
def c(h): return tuple(int(h[i:i + 2], 16) for i in (1, 3, 5)) + (255,)
TAN, TAN_L, TAN_D = c("#c99a62"), c("#efd9a8"), c("#a77a44")
CAN, CAN_L, CAN_D = c("#b4bccc"), c("#dde3ee"), c("#8a92a8")
#            body light, body mid, body dark, helmet stripe, skirt, leaf
PAL = {
    "green": ("#c6f3b8", "#a6e8a0", "#80c081", "#3fbf5f", "#f2eefb", "#8c9a3a"),
    "blue":  ("#d0e6ff", "#a9cdf5", "#7fa5d6", "#3f7fe0", "#dfe9f7", "#8c9a3a"),
    "pink":  ("#ffdcec", "#f7b4d2", "#d98cb0", "#ee4f95", "#f6e8f2", "#8c9a3a"),
    "brown": ("#e6b894", "#d8a07c", "#b57c58", "#e8872a", "#e8872a", "#8c9a3a"),
}
def make(col, happy):
    lt, md, dk, st, sk, lf = (c(x) for x in PAL[col])
    im = Image.new("RGBA", (64, 70), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    def ell(b, f, o=K): d.ellipse(b, fill=f, outline=o)
    def rect(b, f, o=K): d.rectangle(b, fill=f, outline=o)
    def poly(pts, f, o=K): d.polygon(pts, fill=f, outline=o)
    # ragged cloth skirt
    poly([(6, 52), (58, 52), (62, 66), (54, 62), (47, 68), (39, 63), (32, 69), (25, 63), (17, 68), (10, 62), (2, 66)], sk)
    # feet
    ell((13, 61, 27, 69), md); ell((37, 61, 51, 69), md)
    # body, shaded lower and lit upper-left
    ell((8, 32, 56, 64), md)
    ell((12, 38, 24, 46), lt, None); ell((13, 39, 17, 42), c('#ffffff'), None)
    d.arc((8, 32, 56, 64), 20, 160, fill=dk)
    d.arc((9, 33, 55, 63), 30, 150, fill=dk)
    ell((8, 32, 56, 64), None)
    # arms
    ell((1, 45, 13, 59), md); ell((51, 45, 63, 59), md)
    # cardboard shoulder pads
    poly([(4, 39), (15, 35), (20, 43), (9, 47)], TAN); d.line([(7, 40), (16, 37)], fill=TAN_L)
    poly([(60, 39), (49, 35), (44, 43), (55, 47)], TAN); d.line([(57, 40), (48, 37)], fill=TAN_L)
    # belly plate: a cardboard box with a tape stripe
    rect((19, 51, 45, 62), TAN); rect((20, 52, 44, 54), TAN_L, None); rect((29, 52, 35, 61), TAN_L, None)
    d.line([(19, 62), (45, 62)], fill=K)
    # small carried box
    rect((50, 55, 61, 64), TAN); rect((55, 56, 57, 63), TAN_L, None)
    # face
    if happy:
        for x0 in (21, 39):
            d.line([(x0, 45), (x0 + 2, 42), (x0 + 4, 45)], fill=K)
        ell((15, 46, 20, 49), c("#ff9bb5"), None); ell((44, 46, 49, 49), c("#ff9bb5"), None)
        d.line([(29, 47), (31, 49), (33, 49), (35, 47)], fill=K)
    else:
        rect((22, 42, 24, 46), K); rect((40, 42, 42, 46), K)
        d.line([(20, 40), (25, 42)], fill=K); d.line([(44, 40), (39, 42)], fill=K)          # worried brows
        d.line([(29, 49), (35, 49)], fill=K)
        d.line([(18, 44), (18, 47)], fill=c("#8ad8ff"))                                     # a tear
    # tin-can helmet: domed lid, body, coloured stripe, rim
    rect((16, 14, 48, 34), CAN); rect((17, 15, 20, 33), CAN_L, None)
    rect((17, 25, 47, 30), st, None); d.line([(17, 25), (47, 25)], fill=lt)
    rect((14, 33, 50, 37), CAN_D); d.line([(15, 34), (49, 34)], fill=CAN)
    ell((16, 8, 48, 20), CAN_L); ell((21, 10, 43, 17), CAN)
    if col == "green": poly([(33, 25), (29, 31), (32, 31), (31, 36)], c("#ffe14a"), None)   # lightning bolt
    elif col == "brown":
        for (x, y) in [(23, 17), (38, 18), (20, 21), (43, 22), (26, 31)]: d.rectangle((x, y, x + 2, y + 2), fill=c("#9a5a2c"))
        ell((30, 26, 34, 30), c("#ffffff"), None)
    else: poly([(32, 26), (35, 28), (32, 30), (29, 28)], c("#ffffff"), None)
    # sprout
    d.line([(32, 8), (32, 3)], fill=c("#4aa03a"), width=2)
    poly([(32, 5), (22, 1), (20, 6), (30, 8)], lf); poly([(32, 5), (42, 1), (44, 6), (34, 8)], lf)
    return im
for col in PAL:
    make(col, False).save(os.path.join(OUT, f"minion_{col}.png"))
    make(col, True).save(os.path.join(OUT, f"minion_{col}_happy.png"))
print("ok")
