#!/usr/bin/env python3
"""Builds the HyperFrames composition (hf/index.html) for the circular-journey-ticket reel.
Code-drawn cinematic motion graphics: no photos, no AI images."""
import json, html, pathlib

EP = pathlib.Path(__file__).parent
words = [w for w in json.load(open(EP / "words.json")) if not w["text"].startswith("[")]
DUR = 53.5          # VO 49.9 s + end card
PRE = 0.0

# scene windows (from words.json)
S = [
    ("hook", 0.0, 6.25),
    ("name", 6.25, 10.6),
    ("route", 10.6, 14.85),
    ("stops", 14.85, 20.35),
    ("fare", 20.35, 26.9),
    ("valid", 26.9, 32.75),
    ("warn", 32.75, 41.75),
    ("cta", 41.75, 49.9),
    ("end", 49.9, DUR),
]

# ---- captions: chunks of up to 3 words, break on punctuation
chunks, cur = [], []
for w in words:
    cur.append(w)
    t = w["text"]
    if len(cur) == 3 or t.endswith(("!", "।", "?", ",", "…", "—")):
        chunks.append(cur); cur = []
if cur: chunks.append(cur)
chunks = [c for c in chunks if not (len(c) == 1 and c[0]["text"] == "—")]

cap_html, cap_js = [], []
for i, c in enumerate(chunks):
    st = c[0]["start"]
    en = chunks[i + 1][0]["start"] if i + 1 < len(chunks) else c[-1]["end"] + 0.3
    if st >= 49.9: continue
    spans = []
    for j, w in enumerate(c):
        txt = html.escape(w["text"].replace("—", "").strip())
        if not txt: continue
        spans.append(f'<span class="cw" id="cw{i}_{j}">{txt}</span>')
        cap_js.append(f'tl.set("#cw{i}_{j}",{{color:"#FFD23F",scale:1.08}},{w["start"]:.2f});'
                      f'tl.set("#cw{i}_{j}",{{color:"#ffffff",scale:1}},{w["end"]+0.05:.2f});')
    cap_html.append(f'<div class="cap clip" data-track-kind="captions" id="cap{i}" data-start="{st:.2f}" data-duration="{en-st:.2f}">{" ".join(spans)}</div>')
    cap_js.append(f'tl.fromTo("#cap{i}",{{y:24,opacity:0}},{{y:0,opacity:1,duration:0.18,ease:"back.out(2)"}},{st:.2f});')

def scene(name, inner):
    _, a, b = next(s for s in S if s[0] == name)
    return f'<section class="scene clip" id="sc_{name}" data-start="{a}" data-duration="{b-a:.2f}">{inner}</section>'

# deterministic pseudo-random for particles
def rnd(seed):
    x = seed
    while True:
        x = (x * 1103515245 + 12345) & 0x7fffffff
        yield x / 0x7fffffff
R = rnd(7)
particles = "".join(
    f'<i class="pt" style="left:{next(R)*1080:.0f}px;top:{next(R)*1920:.0f}px;width:{4+next(R)*10:.0f}px;height:{4+next(R)*10:.0f}px;opacity:{0.15+next(R)*0.5:.2f}"></i>'
    for _ in range(46))

# stylised route (no country borders): relative positions of Delhi, Agra, Jaipur, Udaipur
CITY = [("दिल्ली", 640, 560), ("आगरा", 800, 860), ("जयपुर", 430, 900), ("उदयपुर", 300, 1240)]
route_d = "M640,560 C760,660 800,760 800,860 C700,900 560,930 430,900 C380,1000 330,1120 300,1240 C420,1060 520,800 640,560"
city_html = "".join(
    f'<div class="city" id="city{i}" style="left:{x}px;top:{y}px"><b></b><span>{n}</span></div>'
    for i, (n, x, y) in enumerate(CITY))

