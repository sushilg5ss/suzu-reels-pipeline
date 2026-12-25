# ---- depth-parallax "camera inside the picture" shots with weather, fire and light (runs inside film.py) ----
AW, AH = 960, 540
_AX, _AY = np.meshgrid((np.arange(AW, dtype=np.float32) + .5) * 2 - .5, (np.arange(AH, dtype=np.float32) + .5) * 2 - .5)
_ART = {}
def art_load(n):
    if n not in _ART:
        if len(_ART) > 1: _ART.clear()
        im = cv2.imread(f"{EP}/art/{n}.jpg"); d = cv2.imread(f"{EP}/art/{n}.d.png", 0).astype(np.float32) / 255
        _ART[n] = (im, d)
    return _ART[n]
def _noise(w, h, cells, seed):
    r = np.random.default_rng(seed); a = r.random((cells[1], cells[0])).astype(np.float32); o = cv2.resize(a, (w, h), interpolation=cv2.INTER_CUBIC); return np.clip(o, 0, 1)
_FOG = None
def fog_tex():
    global _FOG
    if _FOG is None:
        a = sum(_noise(1184, 270, c, 7 + i) * k for i, (c, k) in enumerate((((6, 3), .5), ((14, 6), .3), ((34, 15), .2)))); a = cv2.resize(a, (1184, 270)); r = np.linspace(0, 1, 160, dtype=np.float32)[None]; b = a[:, :1024].copy(); b[:, :160] = a[:, 1024:] * (1 - r) + a[:, :160] * r; _FOG = np.clip(cv2.normalize(b, None, 0, 1, cv2.NORM_MINMAX), 0, 1) ** 1.5
    return _FOG
