# ---- terrain flights + custom animations (runs inside film.py) ----
import math
from scipy.ndimage import gaussian_filter1d, maximum_filter1d
P = TR.RT["P"]; ROUTE = (.10, .62, 1.0); DONE = (.55, .80, .95); COLD = (1.0, .70, .25); RED3 = (.18, .18, 1.0)   # b,g,r glow colours
def ease(x): x = min(1, max(0, x)); return x * x * (3 - 2 * x)
def soft(x): x = min(1, max(0, x)); return x ** 3 * (x * (6 * x - 15) + 10)
class Leg:
    """polyline with cumulative distance"""
    def __init__(s, key, sc):
        a = TR.path(key); s.ll = a; s.xy = np.array([sc.xy(*q[:2]) for q in a]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(s.xy, axis=0).T))]; s.d = d; s.L = d[-1]
        n = 600; g = np.linspace(0, s.L, n); x = np.interp(g, d, s.xy[:, 0]); y = np.interp(g, d, s.xy[:, 1]); s.g = g; s.raw = (x, y)
    def smooth(s, sig): return gaussian_filter1d(s.raw[0], sig, mode="nearest"), gaussian_filter1d(s.raw[1], sig, mode="nearest")
    def at(s, p): q = p * s.L; return float(np.interp(q, s.d, s.xy[:, 0])), float(np.interp(q, s.d, s.xy[:, 1]))
FK = 1.42
def catmull(K, u):
    """keys [[u, ...values]] -> smooth values"""
    us = [k[0] for k in K]
    if u <= us[0]: return list(K[0][1:])
    if u >= us[-1]: return list(K[-1][1:])
    i = max(j for j in range(len(us)) if us[j] <= u); a, b = K[i], K[i + 1]; h = b[0] - a[0]; t = (u - a[0]) / h
    p, n = K[max(0, i - 1)], K[min(len(K) - 1, i + 2)]; out = []
    for j in range(1, len(a)):
        m0 = (b[j] - p[j]) / max(1e-6, b[0] - p[0]) * h if i > 0 else (b[j] - a[j]) * .55; m1 = (n[j] - a[j]) / max(1e-6, n[0] - a[0]) * h if i + 2 < len(K) else (b[j] - a[j]) * .55
        if i == 0 and len(K) == 2: m0 = m1 = (b[j] - a[j]) * .8
        t2, t3 = t * t, t * t * t; out.append((2 * t3 - 3 * t2 + 1) * a[j] + (t3 - 2 * t2 + t) * m0 + (-2 * t3 + 3 * t2) * b[j] + (t3 - t2) * m1)
    return out
def campath(s, sc, n):
    """n frames -> (ex,ey,ez,tx,ty,tz,fov)"""
    c = s["cam"]; out = []; ia = 3 if "leg" in c else 5; ks = [list(q) for q in c["keys"]]
    for p, q in zip(ks, ks[1:]): q[ia] = p[ia] + (q[ia] - p[ia] + 180) % 360 - 180   # shortest way round
    c = {**c, "keys": ks}
    leg = Leg(c["leg"], sc) if "leg" in c else None
    if leg: sx, sy = leg.smooth(c.get("sig", 45))
    for f in range(n):
        u = f / max(1, n - 1)
        if leg:   # follow the road head: keys = [u, dist, hgt, az, up, fov]
            D, Hh, az, up, fov = catmull(c["keys"], u); q = np.clip(prog_at(s, u) + c.get("lead", .04), 0, 1) * (len(leg.g) - 1); x = float(np.interp(q, range(len(sx)), sx)); y = float(np.interp(q, range(len(sy)), sy)); z = sc.altm(x, y, 3) * sc.ex
        else: lo, la, D, Hh, az, up, fov = catmull(c["keys"], u); x, y = sc.xy(lo, la); z = c.get("z0", sc.altm(x, y, 3)) * sc.ex
        a = math.radians(az); out.append([x - math.sin(a) * D, y + math.cos(a) * D, z + Hh, x, y, z + up, fov])
    o = np.array(out); o[:, 6] = np.degrees(2 * np.arctan(np.tan(np.radians(o[:, 6]) / 2) * FK))
    if leg: o[:, 2] = gaussian_filter1d(o[:, 2], 14, mode="nearest"); o[:, 5] = gaussian_filter1d(o[:, 5], 14, mode="nearest")
    clr = c.get("clear", 260); cr_ = c.get("cr", 300); g = np.array([max(sc.altm(q[0] + dx, q[1] + dy, 1) for dx in (-cr_, 0, cr_) for dy in (-cr_, 0, cr_)) for q in o]) * sc.ex + clr
    need = np.maximum(0, g - o[:, 2])
    if need.max() > 0: lift = gaussian_filter1d(maximum_filter1d(need, 41, mode="nearest"), 12, mode="nearest"); o[:, 2] += lift
    return o
