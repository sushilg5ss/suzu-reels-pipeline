import base64
from playwright.sync_api import sync_playwright
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
F="@font-face{font-family:D;font-weight:800;src:url(data:font/ttf;base64,%s)}"%b('/home/claude/rp/assets/fonts/NotoSansDevanagari-ExtraBold.ttf')
base=F+"*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;position:relative;overflow:hidden;font-family:D,Poppins;font-weight:800}.bg{position:absolute;inset:0;background-size:cover}.o{paint-order:stroke fill;-webkit-text-stroke:16px #0a0f1c;text-shadow:0 10px 26px rgba(0,0,0,.75)}div{line-height:1.22}"
A=f"""<style>{base}</style><div class=bg style="background-image:url(data:image/jpeg;base64,{b('a.jpg')});background-position:100% 50%;filter:saturate(1.22) contrast(1.08)"></div>
<div class=bg style="background:linear-gradient(90deg,rgba(6,10,24,.86) 0%,rgba(6,10,24,.6) 32%,rgba(6,10,24,0) 52%)"></div>
<div style="position:absolute;left:64px;top:60px;background:#d6121f;color:#fff;font-size:66px;padding:18px 36px 2px;border-radius:16px;box-shadow:0 8px 24px rgba(0,0,0,.5)">26 जनवरी 2027</div>
<div class=o style="position:absolute;left:52px;top:196px;color:#ffd91a;font-size:330px;font-family:Montserrat,D;font-weight:900;letter-spacing:-8px;line-height:1">₹20</div>
<div class=o style="position:absolute;left:60px;top:520px;color:#fff;font-size:190px">में परेड?</div>
<div style="position:absolute;left:64px;top:800px;background:#ffd91a;color:#0a0f1c;font-size:70px;padding:22px 36px 4px;border-radius:16px">टिकट से गेट तक पूरा प्लान</div><div style="position:absolute;right:28px;top:20px;color:#fff;font-size:30px;background:rgba(0,0,0,.45);padding:10px 16px 0;border-radius:8px">सांकेतिक चित्र</div>"""
Bb=f"""<style>{base}</style><div class=bg style="background-image:url(data:image/jpeg;base64,{b('b.jpg')});filter:saturate(1.2) contrast(1.08)"></div>
<div class=bg style="background:linear-gradient(0deg,rgba(6,10,24,.9) 0%,rgba(6,10,24,.55) 26%,rgba(6,10,24,0) 44%)"></div>
<div class=o style="position:absolute;left:70px;top:44px;color:#fff;font-size:150px;font-family:Montserrat;font-weight:900;line-height:1">1950</div>
<div class=o style="position:absolute;left:0;right:0;bottom:208px;text-align:center;color:#fff;font-size:134px"><span style="color:#ffb04a">26 जनवरी</span> की पहली परेड</div>
<div class=o style="position:absolute;left:0;right:0;bottom:20px;text-align:center;color:#ffd91a;font-size:166px">यहाँ नहीं हुई थी!</div>
<svg style="position:absolute;left:1190px;top:330px" width="270" height="300" viewBox="0 0 270 300"><path d="M30 280 C 20 170, 70 90, 180 60" fill="none" stroke="#0a0f1c" stroke-width="40" stroke-linecap="round"/><path d="M200 8 L262 54 L196 108 Z" fill="#e01525" stroke="#0a0f1c" stroke-width="12"/><path d="M30 280 C 20 170, 70 90, 196 58" fill="none" stroke="#e01525" stroke-width="26" stroke-linecap="round"/></svg>
<div style="position:absolute;right:28px;top:20px;color:#fff;font-size:30px;background:rgba(0,0,0,.45);padding:6px 16px 0;border-radius:8px">सांकेतिक चित्र</div>"""
with sync_playwright() as p:
    br=p.chromium.launch()
    for n,h in (('thumb_A',A),('thumb_B',Bb)):
        g=br.new_page(viewport={'width':1920,'height':1080});g.set_content(h);g.wait_for_timeout(500);g.screenshot(path=n+'.jpg',type='jpeg',quality=92);g.close()
