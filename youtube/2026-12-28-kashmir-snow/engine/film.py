"""Long-form 16:9 travel guide renderer (1920x1080) for the Suzu Travels YouTube channel.

usage:
  python3 engine/long.py EP_DIR check                     # resolves every cue, prints shot times, chapter list
  python3 engine/long.py EP_DIR preview OUT.jpg [t ...]   # contact sheet; no times = the middle of every shot
  python3 engine/long.py EP_DIR thumb                     # EP_DIR/thumb_a.jpg, thumb_b.jpg (1280x720) from episode.json "thumbs"
  python3 engine/long.py EP_DIR all                       # EP_DIR/long.mp4 + chapters.txt

EP_DIR holds:
  episode.json, parts/1.txt .. N.txt (script, one file per chapter), parts/1.mp3 .. N.mp3 (voice),
  parts/1.json .. N.json (transcript or TTS word list), img/*.jpg + credits.json (tools/photos.py)

episode.json = {"chip": "मनाली विंटर गाइड", "music": "travel_upbeat.mp3",
  "chapters": [{"title": "...", "short": "...", "shots": [SHOT, ...]}, ...]   # chapter i uses parts/i.txt; title "" = no card, continues the topic
  "thumbs": [{"bg": "name", "kicker": "..", "title": ["..",".."], "highlight": "..", "side": "l|r"}, ...]}
SHOT = {"cue": "exact words of the script where the shot starts" (omit on a chapter's first shot),
        "bg": "name" | ["name", ...]  (photos in EP/img or assets/img; several = cut every few seconds),
        "kind": "photo|stat|table|list|route|ladder|quote|cta", "label": {"title": "..", "sub": ".."}, ...params}
Every item that appears later takes its own "cue". Cues are matched in order inside the chapter's script.
"""
import os, sys, re, json, math, difflib, subprocess, unicodedata
from multiprocessing import Pool
import numpy as np, cv2
sys.path.insert(0, '/home/claude/ksh')
import terra as TR
from PIL import Image, ImageDraw, ImageFont, ImageFilter
cv2.setNumThreads(1)

ROOT = "/home/claude/rp"; A = f"{ROOT}/assets"
W, H, FPS = 1920, 1080, 25
NAVY, GOLD, WHITE, ICE, RED, GREEN, INK = (8, 24, 46), (127, 224, 255), (255, 255, 255), (200, 220, 240), (240, 72, 42), (46, 184, 120), (6, 16, 30)
COL = {"navy": NAVY, "gold": GOLD, "white": WHITE, "ice": ICE, "red": RED, "green": GREEN}
GAP, LEAD, TAIL, CARD = 0.55, 0.9, 14.0, 1.5      # silence between chapters, pre-roll, end screen, chapter card length
EP = os.path.abspath(sys.argv[1]); ep = json.load(open(f"{EP}/episode.json"))
CRED = json.load(open(f"{EP}/credits.json")) if os.path.isfile(f"{EP}/credits.json") else {}

# ------------------------------------------------------------------ text
_F = {}
BAL={"ExtraBold":800,"Bold":700,"SemiBold":600,"Medium":500}
def font(kind, size, w="Bold"):
    k = (kind, size, w)
    if k not in _F:
        _F[k] = ImageFont.truetype(f"{A}/fonts/cinzel-latin-700-normal.woff", size) if kind == "brand" else ImageFont.truetype(f"/home/claude/ksh/hf/assets/fonts/Baloo2-{BAL[w]}.ttf", int(size * 1.06), layout_engine=ImageFont.Layout.RAQM)
    return _F[k]
def runs(s): return [("dev", s)]
def width(s, size, w="Bold"): return sum(font(k, size, w).getlength(t) for k, t in runs(s))
def draw_text(d, x, y, s, size, w="Bold", fill=WHITE, stroke=0, sfill=None):
    """Draw with the baseline at y; returns the end x."""
    for k, t in runs(s):
        f = font(k, size, w); d.text((x, y), t, font=f, fill=fill, anchor="ls", stroke_width=stroke, stroke_fill=sfill or fill); x += f.getlength(t)
    return x
def fit(s, size, maxw, w="Bold", lo=22):
    while size > lo and width(s, size, w) > maxw: size -= 2
    return size
def wrap(s, size, maxw, w="Bold"):
    out, cur = [], ""
    for x in s.split():
        t = (cur + " " + x).strip()
        if cur and width(t, size, w) > maxw: out.append(cur); cur = x
        else: cur = t
    return out + [cur] if cur else out

