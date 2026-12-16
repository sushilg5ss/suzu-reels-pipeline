"""Scene kinds. Each scene draws its graphics for VO time `v` from a params dict `p`.
All `at` values are VO seconds (from the transcript). See README for the params of each kind."""
import math
from PIL import ImageDraw, Image
from core import *

def tag(fr, text, v, a, y=300, col="orange"):
    p = eo(prog(v, a, .4))
    put(fr, pill(text, 44, C(col), WHITE, r=10), 40 - 300 * (1 - p), y, alpha=p, anchor="lm")

def corner(fr, text, v, a, y=300, col="ice", boxed=False):
    if not text: return
    im = pill(text, 44, (0, 0, 0), C(col), r=12, alpha=180) if boxed else T(text, 38, "Bold", C(col))
    put(fr, im, W - 40, y, anchor="rm", alpha=prog(v, a, .3))

def src(fr, text, v, a, y=1365):
    if text: put(fr, T(text, 26, "Medium", (200, 215, 230)), W / 2, y, alpha=prog(v, a, .5))

def counter(fr, v, a, val, suffix, x, y, size=190, col=WHITE, dur=1.2, decimals=0):
    if v < a: return
    n = val * eo(prog(v, a, dur))
    s = f"{n:.{decimals}f}" if decimals else f"{int(round(n))}"
    put(fr, txt(f"{s}{suffix}", I(size, "Black"), tuple(col)), x, y, scale=eback(prog(v, a, .35)))

def P(p, k, d=None): return p.get(k, d)

# ---------------------------------------------------------------- kinds
def k_hook(fr, v, p, s0):
    """badge, line1, line2, counter{at,value,suffix,label}, pill{at,text,color}"""
    if P(p, "badge"): put(fr, pill(p["badge"], 46, RED, r=10), W / 2, 330)
    put(fr, T(p["line1"], 92), W / 2, 450, scale=eback(prog(v, s0, .35)))
    if P(p, "line2"): put(fr, T(p["line2"], 96, fill=ICE), W / 2, 570, scale=eback(prog(v, P(p, "line2_at", s0 + .8), .35)))
    c = P(p, "counter")
    if c and v >= c["at"]:
        put(fr, rrect(860, 300, 26, (0, 0, 0), 150, outline=RED), W / 2, 820, alpha=eo(prog(v, c["at"], .3)))
        counter(fr, v, c["at"], c["value"], c.get("suffix", ""), W / 2, 775, size=180, dur=1.1, decimals=c.get("decimals", 0))
        put(fr, T(c["label"], 60, fill=YELLOW), W / 2, 905, alpha=prog(v, c["at"] + .4, .3))
    q = P(p, "pill")
    if q and v >= q["at"]:
        put(fr, pill(q["text"], 52, C(q.get("color", "orange")), (20, 10, 0), r=14, padx=34, pady=16), W / 2, 1080, scale=eback(prog(v, q["at"], .35)))

def k_title(fr, v, p, s0):
    """title, subtitle, date_line"""
    pp = eback(prog(v, s0, .5))
    put(fr, snowflake(150, ICE), W / 2, 560, scale=pp, alpha=prog(v, s0, .3))
    put(fr, T(p.get("title", "हिमाचल"), 130), W / 2, 740, scale=pp)
    put(fr, T(p.get("subtitle", "स्नो बुलेटिन"), 118, fill=ICE), W / 2, 880, scale=eback(prog(v, s0 + .35, .5)))
    put(fr, pill(p["date_line"], 44, (0, 0, 0), WHITE, r=14, alpha=170, w="Bold"), W / 2, 1020, alpha=prog(v, s0 + 1.2, .4))

