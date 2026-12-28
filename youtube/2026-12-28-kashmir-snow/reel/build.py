R=lambda s,a,b,c=1:(s.replace(a,b) if a in s else (_ for _ in ()).throw(SystemExit("NOT FOUND "+a[:70])))
f=open("../film.py").read().split('if __name__ == "__main__":')[0]
f=R(f,"W, H, FPS = 1920, 1080, 25","W, H, FPS = 1080, 1920, 25")
import re
f=re.sub(r"GAP, LEAD, TAIL, CARD = [^#]*#","GAP, LEAD, TAIL, CARD = 0.0, 0.12, 1.2, 2.6      #",f)
f=R(f,'SHOTS.append({"ch": N - 1, "t": VEND - 0.2, "kind": "end", "bg": ep["end_bg"]})',"")
f=R(f,"g *= 1 - 0.55 * np.clip((yy - 780) / 300, 0, 1) ** 1.2; g *= 1 - 0.38 * np.clip((170 - yy) / 170, 0, 1)","g *= 1 - 0.44 * np.clip((yy - 1200) / 560, 0, 1) ** 1.1; g *= 1 - 0.46 * np.clip((600 - yy) / 520, 0, 1)")
f=R(f,'exec(open("/home/claude/ksh/fly.py").read())','exec(open("/home/claude/ksh/tr/fly_v.py").read())')
f=f.replace('AT = json.load(open(f"{EP}/at.json")) if os.path.isfile(f"{EP}/at.json") else {}','PH="/home/claude/ksh/ep"; AT = {}').replace('COM = json.load(open(f"{EP}/com.json")) if os.path.isfile(f"{EP}/com.json") else {}','COM = {}')
f=f.replace('f"{EP}/com/{n}.jpg"','f"{PH}/com/{n}.jpg"').replace('f"{EP}/img/{n}.jpg"','f"{PH}/img/{n}.jpg"')
f+='\nexec(open("/home/claude/ksh/tr/over.py").read())\n'
open("film_v.py","w").write(f)
y=open("../fly.py").read()
s=open("/home/claude/spiti/fly_v.py").read();assert "FK = 1.5" in s
i=y.index("o = np.array(out)");print(y[i-40:i+60])
y=R(y,"o = np.array(out)","o = np.array(out); o[:, 6] = np.degrees(2 * np.arctan(np.tan(np.radians(o[:, 6]) / 2) * 1.5))")
i=y.index('    cr = Sprite(text_sprite(s.get("credit", "असली');j=y.index("\n",i);y=y[:i]+'    cr = credit_v(s.get("credit", "3D: Sentinel-2 cloudless 2016 by EOX (CC BY 4.0), Terrain Tiles, OpenStreetMap"))'+y[j:]
y=R(y,"t = (f0 + f) / FPS; c = cp[f].copy()","t = (f0 + f) / FPS; NOW[0] = t; c = cp[f].copy()")
y=R(y,"40 < b[0] < W - 40 and 30 < b[1] < 900","40 < b[0] < W - 40 and 470 < b[1] < 1232")
y=R(y,"min(max(b[0] - w / 2, 24)","min(max(b[0] - w / 2 + l.get('dx', 0), 24)")
y=R(y,"max(Yb - h, 96)","max(Yb - h, 470)")
i=y.index('cr = Sprite(text_sprite(s.get("credit", "प्रतीकात्मक');j=y.index("\n",i);y=y[:i]+'cr = credit_v(s.get("credit", "प्रतीकात्मक एनिमेशन"))'+y[j:]
y=R(y,"        t = f / FPS; fr = draw(t)\n","        t = f / FPS; NOW[0] = t; fr = draw(t)\n")
y=R(y,"w, h = 960, 540; X, Y = np.meshgrid(np.arange(w, dtype=np.float32) - 480, np.arange(h, dtype=np.float32) - 236)","w, h = 540, 960; X, Y = np.meshgrid(np.arange(w, dtype=np.float32) - 270, np.arange(h, dtype=np.float32) - 450)")
y=R(y,"cv2.resize(o, (480, 270))","cv2.resize(o, (270, 480))")
y=R(y,"if k == 0 and t < .8: fr = cv2.convertScaleAbs(fr, alpha=ease(t / .8))","pass")
y=R(y,"ts = 40 if big else 32; ss = 25","ts = 46 if big else 34; ss = 30")
open("fly_v.py","w").write(y)
o=open("/home/claude/spiti/vert_over.py").read()
o=R(o,'l = ep["hook"][1]; z = fit(l, 60, 900','l = ep["small"]; z = fit(l, 60, 900')
o=R(o,"fr = cv2.multiply(fr, VIG, scale=1 / 255)\n        cr.draw","fr = cv2.multiply(fr, VIG, scale=1 / 255)\n        cr.draw") if False else o
o=o.replace("/home/claude/spiti/ep/thumb_a.jpg","/home/claude/ksh/ep/thumb-a.jpg").replace('pill("15:40"','pill("9:48"')
i=o.index("def yt_card(s):");j=o.index("def load_v(n):")
o=o[:i]+'''def yt_card(s):
    out = []; t = s["t"]; T = {q["k"]: q["at"] for q in s["items"]}; th = Image.open("/home/claude/ksh/ep/thumb-a.jpg").convert("RGBA").resize((960, 540), Image.LANCZOS); m = Image.new("L", th.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, 959, 539), 30, fill=255); th.putalpha(m)
    fr = canvas(984, 564); ImageDraw.Draw(fr).rounded_rectangle((0, 0, 983, 563), 38, fill=(255, 255, 255, 255)); fr.alpha_composite(th, (12, 12)); d = ImageDraw.Draw(fr); d.rounded_rectangle((418, 226, 566, 334), 30, fill=(230, 33, 33, 255)); d.polygon([(470, 250), (470, 310), (524, 280)], fill=(255, 255, 255, 255)); dr = pill("9:48", 36, INK, WHITE, "Bold", 16, 5); fr.alpha_composite(dr, (984 - dr.width - 30, 564 - dr.height - 30))
    a = text_sprite("पूरा वीडियो यहाँ देखो", 100, "ExtraBold"); a2 = text_sprite("जाएँ या रुकें, रिफ़ंड, मदद के नंबर", 58, "Bold", GOLD)
    b = canvas(900, 128); d = ImageDraw.Draw(b); d.rounded_rectangle((0, 0, 899, 127), 64, fill=WHITE + (255,)); d.ellipse((44, 34, 88, 78), outline=(90, 90, 90, 255), width=8); d.line((82, 74, 104, 98), fill=(90, 90, 90, 255), width=9); draw_text(d, 136, 86, "Suzu Travels", 66, "ExtraBold", INK); d.rounded_rectangle((740, 28, 856, 100), 22, fill=(230, 33, 33, 255)); d.polygon([(782, 46), (782, 82), (818, 64)], fill=WHITE + (255,))
    l = pill("लिंक डिस्क्रिप्शन में है", 70, RED, WHITE, "ExtraBold", 44, 18)
    return [Sprite(a, (W - a.width) // 2, 270, t, dy=30), Sprite(a2, (W - a2.width) // 2, 420, t + .15, dy=30), Sprite(fr, 48, 540, t + .08, dy=80, dur=.5), Sprite(b, 90, 1122, T["ch"], dy=40), Sprite(l, (W - l.width) // 2, 1430, T["link"], dy=40)]
'''+o[j:]
o=o.replace("im = canvas(tw, 122); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, tw - 1, 121), 20, fill=(0, 0, 0, 175))","im = canvas(tw, 122); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, tw - 1, 121), 20, fill=(8, 24, 46, 215))")
o+='''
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
'''
open("over.py","w").write(o)

o=open("over.py").read()
o=R(o,'cr = credit_v(credit(s["bg"]))','cr = credit_v(credit(s["bg"])); fp = pill("पुरानी फ़ाइल फ़ोटो", 28, (56, 68, 92), WHITE, "Bold", 20, 7); hd = hd + ([Sprite(fp, W - fp.width - 40, 128, 0, dy=0, dur=.01)] if kind == "photo" else [])')
open("over.py","w").write(o)
