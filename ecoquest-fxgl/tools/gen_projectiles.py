import os
import sys
from PIL import Image, ImageDraw

SCALE = 3


def save(img, path):
    img = img.resize((img.width * SCALE, img.height * SCALE), Image.NEAREST)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    img.save(path)


def from_grid(rows, palette):
    h, w = len(rows), max(len(r) for r in rows)
    img = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    for y, row in enumerate(rows):
        for x, ch in enumerate(row):
            if ch in palette:
                img.putpixel((x, y), palette[ch])
    return img


def hexc(s, a=255):
    s = s.lstrip("#")
    return (int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16), a)


def poison_barb():
    rows = [
        "..KKKK..",
        "..KWgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KlgK..",
        "..KLVK..",
        ".KLLVVK.",
        ".KLLVVK.",
        "KLWLVVVK",
        "KLLLVVVK",
        ".KLLVVK.",
        ".KLLVVK.",
        "..KLVK..",
        "..KLVK..",
        "..KLVK..",
        "..KLVK..",
        "...KK...",
    ]
    pal = {
        "K": hexc("1c0c58"),
        "l": hexc("e0dcf8"),
        "W": hexc("ffffff"),
        "g": hexc("b4aee0"),
        "d": hexc("7c76b8"),
        "L": hexc("7a74e0"),
        "V": hexc("3a2aa0"),
    }
    return from_grid(rows, pal)


def barb_shard():
    rows = [
        "..KK....",
        ".KLVKK..",
        "KvVVVVKW",
        ".KKKKK..",
    ]
    pal = {
        "K": hexc("1c0c58"),
        "L": hexc("a8a2f4"),
        "V": hexc("7a74e0"),
        "v": hexc("3a2aa0"),
        "W": hexc("ffffff"),
    }
    return from_grid(rows, pal)


if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "."
    save(poison_barb(), os.path.join(out, "boss", "poison_barb.png"))
    save(barb_shard(), os.path.join(out, "boss", "barb_shard.png"))