def k_bars(fr, v, p, s0):
    """tag, panel_title, unit, items[{at,label,value}], max, footnote{at,text}, source"""
    tag(fr, p["tag"], v, s0, col=P(p, "tag_color", "orange"))
    items = p["items"][:5]; mx = P(p, "max", max(i["value"] for i in items))
    p0 = prog(v, s0 + .4, .3); ph = 100 + 135 * len(items)
    put(fr, rrect(1000, ph, 24, DARK, 200, outline=(120, 180, 230)), W / 2, 560 + ph / 2, alpha=p0)
    put(fr, T(p["panel_title"], 42, "Bold", ICE), 80, 610, alpha=p0, anchor="lm")
    for k, it in enumerate(items):
        if v < it["at"]: continue
        y = 730 + k * 135
        put(fr, T(it["label"], 44, "Bold"), 80, y - 32, anchor="lm", alpha=prog(v, it["at"], .25))
        L = int(600 * (it["value"] / mx) * eo(prog(v, it["at"], .7)))
        if L > 4: put(fr, rrect(L, 46, 12, (0, 0, 0), grad=((200, 240, 255), (90, 170, 240))), 80, y + 22, anchor="lm")
        lab = it.get("text") or f"{it['value']:g} {P(p, 'unit', '')}".strip()
        put(fr, T(lab, 46, fill=YELLOW), 80 + L + 20, y + 22, anchor="lm", alpha=prog(v, it["at"] + .4, .3))
    f = P(p, "footnote")
    if f and v >= f["at"]:
        put(fr, pill(f["text"], 44, NAVY, ICE, r=12, alpha=225), W / 2, min(1255, 560 + ph + 70), scale=eback(prog(v, f["at"], .35)))
    src(fr, P(p, "source"), v, s0 + 1)

def k_big_number(fr, v, p, s0):
    """tag, tag_color, at, value, suffix, decimals, color, label, sub, rows{at,title,items[{at,label,value,color}]} or card{at,icon,top,bottom,color}, source"""
    if P(p, "tag"): tag(fr, p["tag"], v, s0, col=P(p, "tag_color", "red"))
    a = P(p, "at", s0)
    counter(fr, v, a, p["value"], P(p, "suffix", ""), W / 2, 520, size=200, col=C(P(p, "color", "white")), dur=1.0, decimals=P(p, "decimals", 0))
    if v >= a: put(fr, T(p["label"], 70, fill=YELLOW if P(p, "color", "white") == "white" else WHITE), W / 2, 680, alpha=prog(v, a + .4, .3))
    if P(p, "sub"): put(fr, T(p["sub"], 40, "Bold", ICE), W / 2, 780, alpha=prog(v, a + 1, .4))
    r = P(p, "rows")
    if r and v >= r["at"]:
        n = len(r["items"]); ph = 120 + 110 * n
        put(fr, rrect(1000, ph, 24, DARK, 205, outline=(255, 110, 110)), W / 2, 830 + ph / 2, alpha=prog(v, r["at"], .3))
        mx = max(i["value"] for i in r["items"])
        for k, it in enumerate(r["items"]):
            ia = it.get("at", r["at"])
            if v < ia: continue
            y = 830 + 70 + k * 110; c = C(it.get("color", "red"))
            put(fr, T(it["label"], 40, "Bold"), 90, y, anchor="lm", alpha=prog(v, ia, .25))
            L = max(14, int(470 * (it["value"] / mx) * eo(prog(v, ia, .6))))
            put(fr, rrect(L, 44, 10, c), 400, y, anchor="lm")
            put(fr, txt(f"{it['value']:g}", I(50, "Black"), c), 400 + L + 20, y, anchor="lm", alpha=prog(v, ia + .3, .3))
    c = P(p, "card")
    if c and v >= c["at"]:
        pp = eo(prog(v, c["at"], .45)); x = W / 2 + 600 * (1 - pp); col = C(c.get("color", "yellow"))
        put(fr, rrect(980, 250, 26, DARK, 225, outline=col), x, 1080, alpha=pp)
        put(fr, icon(c.get("icon", "warn"), 120), x - 370, 1080, alpha=pp)
        put(fr, T(c["top"], 42, "Bold", ICE), x + 70, 1030, alpha=pp)
        put(fr, T(c["bottom"], 62, fill=col), x + 70, 1120, alpha=pp)
    if P(p, "banner") and v >= p["banner"]["at"]:
        put(fr, pill(p["banner"]["text"], 42, RED, r=12), W / 2, 1265, scale=eback(prog(v, p["banner"]["at"], .35)))
    src(fr, P(p, "source"), v, s0 + 1)