class Sprite:
    """Premultiplied BGR sprite with fast alpha blending."""
    def __init__(s, im, x, y, t0=0.0, dx=0, dy=24, dur=0.4):
        a = np.array(im.convert("RGBA")); al = a[..., 3:4].astype(np.uint16)
        s.pre = ((a[..., 2::-1].astype(np.uint16) * al + 127) // 255).astype(np.uint8)
        s.al = np.repeat(a[..., 3:4], 3, 2); s.x, s.y, s.t0, s.dx, s.dy, s.dur = int(x), int(y), t0, dx, dy, dur
    def draw(s, fr, t, k_out=1.0):
        if t < s.t0: return
        p = min(1.0, (t - s.t0) / s.dur); e = 1 - (1 - p) ** 3; k = min(1.0, p * 1.6) * k_out
        if k <= 0.01: return
        x, y = int(s.x + s.dx * (1 - e)), int(s.y + s.dy * (1 - e)); h, w = s.pre.shape[:2]
        x0, y0, x1, y1 = max(0, x), max(0, y), min(W, x + w), min(H, y + h)
        if x0 >= x1 or y0 >= y1: return
        pre, al = s.pre[y0 - y:y1 - y, x0 - x:x1 - x], s.al[y0 - y:y1 - y, x0 - x:x1 - x]
        if k < 0.995: pre, al = cv2.convertScaleAbs(pre, alpha=k), cv2.convertScaleAbs(al, alpha=k)
        roi = fr[y0:y1, x0:x1]
        fr[y0:y1, x0:x1] = cv2.add(cv2.multiply(roi, 255 - al, scale=1 / 255), pre)

def canvas(w, h): return Image.new("RGBA", (int(w), int(h)), (0, 0, 0, 0))
def panel(w, h, fill=NAVY, alpha=228, r=26, bar=GOLD):
    im = canvas(w, h); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, h - 1), r, fill=fill + (alpha,))
    if bar: d.rounded_rectangle((0, 0, 11, h - 1), 5, fill=bar + (255,))
    return im
def text_sprite(s, size, w="Bold", fill=WHITE, shadow=True, stroke=0):
    tw = int(width(s, size, w)) + 40; im = canvas(tw, size * 1.75); b = int(size * 1.15)
    if shadow:
        draw_text(ImageDraw.Draw(im), 20, b + 3, s, size, w, (0, 0, 0, 210)); im = im.filter(ImageFilter.GaussianBlur(5))
    draw_text(ImageDraw.Draw(im), 20, b, s, size, w, fill, stroke, INK if stroke else None); return im
def pill(s, size, bg, fg=WHITE, w="Bold", px=26, py=12):
    tw = int(width(s, size, w)); h = int(size * 1.35) + 2 * py; im = canvas(tw + 2 * px, h); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, im.width - 1, h - 1), 12, fill=bg + (245,)); draw_text(d, px, int(py + size * 1.02), s, size, w, fg); return im

# ------------------------------------------------------------------ timing
def norm(w): return re.sub(r"[^\w]", "", unicodedata.normalize("NFC", w).replace("़", "").replace("ँ", "ं")).lower()
def dur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
N = len(ep["chapters"]); PART = []
t = LEAD
for i in range(1, N + 1):
    script = re.sub(r"\[[a-z ]+\]", " ", open(f"{EP}/parts/{i}.txt").read()).split()
    wl = json.load(open(f"{EP}/parts/{i}.json")); wl = wl["words"] if isinstance(wl, dict) else wl
    wl = [w for w in wl if w.get("type", "word") == "word" and norm(w["text"]) and "[" not in w["text"]]
    L = dur(f"{EP}/parts/{i}.mp3"); a, b = [norm(x) for x in script], [norm(w["text"]) for w in wl]
    st, en = [None] * len(a), [None] * len(a)
    for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(m.size): st[m.a + k], en[m.a + k] = wl[m.b + k]["start"], wl[m.b + k]["end"]
    known = [(-1, 0.0)] + [(k, v) for k, v in enumerate(st) if v is not None] + [(len(a), L)]
    for k in range(len(a)):
        if st[k] is None:
            p0 = max(z for z in known if z[0] < k); p1 = min(z for z in known if z[0] > k)
            st[k] = p0[1] + (p1[1] - p0[1]) * (k - p0[0]) / (p1[0] - p0[0])
    for k in range(len(a)):
        if en[k] is None: en[k] = st[k + 1] if k + 1 < len(a) else L
    card = CARD if i > 1 and ep["chapters"][i - 1].get("title") else 0.0
    PART.append({"t0": t, "voice": t + card, "card": card, "len": L, "words": script, "norm": a, "st": st, "en": en,
                 "match": sum(1 for x in st if x is not None) and round(sum(m.size for m in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks()) / max(1, len(a)), 2)})
    t += card + L + GAP
VEND = t; TOTAL = round(VEND + TAIL, 2)

class Cues:
    def __init__(s, part): s.p, s.pos = part, 0
    def at(s, cue, from_=None):
        q = [norm(x) for x in cue.split() if norm(x)]; a = s.p["norm"]
        for k in range(s.pos if from_ is None else from_, len(a) - len(q) + 1):
            if a[k:k + len(q)] == q: s.pos = k; return s.p["voice"] + max(0, s.p["st"][k] - 0.08)
        raise SystemExit(f"CUE NOT FOUND (in order) in part {PART.index(s.p) + 1}: {cue!r}")

