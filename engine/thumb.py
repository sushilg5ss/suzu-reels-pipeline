"""Click-worthy 9:16 thumbnail / reel cover.

usage: python3 engine/thumb.py BG_IMAGE OUT.jpg --kicker "..." --title "line 1" "line 2" [--highlight "..."] [--date "..."]

Design rules (Shorts + Instagram grid):
* photo stays bright and saturated (no grey overlay); only the top and bottom edges are darkened
* 2 short headline lines (≤ 14 characters each), very large, white + yellow, thick black outline
* everything important between y 300 and y 1450: inside the Instagram 3:4 grid crop and above the
  Shorts title/buttons overlay at the bottom
* max ~5 words of text in total on the image besides the brand chip
"""
import os, sys, argparse
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageStat
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *

def outlined(text, size, fill, stroke=12):
    f = font_for(text, size, "ExtraBold")
    while True:
        front = txt(text, f, tuple(fill), shadow=False)
        if front.width - 48 <= 1000 or f[1] <= 60: break
        f = (f[0], f[1] - 6, f[2])
    back = txt(text, f, (0, 0, 0), stroke=stroke, shadow=False)
    glow = back.filter(ImageFilter.GaussianBlur(10))
    im = Image.new("RGBA", back.size, (0, 0, 0, 0))
    im.alpha_composite(glow, (0, 6)); im.alpha_composite(back)
    im.alpha_composite(front, ((back.width - front.width) // 2, (back.height - front.height) // 2))
    return im

def make_thumb(bg, out, kicker=None, title=(), highlight=None, date=None):
    im = Image.open(bg).convert("RGB")
    s = max(W / im.width, H / im.height)
    im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    im = im.crop(((im.width - W) // 2, (im.height - H) // 2, (im.width - W) // 2 + W, (im.height - H) // 2 + H))
    lum = ImageStat.Stat(im.convert("L")).mean[0]
    if lum < 95: im = ImageEnhance.Brightness(im).enhance(min(1.5, 95 / max(lum, 30)))   # lift dark photos
    im = ImageEnhance.Color(im).enhance(1.25); im = ImageEnhance.Contrast(im).enhance(1.12)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=3))
    fr = im.convert("RGBA")
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for y in range(H):
        a = 0
        if y < 260: a = 150 * (1 - y / 260)
        if y > 900: a = min(200, 200 * ((y - 900) / 700) ** 1.2)      # darken behind the headline block
        d.line((0, y, W, y), fill=(0, 0, 0, int(a)))
    fr.alpha_composite(g)
    # brand chip + date
    br = txt("SUZU TRAVELS", ("cinzel", 46, None), GOLD, shadow=False)
    put(fr, rrect(br.width - 10, br.height - 14, 30, (0, 0, 0), 180, outline=GOLD, ow=2), 40, 110, anchor="lm")
    put(fr, br, 35, 110, anchor="lm")
    if date: put(fr, pill(date, 34, (0, 0, 0), WHITE, r=12, alpha=170, w="Bold"), W - 40, 110, anchor="rm")
    # headline block (bottom-middle, above the Shorts UI)
    lines = list(title)[:2]
    y = 1080 - 95 * (len(lines) - 1)
    if kicker:
        put(fr, pill(kicker, 50, RED, r=12, padx=32, pady=12), W / 2, y - 175)
    for k, ln in enumerate(lines):
        put(fr, outlined(ln, 150, WHITE if k == 0 else YELLOW), W / 2, y + k * 185)
    if highlight:
        put(fr, pill(highlight, 56, YELLOW, (15, 8, 0), r=16, padx=36, pady=16), W / 2, y + len(lines) * 185 + 20)
    fr.convert("RGB").save(out, quality=90, optimize=True)
    return out

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("bg"); ap.add_argument("out")
    ap.add_argument("--kicker"); ap.add_argument("--title", nargs="+", default=[]); ap.add_argument("--highlight"); ap.add_argument("--date")
    a = ap.parse_args()
    print(make_thumb(a.bg, a.out, a.kicker, a.title, a.highlight, a.date))
