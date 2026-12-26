import subprocess,sys,os,math,re,importlib.util,numpy as np,cv2
from edl import *
sys.path.append('../build')
import gfx
from gfx import F,tw,goldtext,Embers,SER,INT,GOLD,WH,DIM
from PIL import Image,ImageDraw,ImageFilter
W,H=1080,1920;gfx.W,gfx.H=W,H
from gfx import blend,line
cv2.setNumThreads(1)
sp=importlib.util.spec_from_file_location('fe','../build/edl.py');fe=importlib.util.module_from_spec(sp);sp.loader.exec_module(fe)
rs=open('../build/render.py').read();exec(rs[rs.index('x=np.arange(256)'):rs.index('yy,xx=')]);HITF=eval(rs[rs.index('HIT=[')+4:rs.index('HF=[')])
FS={s[0]:s for s in fe.S};NAMES={s[0]:i for i,s in enumerate(S)}
def filmseg(clip,a):
    c=[s for s in fe.S if s[1]==clip];return min(c,key=lambda s:0 if s[2]<=a<s[3] else abs(s[2]-a))[0] if c else None
LK={s[0]:LOOK.get(filmseg(s[1],s[2]),'neu') for s in S if s[1] and s[1]!='STILL'}
HF=[(0,.3),(round(T['title']*24),1.4),(round(T['end']*24),.9)]
for k,o,v in HITF:
    if k in('title','end'): continue
    s=FS[k];ct=s[2]+o*(s[4] or 1)
    for r in S:
        if r[1]==s[1] and r[2]+.04<=ct<r[3]-.08: HF.append((round((T[r[0]]+(ct-r[2])/r[4])*24),v))
yy,xx=np.mgrid[0:H,0:W].astype(np.float32);rr=((xx/W-.5)**2*.7+(yy/H-.5)**2*1.3);vg=np.clip(1.04-rr*.55,0,1)
vg*=1-.42*np.exp(-((yy-1365)/150)**2)*np.exp(-((xx-540)/620)**4)      # calm band behind the captions
vg*=1-.30*np.clip((290-yy)/180,0,1);VIG=np.repeat((np.clip(vg,0,1)*255).astype(np.uint8)[...,None],3,2);del yy,xx,rr,vg
GR=[np.repeat(np.clip(cv2.GaussianBlur(np.random.default_rng(i).normal(128,30,(H,W)).astype(np.float32),(0,0),.8),0,255).astype(np.uint8)[...,None],3,2) for i in range(5)]
def reader(c,a,n,x0,x1):
    p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{a:.4f}','-i',f'src/{c}.mp4','-an','-vf','scale=1920:1080','-r','24','-frames:v',str(n),'-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE,bufsize=1920*1080*3);last=None
    for f in range(n):
        b=p.stdout.read(1920*1080*3)
        if len(b)==1920*1080*3: last=np.frombuffer(b,np.uint8).reshape(1080,1920,3)
        k=f/max(1,n-1);k=k*k*(3-2*k);cx=(x0+(x1-x0)*k)*1920;z=1+.055*math.exp(-f/3.2)+.018*f/n;h=1080/z;w=h*9/16;cx=max(w/2,min(1920-w/2,cx));s=W/w
        M=np.float32([[s,0,W/2-s*cx],[0,s,H/2-s*540]]);fr=cv2.warpAffine(last,M,(W,H),flags=cv2.INTER_CUBIC);bl=cv2.GaussianBlur(fr,(0,0),2.2);yield cv2.addWeighted(fr,1.45,bl,-.45,0)
    p.stdout.close();p.wait()
def shake(fr,f):
    s=0;g=0
    for h,v in HF:
        d=f-h
        if 0<=d<20: s+=v*math.exp(-d/6);g=max(g,v*max(0,1-d/3.2)*.30)
    if s>.03:
        z=1+.03*min(1.6,s);dx=(math.sin(f*2.9)*.7+math.sin(f*5.3))*9*s;dy=(math.sin(f*3.7+1)+.6*math.sin(f*6.1))*11*s;m=(z-1)*W*.5;dx=max(-m,min(m,dx));dy=max(-m,min(m,dy))
        fr=cv2.warpAffine(fr,np.float32([[z,0,W/2-z*W/2+dx],[0,z,H/2-z*H/2+dy]]),(W,H),borderMode=cv2.BORDER_REFLECT)
    if g>.02: fr=cv2.addWeighted(fr,1,np.full_like(fr,(255,236,196)),g,0)
    return fr