def prog_at(s, u):
    p = s.get("prog"); 
    if not p: return 1.0
    a, b, u0, u1 = p.get("a", 0), p.get("b", 1), p.get("u0", 0), p.get("u1", 1); return a + (b - a) * ease((u - u0) / max(1e-6, u1 - u0))
def project(c, x, y, z):
    E = np.array(c[:3]); F = np.array(c[3:6]) - E; F = F / np.linalg.norm(F); R = -np.cross(F, [0, 0, 1.]); R /= np.linalg.norm(R); U = np.cross(F, R)
    if U[2] < 0: U = -U
    foc = H * .5 / math.tan(math.radians(c[6]) / 2); d = np.array([x, y, z]) - E; dz = d @ F
    if dz < 30: return None
    return W / 2 + (d @ R) / dz * foc, H / 2 - (d @ U) / dz * foc, dz
KM = {}
PR = None
HUDB = None
_ts = {}
def tsp(s, size, w="ExtraBold", fill=WHITE):
    k = (s, size, w, fill)
    if k not in _ts: _ts[k] = Sprite(text_sprite(s, size, w, fill), 0, 0, 0, dy=0, dur=.01)
    return _ts[k]
def put(fr, sp, x, y, k=1.0):
    sp.x, sp.y = int(x), int(y); sp.draw(fr, 9, k)
def daycard(s):
    """big opening card over the flight: day number, route, facts"""
    c = s["day"]; t0 = s["t"] + .15; out = []
    if c.get("n"): out.append(Sprite(pill(c["n"], 58, RED, WHITE, "ExtraBold", 34, 14), 110, 300, t0, dx=-60, dy=0))
    sz = fit(c["title"], 128, 1500, "ExtraBold"); out.append(Sprite(text_sprite(c["title"], sz, "ExtraBold"), 88, 400, t0 + .12, dx=-80, dy=0, dur=.5)); x = 110
    for j, (a, b) in enumerate(c.get("facts", [])):
        w = int(max(width(a, 30, "SemiBold"), width(b, 48, "ExtraBold"))) + 64; im = panel(w, 128, alpha=225, r=18); d = ImageDraw.Draw(im); draw_text(d, 34, 46, a, 30, "SemiBold", ICE); draw_text(d, 34, 102, b, 48, "ExtraBold", GOLD); out.append(Sprite(im, x, 640, t0 + .35 + .14 * j, dy=50)); x += w + 22
    return out
def lab_sprite(n, sub, big):
    ts = 44 if big else 34; ss = 28; w = int(max(width(n, ts, "ExtraBold"), width(sub or "", ss, "SemiBold"))) + 44; h = int(ts * 1.5 + (ss * 1.45 if sub else 0)) + 14; im = canvas(w, h); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=NAVY + (222,)); d.rounded_rectangle((0, h - 6, w - 1, h - 1), 3, fill=GOLD + (255,)); draw_text(d, (w - width(n, ts, "ExtraBold")) / 2, ts * 1.12 + 4, n, ts, "ExtraBold", WHITE)
    if sub: draw_text(d, (w - width(sub, ss, "SemiBold")) / 2, ts * 1.12 + ss * 1.5 + 6, sub, ss, "SemiBold", GOLD)
    return Sprite(im, 0, 0, 0, dy=0, dur=.01), w, h
