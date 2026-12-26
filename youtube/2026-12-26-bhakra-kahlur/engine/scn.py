# ---- scenes for the Bhakra film (runs inside film.py after art.py) ----
import cairocffi as cairo
exec(open("/home/claude/kumbh/calx.py").read().split('CUSTOM["cal"] = c_cal')[1])
def csurf(w, h):
    a = np.zeros((h, w, 4), np.uint8); s = cairo.ImageSurface.create_for_data(a, cairo.FORMAT_ARGB32, w, h, w * 4); return a, cairo.Context(s)
def over(fr, a, k=1.0):
    al = a[..., 3]; al3 = cv2.merge([al] * 3); p = a[..., :3]
    if k < .995: al3, p = cv2.convertScaleAbs(al3, alpha=k), cv2.convertScaleAbs(p, alpha=k)
    return cv2.add(cv2.multiply(fr, 255 - al3, scale=1 / 255), p)
def rampv(t, a, b): return ease((t - a) / max(1e-6, b - a))
def cueat(s, key, d=1e9): return next((i["at"] for i in s.get("items", []) if i.get("k") == key), d)
# ------------------------------------------------ water rising over the real photo of the temples
def c_rise(s, k):
    n = s["bg"]; im, d = art_load(n); base = art_base({**s, "orb": 14, "cam": s.get("cam", [[0, .5, .5, 1.03], [1, .5, .5, 1.09]])}, k); D = cv2.resize(d, (480, 270)); y, x = np.mgrid[0:270, 0:480] / np.array([270., 480.])[:, None, None]
    m = (y > .66); A_ = np.polyfit(D[m].ravel(), y[m].ravel(), 1); B, A0 = float(A_[0]), float(A_[1]); lv = s["lv"]; Yg = np.mgrid[0:H, 0:W][0].astype(np.float32) / H; D8 = cv2.resize(cv2.GaussianBlur(d, (0, 0), 1.2), (W, H)).astype(np.float32); murk = np.array(s.get("murk", (96, 112, 86)), np.float32)
    def draw(t):
        u = (t - s["t"]) / (s["end"] - s["t"]); q = catmull(lv, u)[0]; fr = base(t)
        if q <= .002: return fr
        line = A0 + B * (1 - q) * D8; wv = .0016 * np.sin(np.arange(W, dtype=np.float32) * .021 + t * 2.1)[None] + .001 * np.sin(np.arange(W, dtype=np.float32) * .053 - t * 3)[None]; g = Yg - line + wv; M = np.clip(g * 260, 0, 1); M = cv2.GaussianBlur(M, (0, 0), 1.3)
        ym = int(np.clip((A0 + B * (1 - q) * .55), .1, .97) * H); fl = cv2.flip(fr, 0); sh = np.float32([[1, 0, 0], [0, 1, 2 * ym - H]]); fl = cv2.warpAffine(fl, sh, (W, H), borderMode=cv2.BORDER_REFLECT); rx = ((np.sin(np.arange(H) * .19 + t * 3.4) + np.sin(np.arange(H) * .071 - t * 2.2)) * (2 + 10 * np.arange(H) / H)).astype(np.float32); fl = cv2.remap(fl, np.arange(W, dtype=np.float32)[None] + rx[:, None], np.repeat(np.arange(H, dtype=np.float32)[:, None], W, 1), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        n1 = cv2.resize(np.roll(fog_tex(), int(t * 40) % 1024, 1)[:, :240], (W, H)); G = (.72 + .55 * n1)[..., None]; wa = (fl.astype(np.float32) * .42 + murk * .62) * G; gl = np.exp(-(g * 330) ** 2) * (q > .01); out = fr * (1 - M[..., None] * .93) + wa * M[..., None] * .93 + (gl * 95)[..., None]
        return np.clip(out, 0, 255).astype(np.uint8)
    return draw
# ------------------------------------------------ cut-away of the dam: reservoir, tunnel, hoist chamber, galleries, power house
CW, CH_ = 2880, 1620; _CUT = {}
CHAM = (1130, 950, 1470, 1130); GAL = (1470, 1030, 2090, 1100); PWH = (2090, 860, 2480, 1180); TUN = (640, 1250, 2560, 1370)
def cut_bg():
    if "bg" in _CUT: return _CUT["bg"]
    a, c = csurf(CW, CH_); g = cairo.LinearGradient(0, 0, 0, 900); g.add_color_stop_rgb(0, .20, .30, .42); g.add_color_stop_rgb(1, .62, .66, .66); c.set_source(g); c.paint()
    c.set_source_rgb(.26, .36, .36); c.move_to(1500, 420); c.curve_to(1900, 250, 2300, 480, 2880, 380); c.line_to(2880, 1300); c.line_to(1500, 1300); c.fill()
    # rock of the right bank
    c.move_to(560, 1620); c.line_to(700, 900); c.line_to(790, 300); c.curve_to(980, 200, 1250, 190, 1500, 250); c.curve_to(1700, 300, 1800, 560, 1930, 760); c.line_to(2060, 1190); c.line_to(2500, 1210); c.line_to(2620, 1400); c.line_to(2880, 1430); c.line_to(2880, 1620); c.close_path(); c.set_source_rgb(1, 1, 1); c.fill_preserve(); c.new_path()
    bg = a[..., :3].copy(); m, mc = csurf(CW, CH_); mc.move_to(560, 1620); mc.line_to(700, 900); mc.line_to(790, 300); mc.curve_to(980, 200, 1250, 190, 1500, 250); mc.curve_to(1700, 300, 1800, 560, 1930, 760); mc.line_to(2060, 1190); mc.line_to(2500, 1210); mc.line_to(2620, 1400); mc.line_to(2880, 1430); mc.line_to(2880, 1620); mc.close_path(); mc.set_source_rgb(1, 1, 1); mc.fill(); R = rock(CW, CH_, 9, (70, 92, 116)); al = m[..., 3:4] / 255.
    bg = (bg * (1 - al) + R * al).astype(np.uint8); ed = cv2.morphologyEx(m[..., 3], cv2.MORPH_GRADIENT, np.ones((9, 9))); yy = np.mgrid[0:CH_, 0:CW][0]; bg = np.where(((ed > 0) & (yy < 1150))[..., None], (bg * .35 + np.array([46, 110, 74]) * .65).astype(np.uint8), bg)
    # reservoir
    w, wc = csurf(CW, CH_); g = cairo.LinearGradient(0, 360, 0, 1620); g.add_color_stop_rgb(0, .22, .50, .58); g.add_color_stop_rgb(1, .02, .10, .16); wc.set_source(g); wc.move_to(0, 360); wc.line_to(778, 360); wc.line_to(700, 900); wc.line_to(560, 1620); wc.line_to(0, 1620); wc.close_path(); wc.fill(); bg = over(bg, w)
    b, c = csurf(CW, CH_)
    def box(x0, y0, x1, y1, r=16, f=(.10, .11, .13), e=(.70, .72, .72), lw=16):
        c.new_path(); c.arc(x0 + r, y0 + r, r, math.pi, 1.5 * math.pi); c.arc(x1 - r, y0 + r, r, 1.5 * math.pi, 0); c.line_to(x1, y1); c.line_to(x0, y1); c.close_path(); c.set_source_rgb(*f); c.fill_preserve(); c.set_source_rgb(*e); c.set_line_width(lw); c.stroke()
    box(*TUN, r=30, f=(.05, .08, .10)); box(*GAL, r=8, f=(.16, .15, .13), lw=10); box(*CHAM, r=70, f=(.20, .18, .15), lw=20)
    for x in (1215, 1385): c.set_source_rgb(.42, .44, .46); c.rectangle(x - 11, 1120, 22, 150); c.fill(); c.set_source_rgb(.74, .50, .20); c.rectangle(x - 28, 1240, 56, 60); c.fill()
    for x in (1215, 1385):   # hoist machines
        c.set_source_rgb(.55, .20, .14); c.rectangle(x - 46, 1062, 92, 58); c.fill(); c.set_source_rgb(.78, .78, .74); c.arc(x, 1046, 27, 0, 7); c.fill(); c.set_source_rgb(.3, .3, .3); c.arc(x, 1046, 11, 0, 7); c.fill()
    for x in range(1180, 1460, 90): c.set_source_rgb(1, .86, .5); c.arc(x, 976, 8, 0, 7); c.fill()
    for x in range(1540, 2090, 110): c.set_source_rgb(1, .86, .5); c.arc(x, 1046, 6, 0, 7); c.fill()
    box(*PWH, r=6, f=(.20, .22, .24), e=(.80, .80, .78), lw=22)
    for x in (2180, 2290, 2400): c.set_source_rgb(.30, .46, .58); c.arc(x, 1120, 38, math.pi, 0); c.fill(); c.rectangle(x - 38, 1120, 76, 58); c.fill(); c.set_source_rgb(.8, .8, .78); c.rectangle(x - 6, 1040, 12, 46); c.fill()
    for x in range(2120, 2460, 60): c.set_source_rgb(.98, .88, .58); c.rectangle(x, 900, 34, 44); c.fill()
    bg = over(bg, b); riv = np.zeros_like(bg); riv[:] = (120, 128, 66); mk = ((np.mgrid[0:CH_, 0:CW][1] > 2560) & (yy > 1330) & (yy < 1440)).astype(np.float32)[..., None]; bg = (bg * (1 - mk * .85) + riv * mk * .85).astype(np.uint8); _CUT["bg"] = bg; return bg
def c_cut(s, k):
    bg = cut_bg(); r = np.random.default_rng(4); R1 = r.random((900, 5)); L = s["end"] - s["t"]; tc, tb, tg, tp = (cueat(s, q) for q in ("crack", "burst", "gal", "house")); st = s.get("state", 0); tc = -1e3 if st >= 1 else tc; tb = -1e3 if st >= 2 else tb
    labs = [(q["at"], lab_sprite(q["name"], q.get("sub"), q.get("big", True)), q["xy"]) for q in s.get("tags", [])]
    for q in s.get("tags", []): q.setdefault("at", s["t"])
    rocks = s.get("rocks")
    def draw(t):
        u = min(1, max(0, (t - s["t"]) / L)); cx, cy, z = catmull(s["cam"], u); sh = 0
        if t > tb: sh = 7 * math.exp(-max(0, t - tb) * .7) + (1.4 if t > tb else 0)
        cx += math.sin(t * 41) * sh; cy += math.cos(t * 37) * sh; k_ = z * W / 1920.; M = np.float32([[k_, 0, W / 2 - cx * k_], [0, k_, H / 2 - cy * k_]]); fr = cv2.warpAffine(bg, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); X = lambda x, y: (int((x * k_ + M[0, 2]) * 8), int((y * k_ + M[1, 2]) * 8)); lay = np.zeros_like(fr)
        blue, foam = (176, 138, 62), (238, 232, 214)
        def fill(x0, y0, x1, y1, lev, amp=5):   # water in a room: lev 0..1
            if lev <= 0: return
            y = y1 - (y1 - y0) * min(1, lev); xs = np.linspace(x0, x1, 40); p = [X(a, y + amp * math.sin(a * .035 + t * 5) + amp * .6 * math.sin(a * .09 - t * 7)) for a in xs] + [X(x1, y1), X(x0, y1)]; o = fr.copy(); cv2.fillPoly(o, [np.array(p)], blue, cv2.LINE_AA, 3); cv2.addWeighted(o, .82, fr, .18, 0, fr); cv2.polylines(fr, [np.array(p[:40])], False, foam, max(1, int(3 * k_)), cv2.LINE_AA, 3)
        # normal flow in the tunnel
        o = fr.copy(); cv2.fillPoly(o, [np.array([X(648, 1262), X(2552, 1262), X(2552, 1362), X(648, 1362)])], (150, 122, 48), cv2.LINE_AA, 3); cv2.addWeighted(o, .75, fr, .25, 0, fr)
        for a in R1[:150]: x = 650 + (a[0] * 1900 + t * (300 + 260 * a[1])) % 1900; y = 1268 + 88 * a[2]; cv2.line(fr, X(x, y), X(x + 40 + 50 * a[3], y), (205, 190, 130), max(1, int(2 * k_)), cv2.LINE_AA, 3)
        for a in R1[150:210]: x = (a[0] * 620 + t * 14) % 640; y = 400 + 900 * a[2]; cv2.line(fr, X(x, y), X(x + 36, y + 4), (150, 124, 66), 1, cv2.LINE_AA, 3)
        yy = 360 + 4 * np.sin(np.arange(0, 779, 19) * .03 + t * 1.6); cv2.polylines(fr, [np.array([X(a, b) for a, b in zip(np.arange(0, 779, 19), yy)])], False, (226, 214, 190), max(1, int(3 * k_)), cv2.LINE_AA, 3)
        lc = 0
        if t > tc:
            g = min(1, (t - tc) / 3.2) if t < tb else 1; p0 = np.array([1138., 1040.]); r2 = np.random.default_rng(8); pts = [p0 + np.array([0, -70. * g])]
            for i in range(9): pts.append(np.array([1132 + r2.uniform(-9, 12), 970 + 16 * i * (.4 + .6 * g)]))
            cv2.polylines(fr, [np.array([X(*q) for q in pts])], False, (10, 12, 14), max(2, int((3 + 12 * g) * k_)), cv2.LINE_AA, 3)
            pw = .12 + .5 * g if t < tb else 1.0; n = int(60 + 640 * pw)
            for a in R1[:n]:
                life = (a[0] + t * (1.3 + 1.5 * a[1])) % 1; v = (190 + 420 * pw) * (.5 + .8 * a[2]); x = 1142 + v * life; y = 1000 + 70 * a[3] * pw + 260 * life * life * (1.1 - .7 * pw) - 60 * (a[4] - .4) * life; y = min(y, 1122)
                if x > 1462: continue
                cc = int(190 + 60 * a[4]); cv2.line(fr, X(x, y), X(x - v * .05, y - 9 * life), (cc, cc - 4, cc - 26), max(1, int((1.5 + 3.5 * pw * a[1]) * k_)), cv2.LINE_AA, 3)
            lc = min(.16, .05 * (t - tc)) if t < tb else min(1.02, .16 + .5 * (t - tb)); fill(*[CHAM[0] + 10, CHAM[1] + 14, CHAM[2] - 10, CHAM[3] - 8], lc)
        gx = 0
        if t > tb: gx = min(1, max(0, (t - tb - .7) / max(.4, (tg - tb) if tg < 1e8 else 2.4)))
        if st >= 3: gx = 1
        if gx > 0:
            x1 = GAL[0] + (GAL[2] - GAL[0]) * gx; o = fr.copy(); cv2.fillPoly(o, [np.array([X(GAL[0] - 14, GAL[1] + 10), X(x1 - 50, GAL[1] + 12), X(x1, GAL[1] + 34 + 8 * math.sin(t * 21)), X(x1 - 14, GAL[3] - 6), X(GAL[0] - 14, GAL[3] - 6)])], blue, cv2.LINE_AA, 3); cv2.addWeighted(o, .85, fr, .15, 0, fr)
            for a in R1[210:520]:
                x = GAL[0] + (a[0] * 700 + t * (900 + 700 * a[1])) % 700
                if x < x1: y = GAL[1] + 12 + 52 * a[2]; cv2.line(fr, X(x, y), X(x - 60 - 60 * a[3], y + 2), foam if a[4] > .5 else (215, 190, 120), max(1, int(2.4 * k_)), cv2.LINE_AA, 3)
            if gx < 1:
                for a in R1[520:640]: cv2.circle(fr, X(x1 + 46 * (a[0] - .55), GAL[1] + 8 + 56 * a[1]), int((2 + 5 * a[2]) * k_ * 8), foam, -1, cv2.LINE_AA, 3)
        hl = 0
        if gx >= 1: hl = min(s.get("hmax", .42), .02 + .085 * max(0, t - (tg if tg < 1e8 else tb + 3))) if st < 3 else s.get("hmax", .42)
        if hl > 0:
            for a in R1[640:860]: life = (a[0] + t * 1.7) % 1; x = PWH[0] + 14 + 200 * life * (.6 + .6 * a[1]); y = GAL[1] + 20 + 45 * a[2] + 190 * life * life; (y < PWH[3] - 10) and cv2.line(fr, X(x, y), X(x - 12, y - 14), foam, max(1, int(2.6 * k_)), cv2.LINE_AA, 3)
            fill(PWH[0] + 12, PWH[1] + 12, PWH[2] - 12, PWH[3] - 10, hl, 6)
        if rocks:
            for i in range(26):
                t0 = s["t"] + .3 + i * .22; q = t - t0
                if q <= 0: continue
                a = R1[i]; y = min(1330 - 34 * a[3] - 26 * (i // 6), 300 + 260 * q + 190 * q * q * (1 if q < .5 else .35)); x = 520 + 150 * a[0]; rr = 20 + 26 * a[1]; an = a[2] * 6 + q * 2 * (y < 1200); p = [X(x + rr * (1 + .25 * math.sin(j * 2.3 + i)) * math.cos(an + j * 1.05), y + rr * (1 + .2 * math.cos(j * 1.7)) * math.sin(an + j * 1.05)) for j in range(6)]; cv2.fillPoly(fr, [np.array(p)], (84, 98, 110), cv2.LINE_AA, 3); cv2.polylines(fr, [np.array(p)], True, (40, 48, 56), 2, cv2.LINE_AA, 3)
        fr = cv2.multiply(fr, VIG, scale=1 / 255)
        for at, (sp, w, h), (x, y) in labs:
            if t < at: continue
            p = X(x, y); e = ease((t - at) / .4); px, py = p[0] / 8, p[1] / 8; cv2.line(fr, (int(px), int(py)), (int(px), int(py - 70)), (72, 200, 255), 3, cv2.LINE_AA); cv2.circle(fr, (int(px), int(py)), 8, (255, 255, 255), -1, cv2.LINE_AA); put(fr, sp, min(max(px - w / 2, 60), W - w - 40), py - 70 - h, e)
        return fr
    return draw
# ------------------------------------------------ old paper that fills with writing
def paperbg(seed=2):
    if ("p", seed) not in _CUT:
        a = np.clip(np.array([168, 206, 226], np.float32) + nz(W, H, (6, 4), seed)[..., None] * -34 + nz(W, H, (240, 140), seed + 1)[..., None] * -16 + nz(W, H, (40, 22), seed + 2)[..., None] * -18 + 22, 0, 255); y, x = np.mgrid[0:H, 0:W]; e = np.minimum(np.minimum(x, W - x), np.minimum(y, H - y)); a *= (.62 + .38 * np.clip(e / 260., 0, 1) ** .7)[..., None]; _CUT[("p", seed)] = np.clip(a, 0, 255).astype(np.uint8)
    return _CUT[("p", seed)]
INKB = (44, 34, 28)
def c_paper(s, k):
    bg = paperbg(s.get("seed", 2)); sp = []; y = 318; x0 = s.get("x", 230); hs = fit(s["head"], 84, 1420, "ExtraBold"); a = text_sprite(s["head"], hs, "ExtraBold", INKB, shadow=False); sp.append((s["t"] + .15, a, x0 - 20, 158)); ls = s.get("size", 62)
    for q in s["items"]:
        if q.get("k") == "stamp": continue
        l = text_sprite(q["text"], fit(q["text"], ls, 1330, "Bold"), "Bold", (60, 46, 36) if not q.get("red") else (170, 26, 22), shadow=False); sp.append((q["at"], l, x0 - 20, y)); y += s.get("gap", 118)
    ST = next((q for q in s["items"] if q.get("k") == "stamp"), None); stp = None
    if ST:
        w = int(width(ST["text"], 70, "ExtraBold")) + 90; im = canvas(w, 170); d = ImageDraw.Draw(im); d.rounded_rectangle((6, 6, w - 7, 163), 20, fill=(236, 218, 176, 225) if s.get("signs") else None, outline=(176, 24, 24, 235), width=9); draw_text(d, 45, 112, ST["text"], 70, "ExtraBold", (176, 24, 24, 235)); stp = im.rotate(ST.get("rot", 9), expand=True, resample=Image.BICUBIC)
    P_ = [(t0, Sprite(im, x, yy, 0, dy=0, dur=.01), x, yy, im.width, im.height) for t0, im, x, yy in sp]; sg = s.get("signs"); rs = np.random.default_rng(6); SG = None
    if sg:
        SG = []
        for i in range(sg):
            cx, cy = rs.uniform(150, W - 150), rs.uniform(330, 920); n = rs.integers(5, 10); xs = np.cumsum(rs.uniform(6, 15, n)); ys = rs.normal(0, 9, n); q = np.stack([cx + np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, n), xs), cy + np.interp(np.linspace(0, 1, 26), np.linspace(0, 1, n), ys) + 3 * np.sin(np.linspace(0, 14, 26))], 1); SG.append(((q * 8).astype(int), rs.random() < .3, (cx, cy), int(rs.integers(0, 40))))
    def draw(t):
        u = (t - s["t"]) / (s["end"] - s["t"]); z = 1.02 + .05 * u; fr = bg.copy()
        if SG:
            m = int(len(SG) * min(1, max(0, (t - s["t"] - .3) / max(.5, s.get("sdur", 4)))) ** 1.4)
            for q, th, c, v in SG[:m]:
                if th:
                    for r_ in range(4, 22, 4): cv2.ellipse(fr, (int(c[0]), int(c[1])), (int(r_ * .75), r_), v, 0, 360, (150, 92, 70), 2, cv2.LINE_AA)
                else: cv2.polylines(fr, [q], False, (120 - v, 66, 40), 3, cv2.LINE_AA, 3)
        for t0, S_, x, yy, w, h in P_:
            if t < t0: continue
            p = min(1, (t - t0) / max(.35, w / 2300.)); ww = max(8, int(w * p)); S2 = Sprite.__new__(Sprite); S2.pre, S2.al, S2.x, S2.y, S2.t0, S2.dx, S2.dy, S2.dur = S_.pre[:, :ww], S_.al[:, :ww], x, yy, 0, 0, 0, .01; S2.draw(fr, 9)
        if stp is not None and t > ST["at"]:
            p = min(1, (t - ST["at"]) / .16); zz = 1 + 1.4 * (1 - p); q = stp if zz < 1.02 else stp.resize((int(stp.width * zz), int(stp.height * zz))); X_, Y_ = ST.get("xy", (1400, 760)); Sprite(q, X_ - q.width / 2, Y_ - q.height / 2, 0, dy=0, dur=.01).draw(fr, 9, .3 + .7 * p)
        fr = cv2.warpAffine(fr, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H * .45 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return fr
    return draw
# ------------------------------------------------ rows of people / houses as small figures
def person(c, x, y, h, col, bundle=0, step=0.0, skirt=0, child=0):
    """simple silhouette, feet at (x, y)"""
    c.set_source_rgba(*col); hd = h * (.155 if not child else .2); c.arc(x, y - h + hd * .5, hd * .5, 0, 7); c.fill(); sh = h * .17
    c.move_to(x - sh * .75, y - h * .80); c.curve_to(x - sh, y - h * .84, x + sh, y - h * .84, x + sh * .75, y - h * .80)
    if skirt: c.line_to(x + h * .17, y - h * .06); c.line_to(x - h * .17, y - h * .06)
    else: c.line_to(x + sh * .62, y - h * .42); c.line_to(x - sh * .62, y - h * .42)
    c.close_path(); c.fill(); a = math.sin(step) * h * .13; c.set_line_width(h * .085); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for q in (a, -a): c.move_to(x, y - h * .44); c.line_to(x + q * .5, y - h * .22); c.line_to(x + q, y - h * .02); c.stroke()
    c.set_line_width(h * .06)
    if bundle == 1: c.arc(x, y - h * 1.09, h * .15, 0, 7); c.fill(); c.move_to(x + sh * .7, y - h * .76); c.line_to(x + sh * 1.1, y - h * .95); c.line_to(x + h * .08, y - h * 1.08); c.stroke()
    elif bundle == 2: c.save(); c.translate(x - h * .22, y - h * .66); c.scale(1, 1.35); c.arc(0, 0, h * .15, 0, 7); c.restore(); c.fill(); c.move_to(x + sh * .6, y - h * .74); c.line_to(x - h * .1, y - h * .8); c.stroke()
    else: c.move_to(x + sh * .7, y - h * .76); c.line_to(x + sh * .8 + a * .5, y - h * .46); c.stroke(); c.move_to(x - sh * .7, y - h * .76); c.line_to(x - sh * .8 - a * .5, y - h * .46); c.stroke()
def c_crowd(s, k):
    """grid of figures; items k='lit' n=.. lights the first n; houses=1 draws houses"""
    nx, ny = s["grid"]; hh = s.get("fh", 64); gx, gy, x0, y0 = s.get("dx", 60), s.get("dy", 86), s.get("x0", 120), s.get("y0", 330); bg = np.zeros((H, W, 3), np.uint8); yy = np.linspace(0, 1, H)[:, None, None]; bg = np.clip(np.array([44, 24, 12]) * (1.35 - .7 * yy) * np.ones((1, W, 1)), 0, 255).astype(np.uint8); r = np.random.default_rng(3)
    def cell(col, sk):
        a, c = csurf(80, 110)
        if s.get("houses"): c.set_source_rgba(*col); c.move_to(8, 52); c.line_to(40, 20); c.line_to(72, 52); c.close_path(); c.fill(); c.rectangle(16, 54, 48, 40); c.fill(); c.set_source_rgba(.05, .09, .17, 1); c.rectangle(34, 68, 13, 26); c.fill()
        else: person(c, 40, 100, 84, col, 0, .6, sk)
        return a
    dim = [cell((.30, .38, .52, 1), q) for q in (0, 1)]; lit = [cell((*[v / 255 for v in s.get("col", GOLD)], 1), q) for q in (0, 1)]; lit2 = [cell((.95, .33, .27, 1), q) for q in (0, 1)]; sk = r.random((ny, nx)) < .5; ordr = np.arange(nx * ny) if not s.get("shuffle") else r.permutation(nx * ny)
    rank = np.empty(nx * ny, int); rank[ordr] = np.arange(nx * ny); L1 = [q for q in s["items"] if q.get("n") is not None]
    def draw(t):
        fr = bg.copy(); n1 = 0; n2 = 0
        for q in L1:
            if t > q["at"]:
                v = q["n"] * min(1, (t - q["at"]) / q.get("d", 1.2))
                if q.get("red"): n2 = v
                else: n1 = v
        for j in range(ny):
            for i in range(nx):
                m = rank[j * nx + i]; ap = min(1, max(0, (t - s["t"] - .012 * (i + j) - .05) / .25)) if not s.get("still") else 1
                if ap <= 0: continue
                im = (lit2 if m < n2 else lit if m < n1 else dim)[int(sk[j, i])]; x, y = x0 + i * gx, y0 + j * gy; x2, y2 = min(W, x + 80), min(H, y + 110); roi = fr[y:y2, x:x2]; roi[:] = over(roi, im[:y2 - y, :x2 - x], ap)
        return fr
    return draw
# ------------------------------------------------ a family leaves at dusk
def bike(c, x, y, h, col, ph):
    """girl on a bicycle riding right, wheels on y; h = rider height standing"""
    c.set_source_rgba(*col); c.set_line_cap(1); c.set_line_join(1); r = h * .21; w1, w2 = x - h * .30, x + h * .32; yc = y - r; cx, cy = x - h * .02, y - r * .95; seat = (x - h * .10, y - h * .52); bar = (x + h * .24, y - h * .60)
    c.set_line_width(h * .022)
    for w in (w1, w2):
        c.new_sub_path(); c.arc(w, yc, r, 0, 7); c.stroke()
        c.set_line_width(h * .006)
        for j in range(5): a = ph + j * math.pi / 5; c.move_to(w - r * math.cos(a), yc - r * math.sin(a)); c.line_to(w + r * math.cos(a), yc + r * math.sin(a)); c.stroke()
        c.set_line_width(h * .022)
    for a, b in (((w1, yc), (cx, cy)), ((w1, yc), (seat[0] + h * .02, seat[1] + h * .10)), ((cx, cy), (seat[0], seat[1])), ((cx, cy), (bar[0] - h * .02, bar[1] + h * .10)), ((seat[0] + h * .02, seat[1] + h * .10), (bar[0] - h * .02, bar[1] + h * .10)), ((w2, yc), bar), (bar, (bar[0] - h * .07, bar[1] - h * .01))): c.move_to(*a); c.line_to(*b); c.stroke()
    hip = (seat[0], seat[1] - h * .04); sh = (x + h * .04, y - h * .88); c.set_line_width(h * .075)
    for o in (0, math.pi):
        f = (cx + h * .085 * math.cos(ph + o), cy + h * .085 * math.sin(ph + o)); mx, my = (hip[0] + f[0]) / 2 + h * .12, (hip[1] + f[1]) / 2 - h * .05; c.move_to(*hip); c.line_to(mx, my); c.line_to(*f); c.stroke()
    c.set_line_width(h * .13); c.move_to(*hip); c.line_to(*sh); c.stroke(); c.set_line_width(h * .045); c.move_to(sh[0] + h * .02, sh[1] + h * .03); c.line_to(x + h * .16, y - h * .68); c.line_to(bar[0] - h * .05, bar[1]); c.stroke()
    c.arc(sh[0] + h * .05, sh[1] - h * .13, h * .075, 0, 7); c.fill(); c.set_line_width(h * .035); c.move_to(sh[0] - h * .0, sh[1] - h * .14); c.curve_to(sh[0] - h * .08, sh[1] - h * .10, sh[0] - h * .07, sh[1] + h * .02, sh[0] - h * .11, sh[1] + h * .10); c.stroke()
    c.rectangle(w1 - h * .06, yc - r - h * .10, h * .17, h * .075); c.fill()
def c_walk(s, k):
    bg = np.zeros((H, W, 3), np.float32); y = np.linspace(0, 1, H)[:, None]; st = np.array([[0, 70, 38, 30], [.35, 96, 66, 96], [.58, 70, 120, 226], [.66, 90, 170, 250], [1, 60, 110, 200]]) if not s.get("dry") else np.array([[0, 150, 130, 96], [.5, 170, 178, 186], [.66, 150, 196, 226], [1, 120, 170, 210]]); bg[:] = np.stack([np.interp(y[:, 0], st[:, 0], st[:, c + 1]) for c in range(3)], 1)[:, None]; sx, sy = s.get("sun", (1330, 640)); g = np.exp(-(((np.arange(W) - sx)[None] ** 2 + ((np.arange(H) - sy)[:, None]) ** 2) / (2 * 230. ** 2))); bg += g[..., None] * np.array([50, 110, 130]); cv2.circle(bg, (sx, sy), 62, (190, 236, 255), -1, cv2.LINE_AA); bg = np.clip(bg, 0, 255).astype(np.uint8)
    def ridge(seed, y0, amp, col, sc=1.0):
        r = np.random.default_rng(seed); x = np.arange(0, W + 700); q = sum(np.interp(x, np.linspace(0, W + 700, n), r.normal(size=n)) * a for n, a in ((7, 1), (18, .4), (60, .12), (240, .03))); q = gaussian_filter1d(q, 5) * amp + y0; return q, col
    dr = s.get("dry"); RD = [ridge(1, 700, 70 if not dr else 9, (92, 74, 84) if not dr else (150, 180, 200)), ridge(2, 770, 60 if not dr else 8, (62, 46, 52) if not dr else (120, 160, 188)), ridge(5, 905, 22 if not dr else 7, (20, 14, 14) if not dr else (38, 58, 74))]; fam = s.get("fam") or [(0, 210, 1, 0), (150, 190, 0, 1), (262, 120, 0, 0), (390, 205, 2, 0), (520, 186, 1, 1), (640, 104, 0, 1)]; bush = np.random.default_rng(12).random((40, 3))
    def draw(t):
        u = (t - s["t"]); fr = bg.copy()
        for j, (q, col) in enumerate(RD):
            sh = u * (4, 11, 26)[j]; x = np.arange(0, W + 8, 8); yv = np.interp(x + sh, np.arange(len(q)), q); p = np.concatenate([np.stack([x, yv], 1), [[W + 8, H], [0, H]]]); cv2.fillPoly(fr, [(p * 8).astype(int)], col, cv2.LINE_AA, 3)
        q, _ = RD[2]; a, c = csurf(W, H); bx = s.get("x0", 250) + u * s.get("v", 58)
        if dr:
            c.set_source_rgba(.20, .16, .10, 1)
            for b0, b1, b2 in bush:
                x = (b0 * (W + 300) - u * 26) % (W + 300) - 100; yy = np.interp(x + u * 26, np.arange(len(q)), q) + 40 + 120 * b1; [(c.move_to(x, yy), c.line_to(x + 34 * math.cos(z_), yy - 34 * abs(math.sin(z_)) - 6), c.set_line_width(4), c.stroke()) for z_ in np.linspace(.3, 2.8, 7)]
        cs_ = tuple(v / 255 for v in RD[2][1][::-1]); cs_ = (cs_[0] * .9, cs_[1] * .9, cs_[2] * .9, 1)
        for i, (dx, h, b, sk) in enumerate(fam):
            x = bx - dx + 4 * math.sin(t * 1.3 + i); yy = np.interp(x + u * 26, np.arange(len(q)), q) + 10; bob = abs(math.sin(t * 4.2 + i)) * h * .018; (bike(c, x, yy, h, cs_, t * 5.2) if s.get("bike") else person(c, x, yy - bob, h, cs_, b, t * 4.2 + i, sk, h < 130))
        return cv2.LUT(cv2.multiply(over(fr, a), VIG, scale=1 / 255), GRADE)
    return draw
# ------------------------------------------------ the date that came twice
def c_date(s, k):
    bg = np.clip(np.array([34, 18, 10], np.float32) * (1.5 - np.linspace(0, 1, H)[:, None, None]) * np.ones((1, W, 1)), 0, 255).astype(np.uint8); g = np.exp(-(((np.arange(W) - W / 2)[None] ** 2) / (2 * 520. ** 2) + ((np.arange(H) - 500)[:, None] ** 2) / (2 * 300. ** 2)))[..., None]; bg = np.clip(bg + g * np.array([40, 46, 60]), 0, 255).astype(np.uint8); CWd, CHt = 860, 640
    def page(day, mon, yr):
        im = Image.new("RGBA", (CWd, CHt), (250, 244, 230, 255)); d = ImageDraw.Draw(im); d.rectangle((0, 0, CWd, 150), fill=(176, 26, 26, 255)); draw_text(d, (CWd - width(mon, 92, "ExtraBold")) / 2, 108, mon, 92, "ExtraBold", WHITE); draw_text(d, (CWd - width(day, 330, "ExtraBold")) / 2, 440, day, 330, "ExtraBold", INK); draw_text(d, (CWd - width(yr, 128, "ExtraBold")) / 2, 600, yr, 128, "ExtraBold", (176, 26, 26)); return np.array(im)[..., 2::-1].copy()
    Y = s["years"]; PG = {y: page(s.get("day", "12"), s.get("mon", "अक्टूबर"), str(y)) for y in Y}; X0, Y0 = (W - CWd) // 2, 170; tf = cueat(s, "flip"); subs = [(q["at"], Sprite(text_sprite(q["text"], 60, "Bold", GOLD), 0, 0, 0, dy=0, dur=.01)) for q in s["items"] if q.get("text")]
    def draw(t):
        fr = bg.copy(); y = Y[0]; n = len(Y); ph = 0
        if t > tf:
            q = min(1, (t - tf) / s.get("fd", 2.2)); v = (1 - (1 - q) ** 2.2) * (n - 1); i = min(n - 1, int(v)); ph = v - i; y = Y[i]; ny = Y[min(n - 1, i + 1)]
        cv2.rectangle(fr, (X0 + 18, Y0 + 22), (X0 + CWd + 18, Y0 + CHt + 22), (8, 5, 3), -1)
        if t > tf and ph > .02:
            fr[Y0:Y0 + CHt, X0:X0 + CWd] = PG[ny]; c = math.cos(min(1, ph) * math.pi / 2); hh = max(2, int(CHt * c)); p = cv2.resize(PG[y], (CWd, hh), interpolation=cv2.INTER_AREA); fr[Y0:Y0 + hh, X0:X0 + CWd] = cv2.convertScaleAbs(p, alpha=.55 + .45 * c)
        else: fr[Y0:Y0 + CHt, X0:X0 + CWd] = PG[y]
        for x in (X0 + 180, X0 + CWd - 180): cv2.line(fr, (x, Y0 - 40), (x, Y0 + 26), (170, 176, 180), 16, cv2.LINE_AA)
        for i, (at, sp) in enumerate(subs):
            nx = subs[i + 1][0] if i + 1 < len(subs) else 1e9
            if at <= t < nx: put(fr, sp, (W - sp.pre.shape[1]) / 2, 838, ease((t - at) / .4))
        z = 1.0 + .05 * (t - s["t"]) / (s["end"] - s["t"]); return cv2.warpAffine(fr, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, 480 * (1 - z)]]), (W, H))
    return draw
