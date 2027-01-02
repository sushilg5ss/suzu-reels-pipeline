#!/usr/bin/env python3
"""Builds the HyperFrames composition (hf/index.html) for the Jaisalmer 'living fort' reel.
Everything drawn with code: desert sky, dunes, the fort on its hill with lit windows, no photos, no AI images."""
import json, html, pathlib

EP = pathlib.Path(__file__).parent
words = [w for w in json.load(open(EP / "words.json")) if not w["text"].startswith("[")]
VO = 62.64
DUR = 64.2

S = [
    ("hook", 0.0, 6.9),
    ("name", 6.9, 10.45),
    ("year", 10.45, 16.3),
    ("people", 16.3, 26.55),
    ("walls", 26.55, 32.55),
    ("gold", 32.55, 37.05),
    ("temples", 37.05, 40.55),
    ("film", 40.55, 43.95),
    ("unesco", 43.95, 49.0),
    ("warn", 49.0, 55.7),
    ("cta", 55.7, VO),
    ("end", VO, DUR),
]
CUTS = [a for _, a, _ in S]

# ---------- captions: up to 3 words, break on punctuation
chunks, cur = [], []
for w in words:
    if w["text"] == "—":
        continue
    cur.append(w)
    if len(cur) == 3 or w["text"].endswith(("!", "।", "?", ",", "…", "—")):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
cap_html, cap_js = [], []
for i, c in enumerate(chunks):
    st = c[0]["start"]
    en = chunks[i + 1][0]["start"] if i + 1 < len(chunks) else c[-1]["end"] + 0.3
    en = min(en, VO)
    spans = []
    for j, w in enumerate(c):
        txt = html.escape(w["text"].replace("—", "").replace('"', "").strip())
        if not txt: continue
        spans.append(f'<span class="cw" id="cw{i}_{j}">{txt}</span>')
        cap_js.append(f'tl.set("#cw{i}_{j}",{{color:"#FFD23F",scale:1.08}},{w["start"]:.2f});'
                      f'tl.set("#cw{i}_{j}",{{color:"#ffffff",scale:1}},{w["end"]+0.05:.2f});')
    cap_html.append(f'<div class="cap clip" data-track-kind="captions" id="cap{i}" data-start="{st:.2f}" data-duration="{en-st:.2f}">{" ".join(spans)}</div>')
    cap_js.append(f'tl.fromTo("#cap{i}",{{y:24,opacity:0}},{{y:0,opacity:1,duration:0.18,ease:"back.out(2)"}},{st:.2f});')

def scene(name, inner):
    _, a, b = next(s for s in S if s[0] == name)
    return f'<section class="scene clip" id="sc_{name}" data-start="{a}" data-duration="{b-a:.2f}">{inner}</section>'

def rnd(seed):
    x = seed
    while True:
        x = (x * 1103515245 + 12345) & 0x7fffffff
        yield x / 0x7fffffff
R = rnd(11)

# ---------- sand dust, 3 depth layers
dust = ""
for layer, (n, smin, smax, op) in enumerate([(40, 2, 5, .35), (22, 6, 12, .45), (8, 18, 30, .25)]):
    for _ in range(n):
        s = smin + next(R) * (smax - smin)
        dust += (f'<i class="pt L{layer}" style="left:{next(R)*1080:.0f}px;top:{next(R)*1920:.0f}px;'
                 f'width:{s:.0f}px;height:{s:.0f}px;opacity:{op*(.5+next(R)):.2f}"></i>')
stars = "".join(f'<i class="star" style="left:{next(R)*1080:.0f}px;top:{next(R)*900:.0f}px;opacity:{.3+next(R)*.7:.2f}"></i>' for _ in range(60))

