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
    c = s["cam"]; out = []
    leg = Leg(c["leg"], sc) if "leg" in c else None
    if leg: sx, sy = leg.smooth(c.get("sig", 45))
    for f in range(n):
        u = f / max(1, n - 1)
        if leg:   # follow the road head: keys = [u, dist, hgt, az, up, fov]
            D, Hh, az, up, fov = catmull(c["keys"], u); q = np.clip(prog_at(s, u) + c.get("lead", .04), 0, 1) * (len(leg.g) - 1); x = float(np.interp(q, range(len(sx)), sx)); y = float(np.interp(q, range(len(sy)), sy)); z = sc.altm(x, y, 3) * sc.ex
        else: lo, la, D, Hh, az, up, fov = catmull(c["keys"], u); x, y = sc.xy(lo, la); z = c.get("z0", sc.altm(x, y, 3)) * sc.ex
        a = math.radians(az); out.append([x - math.sin(a) * D, y + math.cos(a) * D, z + Hh, x, y, z + up, fov])
    o = np.array(out)
    if leg: o[:, 2] = gaussian_filter1d(o[:, 2], 14, mode="nearest"); o[:, 5] = gaussian_filter1d(o[:, 5], 14, mode="nearest")
    clr = c.get("clear", 260); g = np.array([max(sc.altm(q[0] + dx, q[1] + dy, 1) for dx in (-300, 0, 300) for dy in (-300, 0, 300)) for q in o]) * sc.ex + clr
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
# whole-circuit height profile (km as told in the voice)
_S1="srinagar>kangan|kangan>sonamarg"; _G1="srinagar>tangmarg|tangmarg>gulmarg"; _GP="gulmarg~tangmarg|tangmarg~srinagar|srinagar~anantnag|anantnag>pahalgam"; _PS="pahalgam~anantnag|anantnag>srinagar"
PROF=[("airport>dal",15,"val"),(_S1,80,"val"),("sonamarg~kangan|kangan~srinagar",80,"val"),(_G1,52,"val"),(_GP,145,"val"),("pahalgam>aru|aru~pahalgam|pahalgam>betaab|betaab~pahalgam",40,"val"),(_PS,95,"val")]
def tpath(k):
    o = []
    for q in k.split("|"):
        if "~" in q: a, b = q.split("~"); o.append(np.array(TR.RT["R"][f"{b}>{a}"], float)[::-1])
        else: o.append(np.array(TR.RT["R"][q], float))
    return np.concatenate(o)

TR.path = lambda k: tpath(k)
ANCH = [(0, 1590), (15, 1585), (95, 2730), (175, 1585), (227, 2650), (372, 2130), (412, 2130), (507, 1590)]   # heights as told in the video
def profile():
    f = "/home/claude/kc/geo/profile.npy"
    if os.path.isfile(f): return np.load(f)
    S = {g: TR.Scene(g) for g in ("val",)}; km, al, base = [], [], 0
    for k, L, g in PROF:
        a = tpath(k); xy = np.array([S[g].xy(*q[:2]) for q in a]); d = np.r_[0, np.cumsum(np.hypot(*np.diff(xy, axis=0).T))]; d /= d[-1]; u = np.linspace(0, 1, max(12, int(L / 2)))
        for q in u: x, y = np.interp(q, d, xy[:, 0]), np.interp(q, d, xy[:, 1]); km.append(base + q * L); al.append(S[g].altm(x, y, 1))
        base += L
    al = gaussian_filter1d(np.array(al), 1.2); ax, ay = zip(*ANCH); al = al + np.interp(km, ax, np.array(ay) - np.interp(ax, km, al)); o = np.stack([km, al]); np.save(f, o); return o
PR = profile()
def hud_base():
    w, h = 560, 190; im = panel(w, h, alpha=205, r=20, bar=None); d = ImageDraw.Draw(im); x = 24 + PR[0] / PR[0][-1] * (w - 48); y = 172 - (PR[1] - 1500) / 1500 * 62
    d.polygon([(24, 176)] + list(zip(x, y)) + [(w - 24, 176)], fill=(46, 108, 150, 150)); d.line(list(zip(x, y)), fill=(190, 222, 240, 230), width=2); return im, x, y