# ------------------------------------------------ dam against three Qutub Minars, both to one scale
def c_stack(s, k):
    bg = np.clip(np.array([70, 40, 20], np.float32) * (1.0 + .9 * np.linspace(0, 1, H)[:, None, None]) * np.ones((1, W, 1)), 0, 255).astype(np.uint8); m2 = 3.35; by = 930; t2 = cueat(s, "minar", s["t"] + 1)
    def draw(t):
        fr = bg.copy(); a, c = csurf(W, H); c.set_source_rgb(.10, .13, .10); c.rectangle(0, by, W, H - by); c.fill(); p = ease((t - s["t"] - .1) / 1.6); hh = 226 * m2 * p; x0 = 420
        if p > 0:
            c.move_to(x0, by); c.line_to(x0, by - hh); c.line_to(x0 + 9 * m2 * 1.6, by - hh); c.line_to(x0 + 9 * m2 * 1.6 + hh * .78, by); c.close_path(); c.set_source_rgb(.72, .74, .73); c.fill_preserve(); c.save(); c.clip(); c.set_source_rgba(.3, .33, .35, .5); c.set_line_width(2); [(c.move_to(0, by - i * 22), c.line_to(W, by - i * 22), c.stroke()) for i in range(40)]; c.restore()
        for i in range(3):
            q = ease((t - t2 - i * .55) / .5)
            if q <= 0: continue
            h1 = 72.5 * m2; yb = by - i * h1 - (1 - q) * 160; x = 1440; w0, w1 = 7.2 * m2 * 1.5, 1.5 * m2 * 1.7
            for j in range(5):
                a0, a1 = (0, .40, .62, .78, .90)[j], (.40, .62, .78, .90, 1)[j]; r0, r1 = w0 + (w1 - w0) * a0, w0 + (w1 - w0) * a1; col = (.72, .36, .22) if j < 3 else (.86, .74, .62); c.move_to(x - r0, yb - h1 * a0); c.line_to(x + r0, yb - h1 * a0); c.line_to(x + r1, yb - h1 * a1); c.line_to(x - r1, yb - h1 * a1); c.close_path(); c.set_source_rgba(*col, q); c.fill(); c.set_source_rgba(.95, .85, .7, q); c.rectangle(x - r1 - 6, yb - h1 * a1 - 3, 2 * r1 + 12, 6); c.fill()
        fr = over(fr, a)
        if p > .95: put(fr, tsp("226 मीटर", 92, "ExtraBold", GOLD), 700, 300); put(fr, tsp("भाखड़ा बाँध, नींव से ऊपर तक", 42, "SemiBold"), 700, 420)
        if t > t2 + 1.5: put(fr, tsp("217 मीटर", 70, "ExtraBold", GOLD), 1530, 300); put(fr, tsp("तीन क़ुतुब मीनार", 42, "SemiBold"), 1530, 395)
        return fr
    return draw