SHOTS = []
for i, ch in enumerate(ep["chapters"]):
    c = Cues(PART[i])
    for j, s in enumerate(ch["shots"]):
        s = dict(s); s["ch"] = i
        s["t"] = (PART[i]["voice"] if i else 0.0) if j == 0 else c.at(s["cue"])
        for key in ("items", "rows", "stops", "steps"):
            for it in s.get(key, []): it["at"] = c.at(it["cue"]) if it.get("cue") else s["t"] + 0.3
        if isinstance(s.get("label"), dict) and s["label"].get("cue"): s["label"]["at"] = c.at(s["label"]["cue"])
        c0 = c.pos
        for lb in s.get("labels", []) + s.get("over", []):
            if lb.get("cue"): lb["cueat"] = c.at(lb["cue"], c0)
        c.pos = c0; SHOTS.append(s)
    first = SHOTS[len(SHOTS) - len(ch["shots"])]
    if first.get("kind") in ("fly", "hf"):
        if i: first["t"] = PART[i]["t0"] - GAP * 0.4
        first["card_t"] = first["t"]
    elif PART[i]["card"]: SHOTS.insert(len(SHOTS) - len(ch["shots"]), {"ch": i, "t": PART[i]["t0"] - GAP * 0.4, "kind": "card", "bg": ch.get("card_bg") or ch["shots"][0]["bg"]})
SHOTS.append({"ch": N - 1, "t": VEND - 0.2, "kind": "end", "bg": ep["end_bg"]})
for k, s in enumerate(SHOTS): s["end"] = SHOTS[k + 1]["t"] if k + 1 < len(SHOTS) else TOTAL
bad = [s for s in SHOTS if s["end"] - s["t"] < 0.8]
if bad: raise SystemExit(f"shot too short: {bad[0]}")

# ------------------------------------------------------------------ photos
AT = json.load(open(f"{EP}/at.json")) if os.path.isfile(f"{EP}/at.json") else {}
COM = json.load(open(f"{EP}/com.json")) if os.path.isfile(f"{EP}/com.json") else {}
def photo_path(n):
    if n.startswith("@"):
        n = AT[n[1:]]
        if os.path.isfile(f"{EP}/com/{n}.jpg"): return f"{EP}/com/{n}.jpg"
    for p in (f"{EP}/img/{n}.jpg", f"{A}/img/{n}.jpg"):
        if os.path.isfile(p): return p
    raise SystemExit(f"photo not found: {n}")
def credit(n):
    n = AT.get(n[1:], n) if n.startswith("@") else n
    r = CRED.get(n) or COM.get(n); return "पुरानी फ़ाइल फ़ोटो, " + r if r else "सांकेतिक दृश्य (एआई)"
