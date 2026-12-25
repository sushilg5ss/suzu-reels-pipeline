import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
F='/home/claude/rp/assets/fonts/NotoSansDevanagari-'
def font(w,s): return ImageFont.truetype(F+w+'.ttf',s,layout_engine=ImageFont.Layout.RAQM)
LAT='/home/claude/rp/assets/fonts/Inter-SemiBold.otf'
GOLD=(255,206,92,255);WHITE=(255,255,255,255);CYAN=(150,226,255,255)
import re
def runs(t): return [r for r in re.split(r'([A-Za-z0-9·&./]+(?: [A-Za-z0-9·&./]+)*)',t) if r]
def mlen(d,t,f,g): return sum(d.textlength(r,font=g if re.match(r'[A-Za-z0-9·&./]',r) else f) for r in runs(t))
def mix(d,x,y,t,f,g,dy,col):
    for r in runs(t):
        l=bool(re.match(r'[A-Za-z0-9·&./]',r));d.text((x,y+f.getmetrics()[0]),r,font=g if l else f,fill=col,anchor='ls');x+=d.textlength(r,font=g if l else f)
def wrap(d,txt,f,mx):
    ws=txt.split();L=[];c=''
    for w in ws:
        n=(c+' '+w).strip()
        if d.textlength(n,font=f)>mx and c: L.append(c);c=w
        else: c=n
    return L+[c]
def text_img(txt,size,col,weight='ExtraBold',mx=900,stroke=7,lh=1.32):
    f=font(weight,size);d=ImageDraw.Draw(Image.new('L',(8,8)));L=wrap(d,txt,f,mx)
    if len(L)==2 and len(L[1].split())==1 and len(L[0].split())>2:
        a=txt.split();k=len(a)//2;L=[' '.join(a[:k+len(a)%2]),' '.join(a[k+len(a)%2:])]
    h=int(size*lh*len(L)+size*.7);im=Image.new('RGBA',(1080,h),(0,0,0,0))
    sh=Image.new('RGBA',im.size,(0,0,0,0));ds=ImageDraw.Draw(sh);dd=ImageDraw.Draw(im)
    for i,l in enumerate(L):
        y=int(size*.2+i*size*lh);x=540-dd.textlength(l,font=f)/2
        ds.text((x,y+5),l,font=f,fill=(0,0,0,210),stroke_width=stroke+3,stroke_fill=(0,0,0,210))
        dd.text((x,y),l,font=f,fill=col,stroke_width=stroke,stroke_fill=(12,10,8,255))
    sh=sh.filter(ImageFilter.GaussianBlur(7));sh.alpha_composite(im);return np.array(sh)
def card(txt):   # small time/place card, top left
    f=font('Bold',38);d=ImageDraw.Draw(Image.new('L',(8,8)));g=ImageFont.truetype(LAT,34);w=int(mlen(d,txt,f,g))+64
    im=Image.new('RGBA',(w,78),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,77),16,fill=(14,12,10,205));d.rectangle((0,14,7,63),fill=GOLD)
    mix(d,32,10,txt,f,g,3,WHITE);return np.array(im)
def band(l2,latin=False):
    H=236;im=Image.new('RGBA',(1080,H),(0,0,0,0));a=np.zeros((H,1080,4),np.uint8);a[...,:3]=(12,10,9)
    y=np.arange(H);a[...,3]=(np.clip(y/38,0,1)**1.2*252).astype(np.uint8)[:,None];im=Image.fromarray(a);d=ImageDraw.Draw(im)
    f=font('ExtraBold',52);t='भारत दर्शन';w=d.textlength(t,font=f);g=ImageFont.truetype(LAT,30);s='SUZU TRAVELS';ws=d.textlength(s,font=g)
    x=540-(w+ws+46)/2;d.text((x,46),t,font=f,fill=GOLD);d.rectangle((x+w+21,70,x+w+24,112),fill=(255,206,92,140));d.text((x+w+46,46+f.getmetrics()[0]),s,font=g,fill=(236,232,224,255),anchor='ls')
    d.line((300,42,780,42),fill=(255,206,92,170),width=2)
    if latin:
        g2=ImageFont.truetype(LAT,25);a1='असली फ़ोटो  ';f2=font('SemiBold',29);w1=d.textlength(a1,font=f2);w2=d.textlength(l2,font=g2);x=540-(w1+w2)/2
        d.text((x,134),a1,font=f2,fill=(120,235,150,255));d.text((x+w1,134+f2.getmetrics()[0]),l2,font=g2,fill=(215,210,202,255),anchor='ls')
    else:
        f2=font('SemiBold',29);g2=ImageFont.truetype(LAT,26);w=mlen(d,l2,f2,g2);mix(d,540-w/2,134,l2,f2,g2,3,(208,203,195,255))
    return np.array(im)
def blend(fr,im,x,y,a=1.0):
    h,w=im.shape[:2];y0=max(0,y);x0=max(0,x);y1=min(fr.shape[0],y+h);x1=min(fr.shape[1],x+w)
    if y1<=y0 or x1<=x0: return
    s=im[y0-y:y1-y,x0-x:x1-x];m=s[...,3];ys=np.where(m.any(1))[0]
    if not len(ys): return
    s=s[ys[0]:ys[-1]+1];y0+=ys[0];r=fr[y0:y0+len(s),x0:x1]
    al=(s[...,3:4].astype(np.uint16)*int(a*256)>>8);r[:]=((r.astype(np.uint16)*(255-al)+s[...,2::-1].astype(np.uint16)*al)//255).astype(np.uint8)