# ---------- the fort (stylised, not to scale): hill, bastioned wall, houses with windows, temple spires
def fort_svg():
    g = []
    # hill (Trikuta) in 3 tones + contact shadow
    g.append('<path d="M-40,1560 C120,1440 220,1330 330,1300 L760,1290 C860,1320 980,1430 1120,1560 Z" fill="url(#hillG)"/>')
    g.append('<path d="M-40,1560 C140,1470 260,1390 360,1370 L720,1365 C840,1390 960,1470 1120,1560 Z" fill="#5a2f14" opacity=".55"/>')
    # houses behind the wall
    x = 250
    wins = []
    wi = 0
    while x < 830:
        w = 40 + next(R) * 50; h = 60 + next(R) * 110
        top = 1130 - h
        tone = ["#c98a3e", "#b87833", "#d79b4c"][int(next(R) * 3)]
        g.append(f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="{h+40:.0f}" fill="{tone}"/>')
        g.append(f'<rect x="{x:.0f}" y="{top:.0f}" width="{w:.0f}" height="6" fill="#f2c27a" opacity=".8"/>')  # rim light
        g.append(f'<rect x="{x+w-8:.0f}" y="{top:.0f}" width="8" height="{h+40:.0f}" fill="#6b3a18" opacity=".45"/>')  # side shade
        # jharokha / windows
        for wy in range(int(top) + 18, 1120, 34):
            for wx in range(int(x) + 8, int(x + w) - 14, 20):
                if next(R) < .55:
                    wins.append(f'<rect class="win" id="w{wi}" x="{wx}" y="{wy}" width="10" height="16" rx="5" fill="#ffcf6b"/>')
                    wi += 1
        x += w + 2
    # temple spires (shikhara)
    for cx, hh in ((430, 150), (610, 190), (700, 130)):
        g.append(f'<path d="M{cx-34},1000 Q{cx-30},{1000-hh*.6} {cx},{1000-hh} Q{cx+30},{1000-hh*.6} {cx+34},1000 Z" fill="#d9a252"/>')
        g.append(f'<path d="M{cx},{1000-hh} Q{cx+30},{1000-hh*.6} {cx+34},1000 L{cx+8},1000 Z" fill="#8a4d1e" opacity=".5"/>')
        g.append(f'<rect x="{cx-3}" y="{1000-hh-26}" width="6" height="26" fill="#f4d28e"/>')
        g.append(f'<path class="flag" d="M{cx+3},{1000-hh-26} l34,8 l-34,8 z" fill="#e63946"/>')
    # wall with bastions
    g.append('<path d="M230,1330 L230,1140 L850,1140 L850,1330 Z" fill="url(#wallG)"/>')
    for k in range(230, 851, 12):
        g.append(f'<rect x="{k}" y="1128" width="7" height="14" fill="#e2ac5c"/>')  # merlons
    bast = []
    for bi, bx in enumerate(range(240, 851, 52)):
        bh = 165 + next(R) * 30
        bast.append(f'<g class="bast" id="b{bi}"><path d="M{bx-24},1330 L{bx-24},{1330-bh+24} Q{bx},{1330-bh-6} {bx+24},{1330-bh+24} L{bx+24},1330 Z" fill="url(#bastG)"/>'
                    f'<path d="M{bx+10},1330 L{bx+10},{1330-bh+14} Q{bx+20},{1330-bh+4} {bx+24},{1330-bh+24} L{bx+24},1330 Z" fill="#6e3a16" opacity=".5"/>'
                    f'<rect x="{bx-24}" y="{1330-bh+20}" width="48" height="5" fill="#f6cf86" opacity=".7"/></g>')
    # stone courses texture
    g.append('<rect x="230" y="1140" width="620" height="190" fill="url(#courses)" opacity=".5"/>')
    return "".join(g) + "".join(bast) + "".join(wins), wi
FORT, NWIN = fort_svg()

HTML = f"""<!doctype html>
<html lang="hi" data-resolution="portrait">
<head>
<meta charset="UTF-8"/><meta name="viewport" content="width=1080, height=1920"/>
<script src="assets/gsap.min.js"></script>
<style>
@font-face{{font-family:NotoX;src:url(assets/NotoSansDevanagari-ExtraBold.ttf);font-weight:800}}
@font-face{{font-family:NotoB;src:url(assets/NotoSansDevanagari-Bold.ttf);font-weight:700}}
@font-face{{font-family:NotoS;src:url(assets/NotoSansDevanagari-SemiBold.ttf);font-weight:600}}
@font-face{{font-family:InterBlack;src:url(assets/Inter-Black.otf)}}
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#0b0f24}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:NotoB,sans-serif;color:#fff}}
.clip{{position:absolute;inset:0}}
/* sky layers: blue hour -> day (tawny) -> golden sunset */
.sky{{position:absolute;inset:0}}
#skyN{{background:linear-gradient(180deg,#0a1030 0%,#1b2a5c 45%,#7a4a6a 78%,#e0875a 100%)}}
#skyD{{background:linear-gradient(180deg,#3d8fcf 0%,#8cc6e6 50%,#f1d9a6 100%);opacity:0}}
#skyG{{background:linear-gradient(180deg,#3a2466 0%,#c2456a 38%,#ff8a3d 66%,#ffd27a 100%);opacity:0}}
.star{{position:absolute;width:3px;height:3px;border-radius:50%;background:#fff}}
#sun{{position:absolute;left:700px;top:560px;width:220px;height:220px;border-radius:50%;background:radial-gradient(circle,#fff6d6 0%,#ffd27a 45%,rgba(255,170,80,0) 72%);opacity:0}}
#sunGlow{{position:absolute;left:410px;top:270px;width:800px;height:800px;border-radius:50%;background:radial-gradient(circle,rgba(255,190,110,.55) 0%,rgba(255,150,80,0) 65%);opacity:0}}
.blob{{position:absolute;border-radius:50%}}
#bl1{{width:1000px;height:1000px;left:-400px;top:-250px;background:radial-gradient(circle,rgba(255,130,50,.45) 0%,rgba(255,130,50,0) 68%)}}
#bl2{{width:900px;height:900px;right:-380px;top:600px;background:radial-gradient(circle,rgba(30,170,200,.38) 0%,rgba(30,170,200,0) 68%)}}
/* dunes, 3 depths (far = lighter / bluer = air) */
.dune{{position:absolute;left:-200px;width:1480px}}
#d1{{top:1240px;height:700px}} #d2{{top:1400px;height:600px}} #d3{{top:1560px;height:420px}}
#fortWrap{{position:absolute;inset:0;transform-origin:540px 1250px}}
#fortGold{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,190,80,0) 48%,rgba(255,176,60,.5) 62%,rgba(255,176,60,0) 80%);mix-blend-mode:overlay;opacity:0}}
.mist{{position:absolute;border-radius:50%}}
#m1{{width:1400px;height:300px;left:-200px;top:1330px;background:radial-gradient(50% 50% at 50% 50%,rgba(255,220,180,.35),rgba(255,220,180,0))}}
#m2{{width:1200px;height:260px;left:-100px;top:1470px;background:radial-gradient(50% 50% at 50% 50%,rgba(210,170,200,.28),rgba(210,170,200,0))}}
#rays{{position:absolute;left:-200px;top:200px;width:1500px;height:1300px;background:repeating-conic-gradient(from 200deg at 80% 30%,rgba(255,210,140,.10) 0deg 4deg,rgba(255,210,140,0) 4deg 11deg);opacity:0}}
.pt{{position:absolute;border-radius:50%;background:radial-gradient(circle,#ffe7bd 0%,rgba(255,220,170,0) 70%)}}
#grain{{position:absolute;inset:-40px;opacity:.12;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
#vig{{position:absolute;inset:0;background:radial-gradient(75% 60% at 50% 45%,transparent 55%,rgba(0,0,0,.7) 100%)}}
#grade{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(20,60,90,.18),rgba(255,140,50,.10));mix-blend-mode:soft-light}}
#leak{{position:absolute;width:1700px;height:460px;left:-300px;top:280px;background:radial-gradient(50% 50% at 50% 50%,rgba(255,170,80,.65),rgba(255,170,80,0));transform:rotate(-24deg);opacity:0}}
#panel{{position:absolute;inset:0;background:linear-gradient(180deg,rgba(8,10,28,.82) 0%,rgba(8,10,28,.62) 55%,rgba(8,10,28,.2) 80%,rgba(8,10,28,0) 100%);opacity:0}}
/* brand */
#brand{{position:absolute;left:54px;top:96px;display:flex;gap:14px;align-items:center;z-index:20}}
#brand .logo{{width:64px;height:64px;border-radius:18px;background:linear-gradient(135deg,#ffd23f,#ff8a2a);display:grid;place-items:center;font-family:InterBlack;font-size:34px;color:#3a1a06;box-shadow:0 8px 30px rgba(255,160,60,.5)}}
#brand .t{{font-family:NotoX;font-size:34px;text-shadow:0 3px 12px rgba(0,0,0,.6)}}
#brand .t small{{display:block;font-family:NotoS;font-size:28px;color:#ffd23f;margin-top:-6px}}
.kicker{{position:absolute;left:0;right:0;text-align:center;font-family:NotoX;font-size:46px;color:#ffd23f;text-shadow:0 4px 18px rgba(0,0,0,.8)}}
.big{{position:absolute;left:0;right:0;text-align:center;font-family:NotoX;line-height:1.08;text-shadow:0 10px 40px rgba(0,0,0,.75),0 2px 6px rgba(0,0,0,.6)}}
.big em{{font-style:normal;color:#ffd23f}}
.pill{{position:absolute;left:50%;transform:translateX(-50%);padding:16px 40px;border-radius:999px;font-family:NotoX;font-size:46px;white-space:nowrap;box-shadow:0 14px 40px rgba(0,0,0,.45)}}
.card{{position:absolute;border-radius:34px;background:linear-gradient(160deg,rgba(255,236,200,.18),rgba(255,236,200,.05));border:2px solid rgba(255,220,160,.35);box-shadow:0 30px 80px rgba(0,0,0,.45)}}
/* hook */
#hk1{{top:330px;font-size:82px}}
#hk2{{top:430px;font-size:108px}}
#age{{position:absolute;left:300px;top:640px;width:480px;height:190px;border-radius:30px;background:linear-gradient(135deg,#ffd23f,#ff8a2a);box-shadow:0 30px 90px rgba(255,140,40,.55);display:flex;align-items:center;justify-content:center;gap:18px;color:#3a1a06}}
#ageN{{font-family:InterBlack;font-size:124px;line-height:1}}
#ageL{{font-family:NotoX;font-size:58px}}
#alive{{position:absolute;left:330px;top:870px;width:420px;height:120px;border:9px solid #4ef0a0;border-radius:24px;color:#4ef0a0;font-family:NotoX;font-size:64px;display:grid;place-items:center;transform:rotate(-6deg);background:rgba(20,60,40,.35)}}
/* name */
#nm0{{top:360px;font-size:52px;color:#ffe2b0}}
#nm1{{top:440px;font-size:118px}}
#nm2{{top:590px;font-size:138px;color:#ffd23f;overflow:hidden}}
#nm2 .sh{{position:absolute;top:0;left:-300px;width:180px;height:200px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.8),transparent);transform:skewX(-20deg)}}
/* year */
#yrBox{{position:absolute;left:190px;top:330px;width:700px;height:300px}}
#yrN{{position:absolute;left:0;right:0;top:0;text-align:center;font-family:InterBlack;font-size:250px;line-height:1;color:#ffd23f;text-shadow:0 14px 70px rgba(255,170,40,.6)}}
#yrL{{top:630px;font-size:64px}}
#medal{{position:absolute;left:390px;top:780px;width:300px;height:300px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff3c4,#ffc94a 45%,#c97b16 100%);box-shadow:0 0 0 14px rgba(255,210,100,.25),0 30px 80px rgba(0,0,0,.5);display:grid;place-items:center;font-family:InterBlack;font-size:150px;color:#5a2e06}}
#medal .rib{{position:absolute;top:260px;width:70px;height:140px;background:#e63946;z-index:-1}}
#yrL2{{top:1110px;font-size:56px}}
/* people */
#pieWrap{{position:absolute;left:290px;top:330px;width:500px;height:500px}}
#pieT{{top:860px;font-size:60px}}
#pieT2{{top:945px;font-size:74px}}
.tile{{position:absolute;width:190px;height:190px;border-radius:40px;display:flex;flex-direction:column;align-items:center;justify-content:center;font-family:NotoX;font-size:36px;box-shadow:0 20px 50px rgba(0,0,0,.45),inset 0 3px 0 rgba(255,255,255,.35)}}
.tile b{{font-size:84px;line-height:1.1}}
#ring2{{position:absolute;left:60px;top:1080px;width:960px;height:280px;border:8px dashed #ffd23f;border-radius:60px;opacity:0}}
#inside{{top:1380px;font-size:60px;color:#ffd23f}}
/* walls */
#ruler{{position:absolute;left:940px;top:1100px;width:10px;height:0;background:#4ef0a0;box-shadow:0 0 20px #4ef0a0;border-radius:5px}}
#rulerL{{position:absolute;left:820px;top:1020px;font-family:InterBlack;font-size:66px;color:#4ef0a0;text-shadow:0 4px 16px #000;opacity:0}}
#bN{{top:330px;font-size:60px}}
#bBig{{position:absolute;left:0;right:0;top:400px;text-align:center;font-family:InterBlack;font-size:280px;line-height:1;color:#ffd23f;text-shadow:0 14px 70px rgba(0,0,0,.6)}}
#bL{{top:700px;font-size:60px}}
#stone{{top:790px;font-size:50px;color:#ffe2b0}}
/* gold */
#gD{{position:absolute;left:80px;top:360px;width:420px;padding:26px;text-align:center;font-family:NotoX;font-size:48px}}
#gG{{position:absolute;left:580px;top:360px;width:420px;padding:26px;text-align:center;font-family:NotoX;font-size:48px}}
#gD i,#gG i{{display:block;font-style:normal;font-size:82px;line-height:1.2}}
#gBig{{top:660px;font-size:120px}}
/* temples */
#tBig{{position:absolute;left:0;right:0;top:330px;text-align:center;font-family:InterBlack;font-size:230px;line-height:1;color:#ffd23f}}
#tL{{top:580px;font-size:68px}}
#tSvg{{position:absolute;left:60px;top:760px;width:960px;height:420px}}
#tL2{{top:665px;font-size:58px;color:#ffe2b0}}
/* film */
#clap{{position:absolute;left:190px;top:430px;width:700px;height:470px}}
#clapTop{{position:absolute;left:0;top:0;width:700px;height:100px;border-radius:14px;background:repeating-linear-gradient(135deg,#111 0 60px,#f4f4f4 60px 120px);transform-origin:20px 100px;box-shadow:0 10px 30px rgba(0,0,0,.5)}}
#clapBody{{position:absolute;left:0;top:110px;width:700px;height:360px;border-radius:20px;background:linear-gradient(160deg,#2a2a2e,#121216);border:4px solid #444;box-shadow:0 40px 90px rgba(0,0,0,.6);text-align:center;padding-top:50px}}
#clapBody .a{{font-family:NotoS;font-size:44px;color:#bbb}}
#clapBody .b{{font-family:NotoX;font-size:104px;color:#ffd23f;line-height:1.3}}
#strip{{position:absolute;left:0;top:1000px;width:2400px;height:150px;background:repeating-linear-gradient(90deg,#1a1a1f 0 20px,#d9c7a0 20px 160px,#1a1a1f 160px 180px);border-top:16px dotted #1a1a1f;border-bottom:16px dotted #1a1a1f;opacity:.85}}
#filmL{{top:330px;font-size:60px}}
/* unesco */
#seal{{position:absolute;left:290px;top:380px;width:500px;height:500px}}
#sealTxt{{position:absolute;left:290px;top:380px;width:500px;height:500px;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}}
#sealTxt .y{{font-family:InterBlack;font-size:130px;color:#ffd23f;line-height:1}}
#sealTxt .l{{font-family:NotoX;font-size:54px}}
#uT{{top:940px;font-size:82px}}
#uT2{{top:1060px;font-size:52px;color:#ffe2b0}}
/* warn */
#block{{position:absolute;left:190px;top:420px;width:700px;height:420px;border-radius:12px;background:linear-gradient(160deg,#e6b065,#b9772f 60%,#8d5421);box-shadow:inset 0 0 60px rgba(70,30,5,.55),0 30px 80px rgba(0,0,0,.55);overflow:hidden}}
#block .c{{position:absolute;inset:0;background:url(#);}}
#crack{{position:absolute;left:190px;top:420px;width:700px;height:420px}}
.drop{{position:absolute;width:30px;height:42px;border-radius:50% 50% 50% 50%/60% 60% 40% 40%;background:radial-gradient(circle at 35% 35%,#e9fbff,#52c3f2 60%,#1c7fc2);box-shadow:0 0 18px rgba(90,200,255,.7)}}
#pud{{position:absolute;left:190px;top:860px;width:700px;height:120px;border-radius:50%;background:radial-gradient(50% 50% at 50% 50%,rgba(90,190,240,.55),rgba(60,140,210,.15) 70%,rgba(0,0,0,0));overflow:hidden}}
#pudRef{{position:absolute;left:190px;top:860px;width:700px;height:120px;opacity:.35;background:linear-gradient(0deg,rgba(230,176,101,0),rgba(230,176,101,.8));transform:scaleY(-1)}}
.rip{{position:absolute;left:490px;top:900px;width:100px;height:30px;border:3px solid rgba(220,250,255,.8);border-radius:50%;opacity:0}}
#wT{{top:1000px;font-size:82px;color:#ff5a5f}}
#wT2{{top:1105px;font-size:54px}}
#tap{{position:absolute;left:190px;top:1210px;width:700px;height:130px;border-radius:30px;background:linear-gradient(90deg,#1c7fc2,#2bb3c9);display:flex;align-items:center;justify-content:center;gap:22px;font-family:NotoX;font-size:52px;box-shadow:0 20px 60px rgba(0,0,0,.45)}}
/* cta */
#share{{position:absolute;left:360px;top:330px;width:360px;height:360px;border-radius:50%;background:radial-gradient(circle,#ffd23f 0%,#ff8a2a 70%);display:grid;place-items:center;box-shadow:0 0 0 30px rgba(255,210,63,.15),0 0 0 70px rgba(255,210,63,.07),0 40px 120px rgba(255,140,40,.6)}}
#ring{{position:absolute;left:310px;top:280px;width:460px;height:460px;border-radius:50%;border:6px solid #ffd23f;opacity:0}}
#ctaT{{top:760px;font-size:76px}}
#follow{{top:1080px;background:linear-gradient(90deg,#ff8a2a,#e63946);font-size:52px;color:#fff}}
#ctaPh{{position:absolute;left:0;right:0;top:1210px;text-align:center;font-family:InterBlack;font-size:50px;color:#ffd23f;text-shadow:0 4px 16px #000}}
/* end */
#endLogo{{top:560px;font-size:120px}}
#endSub{{top:740px;font-size:50px;color:#ffe2b0}}
#endPh{{position:absolute;left:0;right:0;top:870px;text-align:center;font-family:InterBlack;font-size:66px;color:#ffd23f;text-shadow:0 4px 16px #000}}
#endWeb{{position:absolute;left:0;right:0;top:960px;text-align:center;font-family:InterBlack;font-size:46px;color:#fff}}
/* captions */
.cap{{top:auto;bottom:330px;height:auto;left:60px;right:60px;text-align:center;font-family:NotoX;font-size:64px;line-height:1.25;z-index:30;text-shadow:0 0 18px rgba(0,0,0,.95),0 4px 10px #000;-webkit-text-stroke:2px rgba(0,0,0,.55)}}
.cw{{display:inline-block;margin:0 6px}}
#src{{position:absolute;left:40px;right:40px;bottom:120px;text-align:center;font-family:NotoS;font-size:28px;color:rgba(255,255,255,.65);z-index:25}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <div id="bg" class="clip" data-start="0" data-duration="{DUR}">
    <div class="sky" id="skyN"></div><div class="sky" id="skyD"></div><div class="sky" id="skyG"></div>
    <div id="stars" class="clip">{stars}</div>
    <div id="sunGlow"></div><div id="sun"></div>
    <div id="rays"></div>
    <div class="blob" id="bl1"></div><div class="blob" id="bl2"></div>
    <svg class="dune" id="d1" viewBox="0 0 1480 700" preserveAspectRatio="none"><path d="M0,200 C300,60 520,170 760,110 C1000,50 1240,160 1480,90 L1480,700 L0,700Z" fill="#c58b55" opacity=".55"/></svg>
    <div id="fortWrap">
      <svg width="1080" height="1920" viewBox="0 0 1080 1920" style="position:absolute;inset:0">
        <defs>
          <linearGradient id="hillG" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#b9782f"/><stop offset=".5" stop-color="#8f5322"/><stop offset="1" stop-color="#4c2810"/></linearGradient>
          <linearGradient id="wallG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#e1a756"/><stop offset=".6" stop-color="#c98a3e"/><stop offset="1" stop-color="#9a5d26"/></linearGradient>
          <linearGradient id="bastG" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f0bc6a"/><stop offset=".55" stop-color="#d09245"/><stop offset="1" stop-color="#8f5422"/></linearGradient>
          <pattern id="courses" width="60" height="22" patternUnits="userSpaceOnUse"><path d="M0 21 H60 M30 0 V11 M0 11 H60 M10 11 V22" stroke="#5a2f12" stroke-width="2" fill="none"/></pattern>
          <radialGradient id="glowW"><stop offset="0" stop-color="#ffcf6b" stop-opacity=".8"/><stop offset="1" stop-color="#ffcf6b" stop-opacity="0"/></radialGradient>
        </defs>
        <ellipse id="townGlow" cx="540" cy="1080" rx="360" ry="170" fill="url(#glowW)" opacity="0"/>
        {FORT}
      </svg>
      <div id="fortGold"></div>
    </div>
    <svg class="dune" id="d2" viewBox="0 0 1480 600" preserveAspectRatio="none"><path d="M0,160 C260,40 520,200 820,100 C1060,30 1260,150 1480,80 L1480,600 L0,600Z" fill="#a8652e"/><path d="M0,160 C260,40 520,200 820,100 C1060,30 1260,150 1480,80" stroke="#f0c07a" stroke-width="5" fill="none" opacity=".6"/></svg>
    <div class="mist" id="m1"></div>
    <svg class="dune" id="d3" viewBox="0 0 1480 420" preserveAspectRatio="none"><path d="M0,120 C300,20 600,170 900,60 C1150,0 1300,90 1480,40 L1480,420 L0,420Z" fill="#6e3d1a"/></svg>
    <div class="mist" id="m2"></div>
    <div id="dust" class="clip">{dust}</div>
    <div id="panel"></div>
    <div id="grade"></div><div id="leak"></div><div id="grain"></div><div id="vig"></div>
  </div>

  {scene("hook", '''
    <div class="big" id="hk1">इस किले के अंदर आज भी</div>
    <div class="big" id="hk2"><em>हज़ारों लोग</em> रहते हैं!</div>
    <div id="age"><span id="ageN">0</span><span id="ageL">साल पुराना</span></div>
    <div id="alive">ज़िंदा किला!</div>''')}

  {scene("name", '''
    <div class="big" id="nm0">राजस्थान का</div>
    <div class="big" id="nm1">जैसलमेर किला</div>
    <div class="big" id="nm2">= सोनार किला<div class="sh"></div></div>''')}

  {scene("year", '''
    <div id="yrBox"><div id="yrN">2027</div></div>
    <div class="big" id="yrL">रावल जैसल ने <em>बनवाया</em></div>
    <div id="medal"><div class="rib" style="left:60px;transform:rotate(14deg)"></div><div class="rib" style="left:170px;transform:rotate(-14deg)"></div>#2</div>
    <div class="big" id="yrL2">राजस्थान का <em>दूसरा सबसे पुराना</em> किला</div>''')}

  {scene("people", '''
    <svg id="pieWrap" viewBox="0 0 500 500">
      <circle cx="250" cy="250" r="230" fill="rgba(255,236,200,.10)" stroke="rgba(255,236,200,.35)" stroke-width="6"/>
      <circle id="pieArc" cx="250" cy="250" r="115" fill="none" stroke="#ffd23f" stroke-width="230" stroke-dasharray="722.6" stroke-dashoffset="722.6" transform="rotate(-90 250 250)"/>
      <circle cx="250" cy="250" r="230" fill="none" stroke="rgba(0,0,0,.25)" stroke-width="3"/>
      <text id="pieTxt" x="330" y="190" font-family="InterBlack" font-size="84" fill="#3a1a06" text-anchor="middle" opacity="0">1/4</text>
    </svg>
    <div class="big" id="pieT">पुराने जैसलमेर की</div>
    <div class="big" id="pieT2">करीब <em>एक-चौथाई आबादी</em></div>
    <div id="ring2"></div>
    <div class="tile" id="ti0" style="left:90px;top:1120px;background:linear-gradient(160deg,#ff9a4a,#d2561e)"><b>🏠</b>घर</div>
    <div class="tile" id="ti1" style="left:320px;top:1120px;background:linear-gradient(160deg,#2bb3c9,#156f8e)"><b>🛍️</b>दुकानें</div>
    <div class="tile" id="ti2" style="left:550px;top:1120px;background:linear-gradient(160deg,#9b5de5,#5b2a9a)"><b>🏨</b>होटल</div>
    <div class="tile" id="ti3" style="left:780px;top:1120px;background:linear-gradient(160deg,#ffd23f,#d69a12);color:#3a1a06"><b>🛕</b>मंदिर</div>''')}

  {scene("walls", '''
    <div class="big" id="bN">पीले पत्थर की दीवारें और</div>
    <div id="bBig">0</div>
    <div class="big" id="bL"><em>बुर्ज!</em></div>
    <div class="big" id="stone">पहाड़ी 76 मीटर ऊँची</div>
    <div id="ruler"></div><div id="rulerL">76 मी</div>''')}

  {scene("gold", '''
    <div class="card" id="gD"><i>☀️</i>दिन में<br/>शेर जैसा रंग</div>
    <div class="card" id="gG"><i>🌇</i>शाम को<br/><span style="color:#ffd23f">सोने जैसा!</span></div>
    <div class="big" id="gBig">इसलिए <em>सोनार किला</em></div>''')}

  {scene("temples", '''
    <div id="tBig">0</div>
    <div class="big" id="tL"><em>जैन मंदिर</em> किले के अंदर</div>
    <svg id="tSvg" viewBox="0 0 960 420">''' + "".join(
        f'<g class="tmp" id="tp{i}"><path d="M{60+i*140-46},400 L{60+i*140-46},300 Q{60+i*140-44},{170-(i%3)*30} {60+i*140},{110-(i%3)*30} Q{60+i*140+44},{170-(i%3)*30} {60+i*140+46},300 L{60+i*140+46},400 Z" fill="url(#tg)"/>'
        f'<path d="M{60+i*140},{110-(i%3)*30} Q{60+i*140+44},{170-(i%3)*30} {60+i*140+46},300 L{60+i*140+46},400 L{60+i*140+14},400 Z" fill="#7a3f14" opacity=".45"/>'
        f'<rect x="{60+i*140-16}" y="340" width="32" height="60" rx="16" fill="#3a1a06"/><circle cx="{60+i*140}" cy="{100-(i%3)*30}" r="9" fill="#ffe08a"/></g>'
        for i in range(7)) + '''<defs><linearGradient id="tg" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#f7cf83"/><stop offset=".6" stop-color="#d9a252"/><stop offset="1" stop-color="#9c5e27"/></linearGradient></defs></svg>
    <div class="big" id="tL2">12वीं से 16वीं सदी के</div>''')}

  {scene("film", '''
    <div class="big" id="filmL">सत्यजीत रे की फ़िल्म</div>
    <div id="clap"><div id="clapTop"></div><div id="clapBody"><div class="a">यहीं शूट हुई</div><div class="b">"सोनार केल्ला"</div></div></div>
    <div id="strip"></div>''')}

  {scene("unesco", '''
    <svg id="seal" viewBox="0 0 500 500">
      <circle cx="250" cy="250" r="236" fill="rgba(255,210,63,.10)"/>
      <circle id="sealArc" cx="250" cy="250" r="226" fill="none" stroke="#ffd23f" stroke-width="12" stroke-dasharray="1420" stroke-dashoffset="1420" transform="rotate(-90 250 250)"/>
      <g id="sealDots">''' + "".join(f'<circle cx="{250+200*__import__("math").cos(k*0.2618):.1f}" cy="{250+200*__import__("math").sin(k*0.2618):.1f}" r="7" fill="#ffd23f"/>' for k in range(24)) + '''</g>
    </svg>
    <div id="sealTxt"><div class="y">2013</div><div class="l">यूनेस्को</div></div>
    <div class="big" id="uT"><em>विश्व धरोहर</em></div>
    <div class="big" id="uT2">"राजस्थान के पहाड़ी किले" में शामिल</div>''')}

  {scene("warn", '''
    <div id="block"></div>
    <svg id="crack" viewBox="0 0 700 420"><path id="cr" d="M350,0 L330,80 L380,140 L340,220 L400,300 L360,420 M380,140 L470,170 L520,240 M340,220 L250,260 L200,330" fill="none" stroke="#2a1205" stroke-width="9" stroke-linecap="round" stroke-dasharray="1300" stroke-dashoffset="1300"/></svg>
    <div id="pudRef"></div><div id="pud"></div>
    <div class="rip" id="r1"></div><div class="rip" id="r2"></div>
    <div class="drop" id="dr1" style="left:520px;top:380px"></div>
    <div class="drop" id="dr2" style="left:470px;top:380px"></div>
    <div class="drop" id="dr3" style="left:570px;top:380px"></div>
    <div class="big" id="wT">ख़तरा: पानी का रिसाव</div>
    <div class="big" id="wT2">नींव कमज़ोर हो रही है</div>
    <div id="tap">🚰 अंदर ठहरो तो पानी बचाओ</div>''')}

  {scene("cta", '''
    <div id="ring"></div>
    <div id="share"><svg width="180" height="180" viewBox="0 0 24 24"><path fill="#3a1a06" d="M18 16.08c-.76 0-1.44.3-1.96.77L8.91 12.7c.05-.23.09-.46.09-.7s-.04-.47-.09-.7l7.05-4.11A2.99 2.99 0 1 0 15 5c0 .24.04.47.09.7L8.04 9.81a3 3 0 1 0 0 4.38l7.12 4.16c-.05.21-.08.43-.08.65A2.92 2.92 0 1 0 18 16.08z"/></svg></div>
    <div class="big" id="ctaT">उस दोस्त को भेजो<br/><em>जो जनवरी में</em><br/>राजस्थान जा रहा है!</div>
    <div class="pill" id="follow">फ़ॉलो करो — सुज़ू ट्रैवल्स</div>
    <div id="ctaPh">+91 70874 88961</div>''')}

  {scene("end", '''
    <div class="big" id="endLogo">सुज़ू <em>ट्रैवल्स</em></div>
    <div class="big" id="endSub">DMC of India · 7+ साल</div>
    <div id="endPh">📞 +91 70874 88961</div>
    <div id="endWeb">suzutravels.com</div>''')}

  <div id="brand" class="clip" data-start="0" data-duration="{DUR}" style="inset:auto;left:54px;top:96px"><div class="logo">S</div><div class="t">सुज़ू ट्रैवल्स<small>सफ़र का छुपा तथ्य</small></div></div>
  {''.join(cap_html)}
  <div id="src" class="clip" data-start="6.9" data-duration="{VO-6.9:.2f}" style="inset:auto;left:40px;right:40px;bottom:120px">स्रोत: विकिपीडिया (जैसलमेर किला), हिस्ट्री हिट · चित्र सांकेतिक, कोड से बनाए गए</div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
const D={DUR};
// ---- always-on life: light blobs, dust (3 depths), mist, stars, flags, grain
tl.fromTo("#bl1",{{x:0,y:0}},{{x:420,y:560,duration:D,ease:"sine.inOut"}},0);
tl.fromTo("#bl2",{{x:0,y:0}},{{x:-380,y:-480,duration:D,ease:"sine.inOut"}},0);
document.querySelectorAll(".pt").forEach((p,i)=>{{const L=p.classList.contains("L2")?3:(p.classList.contains("L1")?2:1);
  tl.fromTo(p,{{x:0,y:0}},{{x:(160+(i*53)%240)*L,y:-(60+(i*29)%120)*L,duration:D,ease:"none"}},0);}});
tl.fromTo("#m1",{{x:-120}},{{x:180,duration:D,ease:"sine.inOut"}},0);
tl.fromTo("#m2",{{x:160}},{{x:-200,duration:D,ease:"sine.inOut"}},0);
tl.fromTo("#d1",{{x:0}},{{x:-60,duration:D,ease:"none"}},0);
tl.fromTo("#d2",{{x:0}},{{x:-130,duration:D,ease:"none"}},0);
tl.fromTo("#d3",{{x:0}},{{x:-220,duration:D,ease:"none"}},0);
tl.fromTo(".flag",{{scaleX:1,transformOrigin:"0% 50%"}},{{scaleX:.7,duration:.35,repeat:Math.floor(D/.35),yoyo:true,ease:"sine.inOut"}},0);
tl.fromTo("#stars .star",{{opacity:.9}},{{opacity:.25,duration:.9,stagger:{{each:.05,repeat:Math.floor(D/1.8),yoyo:true}}}},0);
tl.fromTo("#grain",{{x:0,y:0}},{{x:-30,y:20,duration:0.08,repeat:Math.floor(D/0.08),yoyo:true,ease:"steps(1)"}},0);
// ---- colour story: blue hour (living windows) -> day -> golden sunset -> dusk again
tl.to("#townGlow",{{opacity:1,duration:2.5}},0.4);
tl.to("#stars",{{opacity:0,duration:1.2}},26.0);
tl.to("#skyD",{{opacity:1,duration:1.2}},26.0);
tl.to("#townGlow",{{opacity:0,duration:1.2}},26.0);
tl.to(".win",{{opacity:.15,duration:1.2}},26.0);
tl.to("#skyG",{{opacity:1,duration:2.2,ease:"sine.inOut"}},34.4);
tl.to("#sun",{{opacity:1,duration:.8}},33.4);
tl.to("#sunGlow",{{opacity:1,duration:1}},33.4);
tl.fromTo("#sun",{{y:-260}},{{y:380,duration:5,ease:"sine.in"}},33.4);
tl.to("#rays",{{opacity:1,duration:1.2}},34.6);
tl.to("#fortGold",{{opacity:1,duration:1.6}},35.0);
tl.to("#skyD",{{opacity:0,duration:1}},37.0);
tl.to("#rays",{{opacity:0,duration:1}},43.9);
tl.to("#sun,#sunGlow",{{opacity:0,duration:1}},48.8);
tl.to("#skyG",{{opacity:0,duration:2}},48.8);
tl.to("#stars",{{opacity:1,duration:2}},48.8);
tl.to(".win",{{opacity:1,duration:1.5,stagger:.004}},55.7);
tl.to("#townGlow",{{opacity:1,duration:2}},55.7);
// windows switch on one by one in the hook (the fort is alive)
tl.fromTo(".win",{{opacity:0}},{{opacity:1,duration:.12,stagger:{{each:.012,from:"random"}}}},0.5);
tl.to(".win:nth-child(7n)",{{opacity:.5,duration:.25,yoyo:true,repeat:9,ease:"sine.inOut"}},7);
// camera: push-in on the fort in the hook, pull out for walls, crane in gold
tl.fromTo("#fortWrap",{{scale:1.18,y:80}},{{scale:1,y:0,duration:6.9,ease:"power2.out"}},0);
tl.to("#fortWrap",{{scale:1.08,duration:3,ease:"sine.inOut"}},6.9);
tl.to("#fortWrap",{{scale:1,y:-20,duration:6,ease:"sine.inOut"}},26.55);
tl.to("#fortWrap",{{scale:1.12,y:40,duration:4.5,ease:"sine.inOut"}},32.55);
tl.to("#fortWrap",{{scale:1,y:0,duration:6,ease:"sine.inOut"}},55.7);
// dark panel behind text-heavy scenes
tl.to("#panel",{{opacity:1,duration:.5}},10.3);
tl.to("#panel",{{opacity:.35,duration:.5}},26.45);
tl.to("#panel",{{opacity:.85,duration:.5}},36.95);
tl.to("#panel",{{opacity:.4,duration:.6}},55.6);
tl.to("#panel",{{opacity:.8,duration:.4}},62.5);
// light-leak flash + punch-in on every cut
{json.dumps(CUTS)}.forEach(t=>{{
  tl.fromTo("#leak",{{opacity:0,x:-500}},{{opacity:.9,x:200,duration:.35,ease:"power2.out"}},Math.max(0,t-0.1));
  tl.to("#leak",{{opacity:0,x:700,duration:.4,ease:"power2.in"}},t+0.25);
}});
document.querySelectorAll(".scene").forEach(s=>{{
  const a=parseFloat(s.dataset.start), d=parseFloat(s.dataset.duration);
  tl.fromTo(s,{{scale:1.09,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"expo.out"}},a);
  tl.to(s,{{scale:1.035,duration:Math.max(.1,d-0.4),ease:"none"}},a+0.4);
}});
tl.fromTo("#brand",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"back.out(2)"}},0.2);

// ---- HOOK
tl.fromTo("#hk1",{{y:-60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"expo.out"}},0.1);
tl.fromTo("#hk2",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2.2)"}},1.2);
tl.fromTo("#age",{{rotationX:-90,opacity:0,transformOrigin:"50% 0%"}},{{rotationX:0,opacity:1,duration:.55,ease:"back.out(1.8)"}},3.6);
const ag={{v:0}}; tl.to(ag,{{v:870,duration:1.4,ease:"power3.out",onUpdate:()=>{{document.getElementById("ageN").textContent=Math.round(ag.v)}}}},3.7);
tl.fromTo("#alive",{{scale:3,opacity:0,rotation:6}},{{scale:1,opacity:1,rotation:-6,duration:.3,ease:"power4.in"}},5.7);
tl.fromTo("#alive",{{x:-8}},{{x:8,duration:.05,repeat:5,yoyo:true}},6.0);
// ---- NAME
tl.fromTo("#nm0",{{y:30,opacity:0}},{{y:0,opacity:1,duration:.35}},6.95);
tl.fromTo("#nm1",{{y:120,opacity:0,rotationX:-70}},{{y:0,opacity:1,rotationX:0,duration:.55,ease:"expo.out"}},7.3);
tl.fromTo("#nm2",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2.4)"}},8.9);
tl.fromTo("#nm2 .sh",{{x:0}},{{x:1500,duration:.9,ease:"power2.inOut"}},9.4);
// ---- YEAR: odometer rolls back in time
const yr={{v:2027}};
tl.fromTo("#yrBox",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},10.5);
tl.to(yr,{{v:1156,duration:1.6,ease:"power3.out",onUpdate:()=>{{document.getElementById("yrN").textContent=Math.round(yr.v)}}}},10.55);
tl.fromTo("#yrN",{{color:"#9fe6ef"}},{{color:"#ffd23f",duration:1.6}},10.55);
tl.fromTo("#yrL",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"expo.out"}},11.6);
tl.fromTo("#medal",{{rotationY:-180,scale:.3,opacity:0}},{{rotationY:0,scale:1,opacity:1,duration:.8,ease:"back.out(1.6)"}},14.3);
tl.fromTo("#yrL2",{{y:50,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"expo.out"}},14.0);
tl.to("#medal",{{scale:1.08,duration:.3,yoyo:true,repeat:3,ease:"sine.inOut"}},15.1);
// ---- PEOPLE
tl.fromTo("#pieWrap",{{scale:.5,opacity:0,rotation:-40}},{{scale:1,opacity:1,rotation:0,duration:.6,ease:"back.out(1.8)"}},16.4);
tl.fromTo("#pieT",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.4}},17.6);
tl.fromTo("#pieArc",{{attr:{{"stroke-dashoffset":722.6}}}},{{attr:{{"stroke-dashoffset":541.9}},duration:1.0,ease:"power3.out"}},19.3);
tl.fromTo("#pieTxt",{{opacity:0}},{{opacity:1,duration:.3}},20.1);
tl.fromTo("#pieT2",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2)"}},19.4);
[22.85,23.35,23.85,24.4].forEach((t,i)=>tl.fromTo("#ti"+i,{{y:-500,opacity:0,rotation:(i%2?14:-14)}},{{y:0,opacity:1,rotation:0,duration:.5,ease:"bounce.out"}},t));
tl.fromTo("#ring2",{{scale:1.3,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"power3.out"}},25.15);
// ---- WALLS: bastions rise, counter to 99, height ruler
tl.fromTo(".bast",{{scaleY:.2,transformOrigin:"50% 100%"}},{{scaleY:1,duration:.5,stagger:.08,ease:"back.out(2)",immediateRender:false}},28.6);
tl.fromTo("#bN",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.4}},26.65);
tl.fromTo("#ruler",{{height:0,y:0}},{{height:230,y:-230,duration:1.2,ease:"power3.out"}},26.7);
tl.fromTo("#rulerL",{{opacity:0,y:20}},{{opacity:1,y:-250,duration:1.2,ease:"power3.out"}},26.7);
tl.fromTo("#stone",{{opacity:0}},{{opacity:1,duration:.4}},27.0);
const bb={{v:0}}; tl.fromTo("#bBig",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},30.2);
tl.to(bb,{{v:99,duration:1.4,ease:"power2.out",onUpdate:()=>{{document.getElementById("bBig").textContent=Math.round(bb.v)}}}},30.2);
tl.fromTo("#bL",{{scale:0}},{{scale:1,duration:.4,ease:"back.out(3)"}},31.6);
// ---- GOLD
tl.fromTo("#gD",{{x:-600,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"expo.out"}},32.7);
tl.fromTo("#gG",{{x:600,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"expo.out"}},34.7);
tl.fromTo("#gBig",{{y:60,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},35.7);
// ---- TEMPLES
const tm={{v:0}}; tl.fromTo("#tBig",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.4,ease:"back.out(2)"}},37.2);
tl.to(tm,{{v:7,duration:.9,ease:"power2.out",onUpdate:()=>{{document.getElementById("tBig").textContent=Math.round(tm.v)}}}},37.5);
tl.fromTo(".tmp",{{y:420,opacity:0}},{{y:0,opacity:1,duration:.45,stagger:.12,ease:"back.out(1.6)"}},37.5);
tl.fromTo("#tL",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35}},37.9);
tl.fromTo("#tL2",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35}},38.9);
// ---- FILM
tl.fromTo("#filmL",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.4}},40.6);
tl.fromTo("#clap",{{y:400,opacity:0,rotation:8}},{{y:0,opacity:1,rotation:0,duration:.55,ease:"expo.out"}},40.7);
tl.fromTo("#clapTop",{{rotation:-28}},{{rotation:0,duration:.18,ease:"power4.in"}},42.0);
tl.fromTo("#clap",{{y:0}},{{y:10,duration:.06,yoyo:true,repeat:3}},42.18);
tl.fromTo("#strip",{{x:0}},{{x:-1300,duration:3.4,ease:"none"}},40.55);
// ---- UNESCO
tl.fromTo("#sealArc",{{attr:{{"stroke-dashoffset":1420}}}},{{attr:{{"stroke-dashoffset":0}},duration:1.2,ease:"power2.inOut"}},44.0);
tl.fromTo("#sealDots",{{rotation:0,svgOrigin:"250 250",opacity:0}},{{rotation:90,svgOrigin:"250 250",opacity:1,duration:5,ease:"none"}},44.0);
tl.fromTo("#sealTxt",{{scale:2.6,opacity:0}},{{scale:1,opacity:1,duration:.32,ease:"power4.in"}},44.2);
tl.fromTo("#seal",{{x:-6}},{{x:6,duration:.05,repeat:5,yoyo:true}},44.52);
tl.fromTo("#uT",{{scale:.5,opacity:0}},{{scale:1,opacity:1,duration:.45,ease:"back.out(2.4)"}},47.5);
tl.fromTo("#uT2",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.4}},45.6);
// ---- WARN
tl.fromTo("#block",{{y:-300,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"bounce.out"}},49.05);
tl.fromTo("#cr",{{attr:{{"stroke-dashoffset":1300}}}},{{attr:{{"stroke-dashoffset":0}},duration:1.6,ease:"power2.in"}},50.8);
tl.fromTo("#block",{{x:-8}},{{x:8,duration:.05,repeat:7,yoyo:true}},52.3);
["#dr1","#dr2","#dr3"].forEach((d,i)=>{{tl.fromTo(d,{{y:0,opacity:0}},{{y:470,opacity:1,duration:.7,ease:"power2.in",repeat:6,repeatDelay:.35+i*.1}},50.0+i*.33);}});
["#r1","#r2"].forEach((r,i)=>{{tl.fromTo(r,{{scale:.3,opacity:.9}},{{scale:4,opacity:0,duration:1,repeat:5,ease:"power1.out"}},50.7+i*.5);}});
tl.fromTo("#wT",{{scale:1.8,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.out"}},49.6);
tl.fromTo("#wT2",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35}},51.3);
tl.fromTo("#tap",{{x:-800,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"expo.out"}},53.5);
tl.to("#tap",{{scale:1.05,duration:.3,yoyo:true,repeat:3}},54.4);
// ---- CTA
tl.fromTo("#share",{{scale:0,rotation:-90}},{{scale:1,rotation:0,duration:.6,ease:"back.out(2.2)"}},55.8);
tl.fromTo("#ring",{{scale:.8,opacity:.9}},{{scale:1.5,opacity:0,duration:1.1,repeat:5,ease:"power1.out"}},56.2);
tl.to("#share",{{scale:1.07,duration:.4,yoyo:true,repeat:7,ease:"sine.inOut"}},56.5);
tl.fromTo("#ctaT",{{y:80,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},56.0);
tl.fromTo("#follow",{{scale:0}},{{scale:1,duration:.5,ease:"back.out(3)"}},60.8);
tl.fromTo("#ctaPh",{{opacity:0}},{{opacity:1,duration:.4}},61.2);
// ---- END
tl.fromTo("#endLogo",{{scale:.6,opacity:0,y:60}},{{scale:1,opacity:1,y:0,duration:.6,ease:"expo.out"}},{VO+0.05});
tl.fromTo("#endSub,#endPh,#endWeb",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.4,stagger:.12}},{VO+0.3});
// ---- captions
{''.join(cap_js)}
window.__timelines["main"]=tl;
tl.seek(0);
</script>
</body></html>"""

(EP / "hf" / "index.html").write_text(HTML, encoding="utf-8")
print("ok", len(chunks), "caption chunks,", NWIN, "windows, cuts:", " ".join(f"{c:.2f}" for c in CUTS[1:]))
