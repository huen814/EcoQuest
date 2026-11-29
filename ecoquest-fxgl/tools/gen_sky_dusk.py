"""backdrop/sky_dusk.png (720 x 144): the Mega City dusk sky with every building and tree taken out.

Keeps city.png's own sky gradient, sun and clouds pixel for pixel, and fills where the skyline stood with the same gradient
carried down to a pale glowing horizon. Used behind the portal opening in GroveCutsceneScreen.

Run on its own:  python tools/gen_sky_dusk.py   (needs Pillow)
"""
import os

from PIL import Image

TEX = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "src", "main", "resources", "assets", "textures", "backdrop")
BAND = 6                                                      # the gradient steps every 6 px


def hx(s):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), 255)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3)) + (255,)


def gradient(y):
    y = (y // BAND) * BAND
    if y <= 66:
        return lerp(hx("#a596d6"), hx("#cfb7e4"), y / 66.0)
    if y <= 108:
        return lerp(hx("#cfb7e4"), hx("#e4cbee"), (y - 66) / 42.0)
    return lerp(hx("#e4cbee"), hx("#f4dff2"), (y - 108) / 36.0)


city = Image.open(os.path.join(TEX, "city.png")).convert("RGBA")
W, H = city.size
sky_colours = {city.getpixel((x, y)) for y in range(0, 39) for x in range(W)}   # gradient, sun and clouds only: no building reaches this high
out = Image.new("RGBA", (W, H))
for y in range(H):
    for x in range(W):
        c = city.getpixel((x, y))
        out.putpixel((x, y), c if (y < 66 and c in sky_colours) else gradient(y))
out.save(os.path.join(TEX, "sky_dusk.png"))
print("sky_dusk written", out.size)
