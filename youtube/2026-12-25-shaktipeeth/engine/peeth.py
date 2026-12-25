# ---- the 51 peeths: map tour, falling light, constellation of the goddess, special scenes (runs inside film.py) ----
import devi as DV
# n: (place, region, limb, devi, bhairav, lat, lon, note, short label)
PE = {
1:("हिंगलाज","बलूचिस्तान, पाकिस्तान","ब्रह्मरंध्र (सिर का शिखर)","कोट्टरी","भीमलोचन",25.514,65.515,"","हिंगलाज"),
2:("कश्मीर, अमरनाथ","जम्मू-कश्मीर","कंठ","महामाया","त्रिसंध्येश्वर",34.215,75.501,"","अमरनाथ"),
3:("ज्वालामुखी, कांगड़ा","हिमाचल प्रदेश","जीभ","सिद्धिदा","उन्मत्त",31.876,76.324,"","ज्वालामुखी"),
4:("जालंधर, देवी तालाब","पंजाब","बायाँ वक्ष","त्रिपुरमालिनी","भीषण",31.339,75.578,"","जालंधर"),
5:("कुरुक्षेत्र","हरियाणा","टखना","सावित्री","स्थाणु",29.98,76.83,"","कुरुक्षेत्र"),
6:("श्रीपर्वत","लद्दाख","दाईं कनपटी","श्रीसुंदरी","सुंदरानंद",34.15,77.58,"अंग और जगह पर मतभेद","श्रीपर्वत"),
7:("मानस, मानसरोवर","तिब्बत","दायाँ हाथ","दाक्षायणी","अमर",30.66,81.45,"","मानसरोवर"),
8:("गुह्येश्वरी, काठमांडू","नेपाल","दोनों घुटने","महामाया","कपाली",27.711,85.353,"","काठमांडू"),
9:("गंडकी, मुक्तिनाथ","नेपाल","दायाँ गाल","गंडकी चंडी","चक्रपाणि",28.817,83.872,"","मुक्तिनाथ"),
10:("मिथिला","नेपाल-बिहार सीमा","बायाँ कंधा","उमा","महोदर",26.73,85.92,"सही जगह पर तीन दावे","मिथिला"),
11:("वृंदावन, कात्यायनी","उत्तर प्रदेश","केश","उमा","भूतेश",27.58,77.70,"","वृंदावन"),
12:("काशी, विशालाक्षी","उत्तर प्रदेश","कान का कुंडल","विशालाक्षी","कालभैरव",25.309,83.011,"","काशी"),
13:("प्रयागराज, ललिता","उत्तर प्रदेश","हाथ की उँगलियाँ","ललिता","भव",25.44,81.87,"","प्रयागराज"),
14:("रामगिरि, चित्रकूट","उत्तर प्रदेश","दायाँ वक्ष","शिवानी","चंड",25.18,80.86,"","चित्रकूट"),
15:("पंचसागर","जगह आज तक पक्की नहीं","नीचे के दाँत","वाराही","महारुद्र",None,None,"जगह अज्ञात","पंचसागर"),
16:("हरसिद्धि, उज्जैन","मध्य प्रदेश","कोहनी","मंगलचंडिका","कपिलांबर",23.18,75.62,"","हरसिद्धि"),
17:("भैरव पर्वत, उज्जैन","मध्य प्रदेश","ऊपर का होंठ","अवंती","लंबकर्ण",23.30,75.95,"कुछ मत: गिरनार","भैरव पर्वत"),
18:("शोण, अमरकंटक","मध्य प्रदेश","दायाँ नितंब","नर्मदा","भद्रसेन",22.67,81.75,"","अमरकंटक"),
19:("कालमाधव","अमरकंटक के पास (मान्यता)","बायाँ नितंब","काली","असितांग",22.95,81.35,"जगह पक्की नहीं","कालमाधव"),
20:("प्रभास, सोमनाथ","गुजरात","उदर","चंद्रभागा","वक्रतुंड",20.95,70.45,"","प्रभास"),
21:("पुष्कर","राजस्थान","कलाइयाँ","गायत्री","सर्वानंद",26.49,74.55,"","पुष्कर"),
22:("विराटनगर, जयपुर","राजस्थान","पैर की उँगलियाँ","अंबिका","अमृत",27.45,76.18,"","विराटनगर"),
23:("नासिक, जनस्थान","महाराष्ट्र","ठोड़ी","भ्रामरी","विकृताक्ष",19.99,73.79,"","नासिक"),
24:("करवीर, कोल्हापुर","महाराष्ट्र","तीनों नेत्र","महिषमर्दिनी","क्रोधीश",16.695,74.223,"","कोल्हापुर"),
25:("श्रीशैलम","आंध्र प्रदेश","गर्दन","महालक्ष्मी","संवरानंद",16.074,78.868,"","श्रीशैलम"),
26:("गोदावरी तट","आंध्र प्रदेश","बायाँ गाल","विश्वेशी","दंडपाणि",17.0,81.78,"","गोदावरी तट"),
27:("कांचीपुरम","तमिलनाडु","अस्थियाँ","देवगर्भा","रुरु",12.84,79.70,"कुछ मत: कंकालीतला, बंगाल","कांचीपुरम"),
28:("कन्याकुमारी","तमिलनाडु","पीठ","शर्वाणी","निमिष",8.12,77.62,"","कन्याकुमारी"),
29:("शुचींद्रम","तमिलनाडु","ऊपर के दाँत","नारायणी","संहार",8.30,77.36,"","शुचींद्रम"),
30:("रत्नावली","तमिलनाडु या बंगाल","दायाँ कंधा","कुमारी","शिव",13.1,80.1,"दो मत","रत्नावली"),
31:("लंका, नैनातिवु","श्रीलंका","पायल","इंद्राक्षी","राक्षसेश्वर",9.619,79.774,"","नैनातिवु"),
32:("विरजा / विमला","ओडिशा","नाभि","विमला","जगन्नाथ",20.83,86.34,"जाजपुर या पुरी","जाजपुर"),
33:("वैद्यनाथ, देवघर","झारखंड","हृदय","जयदुर्गा","वैद्यनाथ",24.492,86.70,"","देवघर"),
34:("किरीट","मुर्शिदाबाद, बंगाल","मुकुट","विमला","संवर्त",24.19,88.21,"","किरीट"),
35:("बहुला, केतुग्राम","बंगाल","बायीं भुजा","बहुला","भीरुक",23.70,88.04,"","बहुला"),
36:("कालीघाट, कोलकाता","बंगाल","दाएँ पैर की उँगलियाँ","कालिका","नकुलीश",22.520,88.342,"","कालीघाट"),
37:("वक्रेश्वर","बीरभूम, बंगाल","भौंहों के बीच","महिषमर्दिनी","वक्रनाथ",23.88,87.37,"","वक्रेश्वर"),
38:("नलहाटी","बीरभूम, बंगाल","नली की हड्डी","कालिका","योगीश",24.29,87.83,"","नलहाटी"),
39:("अट्टहास","लाभपुर, बंगाल","नीचे का होंठ","फुल्लरा","विश्वेश",23.83,87.80,"","अट्टहास"),
40:("नंदीपुर","सैंथिया, बंगाल","गले का हार","नंदिनी","नंदिकेश्वर",23.95,87.68,"","नंदीपुर"),
41:("कालीपीठ","बंगाल","सिर","जयदुर्गा","क्रोधीश",23.75,88.28,"","कालीपीठ"),
42:("विभाष, तमलुक","बंगाल","बायाँ टखना","कपालिनी","सर्वानंद",22.29,87.92,"","विभाष"),
43:("त्रिस्रोता, जलपाईगुड़ी","बंगाल","बायाँ पैर","भ्रामरी","ईश्वर",26.56,88.65,"","त्रिस्रोता"),
44:("युगाद्या, क्षीरग्राम","बंगाल","दाएँ पैर का अँगूठा","युगाद्या","क्षीरखंडक",23.55,87.95,"","क्षीरग्राम"),
45:("कामाख्या","गुवाहाटी, असम","योनि","कामाख्या","उमानंद",26.166,91.705,"","कामाख्या"),
46:("जयंती, नर्तियांग","मेघालय","बाईं जंघा","जयंती","क्रमदीश्वर",25.567,92.209,"","जयंती"),
47:("त्रिपुर सुंदरी, उदयपुर","त्रिपुरा","दायाँ पैर","त्रिपुरसुंदरी","त्रिपुरेश",23.509,91.50,"","त्रिपुर सुंदरी"),
48:("सुगंधा, शिकारपुर","बांग्लादेश","नाक","सुनंदा","त्र्यंबक",22.84,90.25,"","सुगंधा"),
49:("करतोया, भवानीपुर","बांग्लादेश","बाईं कनपटी","अपर्णा","वामन",24.60,89.35,"अंग पर मतभेद","करतोया"),
50:("चट्टल, सीताकुंड","चटगाँव, बांग्लादेश","दायीं भुजा","भवानी","चंद्रशेखर",22.634,91.684,"","चटगाँव"),
51:("यशोरेश्वरी","सातखीरा, बांग्लादेश","हथेली","यशोरेश्वरी","चंड",22.31,89.10,"","यशोरेश्वरी")}
assert len(PE) == 51
LL = {n: ((p[6], p[5]) if p[5] else (79.6, 24.3)) for n, p in PE.items()}
GB = (70, 190, 255)     # gold, b g r
def peeth_card(n):
    p = PE[n]; pl, rg, limb, dv, bh = p[:5]; ts = fit(pl, 60, 640, "ExtraBold"); ls = fit(limb, 58, 560, "ExtraBold"); s3 = f"देवी {dv}   भैरव {bh}"
    w = int(max(width(pl, ts, "ExtraBold") + 36 + width(rg, 30, "SemiBold"), width("गिरा:  ", 34, "SemiBold") + width(limb, ls, "ExtraBold"), width(s3, 34, "SemiBold"))) + 236; w = max(w, 760); h = 238
    im = panel(w, h, alpha=226, r=22); d = ImageDraw.Draw(im); d.ellipse((34, 46, 176, 188), fill=GOLD + (255,)); d.ellipse((42, 54, 168, 180), outline=NAVY + (255,), width=3); t = str(n); draw_text(d, 105 - width(t, 74, "ExtraBold") / 2, 144, t, 74, "ExtraBold", INK)
    x = draw_text(d, 206, 78, pl, ts, "ExtraBold", WHITE); draw_text(d, x + 22, 76, rg, 30, "SemiBold", ICE)
    x = draw_text(d, 206, 150, "अंग:", 34, "SemiBold", ICE); draw_text(d, x + 18, 152, limb, ls, "ExtraBold", GOLD); draw_text(d, 206, 208, s3, 34, "SemiBold", WHITE)
    if p[7]:
        q = pill(p[7], 26, RED, WHITE, "Bold", 16, 6); o = canvas(w, h + 34); o.alpha_composite(im, (0, 34)); o.alpha_composite(q, (w - q.width - 22, 8)); return o, 34
    return im, 0
