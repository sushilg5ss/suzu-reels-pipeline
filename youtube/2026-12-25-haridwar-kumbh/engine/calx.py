# ---- 2027 calendar with the bathing days, helper cards (runs inside film.py after special.py) ----
import calendar as _cal
MN = {1: "जनवरी", 2: "फ़रवरी", 3: "मार्च", 4: "अप्रैल"}
EV = {(1,14):("मकर संक्रांति",0),(2,6):("मौनी अमावस्या",0),(2,11):("बसंत पंचमी",0),(2,20):("माघ पूर्णिमा",0),(3,6):("महाशिवरात्रि",1),(3,8):("सोमवती अमावस्या",1),(3,15):("देव डोली स्नान",1),
      (4,7):("नव संवत्सर",0),(4,14):("मेष संक्रांति (मुख्य)",1),(4,15):("राम नवमी",0),(4,20):("चैत्र पूर्णिमा",0)}
PX, PY, PW, PH, PG = 60, 128, 435, 800, 20
def cal_cell(m, d):
    f = (_cal.monthrange(2027, m)[0] + 1) % 7; q = f + d - 1; return PX + (m - 1) * (PW + PG) + 34 + (q % 7) * 61, PY + 178 + (q // 7) * 62
def cal_panel():
    im = canvas(W, H); dr = ImageDraw.Draw(im)
    for m in range(1, 5):
        x = PX + (m - 1) * (PW + PG); dr.rounded_rectangle((x, PY, x + PW - 1, PY + PH - 1), 26, fill=NAVY + (238,)); dr.rounded_rectangle((x, PY, x + PW - 1, PY + 82), 26, fill=(28, 58, 104, 255)); dr.rectangle((x, PY + 50, x + PW - 1, PY + 82), fill=(28, 58, 104, 255))
        t = f"{MN[m]} 2027"; draw_text(dr, x + (PW - width(t, 48, "ExtraBold")) / 2, PY + 60, t, 48, "ExtraBold", WHITE)
        for i, w in enumerate(("र", "सो", "मं", "बु", "गु", "शु", "श")): draw_text(dr, x + 34 + i * 61 - width(w, 28, "SemiBold") / 2 + 1, PY + 124, w, 28, "SemiBold", (255, 150, 130) if i == 0 else ICE)
        for d in range(1, _cal.monthrange(2027, m)[1] + 1): cx, cy = cal_cell(m, d); t = str(d); draw_text(dr, cx - width(t, 32, "Bold") / 2, cy + 11, t, 32, "Bold", (214, 222, 236))
    return im
def cal_day(m, d, col, fg):
    im = canvas(64, 64); dr = ImageDraw.Draw(im); dr.ellipse((3, 3, 60, 60), fill=col + (255,)); t = str(d); draw_text(dr, 32 - width(t, 34, "ExtraBold") / 2, 44, t, 34, "ExtraBold", fg); return im
def cal_line(m, d):
    n, big = EV[(m, d)]; im = canvas(PW - 24, 62); dr = ImageDraw.Draw(im); dr.rounded_rectangle((0, 0, PW - 25, 57), 12, fill=((150, 24, 24) if big else (60, 48, 12)) + (255,)); dr.rounded_rectangle((0, 0, 58, 57), 12, fill=(RED if big else GOLD) + (255,))
    t = str(d); draw_text(dr, 29 - width(t, 32, "ExtraBold") / 2, 41, t, 32, "ExtraBold", WHITE if big else INK); s = fit(n, 33, PW - 100, "ExtraBold"); draw_text(dr, 70, 40, n, s, "ExtraBold", WHITE); return im
def c_cal(s, k):
    """items [{cue, d:[m,d]} | {cue, q:[[m,a,b],..]}], lit [[m,d],..] already on, zoom [[u,cx,cy,z],..]"""
    bg = _dimbg({**s, "bg": s.get("bg", "k01")}, k, .42); lay = []; order = sorted(EV); rows = {}
    for m, d in order: rows[(m, d)] = sum(1 for q in order if q[0] == m and q < (m, d))
    st = Sprite(cal_panel(), 0, 0, s["t"] - (0 if s.get("lit") or s.get("cont") else -.05), dy=0 if s.get("cont") else 40, dur=.01 if s.get("cont") else .5)
    def add(m, d, at):
        big = EV[(m, d)][1]; cx, cy = cal_cell(m, d); lay.append((at, Sprite(cal_day(m, d, RED if big else GOLD, WHITE if big else INK), cx - 32, cy - 32, at, dy=-34, dur=.35), (cx, cy, big))); lay.append((at, Sprite(cal_line(m, d), PX + (m - 1) * (PW + PG) + 12, PY + 552 + rows[(m, d)] * 60, at + .1, dx=-30, dy=0, dur=.35), None))
    for m, d in s.get("lit", []): add(m, d, -9)
    for it in s.get("items", []):
        if "d" in it: add(*it["d"], it["at"])
        for m, a, b in it.get("q", []):
            for d in range(a, b + 1): cx, cy = cal_cell(m, d); lay.append((it["at"], Sprite(cal_day(m, d, GREEN, WHITE), cx - 32, cy - 32, it["at"] + (d - a) * .12, dy=-34, dur=.35), None))
        for m, a, b in it.get("q", []):
            im = canvas(PW - 24, 62); dr = ImageDraw.Draw(im); dr.rounded_rectangle((0, 0, PW - 25, 57), 12, fill=(16, 92, 52, 255)); w_ = f"{a} से {b}: कम भीड़"; draw_text(dr, 20, 40, w_, 33, "ExtraBold", WHITE); lay.append((it["at"], Sprite(im, PX + (m - 1) * (PW + PG) + 12, PY + 552 + 3 * 60, it["at"] + .3, dx=-30, dy=0, dur=.35), None))
    Lk = s["end"] - s["t"]; keys = s.get("zoom", [[0, .5, .5, 1.0], [1, .5, .5, 1.0]])
    def draw(t):
        fr = bg.copy(); st.draw(fr, t)
        for at, sp, c in lay:
            sp.draw(fr, t)
            if c and 0 < t - at < 1.1: q = (t - at) / 1.1; o = fr.copy(); cv2.circle(o, (c[0], c[1]), int(30 + 70 * q), (90, 90, 255) if c[2] else (72, 200, 255), 6, cv2.LINE_AA); fr = cv2.addWeighted(o, .9 * (1 - q), fr, 1 - .9 * (1 - q), 0)
        u = min(1, max(0, (t - s["t"]) / Lk)); x, y, z = catmull(keys, u)
        if z > 1.002: x = min(max(x * W, W / 2 / z), W - W / 2 / z); y = min(max(y * H, H / 2 / z), H - H / 2 / z); fr = cv2.warpAffine(fr, np.float32([[z, 0, W / 2 - z * x], [0, z, H / 2 - z * y]]), (W, H), flags=cv2.INTER_LINEAR)
        if s.get("focus"):
            e = ease((t - s["t"] - s.get("foc0", .2)) / .6)
            for m in range(1, 5):
                if m not in s["focus"]: x = PX + (m - 1) * (PW + PG); fr[PY:PY + PH, x:x + PW] = cv2.convertScaleAbs(fr[PY:PY + PH, x:x + PW], alpha=1 - .62 * e)
        return fr
    return draw
CUSTOM["cal"] = c_cal
def o_warn(s):
    """red warning strip: text, sub"""
    t = s["t"] + .1; ts = fit(s["text"], 74, 1500, "ExtraBold"); w = int(max(width(s["text"], ts, "ExtraBold"), width(s.get("sub", ""), 40, "SemiBold"))) + 210; im = canvas(w, 200); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, w - 1, 199), 26, fill=(168, 22, 22, 240))
    d.polygon([(90, 44), (152, 154), (28, 154)], fill=GOLD + (255,)); d.line((90, 84, 90, 118), fill=INK, width=12); d.ellipse((83, 128, 97, 142), fill=INK); draw_text(d, 176, 96, s["text"], ts, "ExtraBold", WHITE)
    if s.get("sub"): draw_text(d, 178, 160, s["sub"], 40, "SemiBold", (255, 226, 150))
    return [Sprite(im, 80, s.get("y", 712), t, dx=-80, dy=0, dur=.45)]
def o_num(s):
    """mistake number: big round number + text"""
    t = s["t"] + .1; ts = fit(s["text"], 74, 1300, "ExtraBold"); w = int(max(width(s["text"], ts, "ExtraBold"), width(s.get("sub", ""), 40, "SemiBold"))) + 260; im = panel(w, 200, alpha=232, bar=None); d = ImageDraw.Draw(im); d.ellipse((22, 22, 178, 178), fill=RED + (255,)); draw_text(d, 100 - width(s["n"], 110, "ExtraBold") / 2, 139, s["n"], 110, "ExtraBold", WHITE)
    draw_text(d, 206, 96 if s.get("sub") else 124, s["text"], ts, "ExtraBold", WHITE)
    if s.get("sub"): draw_text(d, 208, 160, s["sub"], 40, "SemiBold", GOLD)
    return [Sprite(im, 80, 712, t, dx=-80, dy=0, dur=.45)]
OV.update(warn=o_warn, num=o_num)