# ------------------------------------------------ the bulb
def c_bulb(s, k):
    ton = cueat(s, "on", s["t"] + 1)
    def draw(t):
        g = ease((t - ton) / .5) * (.93 + .07 * math.sin(t * 13)); a, c = csurf(W, H); fr = np.full((H, W, 3), (16, 9, 5), np.uint8); cx, cy = 960, 430; q = np.exp(-(((np.arange(W // 4) * 4 - cx)[None] ** 2 + ((np.arange(H // 4) * 4 - cy)[:, None]) ** 2) / (2 * 330. ** 2))); gl = cv2.resize((q[..., None] * np.array([70, 165, 235]) * g).astype(np.float32), (W, H)); fr = np.clip(fr + gl, 0, 255).astype(np.uint8)
        c.set_source_rgb(.12, .12, .13); c.set_line_width(9); c.move_to(cx, 0); c.line_to(cx, 205); c.stroke(); c.set_source_rgb(.62, .50, .26); c.rectangle(cx - 44, 200, 88, 92); c.fill(); c.set_source_rgb(.35, .28, .14); [(c.rectangle(cx - 46, 214 + i * 20, 92, 7), c.fill()) for i in range(4)]
        c.move_to(cx - 44, 292); c.curve_to(cx - 60, 350, cx - 150, 380, cx - 150, 480); c.arc_negative(cx, 480, 150, math.pi, 0); c.curve_to(cx + 150, 380, cx + 60, 350, cx + 44, 292); c.close_path(); c.set_source_rgba(1, .86 + .1 * g, .55 + .2 * g, .10 + .62 * g); c.fill_preserve(); c.set_source_rgba(1, 1, 1, .5); c.set_line_width(4); c.stroke(); c.set_source_rgba(1, .8 + .2 * g, .4 + .5 * g, .6 + .4 * g); c.set_line_width(6); c.move_to(cx - 60, 470); [c.line_to(cx - 60 + i * 15, 470 - 22 * (i % 2)) for i in range(9)]; c.stroke(); return over(fr, a)
    return draw
CUSTOM.update(rise=c_rise, cut=c_cut, paper=c_paper, crowd=c_crowd, walk=c_walk, date=c_date, stack=c_stack, bulb=c_bulb)