HUDB = None
_ts = {}
def tsp(s, size, w="ExtraBold", fill=WHITE):
    k = (s, size, w, fill)
    if k not in _ts: _ts[k] = Sprite(text_sprite(s, size, w, fill), 0, 0, 0, dy=0, dur=.01)
    return _ts[k]
def put(fr, sp, x, y, k=1.0):
    sp.x, sp.y = int(x), int(y); sp.draw(fr, 9, k)
def draw_hud(fr, km, alt, k):
    global HUDB
    if HUDB is None: im, x, y = hud_base(); HUDB = (Sprite(im, 0, 0, 0, dy=0, dur=.01), x, y)
    sp, x, y = HUDB; X, Y = 1310, 742; put(fr, sp, X, Y, k)
    if k < .5: return
    i = int(np.searchsorted(PR[0], km)); i = min(i, len(x) - 1)
    pts = np.array([[X + a, Y + b] for a, b in zip(x[:i + 1], y[:i + 1])], np.float32)
    if len(pts) > 1: cv2.polylines(fr, [np.int32(pts * 8)], False, (72, 200, 255), 4, cv2.LINE_AA, 3)
    c = (int(X + x[i]), int(Y + y[i])); cv2.circle(fr, c, 11, (255, 255, 255), -1, cv2.LINE_AA); cv2.circle(fr, c, 7, (44, 44, 222), -1, cv2.LINE_AA)
    put(fr, tsp("एयरपोर्ट से", 26, "SemiBold", ICE), X + 8, Y + 6); put(fr, tsp(f"{int(round(km)):,} किमी", 46, "ExtraBold", GOLD), X + 8, Y + 34)
    put(fr, tsp("ऊँचाई", 26, "SemiBold", ICE), X + 300, Y + 6); put(fr, tsp(f"{int(round(alt / 10) * 10):,} मी", 46, "ExtraBold", WHITE), X + 300, Y + 34)
_veh = {}
def vehimg(kind):
    """white pin with a small vehicle, drawn 4x and reduced"""
    k = 4; im = Image.new("RGBA", (132 * k, 124 * k), (0, 0, 0, 0)); d = ImageDraw.Draw(im); S = lambda *v: tuple(int(q * k) for q in v)
    d.polygon([S(52, 88), S(80, 88), S(66, 122)], fill=(255, 255, 255, 255)); d.rounded_rectangle(S(4, 8, 128, 94), 34 * k, fill=(255, 255, 255, 255)); d.rounded_rectangle(S(10, 14, 122, 88), 28 * k, fill=(11, 36, 58, 255))
    if kind == "car":
        d.rounded_rectangle(S(20, 46, 112, 70), 9 * k, fill=(255, 184, 46, 255)); d.polygon([S(34, 48), S(44, 27), S(82, 27), S(98, 48)], fill=(255, 184, 46, 255)); d.polygon([S(41, 46), S(48, 32), S(62, 32), S(62, 46)], fill=(190, 230, 242, 255)); d.polygon([S(67, 46), S(67, 32), S(79, 32), S(90, 46)], fill=(190, 230, 242, 255))
        d.rounded_rectangle(S(46, 20, 78, 27), 3 * k, fill=(224, 48, 72, 255)); d.ellipse(S(104, 50, 112, 58), fill=(255, 255, 255, 255))
        for x in (40, 92): d.ellipse(S(x - 11, 58, x + 11, 80), fill=(20, 24, 24, 255)); d.ellipse(S(x - 5, 64, x + 5, 74), fill=(230, 230, 230, 255))
    if kind == "gond":
        d.line(S(66, 14, 66, 34), fill=(255, 255, 255, 255), width=4 * k); d.rounded_rectangle(S(34, 32, 98, 78), 11 * k, fill=(255, 184, 46, 255)); d.rounded_rectangle(S(41, 39, 62, 59), 4 * k, fill=(190, 230, 242, 255)); d.rounded_rectangle(S(70, 39, 91, 59), 4 * k, fill=(190, 230, 242, 255)); d.rectangle(S(34, 65, 98, 70), fill=(224, 48, 72, 255))
    if kind == "train":
        d.rounded_rectangle(S(20, 28, 100, 72), 6 * k, fill=(255, 255, 255, 255)); d.polygon([S(92, 28), S(104, 32), S(116, 58), S(116, 72), S(92, 72)], fill=(255, 255, 255, 255)); d.rectangle(S(20, 52, 116, 61), fill=(42, 111, 208, 255))
        for x in (26, 44, 62): d.rectangle(S(x, 34, x + 13, 46), fill=(20, 40, 70, 255))
        d.polygon([S(84, 34), S(99, 34), S(107, 48), S(84, 48)], fill=(20, 40, 70, 255)); d.rectangle(S(16, 76, 118, 80), fill=(127, 224, 255, 255))
    return im
