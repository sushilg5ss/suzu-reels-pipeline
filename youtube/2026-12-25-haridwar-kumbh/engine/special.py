# ---- code-drawn scenes: star sky, goddess of stars, nine flames, goddess under water, the discus, the bow ----
import cairocffi as cairo
_NEB = {}
def nebula(seed=3):
    """deep-space plate, a little larger than the frame"""
    if seed not in _NEB:
        w, h = 1120, 630; r = np.random.default_rng(seed); f = lambda c, s: sum(nz(w, h, (c * 2 ** i, c * 2 ** i * .56), s + i) * .5 ** (i + 1) for i in range(5)); a, b = f(3, seed * 10), f(5, seed * 10 + 7); x, y = np.meshgrid(np.linspace(-1, 1, w), np.linspace(-1, 1, h)); band = np.exp(-((y - .35 * x + .1 + (a - .5) * .9) ** 2) / .16)
        m = np.clip((a - .32) * 1.9, 0, 1) * band; d = np.clip((b - .5) * 3, 0, 1) * np.exp(-((y - .35 * x + .1) ** 2) / .05); im = np.stack([26 + 105 * m, 10 + 44 * m + 26 * m * m, 7 + 62 * m * np.clip(b * 1.7, 0, 1.3)], 2) * (1 - .6 * d)[..., None]
        im = cv2.resize(np.clip(im, 0, 255).astype(np.uint8), (2240, 1260), interpolation=cv2.INTER_CUBIC); S = np.zeros_like(im); n = 1500
        for i in range(n): X, Y, q = r.random() * 2240, r.random() * 1260, r.random() ** 7; c = int(70 + 185 * q); cv2.circle(S, (int(X * 8), int(Y * 8)), int((.6 + 1.7 * q) * 8), (c, int(c * (.86 + .1 * r.random())), int(c * (.75 + .25 * r.random()))), -1, cv2.LINE_AA, 3)
        _NEB[seed] = cv2.add(cv2.add(im, S), cv2.GaussianBlur(S, (0, 0), 3))
    return _NEB[seed]