def k_fact(fr, v, p, s0):
    """badge, line{at,text}, big{at,text,color}, sub{at,text}, card{at,icon,title,text}, source"""
    put(fr, pill(P(p, "badge", "मज़ेदार बात"), 56, GOLD, (30, 15, 0), r=14, padx=40), W / 2, 360, scale=eback(prog(v, s0, .4)))
    for key, y, size, col in (("line", 500, 50, WHITE), ("big", 680, 180, COLD), ("sub", 850, 46, YELLOW)):
        e = P(p, key)
        if e and v >= e["at"]:
            im = txt(e["text"], I(size, "Black"), C(e.get("color", col))) if key == "big" and not any("ऀ" <= ch <= "ॿ" for ch in e["text"]) \
                else T(e["text"], size if key != "big" else 110, fill=C(e.get("color", col)))
            put(fr, im, W / 2, y, scale=eback(prog(v, e["at"], .4)) if key == "big" else 1, alpha=prog(v, e["at"], .3))
    c = P(p, "card")
    if c and v >= c["at"]:
        pp = eback(prog(v, c["at"], .4))
        put(fr, rrect(960, 210, 26, DARK, 220, outline=ICE), W / 2, 1100, scale=pp)
        put(fr, icon(c.get("icon", "flake"), 110), 190, 1100, scale=pp)
        put(fr, T(c["title"], 58, fill=ICE), 600, 1055, scale=pp)
        put(fr, T(c["text"], 44), 600, 1135, scale=pp)
    src(fr, P(p, "source"), v, s0 + 1.5)

def k_map_alert(fr, v, p, s0):
    """Himachal districts. tag, date_pill, items[{at,district,level}] level: orange|yellow|red|blue, legend{level:text}, source"""
    tag(fr, p["tag"], v, s0, y=290)
    if P(p, "date_pill"): corner(fr, p["date_pill"], v, s0 + .8, y=290, col="yellow", boxed=True)
    put(fr, map_base(), 0, 0, alpha=eo(prog(v, s0, .5)), anchor="lt")
    fills = {}
    for it in p["items"]:
        if v >= it["at"]: fills[DISTRICTS[it["district"]]] = (C(it["level"]), 200 * eo(prog(v, it["at"], .4)))
    put(fr, map_fill(fills), 0, 0, anchor="lt")
    for it in p["items"]:
        if v >= it["at"]:
            nm = DISTRICTS[it["district"]]; cx, cy = centroid(nm); yel = it["level"] == "yellow"
            put(fr, txt(HI_D[nm], D(32, "ExtraBold"), (20, 10, 0) if yel else WHITE, shadow=not yel), cx, cy, alpha=prog(v, it["at"] + .1, .3))
    first = {}
    for it in p["items"]: first.setdefault(it["level"], it["at"])
    for k, (lvl, text) in enumerate(P(p, "legend", {}).items()):
        if lvl in first and v >= first[lvl]:
            x = 70 + k * 330
            put(fr, rrect(36, 36, 8, C(lvl)), x, 1290, anchor="lm"); put(fr, T(text, 36, "Bold"), x + 50, 1290, anchor="lm")
    src(fr, P(p, "source"), v, s0 + 1.5, y=1370)

