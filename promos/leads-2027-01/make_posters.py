import base64,io,sys
from PIL import Image
from playwright.sync_api import sync_playwright
def b(p): return base64.b64encode(open(p,'rb').read()).decode()
def jpg(p,w=2048):
    return 'data:image/jpeg;base64,'+b(p)
F='node_modules/@fontsource/'
def face(n,f,w): return f"@font-face{{font-family:'{n}';font-weight:{w};src:url(data:font/woff2;base64,{b(F+f)})}}"
FONTS=face('GV','great-vibes/files/great-vibes-latin-400-normal.woff2',400)+face('KS','kaushan-script/files/kaushan-script-latin-400-normal.woff2',400)+face('RS','roboto-slab/files/roboto-slab-latin-800-normal.woff2',800)+face('PF','playfair-display/files/playfair-display-latin-800-normal.woff2',800)+face('OS','oswald/files/oswald-latin-700-normal.woff2',700)
LOGO='data:image/webp;base64,'+b('raw/suzutravels-logo.webp');HP='data:image/webp;base64,'+b('raw/logo_hptourism.webp')
S='fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"'
IC={
'bed':f'<svg viewBox="0 0 32 32" {S}><path d="M4 7v19M4 21h24v5M28 21v-4a4 4 0 0 0-4-4H13v8"/><circle cx="8.5" cy="15.5" r="2.4"/></svg>',
'car':f'<svg viewBox="0 0 32 32" {S}><path d="M4 21v-5l3-1 3-6h12l3 6 3 1v5z"/><path d="M10 15h12"/><circle cx="9.5" cy="22" r="2.6" fill="#fff"/><circle cx="22.5" cy="22" r="2.6" fill="#fff"/></svg>',
'food':f'<svg viewBox="0 0 32 32" {S}><path d="M10 5v22M6.5 5v6a3.5 3.5 0 0 0 7 0V5M22 27V5c-4 2-5 7-5 11h5"/></svg>',
'see':f'<svg viewBox="0 0 32 32" {S}><path d="M3 26l9-15 6 10 3-5 8 10z"/><circle cx="23" cy="8" r="2.6"/></svg>',
'edit':f'<svg viewBox="0 0 32 32" {S}><path d="M6 26l1.5-6L21 6.500l4.500 4.500L12 24.500z"/><path d="M18 9.500l4.500 4.500"/></svg>',
'ph':'<svg viewBox="0 0 32 32" fill="currentColor"><path d="M10.500 4l3.500 7-3 2.500c1.300 3 4.500 6.200 7.500 7.500l2.500-3 7 3.500c0 4-3 7-6.500 6.500C12 26.500 5.500 20 4 10.500 3.500 7 6.500 4 10.500 4z"/></svg>'}
CSS="""*{margin:0;box-sizing:border-box}body{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:Poppins;background:#fff}
.bg{position:absolute;left:0;top:var(--up);width:1080px;height:1080px;background-size:cover}
.top{position:absolute;left:0;right:0;top:0;height:430px;background:linear-gradient(to bottom,var(--d) 0%,var(--d2) 55%,transparent 100%)}
.tab{position:absolute;left:0;top:0;width:164px;height:150px;background:#fff;border-radius:0 0 30px 0;display:flex;align-items:center;justify-content:center;box-shadow:0 6px 22px rgba(0,0,0,.35)}.tab img{width:158px;height:158px;object-fit:contain}
.reg{position:absolute;right:0;top:0;width:150px;height:142px;background:#fff;border-radius:0 0 0 26px;text-align:center;color:#222;font-weight:600;font-size:17px;padding-top:10px;box-shadow:0 6px 22px rgba(0,0,0,.35)}.reg img{width:96px;height:96px;object-fit:contain;display:block;margin:2px auto 0}
.ttl{position:absolute;left:0;right:0;top:var(--tt);text-align:center;color:#fff;text-shadow:0 4px 18px rgba(0,0,0,.65),0 1px 3px rgba(0,0,0,.6)}
.scr{font-family:var(--sf);color:var(--y);font-size:var(--ss);line-height:1}
h1{font-family:var(--hf);font-weight:800;font-size:var(--hs);line-height:1.1;letter-spacing:-.5px}
.dur{display:inline-block;margin-top:12px;font-family:OS;font-weight:700;font-size:36px;letter-spacing:1.5px;color:var(--dk);background:var(--y);padding:4px 26px 6px;border-radius:8px;text-shadow:none}
.pan{position:absolute;left:0;right:0;top:920px;bottom:0;background:#fff}
.fade{position:absolute;left:0;right:0;top:830px;height:91px;background:linear-gradient(to top,#fff,rgba(255,255,255,0))}
.rib{position:absolute;left:28px;top:896px;background:var(--y);color:var(--dk);font-weight:700;font-size:25px;border-radius:12px 12px 0 0;padding:7px 24px 6px}
.pr{position:absolute;left:28px;top:940px;width:684px;height:152px;border-radius:0 18px 18px 18px;background:linear-gradient(135deg,var(--p1),var(--p2));color:#fff;display:flex;align-items:center;box-shadow:0 8px 22px rgba(0,0,0,.25)}
.pr div{flex:1;text-align:center;border-right:2px solid rgba(255,255,255,.55);line-height:1.2}.pr div:last-child{border:0}
.pr i{font-style:normal;display:block;font-size:24px;font-weight:600;color:var(--y)}.pr b{display:block;font-family:RS;font-weight:800;font-size:46px}.pr s{text-decoration:none;font-size:21px;font-weight:500}
.n{position:absolute;left:744px;right:24px;top:932px;font-size:28px;font-weight:600;line-height:33.500px;color:#111}.n b{color:var(--p2);font-weight:700}
.n small{display:block;font-size:21px;line-height:27px;font-weight:500;color:#333}
.ic{position:absolute;left:24px;right:24px;top:1108px;display:flex;justify-content:space-between}.ic div{display:flex;align-items:center;gap:9px;font-weight:600;font-size:23.500px;color:#151515;line-height:1.05}.ic svg{width:46px;height:46px;padding:7px;border:2px solid var(--p2);border-radius:50%;color:var(--p2)}
.tr{position:absolute;left:0;right:0;top:1170px;height:80px;background:linear-gradient(90deg,var(--p1),var(--p2));color:#fff;display:flex;align-items:center;justify-content:space-around;text-align:center;padding:0 16px}.tr div{font-size:22px;font-weight:500;line-height:1.2}.tr b{display:block;color:var(--y);font-size:26px;font-weight:700}
.ft{position:absolute;left:28px;right:28px;top:1256px;display:flex;justify-content:space-between;align-items:center;color:var(--p1);font-weight:700;font-size:38px}.ft span{display:flex;align-items:center;gap:10px}.ft svg{width:42px;height:42px;background:#1fae54;color:#fff;border-radius:50%;padding:8px}.ft em{font-style:normal;font-size:29px;font-weight:600}
.fn{position:absolute;left:28px;right:28px;top:1311px;font-size:16.500px;font-weight:500;color:#444;white-space:nowrap;letter-spacing:-.1px}"""
def make(img,v,script,h,dur,rib,prices,nights,icons,fn):
    return f"""<style>{FONTS}{CSS}:root{{{v}}}</style><div class=bg style="background-image:url({jpg(img)})"></div><div class=top></div><div class=tab><img src="{LOGO}"></div><div class=reg>Registered with<img src="{HP}"></div>
<div class=ttl><div class=scr>{script}</div><h1>{h}</h1><div class=dur>{dur}</div></div><div class=fade></div><div class=pan></div><div class=rib>{rib}</div>
<div class=pr>{''.join(f'<div><i>{a}</i><b>{c}</b><s>{d}</s></div>' for a,c,d in prices)}</div><div class=n>{nights}</div>
<div class=ic>{''.join(f'<div>{IC[a]}<span>{t}</span></div>' for a,t in icons)}</div>
<div class=tr><div><b>Local Himachal DMC</b>Book direct with us</div><div><b>7+ years</b>of trust</div><div><b>5,000+</b>happy guests</div><div><b>Customise it</b>your days, your hotel</div></div>
<div class=ft><span>{IC['ph']}+91 70874 88961</span><em>www.suzutravels.com</em></div><div class=fn>{fn}</div>"""
def N(l): return ''.join(f'<div><b>{n} Night{"s" if n>1 else ""}</b> {p}</div>' for n,p in l)
R=[(2,'Shimla'),(3,'Manali'),(1,'Dharamshala'),(2,'Dalhousie'),(1,'Amritsar')]
I=[('bed','{}'),('car','Private car'),('food','Breakfast + dinner'),('see','Sightseeing')]
ic=lambda h:[('bed',h)]+I[1:]
fn="*Starting price, twin sharing, {}from Chandigarh, for travel 6 Jan to 14 Mar. Changes with dates and hotel. Picture is a collage."
P=[
('deluxe','raw/p_fam2.jpg',"--up:-96px;--tt:80px;--d:rgba(4,44,34,.78);--d2:rgba(4,44,34,.35);--y:#ffd93b;--dk:#06351f;--p1:#04381f;--p2:#0b6b38;--sf:GV;--ss:72px;--hf:RS;--hs:58px",'Beautiful tour of','Shimla - Manali - Dharamshala<br>Dalhousie - Amritsar','9 NIGHTS | 10 DAYS','Deluxe package, 3★ hotels',[('For 2 people','₹23,999*','per person'),('For 4 people','₹17,499*','per person'),('For 6 people','₹16,400*','per person')],N(R),ic('3★ hotels'),fn.format('')),
('premium','raw/p_prem.jpg',"--up:-112px;--tt:84px;--d:rgba(6,14,38,.72);--d2:rgba(6,14,38,.3);--y:#f5cf76;--dk:#0b1838;--p1:#0a1738;--p2:#1c3a78;--sf:GV;--ss:72px;--hf:PF;--hs:58px",'Premium tour of','Shimla - Manali - Dharamshala<br>Dalhousie - Amritsar','9 NIGHTS | 10 DAYS','Premium package, 4★ hotels',[('For 2 people','₹32,399*','per person'),('For 4 people','₹23,699*','per person'),('For 6 people','₹22,199*','per person')],N(R),ic('4★ hotels'),fn.format('')),
('honeymoon','raw/p_hm.jpg',"--up:-96px;--tt:74px;--d:rgba(60,10,60,.6);--d2:rgba(60,10,60,.22);--y:#ffe08a;--dk:#5a0f35;--p1:#5a0f35;--p2:#b3204f;--sf:GV;--ss:92px;--hf:PF;--hs:82px",'Snow honeymoon in','Shimla - Manali','5 NIGHTS | 6 DAYS','Just for the two of you',[('Deluxe 3★','₹13,000*','per person'),('Premium 4★','₹17,500*','per person'),('Luxury 5★','Ask us','for your dates')],N([(2,'Shimla'),(3,'Manali')])+'<small style="margin-top:8px">The Ridge, Mall Road, Kufri<br>Solang Valley, Hadimba<br>Old Manali cafés</small>',ic('Couple stay'),fn.format('')),
]
with sync_playwright() as p:
    br=p.chromium.launch()
    for n,img,v,*a in P:
        pg=br.new_page(viewport={'width':1080,'height':1350},device_scale_factor=2);pg.set_content(make(img,v,*a));pg.wait_for_timeout(500)
        print(n,pg.evaluate("[...document.querySelectorAll('.fn,h1,.n div,.ic,.tr,.ft')].filter(e=>e.scrollWidth>e.clientWidth+1).map(e=>e.className+e.textContent.slice(0,30)+e.scrollWidth+'/'+e.clientWidth)"))
        pg.screenshot(path=f'out/poster_{n}.jpg',type='jpeg',quality=93);pg.close()
    br.close()
