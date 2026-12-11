"""Short (14 s) music-only destination promo reel.

usage: python3 engine/promo.py SPEC.json OUT.mp4
SPEC: {"bg": ["img:a", "img:b"], "kicker": "...", "title": ["line1", "line2"], "chips": ["..", "..", ".."],
       "route": "...", "days": "4 रात / 5 दिन", "music": "path.mp3", "date_label": "..."}
"""
import os, sys, json, math, subprocess
from PIL import Image, ImageEnhance, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from core import *

DUR = 14.0
sp = json.load(open(sys.argv[1])); OUT = sys.argv[2]

def load(ref):
    name = ref.split(":", 1)[1]
    for p in (name, f"{A}/img/{name}.jpg", f"{A}/img/{name}.png"):
        if os.path.isfile(p):
            im = Image.open(p).convert("RGB"); s = max(W / im.width, H / im.height) * 1.3
            return im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    raise FileNotFoundError(ref)
BG = [load(r) for r in sp["bg"]]
L = Layers({"date_label": sp.get("date_label", "सुज़ू ट्रैवल्स"), "brand": ["सुज़ू", "हॉलिडे पैकेज"], "ticker": []}, [], 0)

def kb(im, p, zin=True, dim=0.25, blur=0):
    z = 1.0 + 0.18 * (p if zin else 1 - p)
    cw, ch = W / z * 1.3, H / z * 1.3
    cw, ch = min(cw, im.width), min(ch, im.height)
    x = (im.width - cw) / 2 + (im.width - cw) * 0.15 * (p - .5); y = (im.height - ch) / 2
    fr = im.transform((W, H), Image.AFFINE, (cw / W, 0, x, 0, ch / H, y), resample=Image.BICUBIC)
    if blur: fr = fr.filter(ImageFilter.GaussianBlur(blur))
    return ImageEnhance.Brightness(fr).enhance(1 - dim)

def frame(t):
    if t < 7.0: fr = kb(BG[0], t / 7.0, True, .22)
    elif t < 11.0: fr = kb(BG[-1], (t - 7) / 4.0, False, .28)
    else: fr = kb(BG[0], (t - 11) / 3.0, True, .55, 6)
    fr = fr.convert("RGBA"); L.vignette(fr); L.header(fr)
    if t < 7.0:
        put(fr, pill(sp["kicker"], 46, RED, r=12, padx=30), W / 2, 420, scale=eback(prog(t, 0.2, .35)))
        for k, ln in enumerate(sp["title"][:2]):
            put(fr, T(ln, 112 if k == 0 else 72, fill=WHITE if k == 0 else YELLOW), W / 2, 570 + k * 135, scale=eback(prog(t, 0.5 + .35 * k, .4)))
        for k, c in enumerate(sp["chips"][:3]):
            a = 2.4 + k * 1.0
            if t < a: continue
            pp = eo(prog(t, a, .4)); y = 900 + k * 140; x = 90 + 500 * (1 - pp)
            put(fr, rrect(900, 112, 56, DARK, 215, outline=ICE), x, y, anchor="lt", alpha=pp)
            put(fr, check(66), x + 28, y + 56, anchor="lm", alpha=pp)
            put(fr, T(c, 46), x + 115, y + 56, anchor="lm", alpha=pp)
    elif t < 11.0:
        put(fr, T(sp["route"], 58, fill=ICE), W / 2, 560, scale=eback(prog(t, 7.1, .4)))
        put(fr, rrect(720, 260, 30, (50, 40, 0), 230, outline=GOLD, ow=5), W / 2, 820, scale=eback(prog(t, 7.6, .4)))
        put(fr, T("आराम से घूमिए", 44, "Bold"), W / 2, 740, scale=eback(prog(t, 7.6, .4)))
        put(fr, T(sp["days"], 96, fill=GOLD), W / 2, 840, scale=eback(prog(t, 7.6, .4)))
        put(fr, pill("होटल + कैब + साइटसीइंग", 48, GREEN, (5, 30, 15), r=16, padx=34), W / 2, 1080, scale=eback(prog(t, 8.8, .35)))
    else:
        pp = eo(prog(t, 11.0, .5))
        put(fr, T(sp.get("end_line", "अपनी ट्रिप प्लान कीजिए"), 70), W / 2, 600, alpha=pp)
        put(fr, txt("SUZU TRAVELS", ("cinzel", 100, None), GOLD), W / 2, 760, alpha=pp, scale=.9 + .1 * pp)
        put(fr, T("आपकी पसंद का पैकेज — कोटेशन 24 घंटे में", 42, "Bold", ICE), W / 2, 880, alpha=pp)
        put(fr, pill("+91 70874 88961", 70, GOLD, (20, 10, 0), r=50, padx=50, pady=20, w="Bold"), W / 2, 1030,
            scale=eback(prog(t, 11.4, .4)) * (1 + .03 * math.sin((t - 11.4) * 6)))
        put(fr, txt("suzutravels.com", I(46, "SemiBold"), WHITE), W / 2, 1160, alpha=pp)
    put(fr, T("सांकेतिक दृश्य (एआई)", 24, "Medium", (220, 230, 240)), W - 40, 230, anchor="rm")
    if 6.9 < t < 7.05 or 10.9 < t < 11.05:
        fr.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, 70)))
    return fr.convert("RGB")

tmp = OUT + ".v.mp4"
wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", tmp], stdin=subprocess.PIPE)
for k in range(int(DUR * FPS)): wr.stdin.write(frame(k / FPS).tobytes())
wr.stdin.close(); wr.wait()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-i", sp["music"], "-filter_complex",
                f"[1:a]atrim=0:{DUR},afade=in:d=0.3,afade=out:st={DUR-1.5}:d=1.5,loudnorm=I=-14:TP=-1.5[a]",
                "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", OUT], check=True)
os.remove(tmp); print(OUT)
