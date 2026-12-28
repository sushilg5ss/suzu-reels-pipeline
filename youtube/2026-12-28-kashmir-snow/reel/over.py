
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
    l = ep["small"]; z = fit(l, 60, 900, "ExtraBold"); sm = canvas(W, 110); d = ImageDraw.Draw(sm); draw_text(d, (W - width(l, z, "ExtraBold")) / 2, 76, l, z, "ExtraBold", INK, 9, INK); draw_text(d, (W - width(l, z, "ExtraBold")) / 2, 72, l, z, "ExtraBold", GOLD)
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
    z = fit(s, 70, 940, "ExtraBold"); tw = int(width(s, z, "ExtraBold")) + 70; im = canvas(tw, 122); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, tw - 1, 121), 20, fill=(8, 24, 46, 215)); draw_text(d, 35, 83, s, z, "ExtraBold", WHITE); return Sprite(im, (W - tw) // 2, 1270, 0, dy=0, dur=.01)
def yt_card(s):
    out = []; t = s["t"]; T = {q["k"]: q["at"] for q in s["items"]}; th = Image.open("/home/claude/ksh/ep/thumb-a.jpg").convert("RGBA").resize((960, 540), Image.LANCZOS); m = Image.new("L", th.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 959, 539), 30, fill=255); th.putalpha(m)
    fr = canvas(984, 564); ImageDraw.Draw(fr).rounded_rectangle((0, 0, 983, 563), 38, fill=(255, 255, 255, 255)); fr.alpha_composite(th, (12, 12)); d = ImageDraw.Draw(fr); d.rounded_rectangle((418, 226, 566, 334), 30, fill=(230, 33, 33, 255)); d.polygon([(470, 250), (470, 310), (524, 280)], fill=(255, 255, 255, 255)); dr = pill("9:48", 36, INK, WHITE, "Bold", 16, 5); fr.alpha_composite(dr, (984 - dr.width - 30, 564 - dr.height - 30))
    a = text_sprite("पूरा वीडियो यहाँ देखो", 100, "ExtraBold"); a2 = text_sprite("जाएँ या रुकें, रिफ़ंड, मदद के नंबर", 58, "Bold", GOLD)
    b = canvas(900, 128); d = ImageDraw.Draw(b); d.rounded_rectangle((0, 0, 899, 127), 64, fill=WHITE + (255,)); d.ellipse((44, 34, 88, 78), outline=(90, 90, 90, 255), width=8); d.line((82, 74, 104, 98), fill=(90, 90, 90, 255), width=9); draw_text(d, 136, 86, "Suzu Travels", 66, "ExtraBold", INK); d.rounded_rectangle((740, 28, 856, 100), 22, fill=(230, 33, 33, 255)); d.polygon([(782, 46), (782, 82), (818, 64)], fill=WHITE + (255,))
    l = pill("लिंक डिस्क्रिप्शन में है", 70, RED, WHITE, "ExtraBold", 44, 18)
    return [Sprite(a, (W - a.width) // 2, 270, t, dy=30), Sprite(a2, (W - a2.width) // 2, 420, t + .15, dy=30), Sprite(fr, 48, 540, t + .08, dy=80, dur=.5), Sprite(b, 90, 1122, T["ch"], dy=40), Sprite(l, (W - l.width) // 2, 1430, T["link"], dy=40)]
def load_v(n):
    im = cv2.imread(photo_path(n)); h, w = im.shape[:2]; k = max(1.10 * H / h, 1.10 * W / w); im = cv2.resize(im, (int(w * k), int(h * k)), interpolation=cv2.INTER_LANCZOS4 if k > 1 else cv2.INTER_AREA)
    if k > 1.05: im = cv2.addWeighted(im, 1.35, cv2.GaussianBlur(im, (0, 0), 2.2), -.35, 0)
    return im
_rf = render_frames
def render_frames(k, times=None):
    s = SHOTS[k]; kind = s.get("kind", "photo")
    if kind not in ("photo", "yt"): yield from _rf(k, times); return
    src = load_v(s["bg"]); sh, sw = src.shape[:2]; f0, f1 = round(s["t"] * FPS), round(s["end"] * FPS); L = s["end"] - s["t"]; a, b = s.get("pan", [.42, .58]); z0, z1 = s.get("zoom", [1.0, 1.08]); fy = s.get("fy", .5)
    hd = header_sprites("x") if kind == "photo" else header_sprites("x")[2:]; ov = o_label(s) if kind == "photo" else yt_card(s); cr = credit_v(credit(s["bg"])); fp = pill("पुरानी फ़ाइल फ़ोटो", 28, (56, 68, 92), WHITE, "Bold", 20, 7); hd = hd + ([Sprite(fp, W - fp.width - 40, 128, 0, dy=0, dur=.01)] if kind == "photo" else []); caps = [(p, q, x) for p, q, x in CH if q > s["t"] and p < s["end"]]; cs = {}
    if kind == "yt": src = cv2.convertScaleAbs(cv2.GaussianBlur(src, (0, 0), 16), alpha=.45)
    for f in (range(f0, f1) if times is None else [round(x * FPS) for x in times]):
        t = f / FPS; NOW[0] = t; u = min(1, max(0, (t - s["t"]) / max(.1, L))); z = z0 + (z1 - z0) * u; cw, ch = W * 1.0 / z, H * 1.0 / z; cx = min(max((a + (b - a) * u) * sw, cw / 2), sw - cw / 2); cy = min(max(fy * sh, ch / 2), sh - ch / 2)
        fr = cv2.warpAffine(src, np.float32([[cw / W, 0, cx - cw / 2], [0, ch / H, cy - ch / 2]]), (W, H), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE)
        if kind == "photo": fr = cv2.multiply(fr, VIG, scale=1 / 255)
        cr.draw(fr, 1)
        for sp in hd: sp.draw(fr, 1)
        for sp in ov: sp.draw(fr, t)
        for p, q, x in caps:
            if p <= t < q:
                if x not in cs: cs[x] = cap_sprite(x)
                cs[x].draw(fr, 1); break
        yield trans(fr, t - s["t"]) if k else fr
def cover(out):
    c = ep["cover"]; src = load_v(c["bg"]); sh, sw = src.shape[:2]; z = c.get("zoom", 1.0); cw, ch = W / z, H / z; cx = min(max(c.get("fx", .5) * sw, cw / 2), sw - cw / 2); cy = min(max(c.get("fy", .5) * sh, ch / 2), sh - ch / 2)
    fr = cv2.warpAffine(src, np.float32([[cw / W, 0, cx - cw / 2], [0, ch / H, cy - ch / 2]]), (W, H), flags=cv2.INTER_CUBIC | cv2.WARP_INVERSE_MAP); hv = cv2.cvtColor(fr, cv2.COLOR_BGR2HSV); hv[..., 1] = cv2.convertScaleAbs(hv[..., 1], alpha=1.22); fr = cv2.convertScaleAbs(cv2.cvtColor(hv, cv2.COLOR_HSV2BGR), alpha=1.06, beta=3)
    yv = np.arange(H, dtype=np.float32)[:, None]; g = 1 - .60 * np.exp(-((yv - c.get("ty", 1230) - 60) / 330) ** 2); fr = np.clip(fr * g[..., None], 0, 255).astype(np.uint8); im = Image.fromarray(fr[..., ::-1]).convert("RGBA"); d = ImageDraw.Draw(im); y = c.get("ty", 1230) - 110
    p = pill(c["kicker"], 62, RED, WHITE, "ExtraBold", 32, 14); im.alpha_composite(p, ((W - p.width) // 2, y - p.height - 10))
    for j, l in enumerate(c["title"]):
        sz = fit(l, 190, 960, "ExtraBold", 60); y += int(sz * 1.06); x = (W - width(l, sz, "ExtraBold")) / 2; draw_text(d, x, y + 6, l, sz, "ExtraBold", INK, 20, INK); draw_text(d, x, y, l, sz, "ExtraBold", GOLD if j else WHITE, 3, INK); y += int(sz * .30)
    d.text((W // 2, 330), "SUZU TRAVELS", font=font("brand", 54), fill=(255, 255, 255, 255), anchor="ms", stroke_width=3, stroke_fill=INK); im.convert("RGB").save(out, quality=92)

import random as _r
def arrow(fr, t, t0):
    if t < t0: return
    y = 1590 + int(16 * math.sin((t - t0) * 7)); cv2.polylines(fr, [np.int32([(W // 2 - 60, y), (W // 2, y + 54), (W // 2 + 60, y)])], False, (46, 184, 255), 20, cv2.LINE_AA)
def soft_bg(n, a=.42):
    im = load_v(n); y, x = (im.shape[0] - H) // 2, (im.shape[1] - W) // 2; im = im[y:y + H, x:x + W]; q = cv2.GaussianBlur(cv2.resize(im, (W // 8, H // 8)), (0, 0), 4); im = cv2.resize(q, (W, H)); nv = np.full_like(im, (46, 24, 8)); return cv2.addWeighted(im, a, nv, .55, 0)
def c_cost(s, k):
    """three cities, the totals stay hidden: digits keep rolling behind a lock"""
    bg = soft_bg(s["bg"]); I = {q["k"]: q["at"] for q in s["items"]}; rows = [("दिल्ली से", "del"), ("पुणे से", "pun"), ("बेंगलुरु से", "blr")]; tt = text_sprite("घर से घर तक, एक आदमी का ख़र्च", fit("घर से घर तक, एक आदमी का ख़र्च", 72, 960, "ExtraBold"), "ExtraBold", GOLD); T = Sprite(tt, (W - tt.width) // 2, 470, s["t"], dy=20)
    cards = []
    for j, (n, key) in enumerate(rows):
        im = panel(940, 170, alpha=240, r=26); d = ImageDraw.Draw(im); draw_text(d, 52, 108, n, 70, "ExtraBold", WHITE); d.rounded_rectangle((470, 26, 906, 144), 20, fill=(4, 24, 20, 255)); cards.append(Sprite(im, 70, 610 + j * 200, I[key] - .1, dx=-90, dy=0, dur=.35))
    dg = [Sprite(text_sprite(f"₹ {a}?,???", 74, "ExtraBold", GOLD, shadow=False), 0, 0, 0, dy=0, dur=.01) for a in "123456789"]
    def draw(t):
        fr = bg.copy(); T.draw(fr, t)
        for j, c in enumerate(cards):
            c.draw(fr, t)
            if t > c.t0 + .3: sp = dg[int(t * 14 + j * 4) % 9]; put(fr, sp, 70 + 688 - sp.pre.shape[1] / 2, 610 + j * 200 + 22)
        return fr
    return draw
def c_five(s, k):
    bg = soft_bg(s["bg"]); a = text_sprite("5 ग़लतियाँ", 170, "ExtraBold", WHITE); b = text_sprite("जो पूरी ट्रिप बिगाड़ देती हैं", 66, "Bold", GOLD); A_ = [Sprite(a, (W - a.width) // 2, 500, s["t"], dy=30), Sprite(b, (W - b.width) // 2, 745, s["t"] + .25, dy=20)]
    for j in range(5):
        im = canvas(170, 230); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 169, 229), 26, fill=RED + (250,)); z = 130; n = str(j + 1); draw_text(d, (170 - width(n, z, "ExtraBold")) / 2, 140, n, z, "ExtraBold", WHITE); z = 60; draw_text(d, (170 - width("?", z, "ExtraBold")) / 2, 210, "?", z, "ExtraBold", GOLD); A_.append(Sprite(im, 71 + j * 192, 920, s["t"] + .5 + j * .22, dy=-90, dur=.3))
    def draw(t):
        fr = bg.copy()
        for q in A_: q.draw(fr, t)
        return fr
    return draw
def c_plans(s, k):
    src = load_v(s["bg"]); y, x = (src.shape[0] - H) // 2, (src.shape[1] - W) // 2; bg = cv2.addWeighted(src[y:y + H, x:x + W], .5, np.full((H, W, 3), (46, 24, 8), np.uint8), .45, 0); t1 = s["items"][0]["at"]; A_ = []; a = text_sprite("10 दिन की छुट्टी नहीं?", 96, "ExtraBold", WHITE); A_.append(Sprite(a, (W - a.width) // 2, 500, s["t"], dy=30))
    for j, (n, q) in enumerate([("4 दिन", "शिमला"), ("5 दिन", "धर्मशाला"), ("6 दिन", "शिमला, मनाली"), ("9 दिन", "पूरा चक्कर")]):
        im = panel(460, 230, alpha=240, r=28); d = ImageDraw.Draw(im); draw_text(d, 46, 112, n, 92, "ExtraBold", GOLD); draw_text(d, 46, 184, q, fit(q, 50, 380), "Bold", WHITE); A_.append(Sprite(im, 70 + (j % 2) * 480, 690 + (j // 2) * 255, t1 - .1 + j * .3, dy=60, dur=.35))
    def draw(t):
        fr = bg.copy()
        for q in A_: q.draw(fr, t)
        return fr
    return draw
CUSTOM.update(cost=c_cost, five=c_five, plans=c_plans)
_r2 = render_frames
def render_frames(k, times=None):
    s = SHOTS[k]; L_ = [q["at"] for q in s.get("items", []) if q.get("k") == "link"]
    f0 = round(s["t"] * FPS)
    for i, fr in enumerate(_r2(k, times)):
        if s.get("kind") == "yt": t = (f0 + i) / FPS if times is None else times[i]; arrow(fr, t, L_[0] + .3)
        yield fr