def k_temp_map(fr, v, p, s0):
    """Himachal map with temperature pins. tag, corner, stations[{at,name,lon,lat,temp,label_xy?,snow?}], highlight{at,text,value}, source"""
    tag(fr, p["tag"], v, s0, y=290); corner(fr, P(p, "corner"), v, s0 + .3, y=290)
    put(fr, map_base(), 0, 0, alpha=eo(prog(v, s0, .5)), anchor="lt")
    d = ImageDraw.Draw(fr); used = []
    for st in p["stations"]:
        if v < st["at"]: continue
        px, py = project(st["lon"], st["lat"])
        if st.get("label_xy"): lx, ly = st["label_xy"]
        else:
            lx = px + (230 if px < W / 2 else -230); ly = py
            while any(abs(ly - u[1]) < 120 and abs(lx - u[0]) < 240 for u in used): ly += 120
        used.append((lx, ly))
        neg = str(st["temp"]).startswith("-"); col = COLD if neg else (255, 236, 160)
        pp = eback(prog(v, st["at"], .35))
        d.line((px, py, lx, ly), fill=(255, 255, 255, int(200 * prog(v, st["at"], .2))), width=3)
        d.ellipse((px - 9, py - 9, px + 9, py + 9), fill=col + (255,), outline=WHITE + (255,), width=3)
        put(fr, rrect(220, 110, 18, DARK, 230, outline=col), lx, ly, scale=pp)
        put(fr, T(st["name"], 34, "Bold"), lx, ly - 24, scale=pp)
        put(fr, txt(f"{st['temp']}°", I(48, "Black"), col), lx - (18 if st.get("snow") else 0), ly + 24, scale=pp)
        if st.get("snow"): put(fr, snowflake(34, ICE), lx + 62, ly + 24, scale=pp)
    h = P(p, "highlight")
    if h and v >= h["at"]:
        pp = eback(prog(v, h["at"], .4))
        put(fr, rrect(760, 120, 20, (10, 40, 80), 235, outline=ICE), W / 2, 1265, scale=pp)
        put(fr, T(h["text"], 42), W / 2 - 110, 1265, scale=pp)
        put(fr, txt(h["value"], I(58, "Black"), COLD), W / 2 + 255, 1265, scale=pp)
    src(fr, P(p, "source"), v, s0 + 1.5, y=1350)

def k_cards(fr, v, p, s0):
    """tag, tag_color, corner, items[{at,title,sub,icon,color}] (max 3), source"""
    tag(fr, p["tag"], v, s0, col=P(p, "tag_color", (30, 110, 200))); corner(fr, P(p, "corner"), v, s0 + .2)
    items = p["items"][:3]; ys = {1: [760], 2: [640, 940], 3: [560, 820, 1080]}[len(items)]
    for it, y in zip(items, ys):
        if v < it["at"]: continue
        pp = eo(prog(v, it["at"], .45)); x = W / 2 - 700 * (1 - pp); col = C(it.get("color", "ice"))
        put(fr, rrect(980, 230, 26, DARK, 215, outline=col), x, y, alpha=pp)
        put(fr, icon(it.get("icon", "snow"), 150), x - 350, y, alpha=pp)
        put(fr, T(it["title"], 58), x + 80, y - 42, alpha=pp)
        put(fr, T(it["sub"], 40, "Bold", col), x + 80, y + 45, alpha=pp)
    src(fr, P(p, "source"), v, s0 + 1.5)

def k_duo(fr, v, p, s0):
    """head{text,icon}, pill{at,text}, items[{at,name,value,suffix,decimals,label}] (2), source"""
    put(fr, icon(P(p, "head_icon", "sun"), 160), W / 2, 420, scale=eback(prog(v, s0, .4)))
    put(fr, T(p["head"], 86, fill=GOLD), W / 2, 590, scale=eback(prog(v, s0 + .15, .4)))
    q = P(p, "pill")
    if q: put(fr, pill(q["text"], 52, NAVY, ICE, r=14, alpha=225), W / 2, 720, alpha=prog(v, q["at"], .3), scale=eback(prog(v, q["at"], .35)))
    for it, x in zip(p["items"][:2], (290, 790)):
        if v < it["at"]: continue
        put(fr, rrect(470, 360, 26, DARK, 215, outline=COLD), x, 1010, scale=eback(prog(v, it["at"], .35)))
        put(fr, T(it["name"], 56), x, 890, alpha=prog(v, it["at"], .3))
        counter(fr, v, it["at"], it["value"], it.get("suffix", "°"), x, 1015, size=130, col=C(it.get("color", "cold")), dur=1.0, decimals=it.get("decimals", 0))
        put(fr, T(it.get("label", ""), 34, "Bold", ICE), x, 1130, alpha=prog(v, it["at"] + .3, .3))
    src(fr, P(p, "source"), v, s0 + 2)

