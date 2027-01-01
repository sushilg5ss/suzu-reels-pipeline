import base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
def uri(f,w=1800):
    im=Image.open('raw/'+f).convert('RGBA' if f=='logo.png' else 'RGB')
    if f=='logo.png':
        b=io.BytesIO();im.save(b,'PNG');return 'data:image/png;base64,'+base64.b64encode(b.getvalue()).decode()
    if im.width>w*1.4: im=im.resize((w,int(im.height*w/im.width)))
    b=io.BytesIO();im.save(b,'JPEG',quality=93);return 'data:image/jpeg;base64,'+base64.b64encode(b.getvalue()).decode()
LOGO=uri('logo.png')
CSS="""*{margin:0;box-sizing:border-box}body{font-family:Poppins,Inter;color:#fff;width:100vw;height:100vh;overflow:hidden;position:relative;background:#0a1c33}
.bg{position:absolute;inset:0;background-size:cover}.sh{position:absolute;left:0;right:0;bottom:0;height:56%;background:linear-gradient(to top,rgba(6,18,36,.96) 0%,rgba(6,18,36,.74) 42%,rgba(6,18,36,0) 100%)}
.logo{position:absolute;left:40px;top:40px;width:132px;height:132px;border-radius:50%;background:#fff;padding:5px;object-fit:contain}
.t{position:absolute;left:56px;right:56px;bottom:56px}.k{font-weight:600;font-size:34px;color:#ffd574;margin-bottom:6px}
h1{font-weight:800;font-size:84px;line-height:1.04;letter-spacing:-1px}p{font-weight:500;font-size:38px;line-height:1.35;margin-top:14px}
.pr{display:inline-block;margin-top:22px;background:#ffd574;color:#0a1c33;border-radius:18px;padding:12px 28px;font-weight:800;font-size:54px;line-height:1.1}.pr small{font-weight:600;font-size:28px}
.f{font-size:22px;font-weight:500;color:#dfe7f2;margin-top:16px}"""
def page(img,pos,k,h,p='',price='',f='',size='cover',h1=84):
    return f"""<style>{CSS}h1{{font-size:{h1}px}}</style><div class=bg style="background-image:url({uri(img)});background-position:{pos};background-size:{size}"></div><div class=sh></div><img class=logo src="{LOGO}"><div class=t><div class=k>{k}</div><h1>{h}</h1>{f'<p>{p}</p>' if p else ''}{f'<div class=pr>{price}</div>' if price else ''}{f'<div class=f>{f}</div>' if f else ''}</div>"""
def split(img,pos,ih,k,h,p,price,f,h1,x='',left=56):
    return f"""<style>{CSS}h1{{font-size:{h1}px}}.bg{{bottom:auto;height:{ih}px}}.fd{{position:absolute;left:0;right:0;top:{ih-130}px;height:131px;background:linear-gradient(to top,#0a1c33,rgba(10,28,51,0))}}.t{{bottom:auto;top:{ih-14}px;left:{left}px}}{x}</style><div class=bg style="background-image:url({uri(img)});background-position:{pos}"></div><div class=fd></div><img class=logo src="{LOGO}"><div class=t><div class=k>{k}</div><h1>{h}</h1>{f'<p>{p}</p>' if p else ''}<div class=pr>{price}</div><div class=f>{f}</div></div>"""
F1="*Per person on twin sharing, 4 people in one cab, 3★ hotels, from Chandigarh, for travel 6 Jan to 14 Mar. Pictures are representative."
H1="*Per person, minimum 2 people, 4★ hotels, from Chandigarh. Rate changes with dates and hotel. Pictures are representative."
J=[
('fam_c1',1080,1080,split('fam2.png','50% 50%',640,'5 nights / 6 days','Shimla + Manali family trip','','from ₹12,499* <small>per person</small>',F1,70)),
('fam_c2',1080,1080,page('ridge.png','72% 50%','Nights 1 and 2','Shimla','The Ridge, Mall Road and Kufri')),
('fam_c3',1080,1080,page('solang.jpg','50% 46%','Nights 3, 4 and 5','Manali','Solang Valley, Hadimba Temple, Old Manali')),
('fam_c4',1080,1080,page('car.png','76% 50%','For your family only','Private cab<br>all 6 days','With a driver who knows hill roads')),
('fam_c5',1080,1080,page('room.png','62% 50%','Included in the price','Hotels, breakfast<br>and dinner','3★, 4★ or 5★. You choose, we plan it.','','Pictures are representative.',h1=74)),
('hm_c1',1080,1080,page('cpl1.png','50% 30%','5 nights / 6 days','Himachal<br>honeymoon','','from ₹17,500* <small>per person, 4★</small>',H1,h1=82)),
('hm_c2',1080,1080,page('shimla.png','50% 50%','Nights 1 and 2','Shimla','Evening walks on the Ridge, a day in Kufri')),
('hm_c3',1080,1080,page('solang.jpg','50% 46%','Nights 3, 4 and 5','Manali','Solang Valley and Old Manali cafés')),
('hm_c4',1080,1080,page('car.png','76% 50%','Just the two of you','Private cab<br>all 6 days','Stop wherever you like for photos')),
('hm_c5',1080,1080,page('room.png','62% 50%','Included in the price','4★ stay, breakfast<br>and dinner','Want 5★ or a resort? We can upgrade it.','','Pictures are representative.',h1=74)),
('fam_s45',1080,1350,split('umb.jpg','50% 76%',800,'Shimla + Manali, 5 nights / 6 days','Take the family to the hills','Hotel, private cab, breakfast, dinner and sightseeing in one price','from ₹12,499* <small>per person</small>',F1,68)),
('fam_s916',1080,1920,split('umb.jpg','50% 72%',1010,'Shimla + Manali, 5 nights / 6 days','Take the family<br>to the hills','Hotel, private cab, breakfast, dinner and sightseeing in one price','from ₹12,499* <small>per person</small>',F1,84,'.logo{top:270px}.t{right:130px}',64)),
]
with sync_playwright() as p:
    b=p.chromium.launch();
    for n,w,h,html in J:
        pg=b.new_page(viewport={'width':w,'height':h});pg.set_content(html);pg.wait_for_timeout(250);pg.screenshot(path=f'out/{n}.jpg',type='jpeg',quality=92);pg.close()
    b.close()
def sheet(ns,o,H=640):
    ims=[Image.open(f'out/{n}.jpg') for n in ns];ims=[i.resize((int(i.width*H/i.height),H)) for i in ims]
    W=Image.new('RGB',(sum(i.width+10 for i in ims),H),'white');x=0
    for i in ims: W.paste(i,(x,0));x+=i.width+10
    W.save(o)
sheet(['fam_c1','fam_c4','hm_c1'],'s1.jpg');sheet(['fam_c4','fam_c5','hm_c1'],'s2.jpg');sheet(['hm_c2','hm_c4','hm_c5'],'s3.jpg');sheet(['fam_s45','fam_s916'],'s4.jpg',1000)