stops_html = "".join(f'<div class="stop" id="st{i}" style="top:{470+i*118}px"><b>{i+1}</b><span></span></div>' for i in range(8))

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
html,body{{width:1080px;height:1920px;overflow:hidden;background:#06121f}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:NotoB,sans-serif;color:#fff}}
.clip{{position:absolute;inset:0}}
/* ---------- cinematic base: graded gradient, moving light blobs, grain, vignette ---------- */
#bg{{background:radial-gradient(120% 80% at 50% 0%,#175487 0%,#0c2a4a 45%,#06111f 100%)}}
.blob{{position:absolute;border-radius:50%}}
#b1{{width:900px;height:900px;left:-300px;top:-200px;background:radial-gradient(circle,rgba(255,122,26,.75) 0%,rgba(255,122,26,0) 68%)}}
#b2{{width:800px;height:800px;right:-320px;top:700px;background:radial-gradient(circle,rgba(18,198,220,.65) 0%,rgba(18,198,220,0) 68%)}}
#b3{{width:700px;height:700px;left:100px;bottom:-350px;background:radial-gradient(circle,rgba(255,204,51,.45) 0%,rgba(255,204,51,0) 68%)}}
.pt{{position:absolute;border-radius:50%;background:radial-gradient(circle,#fff3cf 0%,rgba(255,227,168,0) 70%)}}
#rails{{position:absolute;inset:0;opacity:.18;background:repeating-linear-gradient(115deg,transparent 0 90px,rgba(255,210,120,.35) 90px 92px)}}
#grain{{position:absolute;inset:-40px;opacity:.13;mix-blend-mode:overlay;background-image:url("data:image/svg+xml;utf8,<svg xmlns='http://www.w3.org/2000/svg' width='300' height='300'><filter id='n'><feTurbulence type='fractalNoise' baseFrequency='.9' numOctaves='3' stitchTiles='stitch'/></filter><rect width='100%' height='100%' filter='url(%23n)'/></svg>")}}
#vig{{position:absolute;inset:0;background:radial-gradient(75% 60% at 50% 48%,transparent 55%,rgba(0,0,0,.72) 100%)}}
#leak{{position:absolute;width:1600px;height:420px;left:-300px;top:300px;background:radial-gradient(50% 50% at 50% 50%,rgba(255,180,90,.6),rgba(255,180,90,0));transform:rotate(-24deg);opacity:0}}
/* ---------- brand ---------- */
#brand{{position:absolute;left:54px;top:96px;display:flex;gap:14px;align-items:center;z-index:20}}
#brand .logo{{width:64px;height:64px;border-radius:18px;background:linear-gradient(135deg,#ffd23f,#ff8a2a);display:grid;place-items:center;font-family:InterBlack;font-size:34px;color:#0a1f36;box-shadow:0 8px 30px rgba(255,160,60,.5)}}
#brand .t{{font-family:NotoX;font-size:34px;letter-spacing:.5px;text-shadow:0 3px 12px rgba(0,0,0,.6)}}
#brand .t small{{display:block;font-family:NotoS;font-size:22px;color:#ffd23f;margin-top:-6px}}
/* ---------- shared type ---------- */
.kicker{{position:absolute;left:0;right:0;text-align:center;font-family:NotoX;font-size:46px;color:#ffd23f;letter-spacing:1px;text-shadow:0 4px 18px rgba(0,0,0,.7)}}
.big{{position:absolute;left:0;right:0;text-align:center;font-family:NotoX;line-height:1.05;text-shadow:0 10px 40px rgba(0,0,0,.65)}}
.pill{{position:absolute;left:50%;transform:translateX(-50%);padding:18px 40px;border-radius:999px;font-family:NotoX;font-size:44px;white-space:nowrap;box-shadow:0 14px 40px rgba(0,0,0,.45)}}
.glass{{position:absolute;border-radius:36px;background:linear-gradient(160deg,rgba(255,255,255,.16),rgba(255,255,255,.05));border:2px solid rgba(255,255,255,.22);box-shadow:0 30px 80px rgba(0,0,0,.45)}}
/* ---------- hook ---------- */
#ticket{{position:absolute;left:140px;top:560px;width:800px;height:420px;border-radius:34px;background:linear-gradient(135deg,#ffd23f 0%,#ff9a2e 55%,#ff6a3d 100%);box-shadow:0 40px 120px rgba(255,120,40,.55),inset 0 0 0 4px rgba(255,255,255,.35);transform-style:preserve-3d;overflow:hidden}}
#ticket:before,#ticket:after{{content:"";position:absolute;top:170px;width:80px;height:80px;border-radius:50%;background:#071628}}
#ticket:before{{left:-40px}} #ticket:after{{right:-40px}}
#ticket .perf{{position:absolute;left:560px;top:30px;bottom:30px;border-left:6px dashed rgba(10,31,54,.35)}}
#ticket .t1{{position:absolute;left:60px;top:60px;font-family:NotoX;font-size:150px;color:#0a1f36;line-height:1}}
#ticket .t2{{position:absolute;left:66px;top:250px;font-family:NotoX;font-size:52px;color:#0a1f36;opacity:.85}}
#ticket .t3{{position:absolute;left:600px;top:120px;font-family:InterBlack;font-size:120px;color:#0a1f36}}
#ticket .shine{{position:absolute;top:-100px;left:-300px;width:160px;height:700px;background:linear-gradient(90deg,transparent,rgba(255,255,255,.75),transparent);transform:rotate(20deg)}}
#hookline{{top:1060px;font-size:118px}}
#hookline em{{font-style:normal;color:#ffd23f}}
#hookpill{{top:1330px;background:#e63946;color:#fff}}
/* ---------- name ---------- */
#nm1{{top:560px;font-size:64px;color:#9fe6ef}}
#nm2{{top:660px;font-size:150px}}
#nm2 span{{display:inline-block}}
#stamp{{position:absolute;left:120px;top:1050px;width:840px;height:190px;border:10px solid #ff5a5f;border-radius:26px;color:#ff5a5f;font-family:NotoX;font-size:64px;white-space:nowrap;display:grid;place-items:center;transform:rotate(-8deg);text-shadow:none;background:rgba(255,90,95,.08)}}
#loop{{position:absolute;left:810px;top:520px;width:200px;height:200px}}
/* ---------- route ---------- */
#routeSvg{{position:absolute;inset:0}}
.city{{position:absolute;transform:translate(-50%,-50%)}}
.city b{{display:block;width:46px;height:46px;border-radius:50%;background:#ffd23f;box-shadow:0 0 0 10px rgba(255,210,63,.25),0 0 40px #ffd23f}}
.city span{{position:absolute;left:60px;top:-14px;font-family:NotoX;font-size:54px;white-space:nowrap;text-shadow:0 4px 16px #000}}
#city2 span,#city3 span{{left:auto;right:64px}}
#train{{position:absolute;width:64px;height:64px;margin:-32px 0 0 -32px;border-radius:18px;background:#fff;display:grid;place-items:center;font-size:40px;box-shadow:0 0 50px #fff}}
#rtitle{{top:300px;font-size:66px}}
#rtitle em{{font-style:normal;color:#ffd23f}}
/* ---------- stops ---------- */
#track{{position:absolute;left:250px;top:470px;width:12px;height:900px;border-radius:6px;background:linear-gradient(#ffd23f,#ff8a2a);box-shadow:0 0 30px rgba(255,180,60,.6)}}
.stop{{position:absolute;left:216px;display:flex;align-items:center;gap:30px}}
.stop b{{width:80px;height:80px;border-radius:50%;background:#0a1f36;border:6px solid #ffd23f;display:grid;place-items:center;font-family:InterBlack;font-size:38px;color:#ffd23f}}
.stop span{{width:0;height:14px;border-radius:7px;background:rgba(255,255,255,.35)}}
#eight{{position:absolute;right:70px;top:520px;font-family:InterBlack;font-size:420px;line-height:1;color:#ffd23f;text-shadow:0 20px 80px rgba(255,170,40,.6)}}
#eightL{{position:absolute;right:70px;top:960px;width:460px;text-align:center;font-family:NotoX;font-size:60px;line-height:1.15}}
#noTix{{position:absolute;left:560px;top:1090px;width:440px;height:170px}}
.mini{{position:absolute;width:220px;height:110px;border-radius:18px;background:linear-gradient(135deg,#9fe6ef,#4cc3d4);box-shadow:0 10px 30px rgba(0,0,0,.4)}}
#xline{{position:absolute;left:520px;top:1170px;width:0;height:16px;border-radius:8px;background:#ff3b47;transform:rotate(-12deg);transform-origin:left center;box-shadow:0 0 30px #ff3b47}}
/* ---------- fare ---------- */
#fareT{{top:330px;font-size:72px}}
#chart{{position:absolute;left:110px;top:560px;width:860px;height:620px}}
#fareP1{{top:1250px;background:#ffd23f;color:#0a1f36}}
#fareP2{{top:1390px;font-size:60px}}
/* ---------- validity ---------- */
#odo{{position:absolute;left:90px;top:520px;width:900px;height:300px;display:flex;flex-direction:column;align-items:center;justify-content:center}}
#odoN{{font-family:InterBlack;font-size:200px;color:#9fe6ef;line-height:1;text-shadow:0 10px 60px rgba(31,181,201,.6)}}
#odoL{{font-family:NotoX;font-size:56px;margin-top:10px}}
#arrowDn{{position:absolute;left:510px;top:860px;width:60px;height:120px}}
#cal{{position:absolute;left:360px;top:980px;width:360px;height:330px;border-radius:40px;background:#fff;overflow:hidden;box-shadow:0 40px 100px rgba(0,0,0,.5)}}
#cal .top{{height:110px;background:#e63946;display:grid;place-items:center;font-family:NotoX;font-size:50px}}
#calN{{text-align:center;font-family:InterBlack;font-size:170px;color:#0a1f36;line-height:1.3}}
#calL{{position:absolute;left:0;right:0;top:1330px;text-align:center;font-family:NotoX;font-size:58px}}
#formula{{position:absolute;left:100px;right:100px;top:448px;text-align:center;font-family:NotoS;font-size:34px;color:#cfe9ef;opacity:.9}}
/* ---------- warning ---------- */
#phone{{position:absolute;left:390px;top:380px;width:300px;height:520px;border-radius:54px;border:12px solid #dfe8f2;background:#0d2238;box-shadow:0 30px 90px rgba(0,0,0,.6)}}
#phone .sc{{position:absolute;inset:40px 24px;border-radius:20px;background:linear-gradient(#1c3d5f,#0f2840)}}
#phone .bar{{position:absolute;left:46px;right:46px;height:22px;border-radius:11px;background:rgba(255,255,255,.25)}}
#bigX{{position:absolute;left:330px;top:510px;width:420px;height:420px}}
#warnT{{top:930px;font-size:104px;color:#ff5a5f}}
#counter{{position:absolute;left:90px;top:1090px;width:900px;height:300px}}
#counter .row{{position:absolute;left:0;right:0;display:flex;align-items:center;gap:26px;font-family:NotoX;font-size:52px}}
#counter .ic{{width:96px;height:96px;border-radius:26px;display:grid;place-items:center;font-size:54px;flex:none}}
/* ---------- cta ---------- */
#share{{position:absolute;left:340px;top:420px;width:400px;height:400px;border-radius:50%;background:radial-gradient(circle,#ffd23f 0%,#ff8a2a 70%);display:grid;place-items:center;box-shadow:0 0 0 30px rgba(255,210,63,.15),0 0 0 70px rgba(255,210,63,.07),0 40px 120px rgba(255,140,40,.6)}}
#ring{{position:absolute;left:290px;top:370px;width:500px;height:500px;border-radius:50%;border:6px solid #ffd23f;opacity:0}}
#ctaT{{top:900px;font-size:82px}}
#ctaT em{{font-style:normal;color:#ffd23f}}
#follow{{top:1180px;background:linear-gradient(90deg,#ff8a2a,#e63946);font-size:54px;color:#fff}}
#phoneL{{position:absolute;left:0;right:0;top:1330px;text-align:center;font-family:InterBlack;font-size:52px;color:#ffd23f;letter-spacing:1px}}
/* ---------- end ---------- */
#endLogo{{top:700px;font-size:120px}}
#endLogo em{{font-style:normal;color:#ffd23f}}
#endSub{{top:880px;font-size:52px;color:#9fe6ef}}
#endPh{{position:absolute;left:0;right:0;top:1020px;text-align:center;font-family:InterBlack;font-size:66px;color:#ffd23f}}
#endWeb{{position:absolute;left:0;right:0;top:1110px;text-align:center;font-family:InterBlack;font-size:46px;color:#fff;opacity:.9}}
/* ---------- captions ---------- */
.cap{{top:auto;bottom:330px;height:auto;left:60px;right:60px;text-align:center;font-family:NotoX;font-size:64px;line-height:1.25;z-index:30;text-shadow:0 0 18px rgba(0,0,0,.95),0 4px 10px #000;-webkit-text-stroke:2px rgba(0,0,0,.55)}}
.cw{{display:inline-block;margin:0 6px}}
#src{{position:absolute;left:0;right:0;bottom:120px;text-align:center;font-family:NotoS;font-size:26px;color:rgba(255,255,255,.55);z-index:25}}
</style>
</head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{DUR}" data-width="1080" data-height="1920">
  <div id="bg" class="clip" data-start="0" data-duration="{DUR}">
    <div id="rails"></div>
    <div class="blob" id="b1"></div><div class="blob" id="b2"></div><div class="blob" id="b3"></div>
    {particles}
    <div id="leak"></div><div id="grain"></div><div id="vig"></div>
  </div>

  {scene("hook", '''
    <div class="kicker" style="top:420px">रेलवे का छुपा नियम</div>
    <div id="ticket"><div class="perf"></div><div class="t1">1 टिकट</div><div class="t2">भारतीय रेल</div><div class="t3" id="t3">×5</div><div class="shine"></div></div>
    <div class="big" id="hookline">5 शहर <em>घूम आओ!</em></div>
    <div class="pill" id="hookpill">ज़्यादातर लोग नहीं जानते</div>''')}

  {scene("name", '''
    <div class="big" id="nm1">इसका नाम है</div>
    <div class="big" id="nm2"><span>सर्कुलर</span><br/><span style="color:#ffd23f">जर्नी टिकट</span></div>
    <div id="stamp">जहाँ से शुरू, वहीं ख़त्म</div>
    <svg id="loop" viewBox="0 0 300 300"><circle cx="150" cy="150" r="110" fill="none" stroke="rgba(255,255,255,.15)" stroke-width="14"/>
      <circle id="loopArc" cx="150" cy="150" r="110" fill="none" stroke="#9fe6ef" stroke-width="14" stroke-linecap="round" stroke-dasharray="691" stroke-dashoffset="691" transform="rotate(-90 150 150)"/>
      <circle id="loopDot" cx="150" cy="40" r="20" fill="#fff"/></svg>''')}

  {scene("route", f'''
    <div class="big" id="rtitle">उदाहरण: <em>दिल्ली से दिल्ली</em></div>
    <svg id="routeSvg" viewBox="0 0 1080 1920">
      <defs><filter id="glow"><feGaussianBlur stdDeviation="10" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter></defs>
      <path d="{route_d}" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="16" stroke-linecap="round"/>
      <path id="rpath" d="{route_d}" fill="none" stroke="#ffd23f" stroke-width="14" stroke-linecap="round" filter="url(#glow)"/>
    </svg>
    {city_html}
    <div id="train">🚆</div>''')}

  {scene("stops", f'''
    <div class="kicker" style="top:330px">रास्ते में कितने स्टॉप?</div>
    <div id="track"></div>{stops_html}
    <div id="eight">8</div>
    <div id="eightL">जगह उतर सकते हो</div>
    <div id="noTix"><div class="mini" style="left:0;top:0"></div><div class="mini" style="left:110px;top:30px"></div><div class="mini" style="left:220px;top:60px"></div></div>
    <div id="xline"></div>
    <div class="big" style="top:1290px;font-size:54px;left:470px;right:30px" id="noTixL">हर स्टॉप का अलग टिकट नहीं</div>''')}

  {scene("fare", '''
    <div class="big" id="fareT">किराया कैसे कम?</div>
    <svg id="chart" viewBox="0 0 860 620">
      <line x1="60" y1="560" x2="840" y2="560" stroke="rgba(255,255,255,.4)" stroke-width="5"/>
      <line x1="60" y1="40" x2="60" y2="560" stroke="rgba(255,255,255,.4)" stroke-width="5"/>
      <text x="450" y="612" fill="#cfe9ef" font-family="NotoS" font-size="34" text-anchor="middle">दूरी →</text>
      <text x="20" y="300" fill="#cfe9ef" font-family="NotoS" font-size="34" text-anchor="middle" transform="rotate(-90 20 300)">प्रति किमी रेट →</text>
      <path id="curve" d="M70,80 C240,300 420,430 830,500" fill="none" stroke="#1fb5c9" stroke-width="14" stroke-linecap="round" stroke-dasharray="1000" stroke-dashoffset="1000"/>
      <circle id="cdot" cx="70" cy="80" r="22" fill="#fff"/>
    </svg>
    <div class="pill" id="fareP1">लंबी दूरी = सस्ता रेट</div>
    <div class="big" id="fareP2">आम टिकटों से <span style="color:#ffd23f">काफ़ी कम</span></div>''')}

  {scene("valid", '''
    <div class="kicker" style="top:360px">टिकट कितने दिन चलेगा?</div>
    <div id="odo"><div id="odoN">0</div><div id="odoL">किलोमीटर का रूट</div></div>
    <svg id="arrowDn" viewBox="0 0 60 120"><path d="M30 0 V100 M8 78 L30 110 L52 78" stroke="#ffd23f" stroke-width="10" fill="none" stroke-linecap="round"/></svg>
    <div id="cal"><div class="top">वैलिडिटी</div><div id="calN">0</div></div>
    <div id="calL">लगभग <span style="color:#ffd23f">15 दिन</span></div>
    <div id="formula">हर 400 किमी = 1 सफ़र-दिन · हर 200 किमी = 1 ब्रेक-दिन</div>''')}

  {scene("warn", '''
    <div id="phone"><div class="sc"></div><div class="bar" style="top:150px"></div><div class="bar" style="top:200px;right:110px"></div><div class="bar" style="top:250px"></div></div>
    <svg id="bigX" viewBox="0 0 420 420"><path id="x1" d="M70 70 L350 350" stroke="#ff3b47" stroke-width="44" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/><path id="x2" d="M350 70 L70 350" stroke="#ff3b47" stroke-width="44" stroke-linecap="round" stroke-dasharray="400" stroke-dashoffset="400"/></svg>
    <div class="big" id="warnT">ऑनलाइन नहीं!</div>
    <div id="counter">
      <div class="row" id="w1" style="top:0"><div class="ic" style="background:#1fb5c9">🏢</div>स्टेशन का रिज़र्वेशन काउंटर</div>
      <div class="row" id="w2" style="top:110px"><div class="ic" style="background:#ff8a2a">🗂️</div>या रेलवे डिविज़नल ऑफ़िस</div>
      <div class="row" id="w3" style="top:220px"><div class="ic" style="background:#ffd23f">📝</div>पूरा रूट लिखकर ले जाओ</div>
    </div>''')}

  {scene("cta", '''
    <div id="ring"></div>
    <div id="share"><svg width="200" height="200" viewBox="0 0 24 24"><path fill="#0a1f36" d="M18 16.08c-.76 0-1.44.3-1.96.77L8.91 12.7c.05-.23.09-.46.09-.7s-.04-.47-.09-.7l7.05-4.11A2.99 2.99 0 1 0 15 5c0 .24.04.47.09.7L8.04 9.81a3 3 0 1 0 0 4.38l7.12 4.16c-.05.21-.08.43-.08.65A2.92 2.92 0 1 0 18 16.08z"/></svg></div>
    <div class="big" id="ctaT">उस दोस्त को भेजो<br/><em>जो हर शहर का अलग</em><br/>टिकट लेता है!</div>
    <div class="pill" id="follow">फ़ॉलो करो — सुज़ू ट्रैवल्स</div>''')}

  {scene("end", '''
    <div class="big" id="endLogo">सुज़ू <em>ट्रैवल्स</em></div>
    <div class="big" id="endSub">DMC of India · 7+ साल</div>
    <div id="endPh">📞 +91 70874 88961</div>
    <div id="endWeb">suzutravels.com</div>''')}

  <div id="brand" class="clip" data-start="0" data-duration="{DUR}" style="inset:auto;left:54px;top:96px"><div class="logo">S</div><div class="t">सुज़ू ट्रैवल्स<small>सफ़र की काम की बात</small></div></div>
  {''.join(cap_html)}
  <div id="src" class="clip" data-start="6.2" data-duration="43.7" style="inset:auto;left:0;right:0;bottom:120px">स्रोत: भारतीय रेल (पश्चिम रेलवे, सर्कुलर जर्नी टिकट नियम) · नियम बदल सकते हैं, स्टेशन पर पुष्टि करें</div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{paused:true}});
const D={DUR};
// ---- always-on camera drift & light
tl.fromTo("#b1",{{x:0,y:0}},{{x:420,y:620,duration:D,ease:"sine.inOut"}},0);
tl.fromTo("#b2",{{x:0,y:0}},{{x:-380,y:-520,duration:D,ease:"sine.inOut"}},0);
tl.fromTo("#b3",{{x:0,y:0,scale:1}},{{x:300,y:-300,scale:1.4,duration:D,ease:"sine.inOut"}},0);
tl.fromTo("#rails",{{backgroundPositionX:"0px"}},{{backgroundPositionX:"-2600px",duration:D,ease:"none"}},0);
document.querySelectorAll(".pt").forEach((p,i)=>{{tl.fromTo(p,{{y:0}},{{y:-(260+ (i*37)%380),duration:D,ease:"none"}},0);}});
tl.fromTo("#grain",{{x:0,y:0}},{{x:-30,y:20,duration:0.08,repeat:Math.floor(D/0.08),yoyo:true,ease:"steps(1)"}},0);
// light-leak flash at each cut
[0,6.25,10.6,14.85,20.35,26.9,32.75,41.75,49.9].forEach(t=>{{
  tl.fromTo("#leak",{{opacity:0,x:-500}},{{opacity:.9,x:200,duration:.35,ease:"power2.out"}},Math.max(0,t-0.1));
  tl.to("#leak",{{opacity:0,x:700,duration:.4,ease:"power2.in"}},t+0.25);
}});
// scene punch-in on every cut
document.querySelectorAll(".scene").forEach(s=>{{
  const a=parseFloat(s.dataset.start), d=parseFloat(s.dataset.duration);
  tl.fromTo(s,{{scale:1.08,opacity:0,filter:"blur(14px)"}},{{scale:1,opacity:1,filter:"blur(0px)",duration:.45,ease:"expo.out"}},a);
  tl.to(s,{{scale:1.035,duration:d-0.45,ease:"none"}},a+0.45);
}});
tl.fromTo("#brand",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"back.out(2)"}},0.2);

// ---- HOOK
tl.fromTo("#ticket",{{rotationY:-75,rotationX:20,scale:.5,opacity:0}},{{rotationY:0,rotationX:0,scale:1,opacity:1,duration:.9,ease:"back.out(1.6)"}},0.05);
tl.fromTo("#ticket .shine",{{x:0}},{{x:1400,duration:.9,ease:"power2.inOut"}},0.8);
tl.fromTo("#t3",{{scale:3,opacity:0,rotation:-20}},{{scale:1,opacity:1,rotation:0,duration:.45,ease:"back.out(3)"}},1.45);
tl.to("#ticket",{{y:-14,rotation:-2,duration:1.2,ease:"sine.inOut",yoyo:true,repeat:3}},1.9);
tl.fromTo("#hookline",{{y:120,opacity:0,scale:.8}},{{y:0,opacity:1,scale:1,duration:.5,ease:"expo.out"}},2.1);
tl.fromTo("#hookpill",{{scale:0,rotation:-8}},{{scale:1,rotation:0,duration:.45,ease:"back.out(3)"}},4.35);
tl.to("#hookpill",{{scale:1.08,duration:.25,yoyo:true,repeat:3,ease:"sine.inOut"}},4.9);
// ---- NAME
tl.fromTo("#nm1",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.4,ease:"power3.out"}},6.35);
tl.fromTo("#nm2 span",{{y:160,opacity:0,rotationX:-80}},{{y:0,opacity:1,rotationX:0,duration:.6,stagger:.25,ease:"expo.out"}},7.1);
tl.fromTo("#stamp",{{scale:3.2,opacity:0,rotation:8}},{{scale:1,opacity:1,rotation:-8,duration:.32,ease:"power4.in"}},8.8);
tl.fromTo("#stamp",{{x:-8}},{{x:8,duration:.05,repeat:5,yoyo:true}},9.12);
tl.fromTo("#loopArc",{{attr:{{"stroke-dashoffset":691}}}},{{attr:{{"stroke-dashoffset":0}},duration:1.3,ease:"power2.inOut"}},9.2);
tl.fromTo("#loopDot",{{rotation:0,transformOrigin:"150px 150px"}},{{rotation:360,transformOrigin:"150px 150px",svgOrigin:"150 150",duration:1.3,ease:"power2.inOut"}},9.2);
// ---- ROUTE
const rp=document.getElementById("rpath"); const L=rp.getTotalLength();
rp.style.strokeDasharray=L;
tl.fromTo(rp,{{strokeDashoffset:L}},{{strokeDashoffset:0,duration:3.6,ease:"power1.inOut"}},10.75);
tl.fromTo("#rtitle",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.4}},10.7);
const cityT=[10.9,11.7,12.4,12.9];
cityT.forEach((t,i)=>tl.fromTo("#city"+i,{{scale:0,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"back.out(3)"}},t));
const trainObj={{p:0}};
tl.to(trainObj,{{p:1,duration:3.6,ease:"power1.inOut",onUpdate:()=>{{const pt=rp.getPointAtLength(trainObj.p*L);const tr=document.getElementById("train");tr.style.left=pt.x+"px";tr.style.top=pt.y+"px";}}}},10.75);
tl.fromTo("#city0 b",{{scale:1}},{{scale:1.6,duration:.3,yoyo:true,repeat:1}},14.2);
// ---- STOPS
tl.fromTo("#track",{{scaleY:0,transformOrigin:"top"}},{{scaleY:1,duration:.8,ease:"power3.out"}},14.95);
for(let i=0;i<8;i++){{
  tl.fromTo("#st"+i,{{x:-120,opacity:0}},{{x:0,opacity:1,duration:.28,ease:"back.out(2)"}},15.15+i*0.12);
  tl.to("#st"+i+" span",{{width:160,duration:.3}},15.3+i*0.12);
}}
const eightObj={{v:0}};
tl.fromTo("#eight",{{scale:.3,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2.5)"}},15.55);
tl.to(eightObj,{{v:8,duration:.9,ease:"power2.out",onUpdate:()=>{{document.getElementById("eight").textContent=Math.round(eightObj.v)}}}},15.55);
tl.fromTo("#eightL",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.4}},16.1);
tl.fromTo("#noTix .mini",{{y:-300,opacity:0,rotation:-20}},{{y:0,opacity:1,rotation:0,duration:.4,stagger:.15,ease:"bounce.out"}},17.4);
tl.fromTo("#xline",{{width:0}},{{width:480,duration:.35,ease:"power4.out"}},19.3);
tl.fromTo("#noTixL",{{opacity:0,y:30}},{{opacity:1,y:0,duration:.35}},18.4);
// ---- FARE
tl.fromTo("#fareT",{{y:-60,opacity:0}},{{y:0,opacity:1,duration:.45,ease:"expo.out"}},20.45);
tl.fromTo("#chart",{{opacity:0,y:40}},{{opacity:1,y:0,duration:.5}},20.7);
tl.fromTo("#curve",{{attr:{{"stroke-dashoffset":1000}}}},{{attr:{{"stroke-dashoffset":0}},duration:2.6,ease:"power2.inOut"}},23.4);
const cv=document.getElementById("curve"); const CL=cv.getTotalLength(); const cdo={{p:0}};
tl.to(cdo,{{p:1,duration:2.6,ease:"power2.inOut",onUpdate:()=>{{const q=cv.getPointAtLength(cdo.p*CL);const c=document.getElementById("cdot");c.setAttribute("cx",q.x);c.setAttribute("cy",q.y);}}}},23.4);
tl.fromTo("#fareP1",{{scale:0}},{{scale:1,duration:.45,ease:"back.out(3)"}},24.6);
tl.fromTo("#fareP2",{{opacity:0,y:50}},{{opacity:1,y:0,duration:.45,ease:"expo.out"}},21.5);
// ---- VALID
const odo={{v:0}};
tl.fromTo("#odo",{{scale:.6,opacity:0}},{{scale:1,opacity:1,duration:.5,ease:"back.out(2)"}},27.0);
tl.to(odo,{{v:2000,duration:1.6,ease:"power3.out",onUpdate:()=>{{document.getElementById("odoN").textContent=Math.round(odo.v).toLocaleString("en-IN")}}}},29.0);
tl.fromTo("#arrowDn",{{y:-40,opacity:0}},{{y:0,opacity:1,duration:.4}},30.5);
tl.fromTo("#cal",{{rotationX:-90,opacity:0,transformOrigin:"top"}},{{rotationX:0,opacity:1,duration:.6,ease:"back.out(1.6)"}},30.7);
const cal={{v:0}};
tl.to(cal,{{v:15,duration:.9,ease:"power2.out",onUpdate:()=>{{document.getElementById("calN").textContent=Math.round(cal.v)}}}},31.3);
tl.fromTo("#calL",{{opacity:0,scale:.7}},{{opacity:1,scale:1,duration:.4,ease:"back.out(2)"}},31.6);
tl.fromTo("#formula",{{opacity:0}},{{opacity:.9,duration:.5}},31.9);
// ---- WARN
tl.fromTo("#phone",{{y:300,opacity:0,rotation:10}},{{y:0,opacity:1,rotation:0,duration:.6,ease:"expo.out"}},32.9);
tl.fromTo("#x1",{{attr:{{"stroke-dashoffset":400}}}},{{attr:{{"stroke-dashoffset":0}},duration:.22,ease:"power4.in"}},34.7);
tl.fromTo("#x2",{{attr:{{"stroke-dashoffset":400}}}},{{attr:{{"stroke-dashoffset":0}},duration:.22,ease:"power4.in"}},34.95);
tl.fromTo("#phone",{{x:-10}},{{x:10,duration:.05,repeat:7,yoyo:true}},35.2);
tl.fromTo("#warnT",{{scale:2,opacity:0}},{{scale:1,opacity:1,duration:.35,ease:"power4.out"}},34.8);
tl.fromTo("#w1",{{x:-700,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"expo.out"}},36.1);
tl.fromTo("#w2",{{x:-700,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"expo.out"}},37.7);
tl.fromTo("#w3",{{x:-700,opacity:0}},{{x:0,opacity:1,duration:.5,ease:"expo.out"}},40.0);
tl.to("#w3",{{scale:1.06,duration:.3,yoyo:true,repeat:1}},40.6);
// ---- CTA
tl.fromTo("#share",{{scale:0,rotation:-90}},{{scale:1,rotation:0,duration:.6,ease:"back.out(2.2)"}},41.85);
tl.fromTo("#ring",{{scale:.8,opacity:.9}},{{scale:1.5,opacity:0,duration:1.1,repeat:5,ease:"power1.out"}},42.2);
tl.to("#share",{{scale:1.07,duration:.4,yoyo:true,repeat:9,ease:"sine.inOut"}},42.5);
tl.fromTo("#ctaT",{{y:80,opacity:0}},{{y:0,opacity:1,duration:.5,ease:"expo.out"}},42.4);
tl.fromTo("#follow",{{scale:0}},{{scale:1,duration:.5,ease:"back.out(3)"}},47.9);
// ---- END
tl.fromTo("#endLogo",{{scale:.6,opacity:0,y:60}},{{scale:1,opacity:1,y:0,duration:.7,ease:"expo.out"}},50.0);
tl.fromTo("#endSub,#endPh,#endWeb",{{y:40,opacity:0}},{{y:0,opacity:1,duration:.5,stagger:.15}},50.35);
// ---- captions
{''.join(cap_js)}
window.__timelines["main"]=tl;
tl.seek(0);
</script>
</body></html>"""

(EP / "hf" / "index.html").write_text(HTML, encoding="utf-8")
print("ok", len(chunks), "caption chunks")