def k_plan(fr, v, p, s0):
    """badge, question{at,text}, box{at,top,big,bottom}, chips[{at,icon,text}] (2)"""
    put(fr, pill(P(p, "badge", "सुज़ू का प्लान"), 64, GOLD, (30, 15, 0), r=16, padx=44), W / 2, 380, scale=eback(prog(v, s0, .4)))
    q = P(p, "question")
    if q: put(fr, T(q["text"], 78), W / 2, 530, alpha=prog(v, q["at"], .3))
    b = P(p, "box")
    if b and v >= b["at"]:
        pp = eback(prog(v, b["at"], .4))
        put(fr, rrect(760, 300, 30, (50, 40, 0), 230, outline=GOLD, ow=5), W / 2, 760, scale=pp)
        put(fr, T(b.get("top", ""), 44, "Bold"), W / 2, 655, scale=pp)
        big = b["big"]
        put(fr, txt(big, I(150, "Black"), GOLD) if not any("ऀ" <= ch <= "ॿ" for ch in big) else T(big, 110, fill=GOLD), W / 2, 760, scale=pp)
        put(fr, T(b.get("bottom", ""), 48), W / 2, 865, scale=pp)
    for it, x in zip(P(p, "chips", [])[:2], (300, 780)):
        if v < it["at"]: continue
        pp = eback(prog(v, it["at"], .35))
        put(fr, rrect(430, 130, 65, DARK, 225, outline=ICE), x, 1060, scale=pp)
        put(fr, icon(it.get("icon", "sun"), 90), x - 140, 1060, scale=pp)
        put(fr, T(it["text"], 46), x + 40, 1060, scale=pp)

def k_list(fr, v, p, s0):
    """badge, items[{at,text}] (max 5) — checklist / tips"""
    put(fr, pill(P(p, "badge", "सुज़ू टिप"), 70, GOLD, (30, 15, 0), r=16, padx=44), W / 2, 380, scale=eback(prog(v, s0, .4)))
    for k, it in enumerate(p["items"][:5]):
        if v < it["at"]: continue
        pp = eo(prog(v, it["at"], .4)); y = 560 + k * 150; x = 80 + 600 * (1 - pp)
        put(fr, rrect(920, 120, 22, DARK, 215, outline=GREEN), x, y, anchor="lt", alpha=pp)
        put(fr, icon(it.get("icon", "check"), 70), x + 30, y + 60, anchor="lm", alpha=pp)
        put(fr, T(it["text"], 46), x + 125, y + 60, anchor="lm", alpha=pp)
    src(fr, P(p, "source"), v, s0 + 1)

def k_promo(fr, v, p, s0):
    """head, pill{at,text}, card{at,text} — booking push with phone number"""
    put(fr, T(p["head"], 84, fill=GOLD), W / 2, 470, scale=eback(prog(v, s0, .4)))
    q = P(p, "pill")
    if q: put(fr, pill(q["text"], 56, RED, r=14), W / 2, 610, alpha=prog(v, q["at"], .3), scale=eback(prog(v, q["at"], .35)))
    c = P(p, "card")
    if c and v >= c["at"]:
        pp = eback(prog(v, c["at"], .4))
        put(fr, rrect(940, 300, 30, DARK, 225, outline=GREEN, ow=4), W / 2, 950, scale=pp)
        put(fr, check(80), 200, 880, scale=pp)
        put(fr, T(c["text"], 56), W / 2 + 50, 880, scale=pp)
        put(fr, pill("+91 70874 88961", 52, GOLD, (20, 10, 0), r=40, padx=40, w="Bold"), W / 2, 1020, scale=pp)

def k_statement(fr, v, p, s0):
    """Generic: lines[{at,text,size,color,y}] — any headline-style moment."""
    for k, ln in enumerate(p["lines"]):
        if v < ln["at"]: continue
        y = ln.get("y", 480 + k * 140)
        im = pill(ln["text"], ln.get("size", 52), C(ln["pill"]), WHITE, r=14) if ln.get("pill") else T(ln["text"], ln.get("size", 80), fill=C(ln.get("color", "white")))
        put(fr, im, W / 2, y, scale=eback(prog(v, ln["at"], .35)))
    src(fr, P(p, "source"), v, s0 + 1)

