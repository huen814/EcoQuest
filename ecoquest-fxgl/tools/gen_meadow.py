"""backdrop/meadow.png: the title screen's meadow at sunset, for the ending (VictoryScreen) where the siblings look out at it.

Reuses the title screen's own hills, trees, flowers, clouds and swaying-grass art from gen_title.py, changing only the light:
a low orange sun half set behind the far hill, an indigo to pink to gold sky, warm hazy hills, and clouds lit from below.
It writes only backdrop/meadow.png and leaves every title file untouched.

Run on its own:  python tools/gen_meadow.py   (240x160 art px, upscaled x3 to 720x480)
"""
import math
import os
import sys

from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_title as T  # noqa: E402
from gen_sprites import hx, save, pastel  # noqa: E402

W, H = T.W, T.H
SUN = T.SUN


def sunset_sky():
    im = Image.new("RGBA", (W, H))
    px = im.load()
    stops = [(0, hx("#3f3585")), (26, hx("#7a4a9e")), (52, hx("#d8689c")), (78, hx("#ff9a70")), (100, hx("#ffd08a")), (160, hx("#ffe0a8"))]
    glow = hx("#fff0b0")
    for y in range(H):
        for i in range(len(stops) - 1):
            if stops[i][0] <= y <= stops[i + 1][0]:
                t = (y - stops[i][0]) / float(stops[i + 1][0] - stops[i][0])
                base = T.qmix(stops[i][1], stops[i + 1][1], t, 8)
                break
        for x in range(W):
            dist = math.hypot((x - SUN[0]) * 0.8, (y - SUN[1]) * 1.5)
            g = max(0.0, 1 - dist / 95) ** 2 * 0.85
            px[x, y] = T.qmix(base, glow, g, 8)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    sx, sy = SUN
    for r, a in ((30, 40), (23, 70), (18, 110)):
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 200, 120, a))
    d.ellipse([sx - 14, sy - 14, sx + 14, sy + 14], fill=hx("#ffb25e"))
    d.ellipse([sx - 12, sy - 12, sx + 12, sy + 12], fill=hx("#ffcf78"))
    d.ellipse([sx - 8, sy - 9, sx + 7, sy + 6], fill=hx("#ffe8a0"))
    return Image.alpha_composite(im, ov)


KEY = (1, 2, 3, 255)
SHADOW = (163, 154, 208)


def is_shadow_on_sky(c):
    """The title's tree shadow blends toward violet on whatever is under it; on the one row where it lands on the sky key that leaves a dark violet speck."""
    t = (c[0] - KEY[0]) / float(SHADOW[0] - KEY[0])
    if not 0 < t <= 0.5:
        return False
    return abs(c[1] - (KEY[1] + t * (SHADOW[1] - KEY[1]))) < 3 and abs(c[2] - (KEY[2] + t * (SHADOW[2] - KEY[2]))) < 3


def warm_ground(im):
    """Grades everything that is not sky (hills, trees, flowers, grass): golden near the sun, deeper violet-green on the side away from it, darker toward the front.
    The sky is drawn separately, so canopies that rise above the hill line get the same light as the rest of the tree."""
    px = im.load()
    mul, cool = (1.0, 0.70, 0.60), (84, 62, 134)
    for x in range(W):
        top = int(T.far_hill(x)) - 1
        sunf = max(0.0, 1 - abs(x - SUN[0]) / 200)
        for y in range(H):
            c = px[x, y]
            if c == KEY or (y <= top + 1 and is_shadow_on_sky(c)):
                px[x, y] = (0, 0, 0, 0)
                continue
            depth = min(1.0, max(0.0, (y - top) / float(H - top)))
            s = (1.0 - 0.25 * depth) * (0.6 + 0.4 * sunf)
            c = tuple(int(c[i] * (1 + (mul[i] - 1) * s)) for i in range(3)) + (255,)
            c = T.mix(c, cool, 0.42 * (1 - sunf) * (0.3 + 0.7 * depth))
            k = 1 - 0.30 * depth
            px[x, y] = (int(c[0] * k), int(c[1] * k), int(c[2] * k), 255)


def sunset_cloud(w, h, seed):
    c = T.make_cloud(w, h, seed, 0.0)
    px = c.load()
    top, mid, under = hx("#ffe2b8"), hx("#ff9fa0"), hx("#a8629e")
    for y in range(h):
        t = y / float(h)
        col = T.qmix(top, mid, t / 0.55, 3) if t < 0.55 else T.qmix(mid, under, (t - 0.55) / 0.45, 3)
        for x in range(w):
            if px[x, y][3] > 0:
                px[x, y] = col[:3] + (245,)
    return c


CLOUDS = [(10, 16, 46, 16), (88, 36, 30, 11), (146, 10, 52, 18), (52, 60, 24, 9), (168, 66, 40, 10), (196, 28, 30, 10), (112, 78, 34, 8)]


def make():
    T.make_sky = lambda: Image.new("RGBA", (W, H), KEY)
    T.FAR_TREE = (hx("#6fb8bc"), hx("#3f8496"), hx("#b4e8e4"))
    fg = T.make_bg()
    for g in T.make_grass():
        fg.alpha_composite(g)
    warm_ground(fg)
    scene = sunset_sky()
    for i, (x, y, w, h) in enumerate(CLOUDS):
        scene.alpha_composite(sunset_cloud(w, h, 40 + i), (x, y))
    scene.alpha_composite(fg)
    save("backdrop/meadow.png", pastel(scene, 0.06))
    print("sunset meadow written")


if __name__ == "__main__":
    make()