_g = np.arange(256) / 255.; GRADE = np.clip((_g + .16 * (_g - .5) * 4 * _g * (1 - _g) * 1.6 - .012) * 255, 0, 255).astype(np.uint8); NLUT = np.clip((_g ** .80) * 1.12 * 255, 0, 255).astype(np.uint8)
def SATUR(fr):
    """richer greens and blues for the winter satellite picture"""
    m = np.float32([[1.12, -.16, -.06], [-.10, 1.30, -.14], [-.08, -.22, 1.36]]); return cv2.convertScaleAbs(cv2.transform(fr, m), alpha=1.06, beta=2)
GCR = {"bil": "असली ऊँचाई और सैटेलाइट डेटा पर 3D, Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), Terrain Tiles (AWS)", "old": "असली नक्शे पर 3D, आज की झील के नीचे की घाटी अनुमान से, Sentinel-2 cloudless by EOX (CC BY 4.0), Terrain Tiles (AWS)",
       "town": "पुराने शहर का कल्पना से बना 3D, असली ज़मीन के नक्शे पर, असली तस्वीर नहीं", "g": "असली घाटी के नक्शे पर 3D, बाँध प्रकाशित नाप से बनाया, Sentinel-2 cloudless by EOX (CC BY 4.0), Terrain Tiles (AWS)", "map": "असली ऊँचाई के डेटा पर 3D नक्शा, सीमाएँ नहीं दिखाई गईं, रास्ते सांकेतिक, Terrain Tiles (AWS), Sentinel-2 cloudless by EOX"}
