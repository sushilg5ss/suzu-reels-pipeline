import base64
from playwright.sync_api import sync_playwright
b=lambda p:base64.b64encode(open(p,'rb').read()).decode()
from PIL import Image
im=Image.open('ph/ai_b.jpg').convert('RGB');w,h=im.size
im.crop((int(w*.60),0,int(w*.60)+int(h*1080/1060),h) if int(w*.60)+int(h*1080/1060)<=w else (w-int(h*1080/1060),0,w,h)).resize((1080,1060)).save('sh/c_top.jpg',quality=94)
c=int(w*.40);im.crop((int(w*.015),int(h*.12),int(w*.015)+c,int(h*.12)+int(c*900/1080) )).resize((1080,900)).save('sh/c_bot.jpg',quality=94)
F="@font-face{font-family:D;font-weight:800;src:url(data:font/ttf;base64,%s)}"%b('/home/claude/rp/assets/fonts/NotoSansDevanagari-ExtraBold.ttf')
H=f"""<style>{F}*{{margin:0;box-sizing:border-box}}body{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:D;font-weight:800;background:#0a0f1c}}.o{{paint-order:stroke fill;-webkit-text-stroke:16px #0a0f1c;text-shadow:0 10px 26px rgba(0,0,0,.75)}}div{{line-height:1.22}}</style>
<div style="position:absolute;left:0;top:0;width:1080px;height:1060px;background:url(data:image/jpeg;base64,{b('sh/c_top.jpg')});background-size:cover;filter:saturate(1.2) contrast(1.06)"></div>
<div style="position:absolute;left:0;top:1020px;width:1080px;height:900px;background:url(data:image/jpeg;base64,{b('sh/c_bot.jpg')});background-size:cover"></div>
<div style="position:absolute;left:0;right:0;top:760px;height:560px;background:linear-gradient(180deg,rgba(8,12,26,0),rgba(8,12,26,.88) 30%,rgba(8,12,26,.88) 72%,rgba(8,12,26,0))"></div>
<div class=o style="position:absolute;left:0;right:0;top:850px;text-align:center;color:#fff;font-size:112px"><span style="color:#ffb04a">26 जनवरी</span> की<br>पहली परेड</div>
<div class=o style="position:absolute;left:0;right:0;top:1124px;text-align:center;color:#ffd91a;font-size:136px">यहाँ नहीं हुई थी!</div>
<div style="position:absolute;left:50%;transform:translateX(-50%);top:1390px;background:#d6121f;color:#fff;font-size:72px;padding:20px 40px 4px;border-radius:18px;white-space:nowrap">तो कहाँ हुई थी?</div>
<div style="position:absolute;right:30px;top:130px;color:#fff;font-size:28px;background:rgba(0,0,0,.45);padding:8px 14px 0;border-radius:8px">सांकेतिक चित्र</div>"""
with sync_playwright() as p:
    br=p.chromium.launch();g=br.new_page(viewport={'width':1080,'height':1920});g.set_content(H);g.wait_for_timeout(500);g.screenshot(path='sh/cover.jpg',type='jpeg',quality=90)