# ---------------------------------------------------------------- captions
def rich(txt,size,maxw=960,font='ExtraBold'):
    """*gold* words, white rest, heavy dark outline -> RGBA"""
    pt=[(q,i%2==1) for i,p in enumerate(txt.split('*')) for q in re.split('([A-Za-z]+)',p) if q];lat=lambda p:p[0].isascii() and p[0].isalpha()
    while True:
        f=F(font,size);fl=F(INT,int(size*.90));fs=[fl if lat(p) else f for p,_ in pt];w=sum(tw(p,g) for (p,_),g in zip(pt,fs))
        if w<=maxw: break
        size-=2
    pad=46;asc=f.getmetrics()[0];h=asc+f.getmetrics()[1]+pad*2;im=Image.new('RGBA',(int(w)+pad*2,h));sh=Image.new('RGBA',im.size);d=ImageDraw.Draw(im);ds=ImageDraw.Draw(sh);x=pad
    for (p,g),f in zip(pt,fs):
        ds.text((x,pad+asc+5),p,font=f,fill=(0,0,0,255),anchor='ls',stroke_width=9,stroke_fill=(0,0,0,255));x+=tw(p,f)
    sh=sh.filter(ImageFilter.GaussianBlur(7));x=pad
    for (p,g),f in zip(pt,fs): d.text((x,pad+asc),p,font=f,fill=(0,0,0,255),anchor='ls',stroke_width=6,stroke_fill=(14,8,4,255));x+=tw(p,f)
    x=pad
    for (p,g),f in zip(pt,fs): d.text((x,pad+asc),p,font=f,fill=(255,206,84,255) if g else (255,255,255,255),anchor='ls');x+=tw(p,f)
    sh.alpha_composite(im);return np.array(sh)
CAP=[]                                                  # start, end, picture, tag
def tag(t):
    f=F('Bold',38);w=int(tw(t,f))+56;im=Image.new('RGBA',(w,66));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,65),14,fill=(120,18,18,235));d.text((28,46),t,font=f,fill=(255,236,200,255),anchor='ls');return np.array(im)
for f_,a,b,s,ps in N:
    for i,(u,txt) in enumerate(ps):
        t0=s+(u-a)/Q-.05;t1=(s+(ps[i+1][0]-a)/Q-.05) if i+1<len(ps) else s+(b-a)/Q+.22;CAP.append([t0,t1,rich(txt,94),None])
for g,a,b,who,txt in D: CAP.append([T[g]+a-S[NAMES[g]][2],T[g]+b-S[NAMES[g]][2],rich(txt,88),tag(who)])
CAP.sort(key=lambda c:c[0])
for i in range(len(CAP)-1): CAP[i][1]=min(CAP[i][1],CAP[i+1][0]) if CAP[i+1][0]-CAP[i][1]<.35 else CAP[i][1]
for i in range(len(CAP)-1):
    if 0<CAP[i+1][0]-CAP[i][1]<.35: CAP[i][1]=CAP[i+1][0]