def glowpts(fr, pts, col, rad=5, k=1.0):
    """soft lamps at screen points [(x, y, strength)]"""
    L = np.zeros((H // 2, W // 2, 3), np.uint8)
    for x, y, a in pts:
        if 0 < x < W and 0 < y < H: cv2.circle(L, (int(x * 4), int(y * 4)), max(4, int(rad * 4)), tuple(int(v * a * k) for v in col), -1, cv2.LINE_AA, 3)
    G = cv2.GaussianBlur(L, (0, 0), rad * 1.5); return cv2.add(cv2.add(fr, cv2.resize(G, (W, H))), cv2.resize(L, (W, H)))
def h_lamps(s, sc):
    """lamps at given lon/lat points, lit one after another"""
    q = s["lamps"]; pt = json.load(open(q["file"]))[q["key"]] if q.get("file") else q["pts"]; r = np.random.default_rng(2); z = [(*sc.xy(*p[:2]), sc.alt(*p[:2]) * sc.ex + (p[2] if len(p) > 2 else 2)) for p in pt]; o = r.random(len(pt)); ph = r.random(len(pt)) * 6; col = q.get("col", (90, 190, 255)); u0, u1 = q.get("u0", 0), q.get("u1", .6)
    def f(fr, c, t, u):
        P_ = []
        for (x, y, h), a, p in zip(z, o, ph):
            v = ease((u - u0 - (u1 - u0) * a) / .05) * (.75 + .25 * math.sin(t * 5 + p)); g = project(c, x, y, h) if v > .01 else None
            if g: P_.append((g[0], g[1], v))
        return glowpts(fr, P_, col, q.get("rad", 3.2))
    return f
def h_paws(s, sc):
    """paw prints that walk across the gorge"""
    q = s["paws"]; A_, B_ = np.array(q["a"]), np.array(q["b"]); n = q.get("n", 16); pr = [A_ + (B_ - A_) * (i / (n - 1)) for i in range(n)]
    def f(fr, c, t, u):
        L = fr.copy()
        for i, p in enumerate(pr):
            ta = q["u0"] + (q["u1"] - q["u0"]) * i / n; e = ease((u - ta) / .03)
            if e <= 0: continue
            x, y = sc.xy(*p); g = project(c, x, y, max(sc.alt(*p), q.get("z", 0)) * sc.ex + 8)
            if not g: continue
            R_ = min(30, max(7, 9000 / g[2])) * (1.6 - .6 * e); X, Y = g[0], g[1] + (7 if i % 2 else -7); cl = (120, 215, 255); cv2.ellipse(L, (int(X), int(Y)), (int(R_), int(R_ * .8)), 0, 0, 360, cl, -1, cv2.LINE_AA)
            for j in range(4): cv2.circle(L, (int(X + R_ * 1.25 * math.cos(-2.5 + j * .62)), int(Y + R_ * 1.25 * math.sin(-2.5 + j * .62))), max(2, int(R_ * .32)), cl, -1, cv2.LINE_AA)
        return cv2.addWeighted(L, .9, fr, .1, 0)
    return f
def h_vill(s, sc):
    """village dots along the valley; they go out as the water passes them"""
    q = s["vill"]; pt = json.load(open("geo/vill.json")); z = [(*sc.xy(*p[:2]), p[2]) for p in pt]
    def f(fr, c, t, u):
        w = catmull(s["anim"]["water"], u)[0] if isinstance(s.get("anim", {}).get("water"), list) else s.get("anim", {}).get("water", -1e4); on, off = [], []; m = int(len(z) * ease((u - q.get("u0", 0)) / q.get("du", .25)))
        if q.get("alive"): w = -1e4; wt = catmull(s["anim"]["water"], u)[0]
        else: wt = w
        for (x, y, h) in z[:m]:
            g = project(c, x, y, max(h, wt) * sc.ex + 6)
            if g: (off if w > h else on).append((g[0], g[1], 1.0 if w <= h else .55))
        return glowpts(glowpts(fr, on, (80, 200, 255), 3.6), off, (150, 90, 40), 2.6)
    return f
def h_deep(s, sc):
    """seen from under the lake: light shafts, moving ripples of light, drifting silt"""
    h, w = H // 4, W // 4; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); rs = np.random.default_rng(9); P_ = rs.random((90, 4)); per = 34 / (0.35 + 1.3 * yy / h); fade = np.clip(yy / h * 1.5 - .15, 0, 1); a0 = np.arctan2(xx - w * .62, yy + h * .55); fall = np.clip(1 - yy / h * .95, 0, 1) ** 1.1
    def f(fr, c, t, u):
        X, Y = xx / (34 / 1.0) * (1.6 - .9 * yy / h), yy / 15 * (1.6 - .9 * yy / h); q = np.zeros((h, w), np.float32)
        for k, (ax, ay, sp) in enumerate(((1.0, .35, 1.1), (-.6, .9, .9), (.4, -1.1, 1.35), (-.95, -.4, .8))): q += np.sin(X * ax * 2.1 + Y * ay * 2.1 + t * sp + 1.4 * np.sin(Y * .8 + k + t * .5))
        ca = np.clip(1 - np.abs(q) * .62, 0, 1) ** 3 * fade * 46
        sh = np.clip(np.sin(a0 * 19 + t * .22) * .5 + np.sin(a0 * 43 - t * .31 + 1) * .5, 0, 1) ** 1.6 * fall * 66
        L = cv2.GaussianBlur(sh, (0, 0), 2.2) + ca; L3 = np.clip(np.dstack([L * 1.0, L * .95, L * .55]), 0, 255).astype(np.uint8); fr = cv2.add(fr, cv2.resize(L3, (W, H), interpolation=cv2.INTER_LINEAR))
        for a, b, z, v in P_:
            x = int(((a + .012 * t * (1 + z) + .01 * math.sin(t * .7 + v * 9)) % 1.0) * W); y = int(((b - .010 * t * (.4 + z)) % 1.0) * H); r = 1 + int(2.6 * z); cv2.circle(fr, (x, y), r, (200, 196, 150) if z > .5 else (150, 146, 100), -1, cv2.LINE_AA)
        return fr
    return f
HOOK = {"deep": h_deep, "lamps": h_lamps, "paws": h_paws, "vill": h_vill}
def fly_frames(k, times=None):
    s = SHOTS[k]; f0, f1 = round(s["t"] * FPS), round(s["end"] * FPS); n = f1 - f0; Ls = s["end"] - s["t"]; sc_ = dict(s["scene"]); g = sc_.pop("geo"); look = sc_.pop("look", "day")
    rt = [(r[0], tuple(r[1]), r[2], r[3]) for r in s.get("routes", [])]
    if s.get("prog"): rt.append((s["prog"]["leg"], tuple(s["prog"].get("col", ROUTE)), 1, s["prog"].get("wd", 3.0)))
    labs = s.get("labels", []); pts = []; base = TR.Scene(g, look, **sc_)
    rng = np.random.default_rng(k)
    cp = campath(s, base, n)
    for l in labs:
        ll = P[l["at"]] if isinstance(l["at"], str) else l["at"]; x, y = base.xy(*ll); D0 = np.median(np.hypot(cp[:, 0] - x, cp[:, 1] - y)); hgt = l.get("h", .055) * D0 / base.ex; pts += [(ll[0], ll[1], 0), (ll[0], ll[1], hgt)]
    sc = TR.Scene(g, look, routes=rt, pts=pts, **sc_); pr = sc.proc(W, H); gi = None; hk = HOOK[s["hook"]](s, sc) if s.get("hook") else None; L = [lab_sprite(l["name"], l.get("sub"), l.get("big", True)) for l in labs]; vis = np.zeros(len(labs))
    leg = Leg(s["prog"]["leg"], sc) if s.get("prog") else None
    ov = (daycard(s) if s.get("day") else []) + [q for o in s.get("over", []) for q in OV[o["kind"]]({**o, "t": s["t"] + o.get("dt", 0)})] + o_label(s); tcard = s["t"] + (CARD + .5 if s.get("day") else 0)
    hd = [q for q in header_sprites("x")]; caps = [(a, b, x) for a, b, x in CH if b > s["t"] and a < s["end"]]; cs = {}
    cr = credit_v(s.get("credit", GCV.get("town" if g == "town" else "x")))
    an = s.get("anim", {}); A = lambda key, d, u: (lambda v: v if not isinstance(v, list) else catmull(v, u)[0])(an.get(key, d))
    fl = range(n) if times is None else [min(n - 1, max(0, round(x * FPS) - f0)) for x in times]
    for f in fl:
        u = f / max(1, n - 1); t = (f0 + f) / FPS; NOW[0] = t; c = cp[f].copy(); q = A("quake", 0, u)
        if q > 0: j = rng.normal(size=3) * q; c[3] += j[0]; c[4] += j[1]; c[5] += j[2]
        pg = prog_at(s, u)
        if s.get("grow"):
            G_ = s["grow"]; i = int(np.clip(G_[0] + (G_[1] - G_[0]) * soft(min(1, max(0, (u - G_[2]) / (G_[3] - G_[2])))), min(G_[:2]), max(G_[:2])))
            if i != gi: pr.stdin.close(); pr.wait(); sc = TR.Scene(f"g{i:02d}", look, routes=rt, pts=pts, **sc_); pr = sc.proc(W, H); gi = i
        fr, lv = TR.frame(pr, [*c, t * .6, pg, A("snow", 0, u), A("water", -1e4, u), A("cloud", 1 if sc_.get("cloud") else 0, u)], W, H, len(pts))
        fr = SATUR(fr) if g == "hari" else fr; fr = cv2.LUT(cv2.multiply(fr, VIG, scale=1 / 255), NLUT if look == "night" else GRADE)
        if s.get("dim"): fr = cv2.multiply(fr, SIDE, scale=1 / 255)
        fr = hk(fr, c, t, u) if hk else fr
        kc = ease((t - tcard) / .5) if s.get("day") else ease((t - s["t"]) / .4)
        for i, l in enumerate(labs):
            a, b = lv[2 * i], lv[2 * i + 1]; on = b[2] > .5 and 130 < b[0] < W - 130 and 420 < b[1] < 1240 and l.get("u0", 0) <= u <= l.get("u1", 2); vis[i] += ((1.0 if on else 0) - vis[i]) * (.16 if times is None else 1)
            if vis[i] < .04 or a[0] < -1e5: continue
            kk = vis[i] * (kc if s.get("day") else 1); sp, w, h = L[i]
            if kk > .5: cv2.line(fr, (int(a[0] * 8), int(a[1] * 8)), (int(b[0] * 8), int(b[1] * 8)), (72, 200, 255), 3, cv2.LINE_AA, 3); cv2.circle(fr, (int(a[0]), int(a[1])), 7, (255, 255, 255), -1, cv2.LINE_AA)
            put(fr, sp, b[0] - w / 2, b[1] - h, kk)
        if leg is not None and pg < .999 and not s["prog"].get("hide"):
            x, y = leg.at(pg); z = sc.altm(x, y, 1) * sc.ex; r = project(c, x, y, z)
            if r and 0 < r[0] < W and 0 < r[1] < H:
                ph = .5 + .5 * math.sin(t * 6); cc = (int(r[0] * 8), int(r[1] * 8)); o = fr.copy(); cv2.circle(o, cc, int((22 + 12 * ph) * 8), (72, 200, 255), -1, cv2.LINE_AA, 3); fr = cv2.addWeighted(o, .38, fr, .62, 0); cv2.circle(fr, cc, 13 * 8, (255, 255, 255), -1, cv2.LINE_AA, 3); cv2.circle(fr, cc, 8 * 8, (40, 60, 235), -1, cv2.LINE_AA, 3)
        if s.get("count"):   # big running text, e.g. geological time
            C = s["count"]; v = C["a"] + (C["b"] - C["a"]) * soft((u - C.get("u0", 0)) / (C.get("u1", 1) - C.get("u0", 0))); sp = tsp(C["fmt"].format(int(round(v / C.get("step", 1)) * C.get("step", 1))), 84, "ExtraBold", GOLD); put(fr, sp, 90, 640); put(fr, tsp(C["label"], 40, "SemiBold", WHITE), 90, 590)
        cr.draw(fr, 9); ko = min(1.0, max(0.0, (s["end"] - t) / .18)); kd = min(1.0, max(0.0, (tcard - t) / .35)) if s.get("day") else ko
        nd = len(daycard(s)) if False else (0 if not s.get("day") else NDAY(s))
        for i, sp in enumerate(ov): 
            if i < nd:
                if t < tcard: sp.draw(fr, t, kd)
            else: sp.draw(fr, t, ko)
        for sp in hd[(1 if (s.get("day") and t < tcard) else 0):]: sp.draw(fr, 1)
        for a, b, x in caps:
            if a <= t < b:
                if x not in cs: cs[x] = cap_sprite(x)
                cs[x].draw(fr, 1); break
        if k: fr = trans(fr, t - s["t"])
        if k == 0 and t < .8: fr = cv2.convertScaleAbs(fr, alpha=ease(t / .8))
        yield fr
    pr.stdin.close(); pr.wait()
def NDAY(s): return (1 if s["day"].get("n") else 0) + 1 + len(s["day"].get("facts", []))
CUSTOM = {}
def nz(w, h, cells, seed):
    r = np.random.default_rng(seed); return cv2.resize(r.random((max(2, int(cells[1])), max(2, int(cells[0])))).astype(np.float32), (w, h), interpolation=cv2.INTER_CUBIC)
def rock(w, h, seed, tone):
    """layered cliff: strata, cracks, side light"""
    x, y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32)); wob = nz(w, h, (9, 5), seed) * 90 + nz(w, h, (40, 20), seed + 1) * 26
    st = np.zeros((h, w), np.float32); r = np.random.default_rng(seed); q = r.random(260).astype(np.float32); yy = (y + wob * .9 + x * .05); st = q[np.clip((yy / 13).astype(int), 0, 259)] * .30 + q[np.clip((yy / 41).astype(int) + 97, 0, 259)] * .42
    cr = nz(w, h, (150, 16), seed + 3); a = .42 + st + (nz(w, h, (420, 240), seed + 4) - .5) * .42 + (cr - .5) * .55; gx = cv2.Sobel(cv2.GaussianBlur(a, (0, 0), 1.6), cv2.CV_32F, 1, 0) ; gy = cv2.Sobel(cv2.GaussianBlur(a, (0, 0), 1.6), cv2.CV_32F, 0, 1); a = a - gx * 1.1 - gy * .9
    return np.clip(np.array(tone, np.float32)[None, None] * np.clip(a, .12, 1.75)[..., None], 0, 255).astype(np.uint8)