def VEH(kind, f):
    q = round(max(-1, min(1, f)) * 6) / 6; q = q if abs(q) > .1 else .17
    if (kind, q) not in _veh:
        im = vehimg(kind).resize((132, 124), Image.LANCZOS); w = max(16, int(132 * abs(q))); im = im.resize((w, 124), Image.LANCZOS); im = im if q > 0 else im.transpose(Image.FLIP_LEFT_RIGHT); _veh[(kind, q)] = Sprite(im, 0, 0, 0, dy=0, dur=.01)
    return _veh[(kind, q)]
def daycard(s):
    """big opening card over the flight: day number, route, facts"""
    c = s["day"]; t0 = s["t"] + .15; out = []
    if c.get("n"): out.append(Sprite(pill(c["n"], 58, RED, WHITE, "ExtraBold", 34, 14), 110, 300, t0, dx=-60, dy=0))
    sz = fit(c["title"], 128, 1500, "ExtraBold"); out.append(Sprite(text_sprite(c["title"], sz, "ExtraBold"), 88, 400, t0 + .12, dx=-80, dy=0, dur=.5)); x = 110
    for j, (a, b) in enumerate(c.get("facts", [])):
        w = int(max(width(a, 30, "SemiBold"), width(b, 48, "ExtraBold"))) + 64; im = panel(w, 128, alpha=225, r=18); d = ImageDraw.Draw(im); draw_text(d, 34, 46, a, 30, "SemiBold", ICE); draw_text(d, 34, 102, b, 48, "ExtraBold", GOLD); out.append(Sprite(im, x, 640, t0 + .35 + .14 * j, dy=50)); x += w + 22
    return out
def lab_sprite(n, sub, big):
    ts = 40 if big else 32; ss = 25; w = int(max(width(n, ts, "ExtraBold"), width(sub or "", ss, "SemiBold"))) + 44; h = int(ts * 1.5 + (ss * 1.45 if sub else 0)) + 14; im = canvas(w, h); d = ImageDraw.Draw(im)
    d.rounded_rectangle((0, 0, w - 1, h - 1), 14, fill=NAVY + (222,)); d.rounded_rectangle((0, h - 6, w - 1, h - 1), 3, fill=GOLD + (255,)); draw_text(d, (w - width(n, ts, "ExtraBold")) / 2, ts * 1.12 + 4, n, ts, "ExtraBold", WHITE)
    if sub: draw_text(d, (w - width(sub, ss, "SemiBold")) / 2, ts * 1.12 + ss * 1.5 + 6, sub, ss, "SemiBold", GOLD)
    return Sprite(im, 0, 0, 0, dy=0, dur=.01), w, h
