"""Title screen art: grassy meadow, rolling green hills, bright sky, scattered clouds, low sun near the horizon.

Writes (all 240x160 art px, upscaled x3 to 720x480):
  backdrop/title.png          full static scene (clouds + grass baked in) - used by every menu screen
  backdrop/title_bg.png       sky + sun + hills + meadow only            - MainMenuScreen base layer
  backdrop/title_grass0..2.png  transparent swaying-grass layers (far / mid / near) - animated by MainMenuScreen
  backdrop/cloud_0..5.png     individual clouds, drifted by MainMenuScreen

Run on its own:  python tools/gen_title.py   (also called from gen_sprites.py).
"""
import math
import os
import random
import sys

from PIL import Image, ImageDraw, ImageFilter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen_sprites import hx, save, pastel, bubbles, shade  # noqa: E402

W, H = 240, 160
SUN = (204, 99)

GREEN_TREE = (hx("#63d3d0"), hx("#3aa5ae"), hx("#b4f4f0"))   # same teal bubble trees as the other backdrops
FAR_TREE = (hx("#a6e4e0"), hx("#7cc2c8"), hx("#dcfaf6"))


def mix(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


def qmix(a, b, t, steps=4):
    return mix(a, b, round(max(0.0, min(1.0, t)) * steps) / steps)


# ----------------------------------------------------------------------------- hills
def far_hill(x):
    return 100 + 4 * math.sin(x / 37 + 1.0) + 2.5 * math.sin(x / 17 + 2.0) + 3 * math.exp(-((x - SUN[0]) / 16) ** 2)


def mid_hill(x):
    return 109 + 6 * math.sin(x / 46 + 2.2) + 3 * math.sin(x / 21 + 0.4)


def near_hill(x):
    return 121 + 7 * math.sin(x / 58 + 4.0) + 3 * math.sin(x / 25 + 1.3)


def fore_hill(x):
    return 135 + 3 * math.sin(x / 40 + 0.5) + 1.5 * math.sin(x / 13)


# ----------------------------------------------------------------------------- sky
def make_sky():
    im = Image.new("RGBA", (W, H))
    px = im.load()
    top, mid, hor, glow = hx("#a8d8ff"), hx("#d6ecff"), hx("#fde6f0"), hx("#ffeab8")
    for y in range(H):
        t = y / 100.0
        base = qmix(top, mid, t / 0.6, 10) if t < 0.6 else qmix(mid, hor, (t - 0.6) / 0.4, 6)
        for x in range(W):
            dist = math.hypot(x - SUN[0], (y - SUN[1]) * 1.7)
            g = max(0.0, 1 - dist / 110) ** 2 * 0.7
            px[x, y] = qmix(base, glow, g, 7)
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(ov)
    sx, sy = SUN
    d.ellipse([sx - 17, sy - 17, sx + 17, sy + 17], fill=(255, 230, 150, 60))
    d.ellipse([sx - 13, sy - 13, sx + 13, sy + 13], fill=(255, 232, 150, 105))
    d.ellipse([sx - 10, sy - 10, sx + 10, sy + 10], fill=(255, 238, 160, 170))
    d.ellipse([sx - 8, sy - 8, sx + 8, sy + 8], fill=hx("#fff1b0"))
    return Image.alpha_composite(im, ov)


def draw_hill(im, fn, top, bot, seed, flecks):
    px = im.load()
    rnd = random.Random(seed)
    lit, shade_c, rim = hx("#fff4b8"), hx("#a39ad0"), hx("#fffbe0")
    for x in range(W):
        cy = int(round(fn(x)))
        slope = (fn(x + 6) - fn(x - 6)) / 12.0  # >0 = descending to the right = faces the sun
        k = round(max(-1.0, min(1.0, slope / 0.12)) * 2) / 2.0
        sunf = max(0.0, 1 - abs(x - SUN[0]) / 170)
        for y in range(max(0, cy), H):
            d = y - cy
            c = qmix(top, bot, d / 40.0, 6)
            if d < 14:
                s = round((1 - d / 14) * 3) / 3
                if k > 0:
                    c = mix(c, lit, 0.28 * s * k * (0.4 + 0.6 * sunf))
                else:
                    c = mix(c, shade_c, 0.20 * s * -k)
            px[x, y] = mix(c, hx("#fff0c0"), 0.08 * sunf)
        if 0 <= cy < H:
            px[x, cy] = mix(px[x, cy][:3], rim, 0.5 * (0.3 + 0.7 * sunf))
    for _ in range(flecks):
        x = rnd.randrange(W)
        y = int(fn(x)) + rnd.randint(3, 40)
        if 0 <= y < H:
            px[x, y] = shade(px[x, y], 1.05 if rnd.random() < .5 else 0.95)


def tree(im, x, fn, r, pal):
    """Same tree everywhere: trunk, canopy lit from the right (sun side), and a long low shadow cast to the left."""
    fill, out, hi = pal
    px = im.load()
    cy = int(fn(x)) + 1
    # cast shadow along the ground, strongest at the trunk, fading away from the sun
    sl = int(r * 2.8) + 2
    for sx in range(x - sl, x + 2):
        if not 0 <= sx < W:
            continue
        k = 1.0 if sx >= x else 1 - (x - sx) / float(sl + 1)
        base = int(fn(sx))
        rows = (cy, cy + 1) if k > 0.35 else (cy,)
        for sy in rows:
            if sy >= base and 0 <= sy < H:
                px[sx, sy] = mix(px[sx, sy][:3], hx("#a39ad0"), 0.45 * k)
    # trunk
    th = max(2, int(r * 0.8))
    for i in range(th):
        ty = cy - i
        if r >= 5:
            px[x - 1, ty] = hx("#7a4c30")
            px[x, ty] = hx("#a8703f")
        else:
            px[x, ty] = hx("#8a5a3a")
    # canopy: three overlapping bubbles, shaded dark on the left / light on the right
    cyc = cy - th - r + 2
    m = Image.new("L", (W, H), 0)
    md = ImageDraw.Draw(m)
    for dx, dy, rr in ((-0.62 * r, 0.0, 0.78 * r), (0.62 * r, 0.0, 0.78 * r), (0.0, -0.55 * r, 0.95 * r)):
        md.ellipse([x + dx - rr, cyc + dy - rr, x + dx + rr, cyc + dy + rr], fill=255)
    edge = m.filter(ImageFilter.MaxFilter(3))
    mp, ep = m.load(), edge.load()
    dark, light = shade(fill, 0.78), mix(fill, hi, 0.35)
    for yy in range(max(0, cyc - 2 * r - 2), min(H, cyc + 2 * r + 2)):
        for xx in range(max(0, x - 2 * r - 2), min(W, x + 2 * r + 3)):
            if mp[xx, yy] > 127:
                t = 0.5 + 0.5 * ((xx - x) / float(r) * 0.5 - (yy - cyc) / float(r) * 0.4)
                px[xx, yy] = qmix(dark, light, t, 3)
            elif ep[xx, yy] > 127:
                px[xx, yy] = out


def flowers(d, seed, n):
    rnd = random.Random(seed)
    cols = [hx("#ffffff"), hx("#fff27a"), hx("#ffb3d1"), hx("#d3c1ff"), hx("#ffd0a0")]
    for _ in range(n):
        x = rnd.randrange(W)
        y = int(fore_hill(x)) + rnd.randint(2, 24)
        c = rnd.choice(cols)
        d.point((x, y), fill=c)
        if rnd.random() < 0.35:
            d.point((x + 1, y), fill=c); d.point((x, y + 1), fill=shade(c, 0.85))


def make_bg():
    im = make_sky()
    draw_hill(im, far_hill, hx("#cdeedb"), hx("#b8e4cc"), 1, 50)
    for x in (38, 45, 118, 126, 231):
        tree(im, x, far_hill, 3, FAR_TREE)
    draw_hill(im, mid_hill, hx("#b4e8c0"), hx("#9cdcae"), 2, 100)
    tree(im, 176, mid_hill, 4, GREEN_TREE)
    tree(im, 183, mid_hill, 3, GREEN_TREE)
    draw_hill(im, near_hill, hx("#9fe2ae"), hx("#88d49c"), 3, 180)
    tree(im, 22, near_hill, 7, GREEN_TREE)
    draw_hill(im, fore_hill, hx("#b0eab8"), hx("#96dca4"), 4, 300)
    flowers(ImageDraw.Draw(im), 7, 70)
    return im


# ----------------------------------------------------------------------------- clouds
def make_cloud(w, h, seed, warm):
    rnd = random.Random(seed)
    m = Image.new("L", (w, h), 0)
    d = ImageDraw.Draw(m)
    d.ellipse([int(w * 0.04), int(h * 0.5), int(w * 0.96), h - 1], fill=255)
    n = max(3, w // 9)
    for i in range(n):
        cx = w * (0.18 + 0.64 * i / max(1, n - 1)) + rnd.uniform(-2, 2)
        mid = 1 - abs(cx / w - 0.5) * 1.6
        r = h * (0.22 + 0.30 * mid) * rnd.uniform(0.85, 1.1)
        cy = h * 0.62 - r * 0.55
        d.ellipse([cx - r * 1.2, cy - r, cx + r * 1.2, cy + r], fill=255)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    px, mp = im.load(), m.load()
    white, under, peach = hx("#ffffff"), hx("#d8d4f2"), hx("#ffdcc8")
    for x in range(w):
        bottom = max((y for y in range(h) if mp[x, y] > 127), default=-1)
        for y in range(h):
            if mp[x, y] <= 127:
                continue
            ty = y / h
            c = qmix(white, under, (ty - 0.5) / 0.5 * 0.9, 3) if ty > 0.5 else white
            if bottom - y <= 1:
                c = qmix(c, peach, warm, 3)
            px[x, y] = c[:3] + (245,)
    return im


CLOUDS = [  # (x, y, w, h, warm)
    (14, 16, 46, 16, 0.2),
    (92, 40, 30, 11, 0.2),
    (150, 10, 52, 18, 0.4),
    (58, 62, 24, 9, 0.3),
    (176, 52, 34, 12, 0.7),
    (198, 30, 30, 10, 0.5),
]


# ----------------------------------------------------------------------------- swaying grass
def grass_band(rootfn, lo, hi, hmin, hmax, n, seed, dark, light, flower_p=0.0):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    px = im.load()
    rnd = random.Random(seed)
    fl = [hx("#ffffff"), hx("#fff27a"), hx("#ffb3d1"), hx("#d3c1ff")]
    for _ in range(n):
        x = rnd.randrange(W)
        root = int(rootfn(x)) + rnd.randint(lo, hi)
        if not 0 <= root < H:
            continue
        h = rnd.randint(hmin, hmax)
        lean = rnd.choice([0, 1, 1, 1, 2])
        sunf = max(0.0, 1 - abs(x - SUN[0]) / 170)
        tip = mix(light, hx("#fff6c0"), 0.40 * sunf)
        for i in range(h):
            xi, yi = x + round(lean * i / max(1, h - 1)), root - i
            if 0 <= xi < W and 0 <= yi < H:
                px[xi, yi] = mix(dark, tip, i / max(1, h - 1))
        if rnd.random() < flower_p:
            tx, ty = x + lean, root - h
            if 0 <= tx < W - 1 and 1 <= ty < H:
                c = rnd.choice(fl)
                px[tx, ty] = c
                if rnd.random() < 0.5:
                    px[tx + 1, ty] = c
    return im


def make_grass():
    return [
        grass_band(near_hill, 2, 9, 3, 5, 300, 11, hx("#8ccf9c"), hx("#d2f4cc"), 0.02),
        grass_band(fore_hill, 1, 10, 4, 7, 380, 12, hx("#84c996"), hx("#d8f6cc"), 0.05),
        grass_band(lambda x: 148, 0, 11, 5, 9, 230, 13, hx("#7cc18e"), hx("#e0f8cc"), 0.06),
    ]


# ----------------------------------------------------------------------------- output
def make_all():
    bg = make_bg()
    save("backdrop/title_bg.png", pastel(bg, 0.09))

    full = bg.copy()
    for i, (x, y, w, h, warm) in enumerate(CLOUDS):
        c = make_cloud(w, h, 40 + i, warm)
        save("backdrop/cloud_%d.png" % i, c)
        full.alpha_composite(c, (x, y))
    for i, g in enumerate(make_grass()):
        save("backdrop/title_grass%d.png" % i, g)
        full.alpha_composite(g)
    save("backdrop/title.png", pastel(full, 0.09))
    print("title meadow written")


if __name__ == "__main__":
    make_all()
