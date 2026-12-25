import asyncio,sys,os
from playwright.async_api import async_playwright
F="file:///home/claude/kumbh/tools/f/node_modules/@fontsource"
def face(n,p,w): return "".join(f"@font-face{{font-family:'{n}';font-weight:{w};src:url({F}/{p}/files/{p}-{s}-{w}-normal.woff2) format('woff2');unicode-range:{r}}}" for s,r in(("devanagari","U+0900-097F,U+1CD0-1CFF,U+200C-200D,U+20B9,U+25CC,U+A830-A839,U+A8E0-A8FF"),("latin","U+0000-00FF,U+2000-206F")))
CSS=face("Baloo","baloo-2",800)+face("Anek","anek-devanagari",800)+face("Mukta","mukta",800)+"""
*{margin:0;box-sizing:border-box}body{width:1280px;height:720px;overflow:hidden;position:relative;font-family:Baloo;font-weight:800;background:#000}
.bg,.cut{position:absolute;inset:0;width:1280px;height:720px}
.t{position:absolute;white-space:nowrap;line-height:1.0;paint-order:stroke fill;-webkit-text-stroke:22px #120400;stroke-linejoin:round}
.sh{filter:drop-shadow(0 10px 10px rgba(0,0,0,.65))}
.g{position:absolute;white-space:nowrap;line-height:1.0;background-clip:text;-webkit-background-clip:text;color:transparent}
.tag{position:absolute;white-space:nowrap;line-height:1;padding:16px 30px 8px;border-radius:14px;box-shadow:0 8px 18px rgba(0,0,0,.5)}
.strip{position:absolute;left:0;right:0;bottom:0;height:104px;display:flex;background:linear-gradient(#c40d0d,#8f0303);border-top:7px solid #ffd21f}
.strip div{flex:1;text-align:center;color:#fff;font-size:55px;line-height:1;padding-top:27px;border-right:5px solid #ffd21f;text-shadow:0 4px 0 #3b0000}.strip div:last-child{border:0}
"""
def big(x,y,s,txt,c0,c1,st=20,rot=0,ff="Baloo"):
    b=f"left:{x}px;top:{y}px;font-size:{s}px;font-family:{ff};transform:rotate({rot}deg);transform-origin:left top;padding:.14em .1em .1em;"
    return f'<div class="sh"><div class="t" style="{b}color:#120400;-webkit-text-stroke-width:{st}px">{txt}</div><div class="g" style="{b}background-image:linear-gradient({c0} 32%,{c1} 78%)">{txt}</div></div>'
def tag(x,y,s,txt,bg,fg,rot=0): return f'<div class="tag" style="left:{x}px;top:{y}px;font-size:{s}px;background:{bg};color:{fg};transform:rotate({rot}deg)">{txt}</div>'
def pic(n,cls="bg",flt="",tr=""): return f'<img class="{cls}" src="file:///home/claude/kumbh/{n}" style="filter:{flt};transform:{tr};transform-origin:50% 50%">'
W0,W1,Y0,Y1="#ffffff","#ffe9c4","#fff04a","#ff9d00"
OUT="drop-shadow(3px 0 0 #fff) drop-shadow(-3px 0 0 #fff) drop-shadow(0 3px 0 #fff) drop-shadow(0 -3px 0 #fff) drop-shadow(0 0 18px rgba(0,0,0,.6))"
V='saturate(1.25) contrast(1.06) brightness(1.05)'
grad=lambda c:f'<div style="position:absolute;inset:0;background:{c}"></div>'
D={}
D["A"]=pic("ep/art/k03.jpg",flt=V)+grad("linear-gradient(90deg,rgba(70,6,0,.80) 0%,rgba(90,10,0,.55) 38%,rgba(0,0,0,0) 62%)")+pic("th/k03c.png","cut",V+" "+OUT)+tag(38,24,70,"हरिद्वार","#e01212","#fff")+big(18,112,168,"कुंभ 2027",Y0,Y1,26)+big(22,318,116,"किस दिन जाएँ?",W0,W1,20)+big(22,440,116,"किस दिन नहीं?","#ffd0c4","#ff2f12",20)+tag(38,604,62,"रहना, रास्ता, खर्च","#ffd21f","#2a0b00")
D["B"]=pic("ep/art/k01.jpg",flt=V)+grad("linear-gradient(180deg,rgba(40,6,0,.55) 0%,rgba(0,0,0,0) 55%)")+big(6,-6,176,"हरिद्वार",W0,W1,26)+big(578,-6,176,"कुंभ 2027",Y0,Y1,26)+pic("th/k01c.png","cut",V+" drop-shadow(0 0 10px rgba(0,0,0,.6))")+'<div class="strip" style="padding-right:120px"><div>कब जाएँ</div><div>कहाँ रुकें</div><div>कैसे पहुँचें</div><div>कुल खर्च</div></div>'
D["C"]=pic("ep/art/k02.jpg",flt=V)+grad("linear-gradient(90deg,rgba(90,20,0,.62) 0%,rgba(90,20,0,.25) 45%,rgba(0,0,0,0) 62%)")+pic("th/k02c.png","cut",V)+tag(40,38,80,"हरिद्वार","#e01212","#fff",-3)+big(14,124,226,"कुंभ",Y0,Y1,30)+big(20,352,190,"2027",W0,W1,28)+tag(38,574,76,"जाने से पहले देखो","#ffd21f","#2a0b00",-2)
def cal(x,y,d,m,ok): c="#0c8f3c" if ok else "#d80f0f"; return f'<div style="position:absolute;left:{x}px;top:{y}px;width:158px;height:178px;border-radius:18px;background:#fff;border:7px solid {c};text-align:center;box-shadow:0 10px 20px rgba(0,0,0,.55);line-height:1"><div style="background:{c};color:#fff;font-size:40px;padding:12px 0 2px">{m}</div><div style="font-size:98px;color:#1a0a00;padding-top:14px">{d}</div></div>'
D["D"]=pic("ep/art/k03.jpg",flt=V)+grad("linear-gradient(90deg,rgba(70,6,0,.80) 0%,rgba(90,10,0,.55) 40%,rgba(0,0,0,0) 62%)")+pic("th/k03c.png","cut",V+" "+OUT)+big(16,-12,124,"हरिद्वार कुंभ",W0,W1,22)+big(16,112,160,"2027",Y0,Y1,24)+cal(34,300,6,"मार्च",0)+cal(208,300,8,"मार्च",0)+cal(382,300,14,"अप्रैल",0)+tag(34,520,72,"इन दिनों संभलना!","#ffd21f","#b30000",-2)+tag(34,634,44,"तारीखें + रहना + खर्च","#e01212","#fff",0)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path="/usr/bin/google-chrome");pg=await b.new_page(viewport={"width":1280,"height":720},device_scale_factor=1.5)
        for k in (sys.argv[1:] or D):
            open(f"th/{k}.html","w").write(f"<meta charset=utf8><style>{CSS}</style>{D[k]}");await pg.goto(f"file:///home/claude/kumbh/th/{k}.html");await pg.evaluate("document.fonts.ready");await pg.wait_for_timeout(400);await pg.screenshot(path=f"th/{k}.jpg",type="jpeg",quality=93)
        await b.close()
asyncio.run(main())
import cv2,numpy as np
a=[cv2.resize(cv2.imread(f"th/{k}.jpg"),(960,540),interpolation=cv2.INTER_AREA) for k in "ABCD"];cv2.imwrite("/tmp/th.jpg",np.vstack([np.hstack(a[:2]),np.hstack(a[2:])]))
