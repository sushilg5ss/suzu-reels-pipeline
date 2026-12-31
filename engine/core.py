"""Drawing primitives, icons, Himachal map, and the persistent layers (header, ticker, captions, snow, vignette)."""
import os, math, json, random
from functools import lru_cache
from PIL import Image, ImageDraw, ImageFont, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = os.path.join(ROOT, "assets")
W, H, FPS = 1080, 1920, 30
RAQM = ImageFont.Layout.RAQM

NAVY = (8, 20, 40); ICE = (140, 214, 255); WHITE = (255, 255, 255); ORANGE = (255, 122, 0)
YELLOW = (255, 206, 0); RED = (226, 36, 44); GOLD = (255, 200, 90); GREEN = (70, 210, 130)
BLUE = (90, 160, 255); COLD = (120, 200, 255); DARK = (6, 16, 34)
COLORS = {"navy": NAVY, "ice": ICE, "white": WHITE, "orange": ORANGE, "yellow": YELLOW, "red": RED,
          "gold": GOLD, "green": GREEN, "blue": BLUE, "cold": COLD}
def C(c): return COLORS[c] if isinstance(c, str) else tuple(c)

@lru_cache(None)
def dev(s, w="Bold"): return ImageFont.truetype(f"{A}/fonts/NotoSansDevanagari-{w}.ttf", s, layout_engine=RAQM)
@lru_cache(None)
def inter(s, w="Bold"): return ImageFont.truetype(f"{A}/fonts/Inter-{w}.otf", s)
@lru_cache(None)
def cinzel(s): return ImageFont.truetype(f"{A}/fonts/cinzel-latin-700-normal.woff", s)

def D(s, w="Bold"): return ("dev", s, w)
def I(s, w="Bold"): return ("inter", s, w)

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def eo(p): p = clamp(p); return 1 - (1 - p) ** 3
def eback(p, s=1.7): p = clamp(p); p -= 1; return 1 + (s + 1) * p ** 3 + s * p ** 2
def prog(t, a, d=0.35): return clamp((t - a) / d)

def font_for(text, size, w):
    """Devanagari font for Hindi text; Inter for pure numbers/Latin (Devanagari font lacks Latin glyphs)."""
    has_dev = any("ऀ" <= ch <= "ॿ" for ch in text)
    return D(size, w) if has_dev else I(size, "Black" if w == "ExtraBold" else "Bold" if w in ("Bold",) else "SemiBold")

@lru_cache(None)
def txt(text, font_key, fill=WHITE, stroke=0, shadow=True):
    kind, size, w = font_key
    f = dev(size, w) if kind == "dev" else inter(size, w) if kind == "inter" else cinzel(size)
    d = ImageDraw.Draw(Image.new("L", (1, 1)))
    l, t, r, b = d.textbbox((0, 0), text, font=f, stroke_width=stroke)
    pad = 24
    im = Image.new("RGBA", (r - l + 2 * pad, b - t + 2 * pad), (0, 0, 0, 0))
    m = Image.new("L", im.size, 0)
    ImageDraw.Draw(m).text((pad - l, pad - t), text, font=f, fill=255, stroke_width=stroke, stroke_fill=255)
    if shadow:
        sh = m.filter(ImageFilter.GaussianBlur(7)).point(lambda v: int(v * .8))
        im.paste(Image.new("RGBA", im.size, (0, 0, 0, 255)), (0, 3), sh)
    col = Image.new("RGBA", im.size, tuple(fill) + (255,))
    return Image.alpha_composite(im, Image.composite(col, Image.new("RGBA", im.size, (0, 0, 0, 0)), m))

def T(text, size, w="ExtraBold", fill=WHITE, **k):
    """Auto-font text sprite; shrinks to fit max width 1000px."""
    s = size
    while True:
        im = txt(text, font_for(text, s, w), tuple(fill), **k)
        if im.width - 48 <= 1000 or s <= 24: return im
        s -= 4