FH = 452    # small constellation height
def devi_panel():
    im = panel(312, 560, alpha=222, r=22, bar=None); return Sprite(im, 1576, 108, 0, dy=0, dur=.01)
def star_small(n): x, y = DV.star_xy(n, FH); return 1576 + 156 - int(FH * .6 * 1.12) / 2 + x, 124 + y
def glow_add(fr, L, k=1.0):
    """L: half-size uint8 light layer"""
    G1 = cv2.GaussianBlur(L, (0, 0), 2.2); q = cv2.resize(L, (W // 8, H // 8), interpolation=cv2.INTER_AREA); G2 = cv2.resize(cv2.GaussianBlur(q, (0, 0), 3.2), (W // 2, H // 2)); S = cv2.add(cv2.add(L, cv2.convertScaleAbs(G1, alpha=1.1)), cv2.convertScaleAbs(G2, alpha=2.4))
    return cv2.add(fr, cv2.convertScaleAbs(cv2.resize(S, (W, H), interpolation=cv2.INTER_LINEAR), alpha=k))
P8 = lambda x, y: (int(x * 4), int(y * 4))       # full-res px -> half-res fixed point (3 bits)
def beam(L, a, b, wd, col, k):
    """light column a (ground) -> b (top), fading upward; coordinates full-res"""
    n = 14
    for i in range(n):
        u, v = i / n, (i + 1) / n; f = (1 - u) ** 1.4 * k; c = tuple(int(q * f) for q in col); cv2.line(L, P8(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u), P8(a[0] + (b[0] - a[0]) * v, a[1] + (b[1] - a[1]) * v), c, max(1, int(wd * (1 - .5 * u))), cv2.LINE_AA, 3)
def tour_cam(s, sc, n):
    """camera path over the timed stops"""
    it = [] if s.get("nogo") else s["items"]; base = s.get("start"); K = []
    for q in it: lo, la = q.get("ll") or LL[q["n"]]; K.append((q["at"], *sc.xy(lo, la), math.log(q.get("D", s.get("D", 620)) * 1e3), q.get("az", s.get("az", 0)), q.get("pit", s.get("pit", 44))))
    if base: K.insert(0, (s["t"] - 9, *sc.xy(*base[:2]), math.log(base[2] * 1e3), base[3] if len(base) > 3 else 0, base[4] if len(base) > 4 else 50))
    FN = 0
    if s.get("final"): f = s["final"]; FN = 1; K.append((s["t"] + f[0], *sc.xy(*f[1:3]), math.log(f[3] * 1e3), f[4], f[5]))
    f0 = round(s["t"] * FPS); out = []
    for f in range(n):
        t = (f0 + f) / FPS; v = np.array(K[0][1:], float)
        for a, b in zip(K, K[1:]):
            gap = b[0] - a[0]; t1 = b[0] + s.get("late", .35); t0 = max(t1 - s.get("mv", 1.7), a[0] + (s.get("late", .35) if a is not K[0] or not base else -99)); 
            if base and a is K[0]: t0 = max(t0, s["t"] - .2)
            if FN and b is K[-1]: t0, t1 = max(a[0], s["t"] - .2), b[0]
            u = soft((t - t0) / max(.3, t1 - t0)); A_, B_ = np.array(a[1:], float), np.array(b[1:], float)
            if u <= 0: break
            q = A_ + (B_ - A_) * u; dist = math.hypot(*(B_ - A_)[:2]); q[2] += min(.55, .55 * dist / math.exp(max(A_[2], B_[2]))) * math.sin(math.pi * u); v = q
        x, y, lD, az, pit = v; D = math.exp(lD) * (1 - .05 * min(1, (t - s["t"]) / 12)); a = math.radians(az + s.get("drift", 1.1) * (t - s["t"])); p = math.radians(pit); h = D * math.sin(p); d = D * math.cos(p); out.append([x - math.sin(a) * d, y + math.cos(a) * d, h + 9e4, x, y, 2e4, 44, D])
    return np.array(out)
BSH = np.repeat(((1 - .66 * np.clip((np.arange(W, dtype=np.float32) - 980) / 330, 0, 1))[None] * 255 * np.ones((H, 1))).astype(np.uint8)[..., None], 3, 2)
def cnt_sprite(n, sub):
    w = int(max(width(n, 92, "ExtraBold"), width(sub, 36, "SemiBold"))) + 56; im = panel(w, 172, alpha=228, r=18, bar=None); d = ImageDraw.Draw(im); draw_text(d, (w - width(n, 92, "ExtraBold")) / 2, 96, n, 92, "ExtraBold", GOLD); draw_text(d, (w - width(sub, 36, "SemiBold")) / 2, 148, sub, 36, "SemiBold", WHITE); return Sprite(im, 0, 0, 0, dy=0, dur=.01), w, 172
def tour_frames(k, times=None):
    s = SHOTS[k]; f0, f1 = round(s["t"] * FPS), round(s["end"] * FPS); n = f1 - f0; sc = TR.Scene("map", "map", ex=s.get("ex", 9), snl=9900, sna=0, det=0); cp = tour_cam(s, sc, n); pr = sc.proc(W, H)
    it = [q for q in s["items"] if q.get("n")]; new = {q["n"]: q["at"] for q in it if q.get("card", True)}; old = list(range(1, s.get("lit", 0) + 1)); new = {m: (s["t"] - 5 if s.get("re") else a) for m, a in new.items()}; new = {} if s.get("bond") else new; pos = {m: (*sc.xy(*LL[m]), sc.alt(*LL[m]) * sc.ex) for m in PE}
    rain = s.get("rain"); rng = np.random.default_rng(5); 
    if rain: ordr = list(rng.permutation(np.arange(1, 52))); RT_ = {int(m): s["t"] + rain[0] + (rain[1] - rain[0]) * (i / 50) ** .8 for i, m in enumerate(ordr)}; sky = {m: (rng.normal() * 9e4, rng.normal() * 9e4) for m in PE}
    cards = {}; caps = [(a, b, x) for a, b, x in CH if b > s["t"] and a < s["end"]]; cs = {}; hd = header_sprites("x"); showp = s.get("panel", True); pan = devi_panel() if showp else None; cnt = {}
    ov = [q for o in s.get("over", []) for q in OV[o["kind"]]({**o, "t": s["t"] + o.get("dt", 0)})] + o_label(s); chd = (s["t"] + CARD - .1) if s.get("card_t") is not None and PART[s["ch"]]["card"] else 0; cdo = o_card(s) if chd else []; TG = [(cnt_sprite(l["name"], l.get("sub")), sc.xy(*l["ll"]), l["at"], l) for l in s.get("cnt", [])]
    cr = Sprite(text_sprite(s.get("credit", "असली ऊँचाई के डेटा पर 3D नक्शा, सीमाएँ नहीं दिखाई गईं, Terrain Tiles (AWS), Sentinel-2 cloudless 2016 by EOX (CC BY 4.0)"), 18, "SemiBold", (230, 230, 230)), 0, 1048, 0, dy=0, dur=.01); cr.x = W - cr.pre.shape[1]
    bond = s.get("bond"); 
    if bond: BH = 900; BX = 1250; FIG = {}; bxy = {m: (BX + DV.star_xy(m, BH)[0], 60 + DV.star_xy(m, BH)[1]) for m in PE}
    if bond: m_ = DV.draw_figure(BH // 2, 1.0, 2.6); fig = np.clip(m_[..., None] * np.array(GB, np.float32), 0, 255).astype(np.uint8)
    for f in (range(n) if times is None else [min(n - 1, max(0, round(x * FPS) - f0)) for x in times]):
        t = (f0 + f) / FPS; c = cp[f]; D = c[7]; fr, _ = TR.frame(pr, [*c[:7], t * .6, 1, 0, -1e4, 0], W, H, 0); fr = cv2.LUT(cv2.multiply(fr, VIG, scale=1 / 255), GRADE); L = np.zeros((H // 2, W // 2, 3), np.uint8); nums = []; cur = None
        for m in PE:
            x, y, z = pos[m]
            if rain:
                ta = RT_[m]
                if t < ta - 1.1: continue
                if t < ta:   # falling shard: straight streak from high above
                    u = 1 - (ta - t) / 1.1; hx, hy = sky[m]; P_ = lambda q: project(c, x + hx * (1 - q), y + hy * (1 - q), z + 1.1e6 * (1 - q ** 1.5)); a, b = P_(u), P_(max(0, u - .16))
                    if a and b: cv2.line(L, P8(*a[:2]), P8(*b[:2]), (40, 110, 170), 3, cv2.LINE_AA, 3); cv2.circle(L, P8(*a[:2]), 9, (170, 225, 255), -1, cv2.LINE_AA, 3)
                    continue
                age = t - ta
            elif m in new and t < new[m] + .02:
                ta = new[m]
                if t > ta - .5:
                    u = 1 - (ta - t) / .5; a = project(c, x, y, z + D * .75 * (1 - u ** 1.6)); b = project(c, x, y, z + D * .75 * (1 - max(0, u - .3) ** 1.6))
                    if a and b: cv2.line(L, P8(*a[:2]), P8(*b[:2]), (60, 140, 200), 4, cv2.LINE_AA, 3); cv2.circle(L, P8(*a[:2]), 14, (190, 235, 255), -1, cv2.LINE_AA, 3)
                continue
            elif m in new: age = t - new[m]
            elif m in old: age = 99
            else: continue
            g = project(c, x, y, z)
            if not g or not (-200 < g[0] < W + 200 and -100 < g[1] < H + 400): continue
            nxt = [v for v in new.values() if v > new.get(m, 0)]; act = (m in new) and (not nxt or t < min(nxt)); hgt = D * (.26 if act else .035 if D > 9e5 else .05); tp = project(c, x, y, z + hgt * min(1, age * 3)); pu = .85 + .15 * math.sin(t * 3 + m)
            if m == 15 and act and not rain:   # place unknown: a searching ring instead of a pillar
                R = [project(c, x + math.cos(a) * D * .16 * (1 + .1 * math.sin(t * 2)), y + math.sin(a) * D * .16, z) for a in np.linspace(0, 6.283, 49)]
                if all(R): cv2.polylines(L, [np.int32([P8(*q[:2]) for q in R])], True, (60, 60, 210), 3, cv2.LINE_AA, 3); sp = tsp("?", 120, "ExtraBold", GOLD); put(fr, sp, g[0] - sp.pre.shape[1] / 2, g[1] - 150, min(1, age * 2))
                continue
            if tp: beam(L, g, tp, 9 if act else 3, GB, (1.0 if act else .55) * pu)
            cv2.circle(L, P8(*g[:2]), int((26 if act else 11) * pu), (150, 225, 255) if act else (60, 160, 225), -1, cv2.LINE_AA, 3)
            if age < 1.6:
                for dl in (0, .3):
                    q = (age - dl) / 1.2
                    if 0 < q < 1:
                        r = D * (.02 + .20 * q ** .6) * (.5 if rain else 1); R = [project(c, x + math.cos(a) * r, y + math.sin(a) * r, z) for a in np.linspace(0, 6.283, 41)]
                        if all(R): v = (1 - q) ** 1.5; cv2.polylines(L, [np.int32([P8(*q_[:2]) for q_ in R])], True, tuple(int(e * v) for e in GB), 2, cv2.LINE_AA, 3)
            if act and tp and not rain: cur = (m, tp, age)
            elif D < 7.5e5 and not rain and not bond: nums.append((m, g))
        fr = glow_add(fr, L, s.get("glow", .9))
        for m, g in nums: sp = tsp(str(m), 24, "ExtraBold", (255, 236, 190)); put(fr, sp, g[0] - sp.pre.shape[1] / 2, g[1] + 6, .9)
        if cur and not bond:
            m, tp, age = cur; q = ("L", m)
            if q not in cards: cards[q] = lab_sprite(PE[m][8], None, True)
            sp, w, h = cards[q]; put(fr, sp, tp[0] - w / 2, tp[1] - h, ease(age / .35))
        for (sp, w, h), (x, y), tt, l in TG:
            if t > tt: g = project(c, x, y, 2e4 + D * l.get("h", .10)); g0 = project(c, x, y, 1e4); kk = ease((t - tt) / .35); kk > .5 and cv2.line(fr, (int(g0[0]), int(g0[1])), (int(g[0]), int(g[1])), (72, 200, 255), 3, cv2.LINE_AA); put(fr, sp, g[0] - w / 2, g[1] - h, kk)
        if showp and not bond:
            done = [m for m in PE if m in old or (m in new and t > new[m] + .75)]; pan.draw(fr, 1); L2 = np.zeros((H // 2, W // 2, 3), np.uint8)
            for m in done: x, y = star_small(m); ag = t - new[m] - .75 if m in new else 9; r = 2.3 + 5 * math.exp(-ag * 3); cv2.circle(L2, P8(x, y), int(r * 4), (150, 215, 255), -1, cv2.LINE_AA, 3)
            for m, ta in new.items():
                u = (t - ta - .1) / .65
                if 0 < u < 1:
                    g = project(c, *pos[m][:2], pos[m][2] + D * .2) if m != 15 else project(c, *pos[m]); x1, y1 = star_small(m)
                    for j in range(7): v = soft(max(0, u - j * .035)); X = g[0] + (x1 - g[0]) * v; Y = g[1] + (y1 - g[1]) * v - 130 * math.sin(math.pi * v); e = 1 - j / 7; cv2.circle(L2, P8(X, Y), int(16 * e), (int(130 * e), int(210 * e), int(255 * e)), -1, cv2.LINE_AA, 3)
            fr = glow_add(fr, L2, .8); k_ = len(done); sp = tsp(f"{k_} / 51", 50, "ExtraBold", GOLD); put(fr, sp, 1576 + 156 - sp.pre.shape[1] / 2, 582)
        if bond:
            kk = ease((t - s["t"]) / .8); fr = cv2.multiply(fr, BSH, scale=1 / 255); L2 = np.zeros((H // 2, W // 2, 3), np.uint8); h_, w_ = fig.shape[:2]; x0, y0 = BX // 2, 30; w_ = min(w_, W // 2 - x0); L2[y0:y0 + h_, x0:x0 + w_] = cv2.convertScaleAbs(fig[:, :w_], alpha=.62 * kk)
            for m in PE: x, y = bxy[m]; cv2.circle(L2, P8(x, y), 14, (120, 190, 230), -1, cv2.LINE_AA, 3)
            for q in s["items"]:
                if q.get("n") and q.get("txt") and t > q["at"]:
                    m = q["n"]; u = ease((t - q["at"]) / .55); g = project(c, *pos[m]); x, y = bxy[m]; cv2.circle(L2, P8(x, y), 40, (190, 235, 255), -1, cv2.LINE_AA, 3); pts = [(x + (g[0] - x) * v, y + (g[1] - y) * v - 90 * math.sin(math.pi * v)) for v in np.linspace(0, u, 30)]; cv2.polylines(L2, [np.int32([P8(*p) for p in pts])], False, (70, 160, 225), 2, cv2.LINE_AA, 3); beam(L2, g, (g[0], g[1] - 120), 6, GB, u)
            fr = glow_add(fr, L2, .8)
            for q in s["items"]:
                if q.get("txt") and t > q["at"]:
                    m = q["n"]; g = project(c, *pos[m]); key = ("B", m)
                    if key not in cards: cards[key] = lab_sprite(q["txt"], q["sub"], True)
                    sp, w, h = cards[key]; put(fr, sp, g[0] - w / 2 + q.get("dx", 0), g[1] - h - 40 + q.get("dy", 0), ease((t - q["at"] - .3) / .4))
        if s.get("cards", True) and not bond and not rain:
            for q in it:
                m = q["n"]; nx = [o["at"] for o in it if o["at"] > q["at"]]; e_ = min(nx + [q["at"] + q.get("hold", 99), s["end"]])
                if q["at"] - .05 <= t < e_ and q.get("card", True):
                    if m not in cards: cards[m] = peeth_card(m)
                    im, off = cards[m]
                    if not isinstance(im, Sprite): im = Sprite(im, 70, 706 - off, q["at"] - .05, dx=-70, dy=0, dur=.4); cards[m] = (im, off)
                    im.draw(fr, t, min(1, (e_ - t) / .15))
        cr.draw(fr, 9); ko = min(1.0, max(0.0, (s["end"] - t) / .18))
        for sp in ov: sp.draw(fr, t, ko)
        if t < chd + .3:
            for sp in cdo: sp.draw(fr, t, min(1, max(0, (chd + .3 - t) / .3)))
        for sp in (hd[1:] if t < chd else hd): sp.draw(fr, 1)
        for a, b, x in caps:
            if a <= t < b:
                if x not in cs: cs[x] = cap_sprite(x)
                cs[x].draw(fr, 1); break
        if k and not s.get("soft"): fr = trans(fr, t - s["t"])
        yield fr
    pr.stdin.close(); pr.wait()
