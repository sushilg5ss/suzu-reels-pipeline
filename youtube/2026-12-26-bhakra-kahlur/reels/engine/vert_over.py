
# ---- 9:16 look: big hook title, day / fact chips, large captions ----
def credit_v(x): 
    im = text_sprite(x.replace(" / Wikimedia Commons", ", Commons"), 19, "SemiBold", (225, 225, 225)); return Sprite(im, (W - im.width) // 2, 196, 0, dy=0, dur=.01)
HOOK_T = 4.2
NOW = [0.0]
class Hook(Sprite):
    def draw(s, fr, t, k_out=1.0):
        k = 1 - min(1, max(0, (NOW[0] - HOOK_T) / .25))
        if k > 0: Sprite.draw(s, fr, 9, k)
class Small(Sprite):
    def draw(s, fr, t, k_out=1.0): Sprite.draw(s, fr, NOW[0])
def hook_im():
    """persistent two-line title"""
    ls = ep["hook"]; im = canvas(W, 330); d = ImageDraw.Draw(im); y = 0
    for j, l in enumerate(ls):
        z = fit(l, 104 if j else 92, 960, "ExtraBold"); y += int(z * 1.12); draw_text(d, (W - width(l, z, "ExtraBold")) / 2, y + 4, l, z, "ExtraBold", INK, 13, INK); draw_text(d, (W - width(l, z, "ExtraBold")) / 2, y, l, z, "ExtraBold", GOLD if j else WHITE, 2, INK); y += int(z * .34)
    return im
def header_sprites(kind):
    br = canvas(420, 60); ImageDraw.Draw(br).text((210, 42), "SUZU TRAVELS", font=font("brand", 40), fill=(255, 255, 255, 235), anchor="ms")
    l = ep["hook"][1]; z = fit(l, 60, 900, "ExtraBold"); sm = canvas(W, 110); d = ImageDraw.Draw(sm); draw_text(d, (W - width(l, z, "ExtraBold")) / 2, 76, l, z, "ExtraBold", INK, 9, INK); draw_text(d, (W - width(l, z, "ExtraBold")) / 2, 72, l, z, "ExtraBold", GOLD)
    return [Hook(hook_im(), 0, 250, 0, dy=0, dur=.01), Small(sm, 0, 236, HOOK_T, dy=0, dur=.25), Sprite(br, (W - 420) // 2, 130, 0, dy=0, dur=.01)]
def o_label(s):
    lb = s.get("label")
    if not lb: return []
    t0 = lb.get("at", s["t"] + .12); n = lb.get("n"); ts = fit(lb["title"], 78, 860, "ExtraBold"); ss = 46; w = max(width(lb["title"], ts, "ExtraBold"), width(lb.get("sub", ""), ss, "SemiBold")) + 90; h = 212 if lb.get("sub") else 136
    im = panel(w, h, alpha=232, r=22); d = ImageDraw.Draw(im); draw_text(d, 48, 96, lb["title"], ts, "ExtraBold", WHITE)
    if lb.get("sub"): draw_text(d, 48, 172, lb["sub"], ss, "SemiBold", GOLD)
    x = (W - w) // 2; y = lb.get("y", 1130 - h + 60); out = [Sprite(im, x, y, t0, dx=-60, dy=0, dur=.32)]
    if n: p = pill(n, 58, RED, WHITE, "ExtraBold", 30, 10); out.append(Sprite(p, x, y - p.height - 12, t0, dx=-60, dy=0, dur=.32))
    return out
def o_chip(s): return o_label({"t": s["t"], "label": {"title": s["text"], "sub": s.get("sub", "")}})
def o_quote2(s):
    a = text_sprite(s["lines"][0], fit(s["lines"][0], 120, 960, "ExtraBold"), "ExtraBold", GOLD); out = [Sprite(a, (W - a.width) // 2, 900, s["t"], dy=26, dur=.8)]
    b = text_sprite(s["lines"][1], fit(s["lines"][1], 56, 980), "Bold", WHITE); return out + [Sprite(b, (W - b.width) // 2, 1080, s["t"] + .4, dy=20, dur=.7)]
OV.update(chip=o_chip, quote2=o_quote2)
def chunks_v():
    out = []; p = PART[0]; cur = []; ws = p["words"]
    for k, w in enumerate(ws):
        cur.append(k); s = " ".join(ws[q] for q in cur); nxt = s + " " + ws[k + 1] if k + 1 < len(ws) else ""
        if w[-1] in "।?!" or (w[-1] == "," and len(s) > 12) or (nxt and not (ws[k + 1][-1] in "।?!," and width(nxt, 62, "ExtraBold") < 900) and (len(cur) >= 5 or width(nxt, 70, "ExtraBold") > 900 or (k + 2 < len(ws) and len(cur) >= 3 and ws[k + 2][-1] in "।?!"))):
            out.append((p["voice"] + p["st"][cur[0]], p["voice"] + p["en"][cur[-1]], s)); cur = []
    if cur: out.append((p["voice"] + p["st"][cur[0]], p["voice"] + p["en"][cur[-1]], " ".join(ws[q] for q in cur)))
    return [(a, min(b + .25, out[k + 1][0] - .01) if k + 1 < len(out) else b + .3, re.sub(r"[।,]+$", "", x)) for k, (a, b, x) in enumerate(out)]
CH = chunks_v()
def cap_sprite(s):
    z = fit(s, 70, 940, "ExtraBold"); tw = int(width(s, z, "ExtraBold")) + 70; im = canvas(tw, 122); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, tw - 1, 121), 20, fill=(0, 0, 0, 175)); draw_text(d, 35, 83, s, z, "ExtraBold", WHITE); return Sprite(im, (W - tw) // 2, 1270, 0, dy=0, dur=.01)
def yt_card(s):
    out = []; t = s["t"]; th = Image.open("/home/claude/bhakra/th/B.jpg").convert("RGBA").resize((920, 518), Image.LANCZOS); m = Image.new("L", th.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 919, 517), 30, fill=255); th.putalpha(m)
    fr = canvas(944, 542); ImageDraw.Draw(fr).rounded_rectangle((0, 0, 943, 541), 38, fill=(255, 255, 255, 255)); fr.alpha_composite(th, (12, 12)); d = ImageDraw.Draw(fr); d.rounded_rectangle((392, 210, 552, 324), 30, fill=(230, 33, 33, 255)); d.polygon([(446, 236), (446, 298), (506, 267)], fill=(255, 255, 255, 255)); dr = pill("12:35", 34, INK, WHITE, "Bold", 14, 5); fr.alpha_composite(dr, (944 - dr.width - 30, 542 - dr.height - 30))
    a = text_sprite("पूरी फिल्म देखिए", 96, "ExtraBold"); b = pill("YouTube: Suzu Travels", 62, RED, WHITE, "ExtraBold", 40, 18); c = text_sprite("कॉल: +91 70874 88961", 56, "ExtraBold", GOLD)
    return [Sprite(a, (W - a.width) // 2, 330, t, dy=30), Sprite(fr, 68, 530, t + .08, dy=80, dur=.5), Sprite(b, (W - b.width) // 2, 1110, t + .3, dy=30), Sprite(c, (W - c.width) // 2, 1450, t + .5, dy=30)]
def load_v(n):
    im = cv2.imread(f"{EP}/artv/{n}.jpg"); h, w = im.shape[:2]; k = max(H / h, W / w) * 1.02; return cv2.resize(im, (int(w * k), int(h * k)), interpolation=cv2.INTER_LANCZOS4 if k > 1 else cv2.INTER_AREA)
import calendar as _cal
MN = {2: "फ़रवरी 2027", 3: "मार्च 2027", 4: "अप्रैल 2027"}
def cal_v(s):
    """s["cal"] = {"months":[3], "y":430}; s["items"] = [{"cue","m","a","b","col"}] light the days a..b"""
    c = s["cal"]; out = []; n = len(c["months"]); cw = 126; rh = 96 if n == 1 else 57; PW = 940; x0 = (W - PW) // 2; y0 = c.get("y", 400); fs = 58 if n == 1 else 44; top = {}
    for m in c["months"]:
        off = (_cal.monthrange(2027, m)[0] + 1) % 7; nd = _cal.monthrange(2027, m)[1]; rows = (off + nd + 6) // 7; hd = 104 if n == 1 else 78; wk = 66 if n == 1 else 48; ph = hd + wk + rows * rh + 18; im = canvas(PW, ph); d = ImageDraw.Draw(im)
        d.rounded_rectangle((0, 0, PW - 1, ph - 1), 30, fill=NAVY + (240,)); d.rounded_rectangle((0, 0, PW - 1, hd), 30, fill=(28, 58, 104, 255)); d.rectangle((0, hd - 32, PW - 1, hd), fill=(28, 58, 104, 255)); z = 64 if n == 1 else 50
        draw_text(d, (PW - width(MN[m], z, "ExtraBold")) / 2, hd * .5 + z * .36, MN[m], z, "ExtraBold", WHITE)
        for i, w in enumerate(("र", "सो", "मं", "बु", "गु", "शु", "श")): draw_text(d, 92 + i * cw - width(w, 36, "Bold") / 2, hd + wk * .74, w, 36, "Bold", (255, 150, 130) if i == 0 else ICE)
        for q in range(1, nd + 1): cx, cy = 92 + (off + q - 1) % 7 * cw, hd + wk + (off + q - 1) // 7 * rh + rh / 2; draw_text(d, cx - width(str(q), fs * .72, "Bold") / 2 if False else cx - width(str(q), int(fs * .72), "Bold") / 2, cy + fs * .26, str(q), int(fs * .72), "Bold", (214, 222, 236))
        out.append(Sprite(im, x0, y0, s["t"] + .05, dy=60, dur=.4)); top[m] = (y0, off, hd, wk); y0 += ph + 26
    for it in s.get("items", []):
        ty, off, hd, wk = top[it["m"]]; col = {"red": RED, "green": GREEN}[it["col"]]; R_ = int(rh * .47)
        for j, q in enumerate(range(it["a"], it["b"] + 1)):
            cx, cy = x0 + 92 + (off + q - 1) % 7 * cw, ty + hd + wk + (off + q - 1) // 7 * rh + rh / 2; im = canvas(2 * R_ + 4, 2 * R_ + 4); d = ImageDraw.Draw(im); d.ellipse((1, 1, 2 * R_ + 2, 2 * R_ + 2), fill=col + (255,)); draw_text(d, R_ + 2 - width(str(q), fs, "ExtraBold") / 2 if width(str(q), fs, "ExtraBold") < 2 * R_ - 8 else R_ + 2 - width(str(q), int(fs * .86), "ExtraBold") / 2, R_ + 2 + fs * .36, str(q), fs if width(str(q), fs, "ExtraBold") < 2 * R_ - 8 else int(fs * .86), "ExtraBold", WHITE)
            out.append(Sprite(im, cx - R_ - 2, cy - R_ - 2, it["at"] + j * .14, dy=-40, dur=.3))
    return out
COVER_T = .36; _CV = {}
_rf = render_frames
def render_frames(k, times=None):
    s = SHOTS[k]; kind = s.get("kind", "photo")
    if kind in CUSTOM: yield from custom_v(k, times); return
    if kind not in ("photo", "yt"): yield from _rf(k, times); return
    base = art_base(s, k); f0, f1 = round(s["t"] * FPS), round(s["end"] * FPS); hd = header_sprites("x") if kind == "photo" else header_sprites("x")[2:]
    ov = ((cal_v(s) if s.get("cal") else []) + o_label(s) + [q for o in s.get("over", []) for q in OV[o["kind"]]({**o, "t": s["t"] + o.get("dt", 0)})]) if kind == "photo" else yt_card(s); cr = credit_v(credit(s["bg"])); caps = [(p, q, x) for p, q, x in CH if q > s["t"] and p < s["end"]]; cs = {}
    for f in (range(f0, f1) if times is None else [round(x * FPS) for x in times]):
        t = f / FPS; NOW[0] = t; fr = base(t)
        if kind == "yt": b = cv2.GaussianBlur(cv2.resize(fr, (270, 480), interpolation=cv2.INTER_AREA), (0, 0), 6); fr = cv2.convertScaleAbs(cv2.resize(b, (W, H)), alpha=.5)
        if s.get("dim"): fr = cv2.convertScaleAbs(fr, alpha=s["dim"])
        cr.draw(fr, 1)
        for sp in hd: sp.draw(fr, 1)
        for sp in ov: sp.draw(fr, t)
        for p, q, x in caps:
            if p <= t < q:
                if x not in cs: cs[x] = cap_sprite(x)
                cs[x].draw(fr, 1); break
        if k == 0 and t < COVER_T:
            if "c" not in _CV: cover(f"{EP}/cover.jpg"); _CV["c"] = cv2.imread(f"{EP}/cover.jpg")
            yield _CV["c"]; continue
        yield trans(fr, t - s["t"]) if k else fr
def cover(out):
    c = ep["cover"]; src = load_v(c["bg"]); sh, sw = src.shape[:2]; z = c.get("zoom", 1.0); cw, ch = W / z, H / z; cx = min(max(c.get("fx", .5) * sw, cw / 2), sw - cw / 2); cy = min(max(c.get("fy", .5) * sh, ch / 2), sh - ch / 2)
    fr = cv2.warpAffine(src, np.float32([[cw / W, 0, cx - cw / 2], [0, ch / H, cy - ch / 2]]), (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP); hv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV); hv[..., 1] = cv2.convertScaleAbs(hv[..., 1], alpha=1.22); fr = cv2.convertScaleAbs(cv2.cvtColor(hv, cv2.COLOR_HSV2BGR), alpha=1.06, beta=3)
    yv = np.arange(H, dtype=np.float32)[:, None]; g = 1 - .60 * np.exp(-((yv - c.get("ty", 1230) - 60) / 330) ** 2); fr = np.clip(fr * g[..., None], 0, 255).astype(np.uint8); im = Image.fromarray(fr[..., ::-1]).convert("RGBA"); d = ImageDraw.Draw(im); y = c.get("ty", 1230) - 110
    if c.get("note"): draw_text(d, (W - width(c["note"], 28, "SemiBold")) / 2, 1762, c["note"], 28, "SemiBold", (235, 235, 235))
    p = pill(c["kicker"], 62, RED, WHITE, "ExtraBold", 32, 14); im.alpha_composite(p, ((W - p.width) // 2, y - p.height - 10))
    for j, l in enumerate(c["title"]):
        sz = fit(l, 190, 960, "ExtraBold", 60); y += int(sz * 1.06); x = (W - width(l, sz, "ExtraBold")) / 2; draw_text(d, x, y + 6, l, sz, "ExtraBold", INK, 20, INK); draw_text(d, x, y, l, sz, "ExtraBold", GOLD if j else WHITE, 3, INK); y += int(sz * .30)
    d.text((W // 2, 330), "SUZU TRAVELS", font=font("brand", 54), fill=(255, 255, 255, 255), anchor="ms", stroke_width=3, stroke_fill=INK); im.convert("RGB").save(out, quality=92)

def custom_v(k, times=None):
    s = SHOTS[k]; draw = CUSTOM[s["kind"]](s, k); f0, f1 = round(s["t"] * FPS), round(s["end"] * FPS); hd = header_sprites("x"); ov = o_label(s); cr = credit_v(credit(s["bg"]) if s["kind"] == "rise" else "प्रतीकात्मक एनिमेशन"); caps = [(p, q, x) for p, q, x in CH if q > s["t"] and p < s["end"]]; cs = {}
    for f in (range(f0, f1) if times is None else [round(x * FPS) for x in times]):
        t = f / FPS; NOW[0] = t; fr = draw(t)
        if s.get("dim"): fr = cv2.convertScaleAbs(fr, alpha=s["dim"])
        cr.draw(fr, 1)
        for sp in hd: sp.draw(fr, 1)
        for sp in ov: sp.draw(fr, t)
        for p, q, x in caps:
            if p <= t < q:
                if x not in cs: cs[x] = cap_sprite(x)
                cs[x].draw(fr, 1); break
        if k == 0 and t < COVER_T:
            if "c" not in _CV: cover(f"{EP}/cover.jpg"); _CV["c"] = cv2.imread(f"{EP}/cover.jpg")
            yield _CV["c"]; continue
        yield trans(fr, t - s["t"]) if k else fr