CUSTOM = {}
def custom_frames(k, times=None):
    s = SHOTS[k]; f0, f1 = round(s["t"] * FPS), round(s["end"] * FPS); draw = CUSTOM[s["kind"]](s, k); caps = [(a, b, x) for a, b, x in CH if b > s["t"] and a < s["end"]]; cs = {}; hd = header_sprites("x")
    ov = o_label(s) + (head(s["title"], s["t"] + .1, y=96) if s.get("title") else []) + [q for o in s.get("over", []) for q in OV[o["kind"]]({**o, "t": s["t"] + o.get("dt", 0)})]; cr = Sprite(text_sprite(s.get("credit", "प्रतीकात्मक एनिमेशन"), 20, "SemiBold", (235, 235, 235)), 0, 1046, 0, dy=0, dur=.01); cr.x = W - cr.pre.shape[1]
    for f in (range(f0, f1) if times is None else [round(x * FPS) for x in times]):
        t = f / FPS; fr = draw(t)
        for sp in ov: sp.draw(fr, t)
        for sp in (hd[1:] if s.get("title") else hd): sp.draw(fr, 1)
        cr.draw(fr, 1)
        for a, b, x in caps:
            if a <= t < b:
                if x not in cs: cs[x] = cap_sprite(x)
                cs[x].draw(fr, 1); break
        yield trans(fr, t - s["t"])