def k_cta(fr, v, p, s0):
    """line1, line2{at,text}, follow_at, share{at,top,bottom}"""
    put(fr, T(p.get("line1", "कल फिर मिलेंगे"), 86), W / 2, 520, scale=eback(prog(v, s0, .4)))
    l2 = P(p, "line2")
    if l2: put(fr, T(l2["text"], 80, fill=ICE), W / 2, 640, scale=eback(prog(v, l2["at"], .4)))
    fa = P(p, "follow_at")
    if fa is not None and v >= fa:
        put(fr, pill("फ़ॉलो करें", 64, RED, r=18, padx=60, pady=20), W / 2, 820, scale=eback(prog(v, fa, .35)) * (1 + 0.05 * math.sin((v - fa) * 7)))
    sh = P(p, "share")
    if sh and v >= sh["at"]:
        pp = eback(prog(v, sh["at"], .4))
        put(fr, rrect(900, 190, 28, DARK, 220, outline=ICE), W / 2, 1080, scale=pp)
        put(fr, share_icon(90), 210, 1080, scale=pp)
        put(fr, T(sh.get("top", "जो दोस्त हिमाचल जा रहा है —"), 42, "Bold"), 590, 1040, scale=pp)
        put(fr, T(sh.get("bottom", "उसे अभी भेजिए"), 60, fill=YELLOW), 590, 1115, scale=pp)

def k_end(fr, v, p, s0):
    pp = eo(prog(v, s0, .6))
    put(fr, pin(90, YELLOW) if P(p, "series") else snowflake(120, ICE), W / 2, 520, alpha=pp)
    put(fr, T(p.get("line", "हिमाचल की बर्फ़ देखनी है?"), 68), W / 2, 680, alpha=pp)
    put(fr, txt("SUZU TRAVELS", ("cinzel", 96, None), GOLD), W / 2, 850, alpha=pp, scale=0.9 + 0.1 * pp)
    put(fr, txt("DMC OF INDIA  |  7+ YEARS", I(34, "SemiBold"), WHITE), W / 2, 940, alpha=pp)
    put(fr, pill("+91 70874 88961   |   suzutravels.com", 40, DARK, GOLD, r=40, outline=GOLD, alpha=230, w="SemiBold"), W / 2, 1060, alpha=pp)
    put(fr, T("जानकारी के लिए। यात्रा से पहले प्रशासन की एडवाइज़री देखें।", 30, "Medium", (210, 220, 235)), W / 2, 1180, alpha=pp)

