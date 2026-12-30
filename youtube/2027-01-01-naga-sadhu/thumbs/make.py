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

M='Mukta-ExtraBold.ttf';P1=U+'Man_dissolving_into_dust_0bd877b2_2K.png';P2=U+'Sadhu_holding_trishul_on_ridge_4024d27e_2K.png'
def pill(im,s,x,y,sz):
    f=ImageFont.truetype(F+M,sz,layout_engine=ImageFont.Layout.RAQM);b=ImageDraw.Draw(im).textbbox((x,y),s,font=f,anchor='ls');ImageDraw.Draw(im).rounded_rectangle((b[0]-26,b[1]-18,b[2]+26,b[3]+20),18,fill=(200,12,12));ImageDraw.Draw(im).text((x,y),s,font=f,fill=(255,255,255),anchor='ls')
def mk(p,z,cx,x1,a,L,out,pl=None):
    im=dark(bg(p,z,cx=cx),x1,a)
    if pl:pill(im,*pl)
    for l in L:print(out,l[0],tx(im,*l[:6],*l[6:7] if False else (),**(l[7] if len(l)>7 else {})) if False else tx(im,l[0],l[1],l[2],l[3],M,*l[4],**(l[5] if len(l)>5 else {})))
    im.save(out,quality=93);return im
YL=(Y0,Y1);G=dict(st=12,glow=(120,10,0))
A=mk(P1,1.0,.5,1050,.8,[('नागा साधु',56,430,238,WH),('कहाँ ग़ायब',56,710,216,YL),('हो जाते हैं?',56,960,196,RD,G)],'v1.jpg',('कुंभ के बाद',84,170,96))
B=mk(P1,1.0,.5,1050,.8,[('नागा साधु',56,440,238,WH),('कहाँ',56,745,280,YL),('लुप्त?',450,968,250,RD,G)],'v2.jpg',('कुंभ के बाद',84,170,96))
C=mk(P2,1.0,.5,1000,.6,[('नागा साधु',56,290,250,WH),('जाते',56,585,230,YL),('कहाँ हैं?',56,980,330,YL,dict(st=12))],'v3.jpg')
s=Image.new('RGB',(1300,860),(24,24,24))
for i,q in enumerate((A,B,C)):s.paste(q.resize((640,360),Image.LANCZOS),(5+650*(i%2),5+370*(i//2)));s.paste(q.resize((168,94),Image.LANCZOS),(660+180*i,390))
s.save('s2.jpg')
