import numpy as np,cv2,math
from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1920,1080
SAN='/home/claude/rp/assets/fonts/NotoSansDevanagari-';SER='/usr/share/fonts/truetype/noto/NotoSerifDevanagari-Black.ttf';INT='/home/claude/rp/assets/fonts/Inter-SemiBold.otf'
def F(p,s): return ImageFont.truetype(p if '/' in p else SAN+p+'.ttf',s,layout_engine=ImageFont.Layout.RAQM)
def tw(t,f): return ImageDraw.Draw(Image.new('L',(8,8))).textlength(t,font=f)
def line(parts,pad=30,sh=9):
    """parts: (text,font,colour) on one baseline -> RGBA with soft shadow"""
    w=int(sum(tw(t,f) for t,f,_ in parts))+pad*2;asc=max(f.getmetrics()[0] for _,f,_ in parts);h=asc+max(f.getmetrics()[1] for _,f,_ in parts)+pad*2
    im=Image.new('RGBA',(w,h));s=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);ds=ImageDraw.Draw(s);x=pad
    for t,f,c in parts:
        d.text((x,pad+asc),t,font=f,fill=c,anchor='ls');ds.text((x,pad+asc+2),t,font=f,fill=(0,0,0,235),anchor='ls',stroke_width=3,stroke_fill=(0,0,0,235));x+=tw(t,f)
    s=s.filter(ImageFilter.GaussianBlur(sh));s.alpha_composite(im);return np.array(s)
def blend(fr,im,x,y,a=1.):
    if a<=0: return
    h,w=im.shape[:2];x=int(x);y=int(y);y0,x0,y1,x1=max(0,y),max(0,x),min(H,y+h),min(W,x+w)
    if y1<=y0 or x1<=x0: return
    s=im[y0-y:y1-y,x0-x:x1-x];r=fr[y0:y1,x0:x1];al=(s[...,3:4].astype(np.uint16)*int(min(1,a)*256)>>8);r[:]=((r.astype(np.uint16)*(255-al)+s[...,:3].astype(np.uint16)*al)//255).astype(np.uint8)
GOLD=(255,214,128,255);WH=(245,241,234,255);DIM=(205,200,192,255)
def banner():
    return line([('भारत दर्शन',F('Bold',33),GOLD),('   |   ',F(INT,24),(255,214,128,150)),('Suzu Travels',F(INT,27),WH)],24,7)
def goldtext(txt,size,font=SER,track=0):
    """engraved gold lettering: (rgb uint8, alpha uint8)"""
    f=F(font,size);w=int(tw(txt,f))+160;h=int(size*1.75)+80;m=Image.new('L',(w,h));ImageDraw.Draw(m).text((80,40+f.getmetrics()[0]),txt,font=f,fill=255,anchor='ls');m=np.array(m)
    a=m.astype(np.float32)/255;e=cv2.GaussianBlur(a,(0,0),size*.018);gx=cv2.Sobel(e,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(e,cv2.CV_32F,0,1,ksize=5);li=np.clip(-(gx*.5+gy)*1.0,-1,1)
    ys=np.where(a.max(1)>.5)[0];v=np.clip((np.arange(h)-ys[0])/max(1,ys[-1]-ys[0]),0,1)
    st=np.array([[255,246,205],[255,214,120],[214,150,48],[255,222,140],[150,92,24]],np.float32);p=[0,.3,.52,.62,1];c=np.stack([np.interp(v,p,st[:,k]) for k in range(3)],1)[:,None,:]
    n=cv2.GaussianBlur(np.random.default_rng(3).normal(size=(h,w)).astype(np.float32),(0,0),1.2)*9
    rgb=np.clip(np.repeat(c,w,1)+li[...,None]*95+n[...,None],0,255).astype(np.uint8);return rgb,m
class Embers:
    def __init__(s,n,seed=1,up=60,cx=None):
        r=np.random.default_rng(seed);s.p=r.uniform(0,1,(n,2))*(W,H);s.z=r.uniform(.3,1,n)**2;s.v=np.stack([r.normal(0,22,n),-r.uniform(.4,1.6,n)*up],1);s.ph=r.uniform(0,6.3,n);s.fq=r.uniform(1,4,n)
    def draw(s,fr,t,g=1.):
        l=np.zeros((H//2,W//2,3),np.uint8)
        for i in range(len(s.z)):
            x=(s.p[i,0]+s.v[i,0]*t+18*math.sin(s.ph[i]+t*s.fq[i]))%W;y=(s.p[i,1]+s.v[i,1]*t*(1+s.z[i]))%H;b=(.45+.55*math.sin(s.ph[i]*3+t*s.fq[i]*2)**2)*g*s.z[i];r=1+2.0*s.z[i]
            cv2.circle(l,(int(x*8),int(y*8)),int(r*8),(int(255*b),int(150*b),int(50*b)),-1,cv2.LINE_AA,4)
        gl=cv2.GaussianBlur(l,(0,0),5);l=cv2.addWeighted(l,1,gl,1.6,0);cv2.add(fr,cv2.resize(l,(W,H),interpolation=cv2.INTER_LINEAR),fr)
def dust_num(txt,sub):
    """numeral written in golden dust, laid on the arena floor in perspective -> function(age)->RGB add layer"""
    f=F(SER,330);w=int(tw(txt,f));im=Image.new('L',(1400,560));d=ImageDraw.Draw(im);d.text((700-w/2,330),txt,font=f,fill=255,anchor='ls')
    g=F('ExtraBold',110);d.text((700-tw(sub,g)/2,500),sub,font=g,fill=255,anchor='ls');m=np.array(im).astype(np.float32)/255
    M=cv2.getPerspectiveTransform(np.float32([[0,0],[1400,0],[1400,560],[0,560]]),np.float32([[560,742],[1360,742],[1600,1076],[320,1076]]));m=cv2.warpPerspective(m,M,(W,H),flags=cv2.INTER_LINEAR)
    r=np.random.default_rng(len(txt)+7);n=cv2.resize(r.random((H//3,W//3)).astype(np.float32),(W,H),interpolation=cv2.INTER_NEAREST);nb=cv2.GaussianBlur(cv2.resize(r.random((40,70)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC),(0,0),20)
    y0=700
    def lay(fr,age,life):
        k=min(1,age/.16);out=max(0,(age-(life-.28))/.28);th=.25+.9*out
        a=m[y0:]*(np.clip((n[y0:]*.55+nb[y0:]*.6-th*.62)*5+k*1.2,0,1))*k*(1-out*.6)
        gl=cv2.GaussianBlur(cv2.resize(a,(W//4,(H-y0)//4)),(0,0),7);gl=cv2.resize(gl,(W,H-y0))
        I=a*1.0*(.72+.45*n[y0:])+gl*.75+(m[y0:]*max(0,1-age/.2)*.8);reg=fr[y0:];sha=(1-.55*np.clip(a+gl*.6,0,1))[...,None]
        reg[:]=np.clip(reg*sha+np.stack([I*255,I*190,I*84],-1),0,255).astype(np.uint8)
    return lay