def o_hero(s):
    t = s["t"]; a = text_sprite(s["text"], 300, "ExtraBold", WHITE); b = text_sprite(s["sub"], 62, "Bold", GOLD)
    return [Sprite(a, (W - a.width) // 2, 250, t, dy=60, dur=.9), Sprite(b, (W - b.width) // 2, 690, t + .5, dy=30, dur=.6)]
def o_chip(s):
    t = s["t"] + .2; w = int(max(width(s["text"], 78, "ExtraBold"), width(s.get("sub", ""), 38, "SemiBold"))) + 90; im = panel(w, 196, alpha=225); d = ImageDraw.Draw(im); draw_text(d, 46, 96, s["text"], 78, "ExtraBold", GOLD); draw_text(d, 46, 160, s.get("sub", ""), 38, "SemiBold", WHITE)
    return [Sprite(im, 80, s.get("y", 716), t, dx=-70, dy=0, dur=.5)]
def o_quote2(s):
    a = text_sprite(s["lines"][0], 104, "ExtraBold", GOLD); b = text_sprite(s["lines"][1], 48, "Bold", WHITE); return [Sprite(a, (W - a.width) // 2, 560, s["t"], dy=26, dur=1.0), Sprite(b, (W - b.width) // 2, 740, s["t"] + .8, dy=20, dur=.9)]
OV.update(hero=o_hero, chip=o_chip, quote2=o_quote2)

GCV = {"town": "पुराने शहर का कल्पना से बना 3D, असली तस्वीर नहीं", "x": "असली नक़्शे पर 3D, सांकेतिक | Sentinel-2 by EOX (CC BY 4.0), Terrain Tiles"}
