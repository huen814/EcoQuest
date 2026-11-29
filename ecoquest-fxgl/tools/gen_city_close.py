"""Close-up city buildings: the chase scene's backdrop (backdrop/city_close.png, 720x144 = 360x72 art at 2x)."""
import os, random
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "main", "resources", "assets", "textures", "backdrop", "city_close.png")
W, H = 360, 72
OL = (30, 22, 56, 255)


def hx(s):
    s = s.lstrip("#"); return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


def shade(c, f):
    return tuple(max(0, min(255, int(v * f))) for v in c[:3]) + (255,)


def building(d, rnd, x, w, top, base, wall, kind):
    d.rectangle([x, top, x + w, base], fill=wall, outline=OL)
    d.rectangle([x + w - 4, top + 1, x + w - 1, base - 1], fill=shade(wall, .8))          # shaded side
    d.line([(x + 1, top + 1), (x + w - 5, top + 1)], fill=shade(wall, 1.25))               # lit roof edge
    for yy in range(top + 9, base - 12, 16):                                               # floor ledges
        d.line([(x + 1, yy), (x + w - 5, yy)], fill=shade(wall, .7))
    lit = [hx("#ffe28a"), hx("#ffb4d0"), hx("#9fe8ff")]
    for wy in range(top + 4, base - 16, 8):
        for wx in range(x + 4, x + w - 9, 8):
            on = rnd.random() < .55
            col = rnd.choice(lit) if on else hx("#3a3466")
            d.rectangle([wx, wy, wx + 4, wy + 4], fill=col, outline=OL)
            if on:
                d.point((wx + 1, wy + 1), fill=hx("#fff8d8"))
            else:
                d.line([(wx + 1, wy + 3), (wx + 3, wy + 1)], fill=hx("#4a4480"))
    if kind == 0:                                                                          # water tank on the roof
        tx = x + w // 2 - 5
        d.rectangle([tx, top - 9, tx + 9, top], fill=hx("#6a6290"), outline=OL)
        d.polygon([(tx - 1, top - 9), (tx + 10, top - 9), (tx + 4, top - 14)], fill=hx("#4a4478"), outline=OL)
    elif kind == 1:                                                                        # antenna
        ax = x + w // 2
        d.line([(ax, top), (ax, top - 14)], fill=OL)
        d.line([(ax - 4, top - 10), (ax + 4, top - 10)], fill=OL)
        d.point((ax, top - 15), fill=hx("#ff6a8a"))
    else:                                                                                  # AC units
        for ux in (x + 5, x + w - 14):
            d.rectangle([ux, top - 4, ux + 7, top], fill=hx("#7a72a0"), outline=OL)
    if w > 36:                                                                             # fire escape
        fx = x + 8
        for yy in range(top + 18, base - 14, 16):
            d.line([(fx, yy), (fx + 14, yy)], fill=hx("#1c1438"))
            d.line([(fx, yy), (fx + 14, yy + 14)], fill=hx("#1c1438"))
    # shopfront
    d.rectangle([x + 1, base - 12, x + w - 5, base - 1], fill=shade(wall, .6))
    aw = rnd.choice([hx("#c0587a"), hx("#58a0c0"), hx("#d0a050")])
    d.rectangle([x + 2, base - 12, x + w - 6, base - 8], fill=aw, outline=OL)
    for sx in range(x + 3, x + w - 7, 6):
        d.line([(sx, base - 11), (sx, base - 9)], fill=shade(aw, 1.3))
    d.rectangle([x + 4, base - 6, x + w - 8, base - 2], fill=hx("#ffd88a"), outline=OL)


def main():
    rnd = random.Random(21)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for y in range(H):                                                                     # thin violet sky between the towers
        t = y / H
        d.line([(0, y), (W, y)], fill=(int(70 + 60 * t), int(50 + 50 * t), int(120 + 40 * t), 255))
    walls = [hx("#4a3e7c"), hx("#5a4a8a"), hx("#3e3470"), hx("#54467e"), hx("#463a76")]
    xs = [-6, 62, 118, 190, 246, 312]
    tops = [2, 10, 0, 14, 4, 8]
    for i, x in enumerate(xs):
        w = (xs[i + 1] if i + 1 < len(xs) else W + 6) - x + 1
        building(d, rnd, x, w - 1, tops[i], H - 1, walls[i % len(walls)], i % 3)
    d.rectangle([0, H - 3, W, H], fill=hx("#6a6290"))                                      # kerb at the foot of the street
    d.line([(0, H - 3), (W, H - 3)], fill=hx("#8a82b0"))
    im.resize((W * 2, H * 2), Image.NEAREST).save(OUT)


if __name__ == "__main__":
    main()