def neb_frame(t, s, seed=3, z0=1.0, z1=1.10):
    u = (t - s["t"]) / (s["end"] - s["t"]); z = .8572 * (z0 + (z1 - z0) * u) ; M = np.float32([[z, 0, W / 2 - 1120 * z], [0, z, H / 2 - 630 * z]]); return cv2.warpAffine(nebula(seed), M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
def c_constel(s, k):
    """x = centre of the figure, size = its height; stars [a,b], links [a,b], fig [a,b] in seconds from the shot start; tags appear at item times"""
    size, X0 = s.get("size", 940), s.get("x", 960); hw_ = int(size * .6 * 1.12) / 2; Y0 = s.get("y", 24); xy = {m: (X0 - hw_ + DV.star_xy(m, size)[0], Y0 + DV.star_xy(m, size)[1]) for m in PE}; r = np.random.default_rng(8); order = list(r.permutation(list(range(1, 52)))) ; st, lk, fg_ = s.get("stars", [0, 0]), s.get("links"), s.get("fig"); full = DV.draw_figure(size // 2, 1.0, 2.8); T0 = s["t"]; tags = s.get("items", []); sp_ = {}
    zz = s.get("zoom", [1, 1])
    def draw(t):
        q = t - T0; fr = neb_frame(t, s, s.get("seed", 3)); L = np.zeros((H // 2, W // 2, 3), np.uint8)
        if lk and q > lk[0]:
            n_ = (q - lk[0]) / (lk[1] - lk[0]) * len(DV.LINK); al = .8 if not fg_ else .8 - .8 * ease((q - fg_[0]) / max(.1, fg_[1] - fg_[0]))
            for i, (a, b) in enumerate(DV.LINK):
                u = min(1, max(0, (n_ - i) / 3))
                if u > 0: A_, B_ = xy[a], xy[b]; cv2.line(L, P8(*A_), P8(A_[0] + (B_[0] - A_[0]) * u, A_[1] + (B_[1] - A_[1]) * u), tuple(int(v * al) for v in (235, 190, 130)), 2, cv2.LINE_AA, 3)
        if fg_ and q > fg_[0]:
            fr_ = min(1, (q - fg_[0]) / max(.1, fg_[1] - fg_[0])); m = full if fr_ >= 1 else DV.draw_figure(size // 2, soft(fr_), 2.8); br = 1.0 if fr_ < 1 else 1 + .35 * math.exp(-(q - fg_[1]) * 1.6); im = np.clip(m[..., None] * np.array(GB, np.float32) * br, 0, 255).astype(np.uint8); x0 = int((X0 - hw_) / 2); y0 = Y0 // 2; h_, w_ = im.shape[:2]; a0 = max(0, -x0); a1 = min(w_, W // 2 - x0); h1 = min(h_, H // 2 - y0); L[y0:y0 + h1, x0 + a0:x0 + a1] = cv2.add(L[y0:y0 + h1, x0 + a0:x0 + a1], im[:h1, a0:a1])
        for i, m in enumerate(order):
            ta = st[0] + (st[1] - st[0]) * i / 50
            if q < ta: continue
            g = q - ta; rr = ((4.2 if not (fg_ and q > fg_[0] + 1) else 2.4) + 9 * math.exp(-g * 3.5)) * (.85 + .15 * math.sin(t * 2.4 + m)); cv2.circle(L, P8(*xy[m]), int(rr * 4), (210, 235, 255), -1, cv2.LINE_AA, 3)
        if s.get("max"):   # only n stars are shown (teaser)
            pass
        for it in tags:
            if it.get("n") and t > it["at"]: g = t - it["at"]; cv2.circle(L, P8(*xy[it["n"]]), int((12 + 22 * math.exp(-g * 3)) * 4), (190, 235, 255), -1, cv2.LINE_AA, 3)
        fr = glow_add(fr, L, 1.0)
        for it in tags:
            if it.get("txt") and t > it["at"]:
                if it["txt"] not in sp_: sp_[it["txt"]] = lab_sprite(it["txt"], it.get("sub"), True)
                sp, w, h = sp_[it["txt"]]; x, y = xy[it["n"]]; lx = x + it.get("dx", 260); ly = y + it.get("dy", 0); kk = ease((t - it["at"]) / .4); cv2.line(fr, (int(x), int(y)), (int(x + (lx - x) * kk), int(y + (ly - y) * kk)), (72, 200, 255), 2, cv2.LINE_AA); put(fr, sp, lx - (w if lx < x else 0), ly - h / 2, kk)
        if fg_ and q > fg_[1]: fr = SPK(k).draw(fr, t, 0, .8)
        return fr
    return draw
def rock2(w, h, seed, tone):
    f = lambda c, o, sd: sum(nz(w, h, (c * 2 ** i, int(c * 2 ** i * h / w) + 1), sd + i) * .5 ** (i + 1) for i in range(o)); X, Y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); wx, wy = f(4, 5, seed), f(4, 5, seed + 20); b = f(5, 7, seed + 40); b = cv2.remap(b, X + (wx - .5) * 420, Y + (wy - .5) * 300, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); r = 1 - np.abs(f(6, 6, seed + 60) - .5) * 5; r = cv2.remap(r.astype(np.float32), X + (wy - .5) * 300, Y + (wx - .5) * 300, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); H_ = b * 1.6 + np.clip(r, 0, 1) ** 3 * -.20
    H_ = cv2.GaussianBlur(H_.astype(np.float32), (0, 0), .9); gx, gy = cv2.Sobel(H_, cv2.CV_32F, 1, 0), cv2.Sobel(H_, cv2.CV_32F, 0, 1); a = np.clip(.62 - gx * 5.5 - gy * 7.5, .12, 1.9) * (.55 + .9 * np.clip(b, 0, 1)); return np.clip(np.array(tone, np.float32)[None, None] * a[..., None] * (1 + .25 * (wx[..., None] - .5)), 0, 255).astype(np.uint8)
_SPK = {}
def SPK(k, kind="sparks", n=110):
    if (k, kind) not in _SPK: _SPK[(k, kind)] = Parts(kind, n, 77 + k)
    return _SPK[(k, kind)]
def c_flames(s, k):
    """nine flames that come straight out of cracks in the rock"""
    rk = rock2(W, H, 21, (60, 78, 104)); X = [330, 560, 760, 960, 1130, 1330, 1530, 680, 1240]; Y = [560, 690, 520, 640, 500, 650, 560, 830, 840]; SZ = [190, 220, 230, 330, 200, 240, 190, 170, 180]; nw, nh = 480, 270; tex_ = sum(nz(1024, 1024, (14 * 2 ** i, 14 * 2 ** i), 60 + i) * .5 ** (i + 1) for i in range(4)); tex_ = (tex_ - tex_.min()) / (tex_.max() - tex_.min()); tex_ = np.concatenate([tex_, tex_[:, ::-1]], 1); tex_ = np.concatenate([tex_, tex_[::-1]], 0); gx, gy = np.meshgrid(np.arange(nw, dtype=np.float32), np.arange(nh, dtype=np.float32)); crack = rk.copy(); r = np.random.default_rng(4)
    for x, y in zip(X, Y):
        p = [(x - 95, y + 12)]; 
        while p[-1][0] < x + 95: p.append((p[-1][0] + r.integers(10, 26), y + 10 + r.integers(-9, 10)))
        cv2.polylines(crack, [np.int32(p)], False, (6, 8, 12), 15, cv2.LINE_AA)
    rk = cv2.multiply(crack, VIG, scale=1 / 255); on = [s["t"] + .15 + .22 * i for i in range(9)]
    def draw(t):
        A = np.zeros((nh, nw), np.float32)
        for i, (x, y, z) in enumerate(zip(X, Y, SZ)):
            q = ease((t - on[i]) / .6)
            if q <= 0: continue
            cx, cy, h_ = x / 4, y / 4 + 3, z / 4 * 1.5 * q * (.92 + .12 * math.sin(t * 5.3 + i * 2)); x0, x1, y0, y1 = int(max(0, cx - h_ * .7)), int(min(nw, cx + h_ * .7)), int(max(0, cy - h_ * 1.35)), int(min(nh, cy + 4)); u = (gx[y0:y1, x0:x1] - cx) / h_; v = (cy - gy[y0:y1, x0:x1]) / h_
            if u.size == 0: continue
            mx = (gx[y0:y1, x0:x1] * 5 + i * 131) % 1900; my = (gy[y0:y1, x0:x1] * 3.2 + t * 330 + i * 77) % 1900; n_ = cv2.remap(tex_, mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR); wv = u + (n_ - .5) * .55 * np.clip(v, 0, 1) + .05 * math.sin(t * 3 + i) * v; wd = .20 * np.sqrt(np.clip(v + .04, 0, 1)) * np.clip(1.12 - v, 0, 1) * 1.5 + 1e-3; f_ = np.clip(1.25 - (wv / wd) ** 2, 0, 1.25) * np.clip((1.12 - v) * 2.2 - (1 - n_) * .9, 0, 1) * np.clip(v * 9 + .4, 0, 1) * np.clip((.68 - np.abs(u)) * 5, 0, 1); A[y0:y1, x0:x1] = np.maximum(A[y0:y1, x0:x1], f_)
        yb = np.zeros_like(A); F = np.stack([np.clip(A * 1.9 - 1.45, 0, 1) * 185 + np.clip(.35 - abs(A - .22) * 2, 0, 1) * 60, np.clip(A * 1.15 - .20, 0, 1) ** 1.25 * 225, np.clip(A * 2.0, 0, 1) * 255], 2).astype(np.uint8); G = cv2.GaussianBlur(F, (0, 0), 26); fl = .9 + .1 * smooth_n(t, 6, 2); lit = cv2.multiply(rk, cv2.add(cv2.resize(cv2.convertScaleAbs(G, alpha=3.4 * fl), (W, H)), np.full((H, W, 3), (40, 32, 30), np.uint8)), scale=1 / 110); fr = cv2.add(cv2.add(lit, cv2.resize(F, (W, H), interpolation=cv2.INTER_CUBIC)), cv2.convertScaleAbs(cv2.resize(G, (W, H)), alpha=.38)); return SPK(k, "embers", 70).draw(fr, t, 0, .7)
    return draw
def c_under(s, k):
    """the goddess resting under the pond"""
    m = DV.draw_figure(1000, 1.0, 2.6); h_, w_ = m.shape; base = np.zeros((H, W, 3), np.float32); x0 = 960 - w_ // 2; base[40:40 + h_, x0:x0 + w_] = m[..., None] * np.array([120, 205, 235.]); yy_ = np.linspace(0, 1, H)[:, None, None]; bg = (np.array([118, 92, 22.]) * (1 - yy_) ** 1.3 + np.array([34, 22, 6.])) * np.ones((H, W, 1)); im = np.clip(bg + base * .85, 0, 255).astype(np.uint8); im = cv2.add(im, cv2.convertScaleAbs(cv2.GaussianBlur(np.clip(base, 0, 255).astype(np.uint8), (0, 0), 14), alpha=1.6)); X, Yg = np.meshgrid(np.arange(W, dtype=np.float32), np.arange(H, dtype=np.float32)); ca = nz(960, 540, (60, 34), 5); cb = nz(960, 540, (52, 30), 9)
    def draw(t):
        dx = 5 * np.sin(Yg / 47 + t * 1.9) + 3 * np.sin(X / 83 + Yg / 29 - t * 1.3); dy = 4 * np.sin(X / 61 + t * 1.5); fr = cv2.remap(im, X + dx.astype(np.float32), Yg + dy.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); a = np.roll(ca, int(t * 17) % 960, 1); b = np.roll(cb, -int(t * 13) % 960, 1); c_ = np.clip(1 - np.abs(a - b) * 5, 0, 1) ** 2; c_ *= np.linspace(1, .12, 540)[:, None]; C8 = cv2.resize((c_ * 46).astype(np.uint8), (W, H)); C8 = cv2.GaussianBlur(C8, (0, 0), 5); fr = cv2.add(fr, cv2.merge([C8, cv2.convertScaleAbs(C8, alpha=.95), cv2.convertScaleAbs(C8, alpha=.55)])); R_ = np.zeros((270, 480), np.uint8)
        for i in range(7): x = 40 + i * 68 + 16 * math.sin(t * .4 + i * 2); cv2.fillPoly(R_, [np.int32([(x, -5), (x + 16, -5), (x + 70, 280), (x + 10, 280)])], int(26 + 14 * math.sin(t * .8 + i)))
        R_ = cv2.resize(cv2.GaussianBlur(R_, (0, 0), 9), (W, H)); return SPK(k, "sparks", 80).draw(cv2.multiply(cv2.add(fr, cv2.merge([R_, R_, cv2.convertScaleAbs(R_, alpha=.6)])), VIG, scale=1 / 255), -t, 0, .6)
    return draw
def _surf(w, h, fn):
    q = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h); c = cairo.Context(q); fn(c); q.flush(); return np.frombuffer(bytes(q.get_data()), np.uint8).reshape(h, w, 4).copy()
def c_discus(s, k):
    """the discus flies towards us through the stars"""
    N_ = 900
    def g(c):
        c.translate(450, 450)
        for i in range(36):
            c.save(); c.rotate(i * math.pi / 18); c.move_to(-26, -300); c.curve_to(-10, -350, 6, -380, 40, -412); c.curve_to(26, -370, 30, -330, 30, -300); c.close_path(); p = cairo.LinearGradient(0, -300, 0, -412); p.add_color_stop_rgba(0, .95, .60, .16, 1); p.add_color_stop_rgba(1, 1, .95, .7, 1); c.set_source(p); c.fill(); c.restore()
        for r0, r1, a, b in((300, 262, (1, .82, .36), (.62, .34, .06)), (252, 244, (1, .9, .6), (1, .8, .4)), (120, 84, (1, .84, .4), (.6, .32, .05)), (70, 0, (1, .92, .62), (.8, .45, .1))):
            p = cairo.LinearGradient(-r0, -r0, r0, r0); p.add_color_stop_rgba(0, *a, 1); p.add_color_stop_rgba(.5, *b, 1); p.add_color_stop_rgba(1, *a, 1); c.set_source(p); c.new_path(); c.arc(0, 0, r0, 0, 6.2832); c.arc_negative(0, 0, r1, 6.2832, 0) if r1 else None; c.fill()
        for i in range(12):
            c.save(); c.rotate(i * math.pi / 6); c.move_to(-9, -118); c.curve_to(-30, -170, -22, -210, 0, -246); c.curve_to(22, -210, 30, -170, 9, -118); c.close_path(); c.set_source_rgba(1, .78, .32, 1); c.fill_preserve(); c.set_source_rgba(.5, .26, .04, 1); c.set_line_width(4); c.stroke(); c.restore()
    im = _surf(N_, N_, g); L_ = s["end"] - s["t"]
    def draw(t):
        u = (t - s["t"]) / L_; fr = neb_frame(t, s, 5, 1.0, 1.35); z = .10 + 1.05 * u ** 1.7; cx, cy = 1500 - 560 * u ** .8, 250 + 300 * u; til = .42 + .4 * u; a = t * 13; R = np.array([[math.cos(a), -math.sin(a)], [math.sin(a), math.cos(a)]]); S_ = np.array([[z, 0], [.18 * z, z * til]]); M = S_ @ R; o = np.array([cx, cy]) - M @ np.array([450, 450]); q = cv2.warpAffine(im, np.float32(np.c_[M, o]), (W, H), flags=cv2.INTER_AREA if z < .5 else cv2.INTER_LINEAR); q2 = cv2.warpAffine(im, np.float32(np.c_[S_ @ np.array([[math.cos(a - .1), -math.sin(a - .1)], [math.sin(a - .1), math.cos(a - .1)]]), np.array([cx, cy]) - S_ @ np.array([[math.cos(a - .1), -math.sin(a - .1)], [math.sin(a - .1), math.cos(a - .1)]]) @ np.array([450, 450])]), (W, H)); q = cv2.addWeighted(q, .55, q2, .45, 0)
        L = np.zeros((H // 2, W // 2, 3), np.uint8); rg = np.random.default_rng(3)
        for i in range(170):
            ph = rg.random(); a0 = rg.random() * 6.283; rr = 400 * z * (1 + .5 * ((ph + t * 1.6) % 1)); an = a0 + t * 9; f = 1 - (ph + t * 1.6) % 1; p1 = (cx + math.cos(an) * rr, cy + (math.sin(an) * til + .18 * math.cos(an)) * rr); an -= .22; p2 = (cx + math.cos(an) * rr, cy + (math.sin(an) * til + .18 * math.cos(an)) * rr); cv2.line(L, P8(*p1), P8(*p2), (int(40 * f), int(140 * f), int(255 * f)), max(1, int(5 * z)), cv2.LINE_AA, 3)
        tr = [(1500 - 560 * v ** .8, 250 + 300 * v) for v in np.linspace(max(0, u - .35), u, 14)]
        for i in range(13): cv2.line(L, P8(*tr[i]), P8(*tr[i + 1]), (int(3 * i), int(9 * i), int(17 * i)), max(1, int(60 * z * i / 13)), cv2.LINE_AA, 3)
        fr = glow_add(fr, L, 1.0); al = cv2.merge([q[..., 3]] * 3); fr = cv2.add(cv2.multiply(fr, 255 - al, scale=1 / 255), q[..., :3]); return glow_add(fr, cv2.convertScaleAbs(cv2.resize(q[..., :3], (W // 2, H // 2), interpolation=cv2.INTER_AREA), alpha=.35), 1.0)
    return draw
def c_bow(s, k):
    """a bow of light among the stars; the arrow is laid on it"""
    it = s.get("items", [])
    def path_(c, u, pull):
        c.set_line_cap(1); c.set_line_join(1); c.set_line_width(5); c.move_to(300, 40); c.curve_to(300, 70, 318, 84, 340, 100); c.curve_to(470, 190, 500, 270, 470, 330); c.curve_to(462, 350, 462, 370, 470, 390); c.curve_to(500, 450, 470, 530, 340, 620); c.curve_to(318, 636, 300, 650, 300, 680); c.set_dash([1300 * u, 3000]); c.stroke(); c.set_line_width(12); c.set_dash([]); 
        if u > .6: c.move_to(471, 334); c.line_to(471, 386); c.stroke()
        c.set_line_width(2.4)
        if u > .8: c.move_to(300, 60); c.line_to(300 - pull, 360); c.line_to(300, 660); c.stroke(); c.set_line_width(4); c.move_to(300 - pull, 360); c.line_to(640 - pull, 360); c.stroke(); c.move_to(676 - pull, 360); c.line_to(636 - pull, 346); c.line_to(646 - pull, 360); c.line_to(636 - pull, 374); c.close_path(); c.fill(); [(c.move_to(306 - pull + i * 14, 360), c.line_to(288 - pull + i * 14, 345), c.stroke(), c.move_to(306 - pull + i * 14, 360), c.line_to(288 - pull + i * 14, 375), c.stroke()) for i in range(4)]
    def draw(t):
        q = t - s["t"]; fr = neb_frame(t, s, 7); u = soft(q / 1.6); pull = 110 * soft((q - 1.8) / 1.6); a = _surf(W // 2, H // 2, lambda c: (c.scale(.70, .70), c.translate(300, 14), c.set_source_rgba(1, 1, 1, 1), path_(c, u, pull)))[..., 3]; L = cv2.merge([cv2.convertScaleAbs(a, alpha=.28), cv2.convertScaleAbs(a, alpha=.74), a]); return SPK(k).draw(glow_add(fr, L, 1.0), t, 0, .8)
    return draw
def c_quote2s(s, k):
    a = text_sprite(s["lines"][0], fit(s["lines"][0], 112, 1600, "ExtraBold"), "ExtraBold", WHITE); b = text_sprite(s["lines"][1], fit(s["lines"][1], 124, 1600, "ExtraBold"), "ExtraBold", GOLD); A_ = Sprite(a, (W - a.width) // 2, 330, s["t"] + .05, dy=30, dur=.7); B_ = Sprite(b, (W - b.width) // 2, 530, s["t"] + s.get("d2", .9), dy=30, dur=.8)
    def draw(t): fr = SPK(k, "embers", 90).draw(neb_frame(t, s, 9, 1.0, 1.12), t, 0, .9); A_.draw(fr, t); B_.draw(fr, t); return fr
    return draw
def c_vimana(s, k):
    b = art_base({**s, "bg": "b05", "cam": [[0, .66, .155, 3.3], [1, .58, .155, 3.2]], "fx": [], "orb": 10}, k)
    def g(c):
        c.translate(200, 150); gold = cairo.LinearGradient(0, -130, 0, 80); gold.add_color_stop_rgba(0, 1, .95, .72, 1); gold.add_color_stop_rgba(.55, 1, .78, .32, 1); gold.add_color_stop_rgba(1, .70, .36, .08, 1); c.set_source(gold)
        c.move_to(-170, 26); c.curve_to(-150, 30, -130, 40, 0, 40); c.curve_to(120, 40, 150, 26, 186, -10); c.curve_to(170, 56, 110, 82, 0, 82); c.curve_to(-110, 82, -160, 60, -170, 26); c.close_path(); c.fill()
        for x in(-86, -46, -8, 30, 70): c.rectangle(x, -30, 9, 72); c.fill()
        c.move_to(-112, -26); c.line_to(108, -26); c.line_to(92, -44); c.line_to(-96, -44); c.close_path(); c.fill()
        c.move_to(-80, -46); c.curve_to(-70, -76, -40, -84, -30, -92); c.curve_to(-14, -104, -6, -116, -2, -136); c.curve_to(2, -116, 10, -104, 26, -92); c.curve_to(36, -84, 66, -76, 76, -46); c.close_path(); c.fill()
        c.set_source_rgba(.42, .16, .04, .55); c.set_line_width(3); [(c.move_to(-60 + i * 8, -58 - i * 16), c.line_to(56 - i * 8, -58 - i * 16), c.stroke()) for i in range(3)]; c.move_to(-150, 52); c.curve_to(-90, 64, 80, 64, 140, 40); c.stroke()
    im = _surf(400, 260, g); V = [(.02, 330, .60, 95, 0), (-.16, 520, .36, 70, 2), (-.27, 210, .30, 62, 1), (-.40, 470, .80, 120, 3), (-.52, 300, .24, 55, 5), (.17, 200, .22, 60, 4)]
    def draw(t):
        fr = b(t); L = np.zeros((H // 2, W // 2, 3), np.uint8); q = t - s["t"]
        for x0, y0, z, sp, ph in V:
            x = (x0 + .42) * W + q * sp * 1.7; y = y0 + 12 * math.sin(t * 1.3 + ph) - q * 9; M = np.float32([[z, 0, x - 200 * z], [0, z, y - 150 * z]]); o = cv2.warpAffine(im, M, (W, H), flags=cv2.INTER_AREA); al = cv2.merge([o[..., 3]] * 3); fr = cv2.add(cv2.multiply(fr, 255 - al, scale=1 / 255), o[..., :3])
            for i in range(26): f = 1 - i / 26; xx = x - 130 * z - i * 15 * z; cv2.circle(L, P8(xx, y + 40 * z + 9 * math.sin(i * .5 + t * 5) * z), int(max(1, 13 * z * f) * 4), (int(60 * f), int(140 * f), int(230 * f)), -1, cv2.LINE_AA, 3)
        return SPK(k).draw(glow_add(fr, L, .9), t, 0, .7)
    return draw
def c_spring(s, k):
    rk = rock2(W, H, 33, (92, 104, 120)); r = np.random.default_rng(6); p = [(620, 420)]
    while p[-1][0] < 1300: p.append((p[-1][0] + r.integers(14, 34), 420 + 26 * math.sin((p[-1][0] - 620) / 170) + r.integers(-9, 10)))
    top = np.array(p, np.float32); bot = top[::-1] + np.array([0, 1]) * (4 + 15 * np.sin(np.pi * np.clip((top[::-1, 0:1] - 620) / 690, 0, 1))); m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(np.r_[top, bot])], 255, cv2.LINE_AA); rk = cv2.multiply(rk, 255 - cv2.merge([cv2.GaussianBlur(m, (0, 0), 5)] * 3), scale=1 / 255); X, Yg = np.meshgrid(np.arange(W // 2, dtype=np.float32), np.arange(H // 2, dtype=np.float32)); wv = (nz(W // 2, H // 2, (7, 5), 12) - .5) * 60; env = np.clip((Yg - 212) / 22, 0, 1) * np.exp(-((X + wv - 480) / 135) ** 2); a, b = nz(960, 1080, (46, 13), 3), nz(960, 1080, (110, 30), 8); lx, ly = np.meshgrid(np.linspace(-1, 1, W), np.linspace(-1, 1, H)); lamp = np.exp(-((lx * .95) ** 2 + (ly + .05) ** 2) * 1.7); wet = 1 - .45 * cv2.resize(cv2.GaussianBlur(env.astype(np.float32), (0, 0), 12), (W, H))
    base = np.clip(rk * (lamp * wet)[..., None] * np.array([.62, .95, 1.45]) + rk * .08, 0, 255).astype(np.uint8); mx = (X + wv).astype(np.float32)
    def draw(t):
        A_ = cv2.remap(a, np.clip(mx, 0, 959), ((Yg - t * 150) % 1078).astype(np.float32), cv2.INTER_LINEAR); B_ = cv2.remap(b, np.clip(mx, 0, 959), ((Yg - t * 230) % 1078).astype(np.float32), cv2.INTER_LINEAR); w_ = np.clip((A_ * .55 + B_ * .55 - .46) * 2.6, 0, 1) ** 1.6 * env; w8 = cv2.GaussianBlur(cv2.resize((w_ * 170).astype(np.uint8), (W, H)), (0, 0), 2); fr = cv2.convertScaleAbs(base, alpha=.88 + .12 * smooth_n(t, 4, 1)); fr = cv2.add(fr, cv2.merge([w8, cv2.convertScaleAbs(w8, alpha=.90), cv2.convertScaleAbs(w8, alpha=.72)])); return SPK(k, "petals", 40).draw(cv2.multiply(fr, VIG, scale=1 / 255), t, 0, .8)
    return draw
def c_divya(s, k):
    """she becomes light: the golden figure brightens and rises as sparks"""
    m = DV.draw_figure(480, 1.0, 2.8); fig = np.clip(m[..., None] * np.array(GB, np.float32), 0, 255).astype(np.uint8); h_, w_ = m.shape; x0, y0 = (W // 2 - w_) // 2, 24; ys, xs = np.nonzero(m > .5); r = np.random.default_rng(2); ix = r.integers(0, len(ys), 1100); px, py = (xs[ix] + x0) * 2., (ys[ix] + y0) * 2.; ph = r.random(1100); vx = r.normal(size=1100) * 60; vy = -60 - 150 * r.random(1100); L_ = s["end"] - s["t"]; T1 = s.get("at", 2.6); yy, xx = np.mgrid[0:270, 0:480]; rad = np.exp(-(((xx - 240) / 120.) ** 2 + ((yy - 125) / 105.) ** 2)); an = np.arctan2(yy - 110, xx - 240)
    def draw(t):
        q = t - s["t"]; fr = neb_frame(t, s, 9, 1.0, 1.15); u = max(0, q - T1); up = ease(q / T1); ry = (.62 + .38 * np.sin(an * 11 + t * .5) * np.sin(an * 7 - t * .3)); g = rad * ry * (.22 + .55 * up) * (1 + 1.6 * math.exp(-((u - .15) * 3.2) ** 2) * (u > 0)) * math.exp(-u * .32); G = np.clip(g[..., None] * np.array([110, 190, 255.]), 0, 255).astype(np.uint8); fr = cv2.add(fr, cv2.resize(G, (W, H), interpolation=cv2.INTER_CUBIC)); L = np.zeros((H // 2, W // 2, 3), np.uint8); al = ease(q / .7) * (1 - ease(u / 1.3))
        if al > .01: L[y0:y0 + h_, x0:x0 + w_] = cv2.convertScaleAbs(fig, alpha=al * (.75 + .3 * up))
        if u > 0:
            for i in range(1100):
                a = u - ph[i] * .9
                if a > 0: f = math.exp(-a * .42) * (.7 + .3 * math.sin(t * 9 + i)); cv2.circle(L, P8(px[i] + vx[i] * a, py[i] + vy[i] * a * (1 + .25 * a)), 9 if i % 5 else 15, (int(110 * f), int(205 * f), int(255 * f)), -1, cv2.LINE_AA, 3)
        fr = glow_add(fr, L, 1.0); fl = math.exp(-((u - .12) * 5) ** 2) if u > 0 else 0
        return cv2.convertScaleAbs(fr, alpha=1 + .5 * fl, beta=60 * fl)
    return draw
def c_crown(s, k):
    N_ = 640
    def g(c):
        c.scale(4.3, 4.3); c.translate(-300 + 74, -10); c.set_line_width(2.0); c.set_line_cap(1); c.set_line_join(1); c.set_source_rgba(1, 1, 1, 1); it_ = DV.paths(c)
        for i in range(10): next(it_); c.stroke()
    a = _surf(N_, N_, g)[..., 3]; T1 = s["items"][0]["at"]; T2 = s["items"][1]["at"]; ys, xs = np.nonzero(a > 120); r = np.random.default_rng(3); ix = r.integers(0, len(ys), 900); px, py = xs[ix] + 640., ys[ix] + 90.; vx, vy = r.normal(size=900) * 70 + 60, r.normal(size=900) * 60 - 50; col = np.array(GB, np.float32); cards = [lab_big(q["txt"], q["sub"], i) for i, q in enumerate(s["items"])]
    def draw(t):
        fr = neb_frame(t, s, 9); L = np.zeros((H // 2, W // 2, 3), np.uint8); q = max(0, t - T2 - .4); al = ease((t - s["t"]) / .8) * (1 - .93 * ease(q / 1.0)); o = cv2.resize(a, (N_ // 2, N_ // 2), interpolation=cv2.INTER_AREA)[..., None] * (col / 255 * al); L[45:45 + N_ // 2, 320:320 + N_ // 2] = o.astype(np.uint8)
        if q > 0:
            f = math.exp(-q * .9)
            for x, y, u, v in zip(px, py, vx, vy): cv2.circle(L, P8(x + u * q * 1.7, y + v * q * 1.7), 7, (int(70 * f), int(190 * f), int(255 * f)), -1, cv2.LINE_AA, 3)
        fr = glow_add(fr, L, 1.0)
        for i, (sp, w, h) in enumerate(cards): 
            if t > s["items"][i]["at"]: put(fr, sp, 90 if i == 0 else W - 90 - w, 750, ease((t - s["items"][i]["at"]) / .4))
        return fr
    return draw
def lab_big(a, b, i):
    w = int(max(width(a, 72, "ExtraBold"), width(b, 38, "SemiBold"))) + 90; im = panel(w, 190, alpha=225, bar=GOLD if i == 0 else RED); d = ImageDraw.Draw(im); draw_text(d, 46, 92, a, 72, "ExtraBold", GOLD if i == 0 else (255, 120, 110)); draw_text(d, 46, 152, b, 38, "SemiBold", WHITE); return Sprite(im, 0, 0, 0, dy=0, dur=.01), w, 190
def o_hero3(s):
    a = text_sprite(s["text"], fit(s["text"], 200, 1500, "ExtraBold"), "ExtraBold", WHITE); b = text_sprite(s["sub"], 66, "ExtraBold", GOLD); t = s["t"]
    if s.get("left"): k_ = .74; a = text_sprite(s["text"], fit(s["text"], 176, 1080, "ExtraBold"), "ExtraBold", WHITE); b = text_sprite(s["sub"], fit(s["sub"], 58, 1000, "ExtraBold"), "ExtraBold", GOLD); return [Sprite(a, 70, 380, t, dx=-60, dy=0, dur=.9), Sprite(b, 74, 650, t + .8, dy=20, dur=.8)]
    return [Sprite(a, (W - a.width) // 2, 520, t, dy=50, dur=.9), Sprite(b, (W - b.width) // 2, 820, t + .8, dy=20, dur=.8)]
OV["hero3"] = o_hero3
CUSTOM.update(divya=c_divya, crown=c_crown, quote2s=c_quote2s, vimana=c_vimana, spring=c_spring, constel=c_constel, flames=c_flames, under=c_under, discus=c_discus, bow=c_bow)