_g = (np.arange(256) / 255.) ** .90; GRADE = np.clip((_g + .16 * (_g - .5) * 4 * _g * (1 - _g) * 1.6 - .012) * 255, 0, 255).astype(np.uint8); NLUT = np.clip((_g ** .80) * 1.12 * 255, 0, 255).astype(np.uint8)
def fly_frames(k, times=None):
    s = SHOTS[k]; f0, f1 = round(s["t"] * FPS), round(s["end"] * FPS); n = f1 - f0; Ls = s["end"] - s["t"]
    for l in s.get("labels", []):
        if l.get("cueat"): l["u0"] = (l["cueat"] - s["t"]) / Ls
    for o in s.get("over", []):
        if o.get("cueat"): o["dt"] = o["cueat"] - s["t"]
    sc_ = dict(s["scene"]); g = sc_.pop("geo"); look = sc_.pop("look", "day")
    rt = [(r[0], tuple(r[1]), r[2], r[3]) for r in s.get("routes", [])]
    if s.get("prog"): rt.append((s["prog"]["leg"], tuple(s["prog"].get("col", ROUTE)), 1, s["prog"].get("wd", 3.0)))
    labs = s.get("labels", []); pts = []; base = TR.Scene(g, look, **sc_)
    rng = np.random.default_rng(k)
    cp = campath(s, base, n)
    for l in labs:
        ll = P[l["at"]] if isinstance(l["at"], str) else l["at"]; x, y = base.xy(*ll); D0 = np.median(np.hypot(cp[:, 0] - x, cp[:, 1] - y)); hgt = l.get("h", .055) * D0 / base.ex; pts += [(ll[0], ll[1], 0), (ll[0], ll[1], hgt)]
    sc = TR.Scene(g, look, routes=rt, pts=pts, **sc_); pr = sc.proc(W, H); L = [lab_sprite(l["name"], l.get("sub"), l.get("big", True)) for l in labs]; vis = np.zeros(len(labs)); up_ = np.zeros(len(labs))
    leg = Leg(s["prog"]["leg"], sc) if s.get("prog") else None
    ov = (daycard(s) if s.get("day") else []) + [q for o in s.get("over", []) for q in OV[o["kind"]]({**o, "t": s["t"] + o.get("dt", 0)})] + o_label(s); tcard = s["t"] + (CARD + .5 if s.get("day") else 0)
    hd = header_sprites("x") + daystrip(s); caps = [(a, b, x) for a, b, x in CH if b > s["t"] and a < s["end"]]; cs = {}
    cr = Sprite(text_sprite(s.get("credit", "असली ऊँचाई और सैटेलाइट डेटा पर 3D एनिमेशन, Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), Terrain Tiles (AWS), OpenStreetMap contributors"), 18, "SemiBold", (230, 230, 230)), 0, 1048, 0, dy=0, dur=.01); cr.x = W - cr.pre.shape[1] + 0
    an = s.get("anim", {}); A = lambda key, d, u: (lambda v: v if not isinstance(v, list) else catmull(v, u)[0])(an.get(key, d))
    fl = range(n) if times is None else [min(n - 1, max(0, round(x * FPS) - f0)) for x in times]
    for f in fl:
        u = f / max(1, n - 1); t = (f0 + f) / FPS; c = cp[f].copy(); q = A("quake", 0, u)
        if q > 0: j = rng.normal(size=3) * q; c[3] += j[0]; c[4] += j[1]; c[5] += j[2]
        pg = prog_at(s, u); fr, lv = TR.frame(pr, [*c, t * .6, pg, A("snow", 0, u), A("water", -1e4, u), A("cloud", 1 if sc_.get("cloud") else 0, u)], W, H, len(pts))
        fr = cv2.LUT(cv2.multiply(fr, VIG, scale=1 / 255), NLUT if look == "night" else GRADE)
        if look != "night": gy = cv2.cvtColor(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR); fr = cv2.addWeighted(fr, 1.16, gy, -.16, 0)
        car = None
        if leg is not None and (pg < .999 or s.get("keepcar")) and not s.get("nocar"): cx_, cy_ = leg.at(pg); car = project(c, cx_, cy_, sc.altm(cx_, cy_, 1) * sc.ex)
        if s.get("dim"): fr = cv2.multiply(fr, SIDE, scale=1 / 255)
        kc = ease((t - tcard) / .5) if s.get("day") else ease((t - s["t"]) / .4)
        for i, l in enumerate(labs):
            a, b = lv[2 * i], lv[2 * i + 1]; on = b[2] > .5 and 40 < b[0] < W - 40 and 30 < b[1] < 900 and l.get("u0", 0) <= u <= l.get("u1", 2); vis[i] += ((1.0 if on else 0) - vis[i]) * (.16 if times is None else 1)
            if vis[i] < .04 or a[0] < -1e5: continue
            kk = vis[i] * (kc if s.get("day") else 1); sp, w, h = L[i]
            if kk > .5: cv2.line(fr, (int(a[0] * 8), int(a[1] * 8)), (int(b[0] * 8), int(b[1] * 8)), (72, 200, 255), 3, cv2.LINE_AA, 3); cv2.circle(fr, (int(a[0]), int(a[1])), 7, (255, 255, 255), -1, cv2.LINE_AA)
            hit = car and abs(car[0] - b[0]) < w / 2 + 70 and b[1] > car[1] - 138 and b[1] - h < car[1]; tg = max(0., b[1] - (car[1] - 142)) if hit else 0.; up_[i] += (tg - up_[i]) * (.14 if times is None else 1); Yb = b[1] - up_[i]
            if up_[i] > 2 and kk > .5: cv2.line(fr, (int(b[0] * 8), int(b[1] * 8)), (int(b[0] * 8), int(Yb * 8)), (72, 200, 255), 3, cv2.LINE_AA, 3)
            put(fr, sp, min(max(b[0] - w / 2 + l.get('dx', 0), 24), W - w - 24), max(Yb - h, 96), kk)
        if leg is not None and (pg < .999 or s.get("keepcar")) and not s.get("nocar"):
            x, y = leg.at(pg); z = sc.altm(x, y, 1) * sc.ex; r = project(c, x, y, z)
            if r and 0 < r[0] < W and 0 < r[1] < H:
                ph = .5 + .5 * math.sin(t * 6); cc = (int(r[0] * 8), int(r[1] * 8)); o = fr.copy(); cv2.circle(o, cc, int((18 + 12 * ph) * 8), (46, 184, 255), -1, cv2.LINE_AA, 3); fr = cv2.addWeighted(o, .42, fr, .58, 0); cv2.circle(fr, cc, 9 * 8, (255, 255, 255), -1, cv2.LINE_AA, 3)
                x2, y2 = leg.at(min(1, pg + .06)); r2 = project(c, x2, y2, sc.altm(x2, y2, 1) * sc.ex); dxv = (r2[0] - r[0]) if r2 else 0; s["_ft"] = (1.0 if dxv > 0 else -1.0) if "_ft" not in s or abs(dxv) > 26 else s["_ft"]; s["_fl"] = s.get("_fl", s["_ft"]) + (s["_ft"] - s.get("_fl", s["_ft"])) * (.3 if times is None else 1)
                veh = VEH(s.get("veh", "car"), s["_fl"]); put(fr, veh, r[0] - veh.pre.shape[1] / 2, r[1] - veh.pre.shape[0] - 6 + 2.2 * math.sin(t * 9), kc if s.get("day") else 1)
        if s.get("hud"):
            a, b = s["hud"]; km = a + (b - a) * pg; draw_hud(fr, km, float(np.interp(km, PR[0], PR[1])), kc)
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
def c_rope(s, k):
    """Chicham before 2017: a box on a rope over the gorge."""
    sc = TR.Scene("kaza", "gold", ex=1.5, snl=5000, sna=.2, cloud=[3900, .2]); pr = sc.proc(W, H); far, _ = TR.frame(pr, [*sc.orbit(78.0, 32.36, 12500, 3300, 318, 2000), 46, 3, 1, 0, -1e4, 1], W, H, 0); pr.stdin.close(); far = cv2.GaussianBlur(cv2.addWeighted(far, .82, np.full_like(far, 190), .18, 0), (0, 0), 2.2)
    m = np.zeros((H, W), np.uint8); r = np.random.default_rng(2)
    def edge(x0, x1, sgn):
        y = np.arange(470, H + 40, 6.); q = (y - 470) / 610; n = gaussian_filter1d(r.normal(size=len(y)), 1.2) * 13 + gaussian_filter1d(r.normal(size=len(y)), 7) * 60; n -= n[0]; return list(zip(x0 + (x1 - x0) * q ** .75 + sgn * n, y))
    L, R_ = edge(640, 860, 1), edge(1290, 1050, 1); cv2.fillPoly(m, [np.int32([(-5, 452), (300, 440), (640, 470)] + L + [(-5, H + 40)])], 255, cv2.LINE_AA); cv2.fillPoly(m, [np.int32([(W + 5, 430), (1600, 450), (1290, 470)] + R_ + [(W + 5, H + 40)])], 255, cv2.LINE_AA)
    cl = rock(W, H, 4, (78, 116, 160)); back = rock(W, H, 11, (92, 104, 124)); xx = np.arange(W, dtype=np.float32)[None]; yv = np.arange(H, dtype=np.float32)[:, None]
    g = np.clip((yv - 455) / 26, 0, 1); dk = 1 - .62 * np.clip((yv - 470) / 600, 0, 1); bg = far.astype(np.float32); bk = back.astype(np.float32) * (dk * .62)[..., None] + np.array([70, 48, 34]) * .5; bg = bg * (1 - g[..., None]) + bk * g[..., None]
    rv = np.zeros((H, W), np.float32); cv2.fillPoly(rv, [np.int32([(905, 900), (1000, 900), (1085, 1085), (800, 1085)])], 1.0, cv2.LINE_AA); rv = cv2.GaussianBlur(rv, (0, 0), 5); f = nz(W, H, (70, 160), 5); bg = bg * (1 - rv[..., None]) + (np.array([168, 132, 78])[None, None] * (.7 + .7 * f[..., None])) * rv[..., None]
    a = m[..., None] / 255.; dist = cv2.distanceTransform((m > 127).astype(np.uint8), cv2.DIST_L2, 3); rim = np.clip(1 - dist / 46, 0, 1); lit = np.where(xx > 965, 1.18, .74); sh = (1 - .5 * np.clip((yv - 480) / 640, 0, 1)) * (1 + rim * np.where(yv < 640, .35, .05)) * np.where(rim > 0, lit, 1.0)
    bg = np.clip(bg * (1 - a) + cl * sh[..., None] * a, 0, 255).astype(np.uint8); bg = cv2.multiply(bg, VIG, scale=1 / 255)
    A_, B_ = (600, 400), (1330, 400); T2 = s["items"][0]["at"] if s.get("items") else 1e9
    def draw(t):
        fr = bg.copy(); u = ease((t - s["t"] - .2) / max(1, min(T2, s["end"]) - s["t"] - .6)); kb = ease((t - T2) / .8)
        for q in (A_, B_): cv2.line(fr, (q[0], q[1] - 40), (q[0], 480), (40, 60, 90), 16, cv2.LINE_AA)
        sag = lambda x: 360 + 70 * (1 - ((x - 965) / 365) ** 2); px = [(x, sag(x)) for x in range(600, 1331, 10)]; cv2.polylines(fr, [np.int32(np.array(px) * 8)], False, (30, 30, 34), 5, cv2.LINE_AA, 3)
        x = 660 + 600 * u; y = sag(x); a = .06 * math.sin(t * 3.1); c, z = math.cos(a), math.sin(a); rot = lambda X, Y: (int((x + X * c - Y * z) * 8), int((y + X * z + Y * c) * 8))
        for sx in (-34, 34): cv2.line(fr, rot(0, 0), rot(sx, 62), (30, 30, 34), 4, cv2.LINE_AA, 3)
        cv2.circle(fr, rot(-14, 70), 13 * 8, (40, 44, 60), -1, cv2.LINE_AA, 3); cv2.fillPoly(fr, [np.int32([rot(-34, 112), rot(-28, 84), (rot(0, 80)), rot(4, 112)])], (60, 40, 150), cv2.LINE_AA, 3)
        cv2.fillPoly(fr, [np.int32([rot(-44, 96), rot(44, 96), rot(40, 146), rot(-40, 146)])], (52, 96, 150), cv2.LINE_AA, 3); cv2.polylines(fr, [np.int32([rot(-44, 96), rot(44, 96), rot(40, 146), rot(-40, 146)])], True, (24, 44, 76), 4, cv2.LINE_AA, 3); cv2.line(fr, rot(-42, 120), rot(42, 120), (24, 44, 76), 3, cv2.LINE_AA, 3)
        return fr
    return draw