@lru_cache(None)
def rrect(w, h, r, fill, alpha=255, outline=None, ow=3, grad=None):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if grad:
        g = Image.new("RGBA", (w, h)); gd = ImageDraw.Draw(g)
        for y in range(h):
            k = y / max(1, h - 1)
            gd.line((0, y, w, y), fill=tuple(int(grad[0][j] + (grad[1][j] - grad[0][j]) * k) for j in range(3)) + (alpha,))
        m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, w - 1, h - 1), r, fill=255)
        im.paste(g, (0, 0), m)
    else:
        d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=tuple(fill) + (alpha,))
    if outline:
        d.rounded_rectangle((1, 1, w - 2, h - 2), r, outline=tuple(outline) + (255,), width=ow)
    return im

def put(fr, im, x, y, alpha=1.0, scale=1.0, anchor="mm"):
    if alpha <= 0.01: return
    if abs(scale - 1) > 0.01:
        im = im.resize((max(1, int(im.width * scale)), max(1, int(im.height * scale))), Image.BILINEAR)
    if alpha < 0.99:
        a = im.getchannel("A").point(lambda v: int(v * alpha)); im = im.copy(); im.putalpha(a)
    ox = {"l": 0, "m": im.width // 2, "r": im.width}[anchor[0]]
    oy = {"t": 0, "m": im.height // 2, "b": im.height}[anchor[1]]
    x0, y0 = int(x - ox), int(y - oy)
    if x0 >= W or y0 >= H or x0 + im.width <= 0 or y0 + im.height <= 0: return
    cx0, cy0 = max(0, -x0), max(0, -y0)
    cx1, cy1 = min(im.width, W - x0), min(im.height, H - y0)
    fr.alpha_composite(im.crop((cx0, cy0, cx1, cy1)), (x0 + cx0, y0 + cy0))

def pill(text, size, bg, fg=WHITE, padx=30, pady=14, r=None, alpha=235, outline=None, w="ExtraBold"):
    t = txt(text, font_for(text, size, w), tuple(fg), shadow=False)
    bw, bh = t.width - 48 + 2 * padx, t.height - 48 + 2 * pady
    box = rrect(bw, bh, r if r is not None else bh // 2, tuple(bg), alpha, tuple(outline) if outline else None).copy()
    box.alpha_composite(t, ((bw - t.width) // 2, (bh - t.height) // 2))
    return box

# ---------------------------------------------------------------- icons
@lru_cache(None)
def snowflake(sz, col=WHITE):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    c = sz / 2; r = sz * .45; lw = max(2, sz // 14)
    for k in range(6):
        a = math.pi / 3 * k
        d.line((c, c, c + r * math.cos(a), c + r * math.sin(a)), fill=col + (255,), width=lw)
        for s in (-1, 1):
            bx, by = c + r * .6 * math.cos(a), c + r * .6 * math.sin(a)
            d.line((bx, by, bx + r * .3 * math.cos(a + s * .8), by + r * .3 * math.sin(a + s * .8)), fill=col + (255,), width=lw)
    return im

@lru_cache(None)
def sun(sz):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = sz / 2
    for k in range(12):
        a = math.pi / 6 * k
        d.line((c + sz * .3 * math.cos(a), c + sz * .3 * math.sin(a), c + sz * .47 * math.cos(a), c + sz * .47 * math.sin(a)),
               fill=GOLD + (255,), width=max(2, sz // 16))
    d.ellipse((c - sz * .22, c - sz * .22, c + sz * .22, c + sz * .22), fill=(255, 214, 60, 255))
    return im

@lru_cache(None)
def cloud(sz, rain=False, snow=False):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im); col = (225, 235, 245, 255)
    d.ellipse((sz * .12, sz * .30, sz * .52, sz * .62), fill=col); d.ellipse((sz * .32, sz * .16, sz * .76, sz * .58), fill=col)
    d.ellipse((sz * .55, sz * .32, sz * .90, sz * .62), fill=col); d.rectangle((sz * .30, sz * .45, sz * .74, sz * .62), fill=col)
    if rain:
        for k in range(3):
            x = sz * (.30 + .18 * k)
            d.line((x, sz * .70, x - sz * .06, sz * .88), fill=(110, 190, 255, 255), width=max(2, sz // 14))
    if snow:
        for k in range(3): im.alpha_composite(snowflake(sz // 5, ICE), (int(sz * (.22 + .2 * k)), int(sz * .68)))
    return im

@lru_cache(None)
def check(sz):
    im = rrect(sz, sz, sz // 2, GREEN).copy(); d = ImageDraw.Draw(im)
    d.line((sz * .27, sz * .52, sz * .44, sz * .68, sz * .74, sz * .34), fill=WHITE + (255,), width=max(3, sz // 9), joint="curve")
    return im

@lru_cache(None)
def warn(sz):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(sz / 2, sz * .06), (sz * .96, sz * .9), (sz * .04, sz * .9)], fill=YELLOW + (255,))
    d.rectangle((sz * .46, sz * .35, sz * .54, sz * .66), fill=(20, 20, 20, 255))
    d.ellipse((sz * .45, sz * .72, sz * .55, sz * .82), fill=(20, 20, 20, 255))
    return im

@lru_cache(None)
def share_icon(sz):
    im = Image.new("RGBA", (sz, sz), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.polygon([(sz * .05, sz * .48), (sz * .95, sz * .1), (sz * .6, sz * .95), (sz * .45, sz * .6)], fill=WHITE + (255,))
    d.polygon([(sz * .45, sz * .6), (sz * .95, sz * .1), (sz * .38, sz * .78)], fill=(200, 215, 230, 255))
    return im

@lru_cache(None)
def pin(sz, col=RED):
    im = Image.new("RGBA", (sz, int(sz * 1.3)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse((0, 0, sz, sz), fill=tuple(col) + (255,)); d.polygon([(sz * .18, sz * .75), (sz * .82, sz * .75), (sz / 2, sz * 1.3)], fill=tuple(col) + (255,))
    d.ellipse((sz * .3, sz * .3, sz * .7, sz * .7), fill=WHITE + (255,))
    return im

def icon(name, sz):
    return {"snow": lambda: cloud(sz, snow=True), "rain": lambda: cloud(sz, rain=True), "mix": lambda: cloud(sz, rain=True, snow=True),
            "cloud": lambda: cloud(sz), "sun": lambda: sun(sz), "warn": lambda: warn(sz), "check": lambda: check(sz),
            "flake": lambda: snowflake(sz, ICE), "pin": lambda: pin(sz), "share": lambda: share_icon(sz)}[name]()

# ---------------------------------------------------------------- Himachal map
GEO = json.load(open(f"{A}/geo/f_HIMACHALPRADESH_DISTRICTS.geojson"))
LON0, LON1, LAT0, LAT1 = 75.55, 79.05, 30.35, 33.28
COSL = math.cos(math.radians(31.8))
MAPBOX = (70, 400, 1010, 1220)
def project(lon, lat, box=MAPBOX):
    x0, y0, x1, y1 = box
    s = min((x1 - x0) / ((LON1 - LON0) * COSL), (y1 - y0) / (LAT1 - LAT0))
    mw = (LON1 - LON0) * COSL * s; mh = (LAT1 - LAT0) * s
    return x0 + ((x1 - x0) - mw) / 2 + (lon - LON0) * COSL * s, y0 + ((y1 - y0) - mh) / 2 + (LAT1 - lat) * s
POLYS = {}
for f in GEO["features"]:
    g = f["geometry"]
    rings = [g["coordinates"][0]] if g["type"] == "Polygon" else [p[0] for p in g["coordinates"]]
    POLYS[f["properties"]["dtname"]] = [[project(lo, la) for lo, la in r] for r in rings]
DISTRICTS = {"lahaul-spiti": "Lahul & Spiti", "chamba": "Chamba", "kangra": "Kangra", "kullu": "Kullu", "mandi": "Mandi",
             "kinnaur": "Kinnaur", "shimla": "Shimla", "una": "Una", "solan": "Solan", "sirmaur": "Sirmaur",
             "hamirpur": "Hamirpur", "bilaspur": "Bilaspur"}
HI_D = {"Lahul & Spiti": "लाहौल-स्पीति", "Chamba": "चंबा", "Kangra": "कांगड़ा", "Kullu": "कुल्लू", "Mandi": "मंडी",
        "Kinnaur": "किन्नौर", "Shimla": "शिमला", "Una": "ऊना", "Solan": "सोलन", "Sirmaur": "सिरमौर",
        "Hamirpur": "हमीरपुर", "Bilaspur": "बिलासपुर"}
def centroid(name):
    pts = max(POLYS[name], key=len); n = len(pts)
    return sum(p[0] for p in pts) / n, sum(p[1] for p in pts) / n

@lru_cache(None)
def map_base():
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    glow = Image.new("L", (W, H), 0); gd = ImageDraw.Draw(glow)
    for rings in POLYS.values():
        for r in rings: gd.polygon(r, fill=255)
    im.paste(Image.new("RGBA", (W, H), ICE + (255,)), (0, 0), glow.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * .55)))
    d = ImageDraw.Draw(im)
    for rings in POLYS.values():
        for r in rings: d.polygon(r, fill=(16, 38, 70, 235))
    for rings in POLYS.values():
        for r in rings: d.line(r + [r[0]], fill=(150, 200, 240, 200), width=2)
    return im

def map_fill(fills):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for name, (c, a) in fills.items():
        for r in POLYS[name]: d.polygon(r, fill=tuple(c) + (int(a),))
    for name, (c, a) in fills.items():
        for r in POLYS[name]: d.line(r + [r[0]], fill=(255, 255, 255, 230), width=3)
    return im

# ---------------------------------------------------------------- persistent layers
class Layers:
    def __init__(self, ep, words, pre):
        self.ep, self.pre = ep, pre
        self.brand = ep.get("brand", ["हिमाचल", "स्नो बुलेटिन"])
        self.date = ep["date_label"]
        self.tick = ep.get("ticker", [])
        self.words = [w for w in words if w.get("type", "word") == "word" and "[" not in w["text"] and "]" not in w["text"]]
        self.chunks = self._chunks()
        self.skip = ep.get("no_captions_from", 1e9)
        rnd = random.Random(7)
        self.flakes = [(rnd.uniform(0, W), rnd.uniform(0, H), rnd.uniform(1.5, 4.5), rnd.uniform(50, 150), rnd.uniform(0, 6.28)) for _ in range(170)]
        self._header = self._mk_header(); self._strip = self._mk_strip() if self.tick else None; self._vig = self._mk_vig()

    def _mk_header(self):
        im = Image.new("RGBA", (W, 150), (0, 0, 0, 0))
        sr = bool(self.ep.get("series"))
        a = pill(self.brand[0], 40, ORANGE if sr else RED, r=12, padx=22, pady=10)
        b = pill(self.brand[1], 40, NAVY, YELLOW if sr else ICE, r=12, padx=22, pady=10, alpha=225)
        x = 40; im.alpha_composite(a, (x, 40)); x += a.width; im.alpha_composite(b, (x - 6, 40)); x += b.width
        if self.ep.get("series"):      # series style (e.g. घुमक्कड़ ज्ञान): compass pin instead of snowflake, no date pill
            pn = pin(38, YELLOW); im.alpha_composite(pn, (x + 8, 40 + (a.height - pn.height) // 2))
            return im
        im.alpha_composite(snowflake(46, ICE), (x + 4, 40 + (a.height - 46) // 2))
        dt = pill(self.date, 32, (0, 0, 0), WHITE, r=12, padx=18, pady=10, alpha=150, w="Bold")
        im.alpha_composite(dt, (W - 40 - dt.width, 40 + (a.height - dt.height) // 2))
        return im

    def _mk_strip(self):
        parts = []
        for s in self.tick:
            parts.append((txt(s, D(34, "SemiBold"), WHITE, shadow=False), 24)); parts.append((snowflake(30, ICE), 0))
        w = sum(p.width - 2 * tr + 30 for p, tr in parts)
        im = Image.new("RGBA", (w, 70), (0, 0, 0, 0)); x = 0
        for p, tr in parts:
            im.alpha_composite(p.crop((tr, 0, p.width, p.height)) if x - tr < 0 else p, (max(0, x - tr), (70 - p.height) // 2))
            x += p.width - 2 * tr + 30
        return im

    def _mk_vig(self):
        im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for y in range(340): d.line((0, y, W, y), fill=(0, 0, 0, int(170 * (1 - y / 340) ** 1.6)))
        for y in range(1300, H): d.line((0, y, W, y), fill=(0, 0, 0, int(200 * ((y - 1300) / (H - 1300)) ** 1.4)))
        return im

    def _chunks(self):
        self.cs = self.ep.get("caption_size", 58); mw = self.ep.get("caption_words", 5)   # bigger, fewer words: owner 31 Dec 2026
        out, cur = [], []; f = dev(self.cs, "ExtraBold"); d = ImageDraw.Draw(Image.new("L", (1, 1)))
        for w in self.words:
            test = " ".join([x["text"] for x in cur] + [w["text"]])
            if cur and (d.textlength(test, font=f) > 940 or len(cur) >= mw): out.append(cur); cur = []
            cur.append(w)
            if w["text"][-1] in "।?!,": out.append(cur); cur = []
        if cur: out.append(cur)
        return out

    def snow(self, fr, t):
        d = ImageDraw.Draw(fr)
        for (x, y, r, sp, ph) in self.flakes:
            yy = (y + sp * t) % H; xx = (x + 25 * math.sin(t * .8 + ph)) % W
            d.ellipse((xx - r, yy - r, xx + r, yy + r), fill=(255, 255, 255, int(150 + 80 * (r / 4.5))))

    def captions(self, fr, t):
        v = t - self.pre
        if v >= self.skip: return
        for c in self.chunks:
            if c[0]["start"] - 0.05 <= v < c[-1]["end"] + 0.25:
                cs = self.cs; f = dev(cs, "ExtraBold"); d0 = ImageDraw.Draw(Image.new("L", (1, 1)))
                words = [x["text"] for x in c]; sp = d0.textlength(" ", font=f)
                widths = [d0.textlength(x, font=f) for x in words]
                x = (W - (sum(widths) + sp * (len(words) - 1))) / 2; y = 1440
                for wd, ww, w in zip(words, widths, c):
                    col = YELLOW if w["start"] - 0.03 <= v else WHITE
                    k = 1.0 + (0.08 * (1 - prog(v, w["start"], 0.15)) if w["start"] <= v < w["start"] + 0.15 else 0)
                    put(fr, txt(wd, D(cs, "ExtraBold"), (0, 0, 0), stroke=7, shadow=False), x + ww / 2, y, scale=k)
                    put(fr, txt(wd, D(cs, "ExtraBold"), col), x + ww / 2, y, scale=k)
                    x += ww + sp
                return

    def ticker(self, fr, t):
        if not self._strip: return
        y = 1560
        put(fr, rrect(W, 64, 0, DARK, 215), 0, y, anchor="lt")
        sw = self._strip.width; off = int((t * 140) % sw)
        for k in range(3): put(fr, self._strip, 190 - off + k * sw, y + 32, anchor="lm")
        lab = pill("ताज़ा", 32, ORANGE, WHITE, r=0, padx=26, pady=8)
        put(fr, rrect(lab.width + 12, 64, 0, ORANGE), 0, y, anchor="lt"); put(fr, lab, 6, y + 32, anchor="lm")

    def header(self, fr): put(fr, self._header, 0, 60, anchor="lt")
    def vignette(self, fr): fr.alpha_composite(self._vig)