# ---------------------------------------------------------------- series kinds (घुमक्कड़ ज्ञान)
def _board(text, w=860, h=230):
    """Indian Railways style yellow station board (blank when text is empty)."""
    im = Image.new("RGBA", (w, h + 150), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for x in (110, w - 130): d.rectangle((x, h - 10, x + 20, h + 150), fill=(60, 60, 60, 255))
    d.rectangle((0, 0, w - 1, h - 1), fill=(255, 205, 0, 255), outline=(20, 20, 20, 255), width=10)
    if text:
        t = T(text, 120, fill=(15, 15, 15)) if any("\u0900" <= ch <= "\u097f" for ch in text) else txt(text, I(130, "Black"), (15, 15, 15), shadow=False)
        im.alpha_composite(t, ((w - t.width) // 2, (h - t.height) // 2))
    return im

def k_board(fr, v, p, s0):
    """Railway station board. tag, board{at,text ('' = blank)}, stamp{at,text,y}, line{at,text}, ticket{at,top,text}, source"""
    if P(p, "tag"): tag(fr, p["tag"], v, s0, col=P(p, "tag_color", "orange"))
    boards = P(p, "boards") or [dict(P(p, "board", {"at": s0, "text": ""}), y=640)]
    for b in boards:          # boards[{at,text,label,y,scale}]
        if v < b["at"]: continue
        pp = eback(prog(v, b["at"], .45)); y = b.get("y", 640); sc = b.get("scale", 1.0)
        put(fr, _board(b.get("text", "")), W / 2, y, scale=pp * sc)
        if b.get("label"): put(fr, pill(b["label"], 44, DARK, WHITE, r=14, alpha=220, outline=YELLOW), W / 2, y - 235 * sc, alpha=prog(v, b["at"] + .3, .3))
    st = P(p, "stamp")
    if st and v >= st["at"]:
        k = prog(v, st["at"], .25)
        put(fr, pill(st["text"], 64, RED, WHITE, r=12, padx=36, pady=18, outline=WHITE).rotate(-8, expand=True, resample=Image.BICUBIC),
            W / 2 + 60, st.get("y", 600), scale=1 + 1.2 * (1 - eo(k)), alpha=k)
    ln = P(p, "line")
    if ln and v >= ln["at"]: put(fr, T(ln["text"], ln.get("size", 64), fill=C(ln.get("color", "white"))), W / 2, ln.get("y", 920), scale=eback(prog(v, ln["at"], .35)))
    tk = P(p, "ticket")
    if tk and v >= tk["at"]:
        pp = eback(prog(v, tk["at"], .4))
        card = rrect(720, 230, 18, (236, 222, 190), 255, outline=(120, 90, 50), ow=5).copy()
        card.alpha_composite(T(tk.get("top", "टिकट पर आज भी"), 40, "Bold", (90, 60, 20)), (40, 6))
        nm = T(tk["text"], 92, fill=(150, 20, 20)); card.alpha_composite(nm, ((720 - nm.width) // 2, 70))
        put(fr, card.rotate(4, expand=True, resample=Image.BICUBIC), W / 2, 1150, scale=pp)
    src(fr, P(p, "source"), v, s0 + 1.5)

def k_split(fr, v, p, s0):
    """Two states side by side. tag, left{name,color}, right{name,color}, line_at, items[{at,side:l|r|both,text}], title{at,text}, source"""
    if P(p, "tag"): tag(fr, p["tag"], v, s0, col=P(p, "tag_color", "orange"))
    if P(p, "title") and v >= p["title"]["at"]:
        put(fr, T(p["title"]["text"], 76, fill=YELLOW), W / 2, 420, scale=eback(prog(v, p["title"]["at"], .35)))
    la = P(p, "line_at", s0 + .3); k = eo(prog(v, la, .6))
    for side, x in (("left", W / 4), ("right", 3 * W / 4)):
        sd = p[side]
        put(fr, rrect(W // 2 - 30, 760, 26, C(sd.get("color", "navy")), 120), x, 860, alpha=k)
        put(fr, pill(sd["name"], 54, C(sd.get("color", "navy")), WHITE, r=14), x, 540, scale=eback(prog(v, la + .2, .35)))
    if k > 0:
        d = ImageDraw.Draw(fr); y1 = 480 + 780 * k
        for y in range(480, int(y1), 46): d.line((W / 2, y, W / 2, min(y + 28, y1)), fill=(255, 255, 255, 255), width=10)
    rows = {"l": 0, "r": 0, "both": 0}
    for it in P(p, "items", []):
        if v < it["at"]: continue
        sd = it.get("side", "both"); n = rows[sd]; rows[sd] += 1
        x = {"l": W / 4, "r": 3 * W / 4, "both": W / 2}[sd]; y = 680 + n * 170 if sd != "both" else 1040 + n * 120
        im = pill(it["text"], 44 if sd != "both" else 50, DARK, WHITE, r=16, alpha=225, outline=YELLOW)
        put(fr, im, x, y, scale=eback(prog(v, it["at"], .35)))
    src(fr, P(p, "source"), v, s0 + 1.5)

KINDS = {"hook": k_hook, "title": k_title, "bars": k_bars, "big_number": k_big_number, "fact": k_fact,
         "map_alert": k_map_alert, "temp_map": k_temp_map, "cards": k_cards, "duo": k_duo, "plan": k_plan,
         "list": k_list, "promo": k_promo, "statement": k_statement, "cta": k_cta, "end": k_end, "board": k_board, "split": k_split}