def c_sleep(s, k):
    """altitude slept at each night: items [{cue, n, name, v, col}]"""
    im = load_bg(s["bgp"])[:H, :W]; im = cv2.GaussianBlur(cv2.resize(im, (W // 8, H // 8)), (0, 0), 3); bg = cv2.convertScaleAbs(cv2.resize(im, (W, H)), alpha=.30); bg = cv2.add(bg, np.full_like(bg, (18, 9, 4)))
    X = lambda i: 170 + i * 280; Y = lambda v: int(870 - (v - 1900) / 2500 * 600)
    for v in (2000, 2500, 3000, 3500, 4000): cv2.line(bg, (110, Y(v)), (1810, Y(v)), (90, 70, 52), 1); put(bg, tsp(f"{v:,}", 24, "SemiBold", (170, 190, 215)), 18, Y(v) - 28)
    cv2.line(bg, (110, Y(3000)), (1810, Y(3000)), (72, 200, 255), 3); it = s["items"]
    def draw(t):
        fr = bg.copy()
        for i, r in enumerate(it):
            q = ease((t - r["at"]) / .5)
            if q <= 0: continue
            x = X(r.get("x", i)); y1, y0 = Y(r["v"]), 870; y = int(y0 + (y1 - y0) * q); c = {"red": (44, 44, 222), "gold": (72, 200, 255), "ice": (255, 220, 160), "green": (120, 190, 60)}[r.get("col", "ice")]
            cv2.rectangle(fr, (x, y), (x + 176, y0), (58, 34, 16), -1); cv2.rectangle(fr, (x, y), (x + 176, y + 10), c, -1); 
            if q > .9:
                sp = tsp(f"{r['v']:,}", 44, "ExtraBold", GOLD if r.get("col") != "red" else (255, 120, 110)); put(fr, sp, x + 88 - sp.pre.shape[1] / 2, y - 74); sp = tsp(r["name"], 32, "ExtraBold"); put(fr, sp, x + 88 - sp.pre.shape[1] / 2, y0 - 100); sp = tsp(r["n"], 25, "SemiBold", ICE); put(fr, sp, x + 88 - sp.pre.shape[1] / 2, y0 - 52)
                if r.get("d"): sp = tsp(r["d"], 34, "ExtraBold", (255, 170, 90) if r.get("warn") else (120, 230, 160)); put(fr, sp, x + 88 - sp.pre.shape[1] / 2, y + 16)
        return fr
    return draw
CUSTOM = {"rope": c_rope, "sleep": c_sleep}
def custom_frames(k, times=None):
    s = SHOTS[k]; f0, f1 = round(s["t"] * FPS), round(s["end"] * FPS); draw = CUSTOM[s["kind"]](s, k); caps = [(a, b, x) for a, b, x in CH if b > s["t"] and a < s["end"]]; cs = {}; hd = header_sprites("x") + daystrip(s)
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

def c_hf(s, k):
    """full-frame HyperFrames animation, one file per shot"""
    n = round(s["end"] * FPS) - round(s["t"] * FPS); p = f"{EP}/hf/{s['id']}.mp4"; st = {"f": -1, "pr": None, "im": None}
    if not os.path.isfile(p): bl = np.full((H, W, 3), (38, 46, 10), np.uint8); put(bl, tsp("HF " + s["id"], 90), 300, 400); return lambda t: bl.copy()
    def draw(t):
        i = max(0, round(t * FPS) - round(s["t"] * FPS))
        if st["pr"] is None or i < st["f"] or i > st["f"] + 60:
            if st["pr"]: st["pr"].kill()
            st["pr"] = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", str(max(0, i / FPS)), "-i", p, "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], stdout=subprocess.PIPE); st["f"] = i - 1
        while st["f"] < i:
            b = st["pr"].stdout.read(W * H * 3); st["f"] += 1
            if len(b) == W * H * 3: st["im"] = np.frombuffer(b, np.uint8).reshape(H, W, 3)
        return st["im"].copy()
    return draw
CUSTOM["hf"] = c_hf

def c_tunnel(s, k):
    """driving through a road tunnel: lights rush past, then daylight at the end"""
    w, h = 960, 540; X, Y = np.meshgrid(np.arange(w, dtype=np.float32) - 480, np.arange(h, dtype=np.float32) - 236); road = Y > 0
    a = np.abs(X) / 1.32; up = np.where(Y < 0, -Y, 0); rr = (a ** 2.6 + up ** 2.6) ** (1 / 2.6); yr = np.maximum(Y, .1) * 1.75; wall = np.where(road & (yr > a), yr, rr); rr = np.maximum(wall, 2.0); Z = 520 / rr; fog = np.exp(-Z * .030); isroad = road & (yr >= a); lx = X / np.maximum(Y, .5)
    th = np.arctan2(up, X); lamp = np.exp(-((np.abs(th - math.pi / 2) - .42) / .05) ** 2) * (~isroad); strip = np.exp(-((np.abs(th) - .30) / .03) ** 2) * (~isroad) + np.exp(-((np.abs(th - math.pi) - .30) / .03) ** 2) * (~isroad)
    n = fbmtex(); Ls = s["end"] - s["t"]
    def draw(t):
        u = (t - s["t"]); v = 62 * u; zz = Z + v
        on = (np.mod(zz, 9.0) < 4.2).astype(np.float32); near = .20 + .80 * np.exp(-((np.mod(zz, 9.0) - 2.1) / 2.6) ** 2)
        tex = n[(np.mod(zz * 12, 512)).astype(int), (np.mod(th * 90, 512)).astype(int)]
        base = np.where(isroad, .115 + .03 * tex, .30 + .10 * tex) * near * fog; rib = (np.mod(zz, 18.0) < .5) & ~isroad; base = np.where(rib, base * .5, base)
        im = np.stack([base * .62, base * .86, base * 1.12], -1); L = (lamp * on * fog * 1.9)[..., None] * np.array([.62, .90, 1.15], np.float32); im = im + L
        im += (strip * fog * (np.mod(zz, 6) < 3) * .9)[..., None] * np.array([.35, .85, .40], np.float32)
        cl = (np.abs(lx) < .035) & isroad & (np.mod(zz, 7) < 3.4); ed = (np.abs(np.abs(lx) - 1.05) < .04) & isroad; im += ((cl * .85 + ed * .6) * fog)[..., None].astype(np.float32) * np.array([.80, .95, 1.0], np.float32)
        im += np.exp(-((X / 150) ** 2 + ((Y - 150) / 70) ** 2))[..., None] * .10 * isroad[..., None]
        e = ease((u - (Ls - 1.7)) / 1.7); R_ = 3 + 900 * e ** 3.2; d = np.sqrt((X / 1.25) ** 2 + (Y + 8) ** 2); g = 1 / (1 + np.exp((d - R_) / (3 + R_ * .10))); hal = np.exp(-d / (30 + R_ * 1.2)) * (.25 + .75 * e); im = im * (1 - g[..., None]) + g[..., None] * np.array([1.0, .98, .95]) + hal[..., None] * np.array([.55, .50, .46])
        o = cv2.resize((np.clip(im, 0, 1) ** .78 * 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_CUBIC); bl = cv2.resize(cv2.GaussianBlur(cv2.resize(o, (480, 270)), (0, 0), 7), (W, H)); return cv2.addWeighted(o, 1, bl, .38, 0)
    return draw
def fbmtex():
    r = np.random.default_rng(5); o = np.zeros((512, 512), np.float32)
    for q, a in ((8, .5), (24, .3), (80, .2)): o += cv2.resize(r.random((q, q)).astype(np.float32), (512, 512), interpolation=cv2.INTER_CUBIC) * a
    return o
CUSTOM["tunnel"] = c_tunnel