CY=1365
def captions(fr,t):
    for a,b,im,tg in CAP:
        if a<=t<b:
            q=t-a;z=1+.16*math.exp(-q*16)-.10*math.exp(-q*40);h,w=im.shape[:2]
            if abs(z-1)>.004: im=cv2.resize(im,(int(w*z),int(h*z)),interpolation=cv2.INTER_LINEAR);h,w=im.shape[:2]
            blend(fr,im,(W-w)//2,CY-h//2,min(1,(q+.04)/.08))
            if tg is not None: blend(fr,tg,(W-tg.shape[1])//2,CY-150,min(1,(q+.04)/.08))
BAN=line([('भारत दर्शन',F('Bold',42),GOLD),('   |   ',F(INT,30),(255,214,128,170)),('Suzu Travels',F(INT,36),WH)],24,7)
def pill(ps,h=52):
    w=int(sum(tw(t,f) for t,f in ps))+48;im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),h//2,fill=(0,0,0,165),outline=(255,255,255,120),width=2);x=24
    for t,f in ps: d.text((x,h*.70),t,font=f,fill=(255,255,255,255),anchor='ls');x+=tw(t,f)
    return np.array(im)
AIL=pill([('AI',F(INT,28)),(' से बने दृश्य',F('SemiBold',31))])
TX=(W-BAN.shape[1]-AIL.shape[1]+4)//2
def top(fr): blend(fr,BAN,TX,128);blend(fr,AIL,TX+BAN.shape[1]-4,128+(BAN.shape[0]-AIL.shape[0])//2)
HK=[rich('श्रीकृष्ण से',98),rich('*22 दिन का मल्लयुद्ध!*',112,1000)]
def hook(fr,t):
    if t<2.25:
        k=1
        for im,y in zip(HK,(372,496)): blend(fr,im,(W-im.shape[1])//2,y-im.shape[0]//2,k)
def gold_line(txt,size): 
    rgb,m=goldtext(txt,size);return rgb,m
def lay(fr,g,cx,cy,z=1.,al=1.):
    rgb,m=g;h,w=m.shape;M=np.float32([[z,0,cx-z*w/2],[0,z,cy-z*h/2]]);A=cv2.warpAffine(m,M,(W,H));R=cv2.warpAffine(rgb,M,(W,H));gl=cv2.GaussianBlur(cv2.resize(A,(W//4,H//4)),(0,0),10);gl=cv2.resize(gl,(W,H)).astype(np.float32)[...,None]/255
    x=fr*(1-.72*np.clip(gl*1.25,0,1)*al)+gl*np.float32([60,32,6])*al;a=(A.astype(np.float32)/255*al)[...,None];return np.clip(x*(1-a)+R*a,0,255).astype(np.uint8)
def poster():
    im=cv2.cvtColor(cv2.imread('poster.png'),cv2.COLOR_BGR2RGB);im=cv2.resize(im,(W,round(im.shape[0]*W/im.shape[1])),interpolation=cv2.INTER_LANCZOS4);up=170;im=cv2.copyMakeBorder(im,up,0,0,0,cv2.BORDER_REFLECT)[:H]
    b=cv2.GaussianBlur(im,(0,0),14);k=np.clip((np.arange(H)-up*.55)/(up*.9),0,1)[:,None,None];return (b*(1-k)+im*k).astype(np.uint8)
G1=G2=G3=None
STR=None
def strip(txt,size=62):
    f=F('ExtraBold',size);w=int(tw(txt,f))+84;h=int(size*1.75);im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),12,fill=(158,16,20,245),outline=(255,206,110,255),width=3);d.text((42,h*.70),txt,font=f,fill=(255,255,255,255),anchor='ls');return np.array(im)
LOK=line([('हिमाचल की लोककथा और मान्यता पर आधारित',F('Medium',36),(236,228,214,255))],24,6)
def title(N_):
    P=poster();em=Embers(110,4,90);a,b=goldtext('कलियुग के',118),goldtext('न्याय के देवता',178);st=strip('बाबा सिद्ध चानो की कथा')
    for f in range(N_):
        t=f/24;z=1.10-.05*(1-math.exp(-t*4))+.02*t;fr=cv2.warpAffine(P,np.float32([[z,0,W/2-z*W/2],[0,z,900-z*900]]),(W,H),borderMode=cv2.BORDER_REFLECT);em.draw(fr,t,1)
        q=1+.8*math.exp(-t*15);fr=lay(fr,a,W/2,398,q,min(1,(f+1)/3));fr=lay(fr,b,W/2,540,q,min(1,(f+1)/3))
        k=min(1,max(0,t-.35)/.2);blend(fr,st,(W-st.shape[1])//2,CY-55+int((1-k)*20),k);blend(fr,LOK,(W-LOK.shape[1])//2,CY+70,k);yield fr
QTX='बाबा सिद्ध चानो भारत दर्शन'
def sbar(n,cur):
    w,h=940,122;im=Image.new('RGBA',(w,h));d=ImageDraw.Draw(im);d.rounded_rectangle((0,0,w-1,h-1),61,fill=(255,255,255,250),outline=(206,24,28,255),width=5);d.ellipse((38,34,78,74),outline=(40,40,40,255),width=7);d.line((74,70,94,90),fill=(40,40,40,255),width=9)
    f=F('Bold',54);x=122;cl=re.findall('.[\u0900-\u0903\u093a-\u094f\u200c\u200d]*(?:(?<=\u094d).[\u0900-\u0903\u093a-\u094f]*)*',QTX);t=''.join(cl[:n])
    d.text((x,80),t,font=f,fill=(24,24,24,255),anchor='ls')
    if cur: d.rectangle((x+tw(t,f)+6,34,x+tw(t,f)+10,90),fill=(206,24,28,255))
    return np.array(im),len(cl)
def endcard(N_):
    P=poster();em=Embers(110,9,70);a=goldtext('पूरी फ़िल्म',150);b=rich('*YouTube पर देखिए!*',104);se=rich('सर्च कीजिए',64);nm=line([('भारत दर्शन',F('ExtraBold',62),GOLD),('   |   ',F(INT,40),(255,214,128,170)),('Suzu Travels',F(INT,50),WH)],30,9);ncl=sbar(0,0)[1]
    dk=np.ones((H,1,1),np.float32);y=np.arange(H);dk[:,0,0]=.80-.52*np.clip((y-1080)/160,0,1);P=(P*dk).astype(np.uint8)
    for f in range(N_):
        t=f/24;z=1.03+.006*t;fr=cv2.warpAffine(P,np.float32([[z,0,W/2-z*W/2],[0,z,900-z*900]]),(W,H),borderMode=cv2.BORDER_REFLECT);em.draw(fr,t,.9)
        q=1+.5*math.exp(-t*14);fr=lay(fr,a,W/2,420,q,min(1,(f+1)/3));k=min(1,max(0,t-.5)/.15);z=1+.2*math.exp(-max(0,t-.5)*14);c=cv2.resize(b,None,fx=z,fy=z) if abs(z-1)>.004 else b;blend(fr,c,(W-c.shape[1])//2,560-c.shape[0]//2,k)
        k=min(1,max(0,t-1.9)/.25);blend(fr,se,(W-se.shape[1])//2,1215-se.shape[0]//2,k);n=int(max(0,t-2.7)/.115)
        im,_=sbar(min(ncl,n),int(t*3)%2==0 or n<ncl);blend(fr,im,(W-im.shape[1])//2,1275+int((1-k)*24),k)
        k=min(1,max(0,t-.8)/.3);blend(fr,nm,(W-nm.shape[1])//2,1430,k);blend(fr,LOK,(W-LOK.shape[1])//2,1545,k)
        yield fr
FO={'gs':0,'gopen':5,'roost':0}
def seg(n,out=None,only=None):
    i=NAMES[n];_,c,a,b,v,x0,x1=S[i];M_=nfr(S[i]);f0=round(T[n]*24);p=None;plain=c is None or c=='STILL'
    if out: p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','24','-i','-','-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-vf','scale=out_color_matrix=bt709:out_range=tv','-g','48','-video_track_timescale','24000',out+'.part.mp4'],stdin=subprocess.PIPE)
    for f,fr in enumerate(title(M_) if n=='title' else endcard(M_) if n=='end' else reader(c,a,M_,x0,x1)):
        if only is not None and f not in only: continue
        F_=f0+f;t=F_/24
        if not plain: fr=cv2.LUT(fr,LUTS[LK[n]]);fr=cv2.multiply(fr,VIG,scale=1/255.)
        fr=cv2.addWeighted(fr,1,GR[F_%5],.05,-6.4);fr=shake(fr,F_)
        if FO.get(n): fr=cv2.convertScaleAbs(fr,alpha=min(1,(M_-f)/FO[n]))
        if n=='end' and M_-f<8: fr=cv2.convertScaleAbs(fr,alpha=(M_-f)/8)
        hook(fr,t);captions(fr,t);top(fr)
        if only is not None: cv2.imwrite(f'st_{n}_{f}.jpg',fr[...,::-1],[1,88])
        if p: p.stdin.write(fr.tobytes())
        if only is not None and f>=max(only): break
    if p: p.stdin.close();assert p.wait()==0;os.rename(out+'.part.mp4',out)
if __name__=='__main__':
    if sys.argv[1]=='still':
        for q in sys.argv[2:]: n,t=q.split(':');seg(n,only=[int(float(t)*24)])
    else:
        os.makedirs('seg',exist_ok=True)
        for n in sys.argv[2:] or [s[0] for s in S]:
            o=f'seg/{NAMES[n]:02d}_{n}.mp4'
            if not os.path.exists(o): seg(n,o);print(n,flush=True)
