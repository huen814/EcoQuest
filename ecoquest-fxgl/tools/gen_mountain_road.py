"""A straight mountain road: backdrop/mountain_road.png (720x336 = the ground rows 3-9, art at 2x). It tiles sideways.
Above the road the hillside drops away towards the city (lighter and hazier with distance, a barrier along the edge);
below it the mountain rises (a cut bank, then slope getting darker and steeper). No bushes or rocks."""
import os, random
from PIL import Image, ImageDraw

OUT = os.path.join(os.path.dirname(__file__), "..", "src", "main", "resources", "assets", "textures", "backdrop", "mountain_road.png")
W, H = 360, 168
CY, HW = 86, 30                                                                       # road centre row and half width (logical px; ChaseScreen reads the same rows)


def hx(s):
    s = s.lstrip("#"); return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


def mix(a, b, t):
    t = max(0.0, min(1.0, t))
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


def main():
    rnd = random.Random(3)
    im = Image.new("RGBA", (W, H))
    px = im.load()
    d = ImageDraw.Draw(im)
    up_edge, dn_edge = CY - HW - 4, CY + HW + 4
    near, far = hx("#5f8f4a"), hx("#a9c79a")                                          # downhill side: fades towards the hazy valley
    low, high = hx("#4e7e3e"), hx("#27492f")                                          # uphill side: deepens into shadowed mountain
    for y in range(H):
        if y < up_edge:
            u = up_edge - y
            col = mix(near, far, (u / up_edge) ** 0.9)
            if (u // 14) % 2 == 1:                                                    # faint straight steps, no lines
                col = mix(col, hx("#ffffff"), .05)
            if u < 3:                                                                 # dark lip just beyond the barrier
                col = mix(col, hx("#2f5a30"), .75)
        else:
            v = y - dn_edge
            if v < 6:                                                                 # raw earth cut into the slope
                col = mix(hx("#a08060"), hx("#7a5e44"), v / 6.0)
            else:
                w = v - 6
                col = mix(low, high, (w / (H - dn_edge - 6)) ** 0.9)
                if (w // 14) % 2 == 1:
                    col = mix(col, hx("#000000"), .07)
        for x in range(W):
            px[x, y] = col
    for _ in range(500):                                                              # fine grass speckle
        x, y = rnd.randrange(W), rnd.randrange(H)
        r, g, b, _a = px[x, y]
        f = rnd.choice([.9, 1.1])
        px[x, y] = (min(255, int(r * f)), min(255, int(g * f)), min(255, int(b * f)), 255)

    d.rectangle([0, CY - HW - 3, W, CY + HW + 3], fill=hx("#a49a8a"))                 # gravel verge
    d.rectangle([0, CY - HW, W, CY + HW], fill=hx("#797689"))                         # tarmac
    for x in range(0, W, 14):                                                         # dashed centre line
        d.line([(x, CY), (x + 6, CY)], fill=hx("#f2e8b0"))
        d.line([(x, CY + 1), (x + 6, CY + 1)], fill=hx("#f2e8b0"))
    for x in range(0, W, 13):                                                         # wear on the tarmac
        d.point((x, CY + rnd.randrange(-HW + 3, HW - 3)), fill=hx("#6a677a"))
    im.resize((W * 2, H * 2), Image.NEAREST).save(OUT)


if __name__ == "__main__":
    main()