def load_bg(n):
    """Photo scaled to cover 1.18x the frame; portrait photos sit on a blurred copy of themselves."""
    im = cv2.imread(photo_path(n)); h, w = im.shape[:2]; tw, th = int(W * 1.18), int(H * 1.18)
    if w / h < 1.15 and not credit(n).startswith("सांकेतिक"):
        k = max(tw / w, th / h); b = cv2.resize(im, None, fx=k, fy=k); y, x = (b.shape[0] - th) // 2, (b.shape[1] - tw) // 2
        b = cv2.resize(cv2.GaussianBlur(cv2.resize(b[y:y + th, x:x + tw], (tw // 8, th // 8)), (0, 0), 9), (tw, th)); b = cv2.convertScaleAbs(b, alpha=.6)
        k = th / h; f = cv2.resize(im, (int(w * k), th), interpolation=cv2.INTER_AREA); x = (tw - f.shape[1]) // 2; b[:, x:x + f.shape[1]] = f; return b
    k = max(tw / w, th / h); im = cv2.resize(im, (int(w * k + 1), int(h * k + 1)), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC)
    y = int((im.shape[0] - th) * ep.get("focus", {}).get(n, 0.45)); x = (im.shape[1] - tw) // 2
    return im[y:y + th, x:x + tw].copy()
g = np.ones((H, W), np.float32)
yy = np.arange(H, dtype=np.float32)[:, None]
g *= 1 - 0.55 * np.clip((yy - 780) / 300, 0, 1) ** 1.2; g *= 1 - 0.38 * np.clip((170 - yy) / 170, 0, 1)
VIG = np.repeat((g * 255).astype(np.uint8)[..., None], 3, 2)
SIDE = np.ones((H, W), np.float32) * (0.50 + 0.50 * np.clip((np.arange(W, dtype=np.float32)[None] - 900) / 800, 0, 1))
SIDE = np.repeat((SIDE * 255).astype(np.uint8)[..., None], 3, 2)
PANEL_KINDS = {"stat", "table", "list", "route", "ladder", "quote", "cta"}

# ------------------------------------------------------------------ overlays: each returns a list of Sprites
def o_label(s):
    lb = s.get("label")
    if not lb: return []
    t0 = lb.get("at", s["t"] + 0.35); ts, ss = 58, 34; tw = max(width(lb["title"], ts, "ExtraBold"), width(lb.get("sub", ""), ss, "SemiBold")) + 76
    h = 168 if lb.get("sub") else 112; im = panel(tw, h, alpha=215); d = ImageDraw.Draw(im); draw_text(d, 40, 76, lb["title"], ts, "ExtraBold", WHITE)
    if lb.get("sub"): draw_text(d, 40, 136, lb["sub"], ss, "SemiBold", GOLD)
    return [Sprite(im, 80, 730 if h == 168 else 780, t0, dx=-60, dy=0)]
def head(title, t0, x=90, y=130): return [Sprite(text_sprite(title, fit(title, 66, 1100, "ExtraBold"), "ExtraBold", GOLD), x - 20, y, t0, dy=18)]
def o_stat(s):
    """kicker, big, unit, label, sub"""
    t0 = s["t"] + 0.2; out = []
    big = s["big"]; bs = fit(big, 230, 1000, "ExtraBold"); w = max(width(big, bs, "ExtraBold"), width(s.get("label", {}).get("t", "") if isinstance(s.get("label"), dict) else s.get("text", ""), 54)) + 120
    txt = s.get("text", ""); lines = wrap(txt, 54, 1000); w = max(width(big, bs, "ExtraBold"), *[width(l, 54) for l in lines] or [0]) + 120
    h = 90 + bs * 1.12 + 78 * len(lines) + (70 if s.get("kicker") else 0) + 20; im = panel(w, h); d = ImageDraw.Draw(im); y = 40
    if s.get("kicker"): draw_text(d, 56, y + 42, s["kicker"], 40, "SemiBold", ICE); y += 66
    y += bs * 0.98; draw_text(d, 52, y, big, bs, "ExtraBold", COL[s.get("color", "gold")]); y += bs * .16 + 22
    for l in lines: y += 62; draw_text(d, 56, y, l, 54, "Bold", WHITE); y += 14
    return [Sprite(im, 90, max(150, (900 - h) // 2 + 60), t0, dx=-70, dy=0, dur=.5)]
def o_table(s):
    """title, cols [..], rows [{cue, cells [..], color?, total?}]"""
    out = head(s["title"], s["t"] + .15, y=70); rows = s["rows"]; nc = len(rows[0]["cells"]); rh = min(112, int(690 / (len(rows) + (1 if s.get("cols") else 0))))
    cw = s.get("widths") or ([560] + [int(700 / (nc - 1))] * (nc - 1)); tw = sum(cw) + 60; y = 226
    if s.get("cols"):
        im = canvas(tw, 62); d = ImageDraw.Draw(im); x = 34
        for c, w in zip(s["cols"], cw): draw_text(d, x, 44, c, 34, "SemiBold", ICE); x += w
        out.append(Sprite(im, 90, y, s["t"] + .3)); y += 64
    for r in rows:
        tot = r.get("total"); im = panel(tw, rh - 12, fill=(GOLD if tot else NAVY), alpha=250 if tot else 226, r=16, bar=None if tot else COL[r.get("color", "gold")]); d = ImageDraw.Draw(im); x = 34
        for j, (c, w) in enumerate(zip(r["cells"], cw)):
            sz = fit(c, 46 if not tot else 50, w - 18, "Bold"); draw_text(d, x, (rh - 12) * .5 + sz * .36, c, sz, "ExtraBold" if (j or tot) else "Bold", INK if tot else (WHITE if j == 0 else GOLD)); x += w
        out.append(Sprite(im, 90, y, r["at"], dx=-50, dy=0)); y += rh
    return out
def o_list(s):
    """title, items [{cue, text, sub?, icon: check|cross|num}]"""
    out = head(s["title"], s["t"] + .15, y=70); it = s["items"]; rh = min(150, int(700 / len(it))); y = 236
    for k, r in enumerate(it):
        ts = fit(r["text"], 50, 960); w = max(width(r["text"], ts), width(r.get("sub", ""), 34, "SemiBold")) + 190; im = panel(max(760, w), rh - 16, r=18, bar=None); d = ImageDraw.Draw(im); cy = (rh - 16) / 2
        ic = r.get("icon", s.get("icon", "num")); c = {"check": GREEN, "cross": RED}.get(ic, GOLD); d.ellipse((24, cy - 36, 96, cy + 36), fill=c + (255,))
        if ic == "num": n = str(r.get("n", k + 1)); draw_text(d, 60 - width(n, 44, "ExtraBold") / 2, cy + 16, n, 44, "ExtraBold", INK)
        elif ic == "check": d.line((44, cy + 2, 56, cy + 16, 78, cy - 14), fill=WHITE, width=8, joint="curve")
        else: d.line((46, cy - 14, 74, cy + 14), fill=WHITE, width=8); d.line((74, cy - 14, 46, cy + 14), fill=WHITE, width=8)
        if r.get("sub"): draw_text(d, 124, cy - 4, r["text"], ts, "ExtraBold"); draw_text(d, 124, cy + 44, r["sub"], 34, "SemiBold", ICE)
        else: draw_text(d, 124, cy + ts * .36, r["text"], ts, "ExtraBold")
        out.append(Sprite(im, 90, y, r["at"], dx=-60, dy=0)); y += rh
    return out
def o_route(s):
    """title, stops [{cue?, name, sub?, color?}] joined by a line"""
    out = head(s["title"], s["t"] + .15, y=110); n = len(s["stops"]); x0, x1, y = 200, 1720, 520
    bg = panel(1740, 420, alpha=205); out.append(Sprite(bg, 90, 300, s["t"] + .1)); step = (x1 - x0) / (n - 1)
    for k, st in enumerate(s["stops"]):
        x = x0 + step * k
        if k:
            ln = canvas(step, 16); ImageDraw.Draw(ln).rounded_rectangle((0, 4, step, 12), 4, fill=GOLD + (255,)); out.append(Sprite(ln, x - step, y - 8, st["at"], dx=-40, dy=0))
        dt = canvas(56, 56); d = ImageDraw.Draw(dt); d.ellipse((0, 0, 55, 55), fill=WHITE + (255,)); d.ellipse((9, 9, 46, 46), fill=COL[st.get("color", "red")] + (255,)); out.append(Sprite(dt, x - 28, y - 28, st["at"] + .1, dy=-30))
        nm = text_sprite(st["name"], fit(st["name"], 46, step - 10, "ExtraBold"), "ExtraBold"); out.append(Sprite(nm, x - nm.width / 2, y - 122, st["at"] + .1))
        if st.get("sub"): sb = text_sprite(st["sub"], fit(st["sub"], 34, step + 20, "SemiBold"), "SemiBold", ICE); out.append(Sprite(sb, x - sb.width / 2, y + 44, st["at"] + .2))
    return out
def o_ladder(s):
    """Altitude ladder. title, steps [{cue, name, value (number), text, sub, color}] lowest first"""
    out = head(s["title"], s["t"] + .15, y=70); st = s["steps"]; mx = max(x["value"] for x in st); n = len(st); bw = 330
    for k, r in enumerate(st):
        bh = int(150 + 390 * (r["value"] - s.get("base", 0)) / (mx - s.get("base", 0))); im = canvas(bw, bh + 150); d = ImageDraw.Draw(im); c = COL[r.get("color", "ice")]
        d.rounded_rectangle((0, 150, bw - 1, bh + 149), 20, fill=NAVY + (235,)); d.rounded_rectangle((0, 150, bw - 1, 164), 6, fill=c + (255,))
        draw_text(d, (bw - width(r["text"], 46, "ExtraBold")) / 2, 222, r["text"], 46, "ExtraBold", c)
        ss = 32
        for q, l in enumerate(wrap(r.get("sub", ""), ss, bw - 40, "SemiBold")): draw_text(d, (bw - width(l, ss, "SemiBold")) / 2, 270 + q * 42, l, ss, "SemiBold", WHITE)
        ns = fit(r["name"], 56, bw, "ExtraBold"); draw_text(d, (bw - width(r["name"], ns, "ExtraBold")) / 2, 126, r["name"], ns, "ExtraBold", WHITE, 3, INK)
        out.append(Sprite(im, 110 + k * (bw + 40), 930 - bh - 150, r["at"], dy=120, dur=.6))
    return out
def o_quote(s):
    """lines [..] big statement; highlight = index of the gold line"""
    sz = 84; ls = [x for l in s["lines"] for x in wrap(l, sz, 1180, "ExtraBold")]; h = 70 + len(ls) * 122; w = max(width(l, sz, "ExtraBold") for l in ls) + 120; im = panel(w, h); d = ImageDraw.Draw(im)
    for k, l in enumerate(ls): draw_text(d, 58, 120 + k * 122, l, sz, "ExtraBold", GOLD if k == s.get("highlight", len(ls) - 1) else WHITE)
    return [Sprite(im, 90, (940 - h) // 2 + 40, s["t"] + .15, dx=-70, dy=0, dur=.5)]
def phones(w=1000):
    im = panel(w, 176); d = ImageDraw.Draw(im)
    draw_text(d, 50, 62, "कॉल या WhatsApp", 40, "SemiBold", ICE); draw_text(d, 50, 142, "+91 70874 88961", 76, "ExtraBold", GOLD); return im
def o_cta(s):
    out = [Sprite(text_sprite(s.get("title", "चैनल सब्सक्राइब करें"), 88, "ExtraBold"), 70, 190, s["t"] + .15)]
    out.append(Sprite(pill("SUBSCRIBE", 60, RED, WHITE, "ExtraBold", 54, 22), 90, 370, s["t"] + .4))
    return out + [Sprite(phones(), 90, 560, s["t"] + .7, dx=-50, dy=0)]
def o_card(s):
    ch = ep["chapters"][s["ch"]]; t = ch["title"].split(": ", 1)[-1] if ch.get("dn") else ch["title"]; sz = fit(t, 118, 1500, "ExtraBold"); out = [Sprite(pill(f"दिन {ch['dn']}" if ch.get("dn") else f"भाग {sum(1 for c in ep['chapters'][1:s['ch'] + 1] if c.get('title'))}", 46, RED, WHITE, "ExtraBold"), 130, 360, s["t"] + .1, dx=-40, dy=0)]
    return out + [Sprite(text_sprite(t, sz, "ExtraBold", WHITE), 110, 440, s["t"] + .2, dx=-70, dy=0, dur=.5)]
def o_end(s):
    """Left half free for the YouTube end-screen video; right side brand + phone."""
    out = []; br = canvas(760, 130); ImageDraw.Draw(br).text((0, 100), "SUZU TRAVELS", font=font("brand", 84), fill=GOLD, anchor="ls"); out.append(Sprite(br, 1110, 250, s["t"] + .2))
    out.append(Sprite(text_sprite("हिमाचल और कश्मीर की", 50, "Bold"), 1092, 370, s["t"] + .35)); out.append(Sprite(text_sprite("सही जानकारी, हिंदी में", 50, "Bold"), 1092, 440, s["t"] + .45))
    out.append(Sprite(phones(740), 1100, 540, s["t"] + .6))
    out.append(Sprite(text_sprite("अगला वीडियो देखिए", 46, "ExtraBold"), 120, 250, s["t"] + .5)); return out
OV = {"photo": lambda s: [], "stat": o_stat, "table": o_table, "list": o_list, "route": o_route, "ladder": o_ladder, "quote": o_quote, "cta": o_cta, "card": o_card, "end": o_end}

# ------------------------------------------------------------------ captions + persistent header
def chunks():
    out = []
    for p in PART:
        cur = []
        for k, w in enumerate(p["words"]):
            cur.append(k); s = " ".join(p["words"][q] for q in cur)
            nxt = s + " " + p["words"][k + 1] if k + 1 < len(p["words"]) else ""
            if w[-1] in "।?!" or (w[-1] == "," and len(s) > 22) or w.endswith("...") or (nxt and width(nxt, 46) > 1050):
                out.append((p["voice"] + p["st"][cur[0]], p["voice"] + p["en"][cur[-1]], s)); cur = []
        if cur: out.append((p["voice"] + p["st"][cur[0]], p["voice"] + p["en"][cur[-1]], " ".join(p["words"][q] for q in cur)))
    return [(a, min(b + .25, out[k + 1][0] - .02) if k + 1 < len(out) else b + .3, re.sub(r"[।,]+$", "", s).replace("...", "")) for k, (a, b, s) in enumerate(out)]
CH = chunks()
def cap_sprite(s):
    tw = int(width(s, 46)) + 64; im = canvas(tw, 78); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, tw - 1, 77), 14, fill=(0, 0, 0, 165)); draw_text(d, 32, 54, s, 46, "Bold", WHITE)
    return Sprite(im, (W - tw) // 2, 964, 0, dy=0, dur=.01)
def daystrip(s):
    n = ep["chapters"][s["ch"]].get("dn")
    if not n: return []
    im = canvas(560, 62); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 559, 61), 30, fill=NAVY + (215,)); x = 34
    for q in range(1, 11):
        r = 23 if q == n else 15; c = GOLD if q == n else GREEN if q < n else (92, 128, 118); d.ellipse((x - r, 31 - r, x + r, 31 + r), fill=c + (255,))
        t = str(q); z = 32 if q == n else 20; f = font("dev", z, "ExtraBold"); d.text((x, 31), t, font=f, fill=INK if q == n else WHITE, anchor="mm"); x += 54.6
    return [Sprite(im, 680, 38, 0, dy=0, dur=.01)]
def header_sprites(kind):
    out = [] if kind in ("table", "list", "ladder", "route") else [Sprite(pill(ep["chip"], 32, NAVY, GOLD, "Bold", 22, 9), 60, 40, 0, dy=0, dur=.01)]   # those kinds have their own heading
    br = canvas(330, 60); ImageDraw.Draw(br).text((0, 42), "SUZU TRAVELS", font=font("brand", 34), fill=(255, 255, 255, 225), anchor="ls"); return out + [Sprite(br, 1570, 42, 0, dy=0, dur=.01)]

# ------------------------------------------------------------------ render
XF = .45
def trans(fr, dt):
    """short push-in with zoom blur at every cut"""
    if dt > .28: return fr
    p = 1 - dt / .28; out = fr
    for z in (1.05, 1.11): 
        zz = 1 + (z - 1) * p; out = cv2.addWeighted(out, .62, cv2.warpAffine(fr, np.float32([[zz, 0, W / 2 * (1 - zz)], [0, zz, H / 2 * (1 - zz)]]), (W, H), borderMode=cv2.BORDER_REFLECT), .38, 0)
    return cv2.convertScaleAbs(out, alpha=1 + .25 * p)
exec(open("/home/claude/ksh/fly.py").read())
def render_frames(k, times=None):
    s = SHOTS[k]; kind = s.get("kind", "photo"); L = s["end"] - s["t"]
    if kind == "fly": yield from fly_frames(k, times); return
    if kind in CUSTOM: yield from custom_frames(k, times); return
    names = s["bg"] if isinstance(s["bg"], list) else [s["bg"]]
    f0, f1 = round(s["t"] * FPS), round(s["end"] * FPS); cut = L / len(names); cache = {}
    ov = OV[kind](s) + (o_label(s) if kind == "photo" else []); hd = header_sprites(kind) + (daystrip(s) if kind not in ("table", "list") else []) if kind not in ("card", "end") else []
    if kind not in ("card", "end", "cta"): fp = pill("पुरानी फ़ाइल फ़ोटो", 28, (56, 68, 92), WHITE, "Bold", 20, 7); hd.append(Sprite(fp, 1880 - fp.width, 104, 0, dy=0, dur=.01))
    caps = [(a, b, x) for a, b, x in CH if b > s["t"] and a < s["end"]] if kind not in ("card", "end") else []; cs = {}; crs = {}; last = None
    for f in (range(f0, f1) if times is None else [round(x * FPS) for x in times]):
        t = f / FPS; q = min(len(names) - 1, max(0, int((t - s["t"]) / cut))); n = names[q]
        if n not in cache: cache.clear(); cache[n] = load_bg(n)
        src = cache[n]; p = ((t - s["t"]) - q * cut) / cut; mode = (k + q) % 4; sh, sw = src.shape[:2]
        z = (1.18 - .13 * p) if mode == 0 else (1.05 + .13 * p) if mode == 1 else 1.08; cw, chh = W * 1.18 / z, H * 1.18 / z
        cx = sw / 2 + ((p - .5) * 150 if mode == 2 else (.5 - p) * 150 if mode == 3 else 0); cx = min(max(cx, cw / 2), sw - cw / 2)
        x0, y0 = cx - cw / 2, (sh - chh) / 2
        fr = cv2.warpAffine(src, np.float32([[cw / W, 0, x0], [0, chh / H, y0]]), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        fr = cv2.multiply(fr, VIG, scale=1 / 255)
        xf = ((t - s["t"]) - q * cut)
        if q and xf < XF and last is not None: fr = cv2.addWeighted(fr, xf / XF, last, 1 - xf / XF, 0)
        elif xf > cut - 1.6 / FPS: last = fr
        if kind in PANEL_KINDS: fr = cv2.multiply(fr, SIDE, scale=1 / 255)
        if kind in ("card", "end"): fr = cv2.convertScaleAbs(fr, alpha=.42)
        if n not in crs:
            c = credit(n); crs[n] = Sprite(text_sprite(c, 20, "SemiBold", (235, 235, 235)), W - int(width(c, 20, "SemiBold")) - 70, 1046, 0, dy=0, dur=.01)
        crs[n].draw(fr, 1)
        ko = min(1.0, max(0.0, (s["end"] - t) / .18)) if kind != "end" else 1.0
        for sp in ov: sp.draw(fr, t, ko)
        for sp in hd: sp.draw(fr, 1)
        for a, b, x in caps:
            if a <= t < b:
                if x not in cs: cs[x] = cap_sprite(x)
                cs[x].draw(fr, 1); break
        fr = trans(fr, t - s["t"]) if k else fr
        if kind == "end" and TOTAL - t < 1: fr = cv2.convertScaleAbs(fr, alpha=max(0, TOTAL - t))
        yield fr
def seg(k):
    out = f"{EP}/seg/{k:03d}.mp4"
    wr = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23",
                           "-threads", "1", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE); n = 0
    for fr in render_frames(k): wr.stdin.write(fr.tobytes()); n += 1
    wr.stdin.close()
    if wr.wait(): raise RuntimeError(f"segment {k} failed")
    return k, n
def stamp(t): return f"{int(t) // 60}:{int(t) % 60:02d}"
def chapters(): return ["0:00 " + (ep["chapters"][0].get("title") or "शुरुआत")] + [f"{stamp(PART[i]['t0'])} {ep['chapters'][i]['title']}" for i in range(1, N) if ep["chapters"][i].get("title")]
def preview(out, times):
    tl = []
    for t in times or [s["t"] + (s["end"] - s["t"]) * .82 for s in SHOTS]:
        k = max(i for i, s in enumerate(SHOTS) if s["t"] <= t + 1e-6); tl.append(cv2.resize(next(render_frames(k, [t])), (640, 360), interpolation=cv2.INTER_AREA))
    c = 3; r = (len(tl) + c - 1) // c; sh = np.zeros((r * 360, c * 640, 3), np.uint8)
    for i, im in enumerate(tl): sh[i // c * 360:i // c * 360 + 360, i % c * 640:i % c * 640 + 640] = im
    cv2.imwrite(out, sh, [cv2.IMWRITE_JPEG_QUALITY, 88])
def mix():
    inp, af, labs = [], [], []
    for i, p in enumerate(PART):
        inp += ["-i", f"{EP}/parts/{i + 1}.mp3"]; d = int(p["voice"] * 1000); af.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,volume=1.6,adelay={d}|{d}[v{i}]"); labs.append(f"[v{i}]")
    m = len(PART); inp += ["-stream_loop", "-1", "-i", f"{A}/music/{ep.get('music', 'travel_upbeat.mp3')}", "-i", f"{A}/sfx/swoosh.mp3"]
    af.append("".join(labs) + f"amix=inputs={m}:normalize=0:duration=longest,apad,atrim=0:{TOTAL},asplit=2[vo][key]")
    af.append(f"[{m}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{TOTAL},volume=0.26,afade=out:st={TOTAL - 3}:d=3[mu];[mu][key]sidechaincompress=threshold=0.03:ratio=8:attack=15:release=500[md]")
    cards = [s["t"] for s in SHOTS if s.get("kind") == "card"]; mixl = "[vo][md]"; k = 2
    if cards:
        af.append(f"[{m + 1}:a]aresample=48000,aformat=channel_layouts=stereo,asplit={len(cards)}" + "".join(f"[s{j}]" for j in range(len(cards))))
        for j, c in enumerate(cards): d = int(c * 1000); af.append(f"[s{j}]volume=0.5,adelay={d}|{d}[x{j}]"); mixl += f"[x{j}]"; k += 1
    af.append(f"{mixl}amix=inputs={k}:normalize=0:duration=first,alimiter=limit=0.95,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[out]")
    with open(f"{EP}/seg/list.txt", "w") as f: f.writelines(f"file '{EP}/seg/{k:03d}.mp4'\n" for k in range(len(SHOTS)))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", f"{EP}/seg/list.txt", "-c", "copy", f"{EP}/seg/video.mp4"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", *inp, "-filter_complex", ";".join(af), "-map", "[out]", "-c:a", "aac", "-b:a", "192k", "-t", str(TOTAL), f"{EP}/seg/audio.m4a"], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"{EP}/seg/video.mp4", "-i", f"{EP}/seg/audio.m4a", "-c", "copy", "-movflags", "+faststart", "-t", str(TOTAL), f"{EP}/long.mp4"], check=True)

def thumb(cfg, out):
    """1280x720 thumbnail: one bright real photo, at most 5 words, huge outlined text."""
    im = cv2.imread(photo_path(cfg["bg"])); h, w = im.shape[:2]; k = max(1280 / w, 720 / h) * cfg.get("zoom", 1.0); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA)
    y, x = int((im.shape[0] - 720) * cfg.get("fy", .5)), int((im.shape[1] - 1280) * cfg.get("fx", .5)); im = im[y:y + 720, x:x + 1280]
    hsv = cv2.cvtColor(im, cv2.COLOR_BGR2HSV); hsv[..., 1] = cv2.convertScaleAbs(hsv[..., 1], alpha=1.3); im = cv2.convertScaleAbs(cv2.cvtColor(hsv, cv2.COLOR_HSV2BGR), alpha=1.08, beta=4)
    fr = Image.fromarray(im[..., ::-1]).convert("RGBA"); left = cfg.get("side", "l") == "l"; gr = np.zeros((720, 1280, 4), np.uint8); r = np.clip(1 - np.arange(1280) / 900, 0, 1) ** .8 * 190
    gr[..., 3] = (r if left else r[::-1]).astype(np.uint8); fr.alpha_composite(Image.fromarray(gr)); d = ImageDraw.Draw(fr); X = 44
    lines = cfg["title"]; szs = [fit(l, cfg.get("size", 170), cfg.get("maxw", 900), "ExtraBold", 60) for l in lines]; tot = sum(int(z * 1.22) for z in szs); y = (720 - tot) // 2 + (30 if cfg.get("kicker") else -20)
    if cfg.get("kicker"): pl = pill(cfg["kicker"], 50, RED, WHITE, "ExtraBold", 26, 10); fr.alpha_composite(pl, (X, max(26, y - 96)))
    for j, (l, z) in enumerate(zip(lines, szs)):
        x = X if left else 1280 - X - int(width(l, z, "ExtraBold")); b = y + int(z * .98); draw_text(d, x, b + 5, l, z, "ExtraBold", INK, 16, INK); draw_text(d, x, b, l, z, "ExtraBold", WHITE if j == 0 else GOLD, 3, INK); y += int(z * 1.22)
    if cfg.get("highlight"): pl = pill(cfg["highlight"], 54, GOLD, INK, "ExtraBold", 28, 12); fr.alpha_composite(pl, (X if left else 1280 - X - pl.width, min(720 - pl.height - 24, y + 14)))
    fr.convert("RGB").save(out, quality=92)

if __name__ == "__main__":
    cmd = sys.argv[2]
    if cmd == "check":
        print("script/voice match per part:", [p["match"] for p in PART], "| total", stamp(TOTAL))
        for s in SHOTS: print(f"{s['t']:7.2f} {s['end'] - s['t']:6.2f}s {s.get('kind', 'photo'):6s} {s.get('bg') if isinstance(s.get('bg'), str) else '+'.join(s.get('bg') or [str(s.get('scene',{}).get('geo',''))])}")
        print("\n".join(chapters()))
    elif cmd == "preview": preview(sys.argv[3], [float(x) for x in sys.argv[4:]])
    elif cmd == "thumb":
        for j, c in enumerate(ep["thumbs"]): thumb(c, f"{EP}/thumb_{'abcd'[j]}.jpg")
    elif cmd == "all":
        os.makedirs(f"{EP}/seg", exist_ok=True)
        with Pool(os.cpu_count() or 2) as pool:
            for k, n in pool.imap_unordered(seg, range(len(SHOTS))): print("seg", k, n, flush=True)
        mix(); open(f"{EP}/chapters.txt", "w").write("\n".join(chapters()) + "\n"); print("done", f"{EP}/long.mp4", TOTAL)
