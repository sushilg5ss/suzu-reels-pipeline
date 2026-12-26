import numpy as np,cv2
from PIL import Image,ImageDraw,ImageFilter
from gfx import F,INT,tw
W,H=1920,1080
GOLD=((255,250,196),(255,208,40),(240,120,12));WHITE=((255,255,255),(255,255,255),(226,226,226));RED=(196,16,20,255)
def base(p,sat=1.14,br=1.06):
    a=cv2.imread(p)[...,::-1];a=cv2.resize(a,(W,int(round(a.shape[0]*W/a.shape[1]))),interpolation=cv2.INTER_LANCZOS4);y=(a.shape[0]-H)//2;a=a[max(0,y):max(0,y)+H];a=cv2.resize(a,(W,H)) if a.shape[0]!=H else a
    a=cv2.addWeighted(a,1.45,cv2.GaussianBlur(a,(0,0),2.4),-.45,0).astype(np.float32)/255;g=a.mean(2,keepdims=True);return np.clip((g+(a-g)*sat)*br,0,1)
def fit(t,w,mx=400,fn='ExtraBold'):
    s=mx
    while tw(t,F(fn,s))>w: s-=2
    return F(fn,s),s
def text(im,t,f,x,y,ramp,st,anchor='ls',sh=16):
    s=Image.new('RGBA',im.size);ImageDraw.Draw(s).text((x,y+8),t,font=f,fill=(0,0,0,255),anchor=anchor,stroke_width=st+10,stroke_fill=(0,0,0,255));im.alpha_composite(s.filter(ImageFilter.GaussianBlur(sh)))
    l=Image.new('RGBA',im.size);ImageDraw.Draw(l).text((x,y),t,font=f,fill=(255,255,255,255),anchor=anchor,stroke_width=st,stroke_fill=(26,6,2,255))
    m=Image.new('L',im.size);ImageDraw.Draw(m).text((x,y),t,font=f,fill=255,anchor=anchor);m=np.array(m);ys=np.where(m.max(1)>60)[0];v=np.clip((np.arange(H)-ys[0])/(ys[-1]-ys[0]),0,1);G=np.stack([np.interp(v,(0,.42,1),[q[i] for q in ramp]) for i in range(3)],1)[:,None,:];a=np.array(l);k=m[...,None]/255.;a[...,:3]=(a[...,:3]*(1-k)+G*k).astype(np.uint8);im.alpha_composite(Image.fromarray(a))
def strap(im,t,x,y,w,h,col=RED,ink=(255,255,255,255),ctr=True):
    s=Image.new('RGBA',im.size);d=ImageDraw.Draw(s);d.rounded_rectangle((x,y+8,x+w,y+h+8),18,fill=(0,0,0,220));im.alpha_composite(s.filter(ImageFilter.GaussianBlur(14)))
    d=ImageDraw.Draw(im);d.rounded_rectangle((x,y,x+w,y+h),18,fill=col,outline=(255,214,96,255),width=4);f,sz=fit(t,w-64,int(h*.70));a,b=f.getmetrics();d.text((x+w/2,y+h/2+sz*.27),t,font=f,fill=ink,anchor='ms')
def brand(im,x,y):
    f=F('Bold',38);g=F(INT,31);d=ImageDraw.Draw(im);d.text((x,y),'भारत दर्शन',font=f,fill=(255,214,120,255),anchor='ls',stroke_width=3,stroke_fill=(0,0,0,255));d.text((x+tw('भारत दर्शन',f)+16,y),'| Suzu Travels',font=g,fill=(245,240,232,255),anchor='ls',stroke_width=3,stroke_fill=(0,0,0,255))
def save(im,n): im.convert('RGB').save(n,quality=93,subsampling=0)
# 1 the god of justice
a=base('th/scale.png');x=np.linspace(0,1,W)[None,:,None];a=np.clip(a*(1-.25*np.clip((.40-x)/.2,0,1)),0,1);im=Image.fromarray((a*255).astype(np.uint8)).convert('RGBA')
brand(im,56,82)
f,_=fit('कलियुग के',640,250);text(im,'कलियुग के',f,52,330,WHITE,10)
f,_=fit('न्याय के',860,400);f=F('ExtraBold',285);text(im,'न्याय के',f,46,590,GOLD,12);text(im,'देवता',F('ExtraBold',285),46,850,GOLD,12)
strap(im,'बाबा सिद्ध चानो की कथा',48,918,800,122)
save(im,'thumb_1.jpg')
# 2 the face-off
a=base('th/face.png',1.1,1.08);y=np.linspace(0,1,H)[:,None,None];a=a*(1-.80*np.clip((y-.62)/.28,0,1));im=Image.fromarray((a*255).astype(np.uint8)).convert('RGBA')
f,_=fit('कलियुग के न्याय के देवता',1560,260);text(im,'कलियुग के न्याय के देवता',f,60,868,GOLD,11);strap(im,'बाबा सिद्ध चानो की कथा: 22 दिन श्रीकृष्ण से युद्ध',62,926,1560,122)
save(im,'thumb_2.jpg')
# 3 sunrise
a=base('th/sun.png',1.12,1.1);a=a*(1-.75*np.clip((y-.66)/.25,0,1));im=Image.fromarray((np.clip(a,0,1)*255).astype(np.uint8)).convert('RGBA')
f,_=fit('कलियुग के न्याय के देवता',1560,260);text(im,'कलियुग के न्याय के देवता',f,60,868,GOLD,11);strap(im,'बाबा सिद्ध चानो की अनसुनी कहानी',62,926,1100,122)
save(im,'thumb_3.jpg')
b=[cv2.resize(cv2.imread(f'thumb_{i}.jpg'),(1120,630),interpolation=cv2.INTER_AREA) for i in(1,2,3)]
s=[cv2.resize(q,(246,138),interpolation=cv2.INTER_AREA) for q in b];r=np.zeros((160,1120,3),np.uint8)
for i,q in enumerate(s): r[10:148,20+i*280:266+i*280]=q
cv2.imwrite('th/T.jpg',np.vstack(b+[r]))