def smooth_n(t, sp, seed): return .5 + .5 * (math.sin(t * sp + seed) * .5 + math.sin(t * sp * 2.37 + seed * 1.7) * .3 + math.sin(t * sp * 5.1 + seed * 2.9) * .2)
class Parts:
    """deterministic particles: position is a function of time, so every frame can be drawn on its own"""
    def __init__(s, kind, n, seed):
        r = np.random.default_rng(seed); s.kind, s.n = kind, n; s.x, s.y, s.z, s.p, s.q = r.random(n), r.random(n), r.random(n) ** 1.6, r.random(n) * 6.28, r.random(n)
    def draw(s, fr, t, cx=0., k=1.0):
        L = np.zeros((AH, AW, 3), np.uint8); kind = s.kind; near = []
        if kind == "rain":
            v = 1.9 + 1.5 * s.z; y = (s.y + t * v) % 1.15 - .1; x = (s.x - .16 * t * v - cx * (.3 + s.z)) % 1.1 - .05
            for i in range(s.n): X, Y, l = x[i] * AW, y[i] * AH, 14 + 40 * s.z[i]; c = int(70 + 90 * s.z[i]); cv2.line(L, (int(X * 8), int(Y * 8)), (int((X - l * .15) * 8), int((Y + l) * 8)), (c, int(c * .93), int(c * .86)), 1 if s.z[i] < .75 else 2, cv2.LINE_AA, 3)
        elif kind in ("snow", "storm"):
            w = 3.6 if kind == "storm" else .55; v = .05 + .12 * s.z; y = (s.y + t * v * (2.2 if kind == "storm" else 1)) % 1.1 - .05; x = (s.x + .02 * np.sin(t * .9 + s.p) - t * w * (.05 + .10 * s.z) - cx * (.3 + 1.2 * s.z)) % 1.1 - .05
            for i in range(s.n):
                rr = 1 + 3.2 * s.z[i]; c = int(235 - 110 * s.z[i]); p = (int(x[i] * AW * 8), int(y[i] * AH * 8))
                if s.z[i] > .72: near.append((p, rr * 2.4))
                else: cv2.circle(L, p, int(rr * 8 * .6), (c, c, int(c * .96)), -1, cv2.LINE_AA, 3)
            if near:
                N = np.zeros((AH // 2, AW // 2, 3), np.uint8)
                for p, rr in near: cv2.circle(N, (p[0] // 2, p[1] // 2), int(rr * 2.3), (62, 61, 58), -1, cv2.LINE_AA, 3)
                L = cv2.add(L, cv2.resize(cv2.GaussianBlur(N, (0, 0), 2.6), (AW, AH)))
        elif kind in ("embers", "ash"):
            v = .06 + .16 * s.q; life = (s.y + t * v) % 1.0; y = 1.06 - 1.15 * life; x = (s.x + .05 * np.sin(t * (.7 + s.q) + s.p) + .06 * life * np.sin(s.p * 3) + (.16 * life if kind == "ash" else 0) - cx * (.3 + s.z)) % 1.1 - .05
            for i in range(s.n):
                f = (.55 + .45 * math.sin(t * (7 + 6 * s.q[i]) + s.p[i])) * min(1, 6 * life[i]) * min(1, 3 * (1 - life[i])); rr = .7 + 2.3 * s.z[i]
                if kind == "ash" and i % 3: c = int(120 * f); col = (c, c, c)
                else: col = (int(40 * f), int(140 * f), int(255 * f))
                p = (int(x[i] * AW * 8), int(y[i] * AH * 8)); vx = int((8 + 30 * s.z[i]) * math.sin(s.p[i] + t)); cv2.line(L, p, (p[0] + vx, p[1] - int(16 + 46 * s.z[i])), col, max(1, int(rr)), cv2.LINE_AA, 3)
            G = cv2.GaussianBlur(cv2.resize(L, (AW // 4, AH // 4), interpolation=cv2.INTER_AREA), (0, 0), 3); L = cv2.add(L, cv2.convertScaleAbs(cv2.resize(G, (AW, AH)), alpha=2.2))
        elif kind in ("dust", "sparks", "petals"):
            col = {"dust": (150, 190, 225), "sparks": (255, 215, 160), "petals": (110, 120, 235)}[kind]; y = (s.y - t * (.008 + .02 * s.q) + .02 * np.sin(t * .5 + s.p)) % 1.1 - .05; x = (s.x + .02 * np.sin(t * .4 + s.p) + t * .006 - cx * (.3 + s.z)) % 1.1 - .05
            if kind == "petals": y = (s.y + t * (.04 + .05 * s.q)) % 1.1 - .05; x = (s.x + .05 * np.sin(t * .8 + s.p) - cx * (.3 + s.z)) % 1.1 - .05
            for i in range(s.n): f = .35 + .65 * (.5 + .5 * math.sin(t * (1 + 2 * s.q[i]) + s.p[i])); f *= .8 if kind != "dust" else .5; cv2.circle(L, (int(x[i] * AW * 8), int(y[i] * AH * 8)), int((.7 + 1.9 * s.z[i]) * 8), tuple(int(c * f) for c in col), -1, cv2.LINE_AA, 3)
            L = cv2.GaussianBlur(L, (0, 0), .9)
        if k < .99: L = cv2.convertScaleAbs(L, alpha=k)
        return cv2.add(fr, cv2.resize(L, (W, H), interpolation=cv2.INTER_LINEAR))
PRESET = {"in": ([.5, .5, 1.05], [.5, .5, 1.24]), "out": ([.5, .5, 1.26], [.5, .5, 1.06]), "l": ([.55, .5, 1.13], [.45, .5, 1.13]), "r": ([.45, .5, 1.13], [.55, .5, 1.13]), "up": ([.5, .58, 1.14], [.5, .42, 1.14]), "down": ([.5, .42, 1.14], [.5, .58, 1.14])}
NP = {"rain": 420, "snow": 300, "storm": 460, "embers": 150, "ash": 330, "dust": 70, "sparks": 90, "petals": 46}
def art_base(s, k):
    """returns draw(t) for shot s (picture s['bg'])"""
    n = s["bg"]; im, d = art_load(n); ih, iw = im.shape[:2]; k0 = max(W / iw, H / ih); L = s["end"] - s["t"]; cam = s.get("cam", ("in", "r", "out", "l")[k % 4])
    if isinstance(cam, str): a, b = PRESET[cam]; keys = [[0, *a], [1, *b]]
    else: keys = cam
    par = s.get("par", 1.0); T0 = s.get("orb", 62) * par; KZ = .13 * par; fx = {(f if isinstance(f, str) else f[0]): (1.0 if isinstance(f, str) else f[1]) for f in s.get("fx", [])}
    P_ = {f: Parts(f, int(NP[f] * v), 31 + k) for f, v in fx.items() if f in NP}; dh, dw = d.shape; sg = 1 if k % 2 else -1; rng = np.random.default_rng(k + 5); jt = rng.normal(size=(400, 2)); fl = s.get("flash", []); FT = fog_tex() if ("fog" in fx or s.get("fogk")) else None
    dmed = float(np.median(d))
    def draw(t):
        u = min(1, max(0, (t - s["t"]) / L)); e = u + .5 * (u * u * (3 - 2 * u) - u); c = catmull([[q[0], *q[1:4]] for q in keys], e); z = k0 * c[2]; vw, vh = W / z, H / z; cx = float(min(max(c[0] * iw, vw / 2), iw - vw / 2)); cy = float(min(max(c[1] * ih, vh / 2), ih - vh / 2)); z = float(z)
        jx = jy = 0
        if "shake" in fx: q = (t * 14) % 399; i = int(q); w = q - i; j = (jt[i] * (1 - w) + jt[i + 1] * w) * 7 * fx["shake"]; jx, jy = float(j[0]), float(j[1])
        tx = sg * T0 * (e - .5); ty = -.35 * T0 * (e - .5); pz = KZ * (e - .35)
        ox, oy = (_AX - W / 2 - jx), (_AY - H / 2 - jy); sx, sy = ox / z + cx, oy / z + cy
        for _ in range(3):
            D = cv2.remap(d, sx * (dw / iw), sy * (dh / ih), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE) - dmed; m = 1 / (z * (1 + pz * D)); sx = (ox - tx * D) * m + cx; sy = (oy - ty * D) * m + cy
        mx, my = cv2.resize(sx, (W, H), interpolation=cv2.INTER_LINEAR), cv2.resize(sy, (W, H), interpolation=cv2.INTER_LINEAR); fr = cv2.remap(im, mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)
        fk = s.get("fogk"); fa = catmull(fk, u)[0] if fk else fx.get("fog", 0)
        if fa > 0:
            sh = int(t * 26 + 200 * cx / iw) % 1024; a = np.roll(FT, -sh, 1)[:, :480]; b = np.roll(FT, int(t * 14) % 1024, 1)[::-1, 300:780]; D2 = cv2.resize(D + dmed, (480, 270)); al = np.clip((a * .6 + b * .5) * (1.05 - D2) * .62 * fa + max(0, fa - 1) * .5, 0, .93); col = np.array(s.get("fogc", (205, 196, 186)), np.float32); A8 = cv2.resize((al * 255).astype(np.uint8), (W, H)); A3 = cv2.merge([A8] * 3); F = np.empty_like(fr); F[:] = col.astype(np.uint8); fr = cv2.add(cv2.multiply(fr, 255 - A3, scale=1 / 255), cv2.multiply(F, A3, scale=1 / 255))
        for g, (a, b), sp in (("fire", (2, 0), 3.1), ("holy", (0, 2), 1.1)):
            if g in fx:
                q = cv2.resize(fr, (480, 270), interpolation=cv2.INTER_AREA); m = cv2.subtract(cv2.subtract(q[..., a], q[..., b]), 60); m = cv2.threshold(cv2.subtract(q[..., a], 120), 0, 255, cv2.THRESH_TOZERO)[1] if g == "holy" else m; m = cv2.convertScaleAbs(m, alpha=2.2); G = cv2.GaussianBlur(cv2.multiply(q, cv2.merge([m] * 3), scale=1 / 255), (0, 0), 15); f = (.25 + .75 * smooth_n(t, sp, k)) * fx[g]; fr = cv2.add(fr, cv2.convertScaleAbs(cv2.resize(G, (W, H)), alpha=(.36 if g == "holy" else .8) * f))
        ccx = (cx - iw / 2) / iw + tx / W
        for f, p in P_.items(): fr = p.draw(fr, t, ccx)
        for ft in fl:
            q = t - (s["t"] + ft)
            if 0 <= q < .7: v = math.exp(-q * 7) + (.7 * math.exp(-(q - .16) * 9) if q > .16 else 0); fr = cv2.convertScaleAbs(fr, alpha=1 + .85 * v, beta=26 * v)
        return cv2.LUT(cv2.multiply(fr, VIG, scale=1 / 255), GRADE)
    return draw

def o_hero2(s):
    a = text_sprite(s["text"], fit(s["text"], 210, 1700, "ExtraBold"), "ExtraBold", WHITE); b = text_sprite(s["sub"], 74, "ExtraBold", GOLD); t = s["t"]
    return [Sprite(a, (W - a.width) // 2, 560, t, dy=40, dur=1.0), Sprite(b, (W - b.width) // 2, 850 - 20, t + 1.1, dy=20, dur=.8)]
def o_quote3(s): a = text_sprite(s["text"], 150, "ExtraBold", GOLD); return [Sprite(a, (W - a.width) // 2, 690, s["t"], dy=26, dur=1.2)]
OV.update(hero2=o_hero2, quote3=o_quote3)
def _dimbg(s, k, a=.34):
    b = art_base({**s, "cam": [[0, .5, .5, 1.05], [1, .5, .5, 1.05]], "fx": [], "orb": 0, "fogk": None}, k)(s["t"]); b = cv2.GaussianBlur(cv2.resize(b, (W // 4, H // 4), interpolation=cv2.INTER_AREA), (0, 0), 4); b = cv2.convertScaleAbs(cv2.resize(b, (W, H)), alpha=a); return cv2.add(b, np.full_like(b, (20, 10, 4)))
def _minar(h):
    """a simple tapering five-storey tower"""
    w = int(h * .30); im = np.zeros((h, w, 3), np.uint8); m = np.zeros((h, w), np.uint8); c = w / 2; lv = [0, .37, .58, .75, .89, 1.0]; half = lambda q: w * (.40 - .27 * q)
    for i in range(5):
        a, b = lv[i], lv[i + 1]; P4 = np.int32([(c - half(a), h - a * h * .97), (c + half(a), h - a * h * .97), (c + half(b), h - b * h * .97), (c - half(b), h - b * h * .97)]); col = (66, 104, 190) if i < 3 else (150, 190, 226); cv2.fillPoly(im, [P4], col, cv2.LINE_AA); cv2.fillPoly(m, [P4], 255, cv2.LINE_AA)
        y = int(h - b * h * .97); cv2.rectangle(im, (int(c - half(b) * 1.35), y), (int(c + half(b) * 1.35), y + max(2, h // 60)), (120, 200, 255), -1); cv2.rectangle(m, (int(c - half(b) * 1.35), y), (int(c + half(b) * 1.35), y + max(2, h // 60)), 255, -1)
        for q in (-.5, 0, .5): cv2.line(im, (int(c + q * half(a)), int(h - a * h * .97)), (int(c + q * half(b)), y), tuple(int(v * .72) for v in col), 1, cv2.LINE_AA)
    return im, m
def c_qutub(s, k):
    bg = _dimbg(s, k); im, m = _minar(118); mh, mw = m.shape; T2 = s["items"][0]["at"]; t0 = s["t"] + .3; pos = [(1010 + c * 88, 800 - r * 124) for r in range(6) for c in range(9)]; al = cv2.merge([m] * 3)
    def draw(t):
        fr = bg.copy(); v = 3900 * soft((t - t0) / max(1.2, T2 - t0 - .3)); put(fr, tsp(f"{int(v / 10) * 10:,} मी", 190, "ExtraBold", GOLD), 70, 330); put(fr, tsp("जाओं से चोटी तक, उतार के बाद की चढ़ाई भी जोड़कर", 36, "SemiBold", ICE), 80, 650)
        n = int(54 * ease((t - T2) / 1.7))
        for x, y in pos[:n]: r = fr[y:y + mh, x:x + mw]; fr[y:y + mh, x:x + mw] = cv2.add(cv2.multiply(r, 255 - al, scale=1 / 255), cv2.multiply(im, al, scale=1 / 255))
        if t > T2: put(fr, tsp("= कुतुब मीनार 50+ बार", 74, "ExtraBold", WHITE), 72, 740, ease((t - T2) / .4))
        return fr
    return draw
def c_sleep2(s, k):
    bg = _dimbg(s, k, .30); it = s["items"]; X = lambda i: 200 + i * 330; Y = lambda v: int(770 - (v - 1200) / 4000 * 500)
    for v in (2000, 3000, 4000, 5000): cv2.line(bg, (130, Y(v)), (1830, Y(v)), (90, 70, 52), 1); put(bg, tsp(f"{v:,} मी", 26, "SemiBold", (170, 190, 215)), 10, Y(v) - 44)
    cv2.line(bg, (130, Y(3000)), (1830, Y(3000)), (72, 200, 255), 3)
    def draw(t):
        fr = bg.copy()
        for i, r in enumerate(it):
            q = ease((t - r["at"]) / .6)
            if q <= 0: continue
            x = X(i); y1, y0 = Y(r["v"]), 770; y = int(y0 + (y1 - y0) * q); c = {"red": (44, 44, 222), "gold": (72, 200, 255), "ice": (255, 220, 160), "green": (120, 190, 60)}[r["col"]]; ov = fr[y:y0, x:x + 230]; fr[y:y0, x:x + 230] = cv2.addWeighted(ov, .25, np.full_like(ov, (66, 40, 18)), .75, 0); cv2.rectangle(fr, (x, y), (x + 230, y + 12), c, -1)
            if q > .9:
                for txt, sz, w, col, yy in ((f"{r['v']:,} मी", 52, "ExtraBold", GOLD, y - 88), (r["name"], 44, "ExtraBold", WHITE, y0 + 4), (r["n"], 34, "SemiBold", ICE, y0 + 72)): sp = tsp(txt, sz, w, col); put(fr, sp, x + 115 - sp.pre.shape[1] / 2, yy)
                if r.get("d"): sp = tsp(r["d"], 44, "ExtraBold", (120, 230, 160)); put(fr, sp, x + 115 - sp.pre.shape[1] / 2, y + 18)
        return fr
    return draw
CUSTOM.update(qutub=c_qutub, sleep=c_sleep2)
