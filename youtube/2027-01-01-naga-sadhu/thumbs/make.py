from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance,features
import numpy as np
print(features.check('raqm'));U='/mnt/user-data/uploads/Downloads/';F='/home/claude/cd/fonts/'
W,H=1920,1080
def bg(p,z=1.,cx=.5,cy=.5,con=1.08,sat=1.12):
    im=Image.open(p).convert('RGB');w,h=im.size;s=max(W/w,H/h)*z;im=im.resize((round(w*s),round(h*s)),Image.LANCZOS);x=round((im.width-W)*cx);y=round((im.height-H)*cy);im=im.crop((x,y,x+W,y+H))
    return ImageEnhance.Color(ImageEnhance.Contrast(im).enhance(con)).enhance(sat)
def dark(im,x1,a):
    m=np.clip(1-np.arange(W)/x1,0,1)**.8*a;A=np.asarray(im).astype(float)*(1-m[None,:,None])+np.array([4,8,16])*m[None,:,None];return Image.fromarray(A.astype('uint8'))
def tx(im,s,x,y,sz,font,c0,c1,st=10,glow=None,rot=0):
    f=ImageFont.truetype(F+font,sz,layout_engine=ImageFont.Layout.RAQM)
    if 'Baloo' in font:f.set_variation_by_axes([800])
    L=Image.new('L',(W,H),0);ImageDraw.Draw(L).text((x,y),s,font=f,fill=255,anchor='ls');b=L.getbbox();S=Image.new('L',(W,H),0);ImageDraw.Draw(S).text((x,y),s,font=f,fill=255,anchor='ls',stroke_width=st)
    g=S.filter(ImageFilter.GaussianBlur(26))
    if glow:im.paste(Image.new('RGB',(W,H),glow),(0,0),g.point(lambda v:min(255,int(v*.9))))
    sh=Image.new('L',(W,H),0);sh.paste(S,(8,12));im.paste((0,0,0),(0,0),sh.filter(ImageFilter.GaussianBlur(8)));im.paste((0,0,0),(0,0),S)
    g=np.linspace(0,1,b[3]-b[1])[:,None,None];col=(np.array(c0)*(1-g)+np.array(c1)*g);A=Image.fromarray(np.broadcast_to(col,(b[3]-b[1],W,3)).astype('uint8'));G=Image.new('RGB',(W,H));G.paste(A,(0,b[1]));im.paste(G,(0,0),L);return b
Y0,Y1=(255,240,90),(255,170,0);WH=((255,255,255),(225,232,240));RD=((255,86,40),(214,10,10))
a=dark(bg(U+'Man_dissolving_into_dust_0bd877b2_2K.png',1.0),1000,.75)
print(tx(a,'कुंभ के बाद',66,300,150,'Mukta-ExtraBold.ttf',*WH));print(tx(a,'कहाँ',60,590,300,'Mukta-ExtraBold.ttf',Y0,Y1));print(tx(a,'ग़ायब?',60,940,330,'Mukta-ExtraBold.ttf',*RD,st=12,glow=(120,10,0)))
a.save('a.jpg',quality=93)
b=dark(bg(U+'Sadhu_holding_trishul_on_ridge_4024d27e_2K.png',1.0),1000,.55)
tx(b,'ये जाते',60,330,240,'Mukta-ExtraBold.ttf',*WH);tx(b,'कहाँ हैं?',60,960,330,'Mukta-ExtraBold.ttf',Y0,Y1,st=12)
b.save('b.jpg',quality=93)
s=Image.new('RGB',(1300,820),(24,24,24))
for i,q in enumerate((a,b)):s.paste(q.resize((640,360),Image.LANCZOS),(5+650*i,5));s.paste(q.resize((168,94),Image.LANCZOS),(5+650*i,380))
s.save('s.jpg')
