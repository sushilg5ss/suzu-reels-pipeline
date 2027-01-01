"""rd.py N OUT.mp4 | rd.py prev OUT.jpg n:t ...   the 26 January film"""
import sys,os,json,math
from kit import *
import dmap as D
VP='/home/claude/rp/youtube/2027-01-01-republic-day/parts';NP=20
LEAD=.35;TAILS={1:.7,3:1.0,5:.6,6:.6,9:.6,13:.7,14:2.0,15:.9,16:.7,17:2.4,18:.6,19:1.0,20:17.,21:0.}
DU={n:json.load(open(f'{VP}/{n}.json'))['dur'] for n in range(1,NP+1)};DU[0]=3.8
DU[21]=12.0
def lead(n):return .8 if n==1 else 0. if n in(0,21) else LEAD
def tail(n):return TAILS.get(n,.45)
def frames(n):return int(round((lead(n)+DU[n]+tail(n))*FPS)) if n else int(DU[0]*FPS)
_o={}
def once(k,f):
    if k not in _o:_o[k]=f()
    return _o[k]
CRD=json.load(open('credits.json'))
def CR(n):
    if n.startswith('ai_'):return 'सांकेतिक दृश्य (AI)'
    c=CRD.get(n)
    if not c:return ''
    return f"फ़ोटो: {c['by']} / Unsplash" if 'Unsplash' in c['lic'] else 'फ़ोटो: भारत सरकार (GODL-India), Wikimedia Commons'
def has(n):return os.path.isfile(f'ph/{n}.jpg')
def pick(*n):return next((x for x in n if has(x)),n[-1])
# ---------- grade
def lut(r,g,b,c=1.06,l=0):
    x=np.linspace(0,1,256);s=np.clip(.5+(x-.5)*c,0,1);s=s*.7+.3*(s*s*(3-2*s));return np.stack([np.clip(s**p*q*255+l,0,255) for p,q in((1/r,1),(1/g,1),(1/b,1))],1).astype(np.uint8)[None]
LU={'':lut(1.03,1.,.97),'w':lut(1.10,1.0,.88,1.06),'c':lut(.94,1.,1.08,1.05),'n':lut(1,1,1,1.0),'k':lut(1.0,1.,1.02,1.16)}
def grade(u,g=''):return cv2.LUT(u,LU[g])
def sepia(u,a=1.):
    if a<=0:return u
    l=u.astype(f32)@np.array([.34,.55,.11],f32);l=l*1.03+6;l=255*(np.clip(l/255,0,1)**1.45)*.95;s=np.stack([l*1.05+8,l*.93+4,l*.75],-1);return np.clip(u*(1-a)+s*a,0,255).astype(np.uint8)
def sat(u,k):l=u.mean(-1,keepdims=True);return np.clip(l+(u-l)*k,0,255).astype(np.uint8)
SN=lambda n,s=1,**k:once(f's_{n}_{s}_{k}',lambda:Snow(n,s,**k))
MO=lambda n,s=1,**k:once(f'm_{n}_{s}_{k}',lambda:Motes(n,s,**k))
# ---------- soft fog that drifts
def _nx():
    g=np.random.default_rng(7);a=cv2.GaussianBlur(np.tile(g.normal(size=(540,960)).astype(f32),(1,2)),(0,0),50)*46+cv2.GaussianBlur(np.tile(g.normal(size=(540,960)).astype(f32),(1,2)),(0,0),16)*8;return (a-a.min())/(a.max()-a.min())
def mist(f,T,g=.2,col=(222,226,234),y0=.3,sp=26):
    a=once('nx',_nx);d=int(T*sp)%960;m=a[:,d:d+960];d2=int(T*sp*.55+300)%960;m=np.clip((m*a[:,d2:d2+960]*4-.62)*1.9,0,1);r=np.clip((np.linspace(0,1,540)-y0)/(1-y0),0,1)[:,None]**.8;m=cv2.resize((m*r*g).astype(f32),(W,H))[...,None];return (f*(1-m)+np.array(col,f32)*m).astype(np.uint8)
class Petals:
    def __init__(s,n,seed):r=np.random.default_rng(seed);s.p=r.uniform(0,1,(n,2));s.z=r.uniform(.3,1,n)**1.4;s.ph=r.uniform(0,6.28,n);s.c=r.integers(0,3,n)
    def draw(s,f,T,g=1.):
        C=((214,48,84),(255,150,40),(240,92,120))
        for i in range(len(s.z)):
            z=s.z[i];x=(s.p[i,0]*(W+300)+60*math.sin(s.ph[i]+T*1.2)+T*40*z)%(W+300)-150;y=(s.p[i,1]*(H+200)+T*(90+190*z))%(H+200)-100;a=7+20*z*z;b=a*(.25+.6*abs(math.sin(s.ph[i]+T*3.1*(.5+z))));c=C[s.c[i]];k=.78+.22*math.sin(s.ph[i]*3+T*2)
            cv2.ellipse(f,(int(x*8),int(y*8)),(int(a*8),int(b*8)),math.degrees(s.ph[i]+T*1.7*(1 if i%2 else -1)),0,360,tuple(int(q*k*g) for q in c),-1,cv2.LINE_AA,3)
PT=lambda n=70,s=1:once(f'pt{n}{s}',lambda:Petals(n,s))
# ---------- photos with depth
PH=lambda n,**k:once('p_'+n+str(k),lambda:Pho(n,**k))
def ph(name,a,b,g='',dx=.055,ex=1.,mi=0,mo=0,pe=0,step=0,post=None,rel=.5):
    """a,b = (cx,cy,width) crops; step = march beat shake"""
    def f(t,d,T):
        u=t/max(d,.1);u=u*.8+.2*sm(u);p=PH(name,rel=rel);hm=p.h*W/H/p.w;q=min(1,.965*min(1,hm)/max(a[2],b[2]));A_,B_=[(min(max(c[0],c[2]*q*.505),1-c[2]*q*.505),min(max(c[1],c[2]*q/hm*.51),1-c[2]*q/hm*.51),c[2]*q) for c in(a,b)];c=[lerp(x,y,u) for x,y in zip(A_,B_)]
        if step:c[1]+=.0022*abs(math.sin(math.pi*T*step))*c[2]/hm
        r=p.at(*c,dx=lerp(-dx,dx,u),dz=.10*u)
        if mo:MO(70,3).draw(r,T,mo)
        o=grade(gam(r*ex),g)
        if mi:o=mist(o,T,mi)
        if pe:o=np.ascontiguousarray(o);PT(pe).draw(o,T)
        return post(o,t,T) if post else o
    f.cr=CR(name);return f
def flag(t,d,T):
    """the flag photo, cloth moved by the wind"""
    im=once('fl',lambda:cv2.resize(cv2.imread('ph/flag1.jpg')[...,::-1],(2400,1589)));z=1.0+.05*t/d;w,h=1920/z,1080/z;x0,y0=(2400-w)*.42,(1589-h)*.20
    X,Y=once('gr',lambda:np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32)));mx=X/z+x0;my=Y/z+y0;r=np.clip((mx-690)/900,0,1);ph_=mx*.0105-T*5.2;dy=r*20*np.sin(ph_)+r*8*np.sin(mx*.021-T*8.1+1);dx=r*9*np.sin(ph_*.9+1.2);o=cv2.remap(im,mx+dx,my+dy,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT).astype(f32)
    b=(o[...,2]>o[...,0]*1.25)&(o[...,2]>120);m=cv2.GaussianBlur((1-b.astype(f32)),(0,0),3)*r;o*=(1+.13*m*np.sin(ph_+.9))[...,None];return grade(np.clip(o,0,255).astype(np.uint8),'')
flag.cr=CR('flag1')
def lit(t,d,T,t0=0.,sp=1.2,a=(.5,.52,1.),b=(.5,.50,.86)):
    """evening: all lights of the palace come on"""
    im=once('br',lambda:cv2.resize(cv2.imread('ph/ai_br.jpg')[...,::-1],(2200,1238),interpolation=cv2.INTER_AREA).astype(f32));dk=once('brd',lambda:_dark(im));u=t/max(d,.1);c=[lerp(x,y,sm(u)) for x,y in zip(a,b)];w=2200*c[2]*.985;h=w*H/W;M=np.float32([[W/w,0,-(c[0]*2200-w/2)*W/w],[0,H/h,-(c[1]*1238-h/2)*H/h]])
    k=(T-t0)/sp
    if k<=0:q=dk
    elif k>=1.6:q=im
    else:R=once('brr',lambda:np.hypot((np.arange(2200)[None]-1100)/1100,(np.arange(1238)[:,None]-700)/900).astype(f32));m=np.clip((k*1.5-R)/.22,0,1)[...,None];fl=1+.25*np.exp(-((k*1.5-R)/.12)**2)[...,None];q=(dk*(1-m)+im*m)*fl
    o=cv2.warpAffine(q,M,(W,H),flags=cv2.INTER_LINEAR);o*=1+.02*math.sin(T*7);return np.clip(o,0,255).astype(np.uint8)
lit.cr=CR('ai_br')
def _dark(im):
    m=np.clip((im[...,0]-im[...,2]-18)/70,0,1);m=cv2.GaussianBlur(m,(0,0),3);l=im.mean(-1,keepdims=True);d=(l*.55+im*.45)*np.array([.42,.47,.62],f32);return im*(1-m[...,None])*np.array([.72,.76,.86],f32)+d*m[...,None]*.72
# ---------- the 3D city
BL=lambda n:once('b_'+n,lambda:Blen(n))
def d3(v,k0,k1,over=None,sep=0.,haze=.010,ex=1.12,hc=(.74,.70,.68),e=True,lab='सांकेतिक 3D नक्शा'):
    def f(t,d,T):
        u=t/max(d,.1);u=u*.6+.4*sm(u) if e else u;r,z,C=BL('delhi_'+v).at(lerp(k0,k1,u),{'a':1});m=np.where(z>600,0,1-np.exp(-np.maximum(z-6,0)*haze))[...,None].astype(f32);far=np.where(z>900,0,np.clip((z-60)/90,0,1))[...,None].astype(f32);hc_=hz_col(r,z,hc);r=r*(1-m)+hc_*m;r=r*(1-far)+hc_*far;o=grade(sat(tone(bloom(r,1.2,.25),ex),.96),'k');s=sep(T) if callable(sep) else sep;o=np.ascontiguousarray(sepia(o,s))
        if over:over(o,T,C)
        return o
    f.cr=lab;return f
def hz_col(r,z,hc):
    s=z[::6,::6]>900
    if s.mean()<.02:return np.array([.52,.53,.52],f32)
    rows=np.where(s.mean(1)>.5)[0];b=rows[-1] if len(rows) else 0;q=r[::6,::6][max(0,b-7):b+1][s[max(0,b-7):b+1]];return (np.median(q,0)*.97).astype(f32) if len(q)>20 else np.array([.52,.53,.52],f32)
def w2(C,x,y,z=.05):return proj(C,(x,y,z))
def poly(f,pts,col,w,g=1.,u=1.):
    if g<=0 or u<=0 or len(pts)<2:return
    p=np.array(pts,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L_=d[-1]*min(1,u)
    if L_<2:return
    s=np.linspace(0,L_,max(2,int(L_/6)));q=np.stack([np.interp(s,d,p[:,i]) for i in(0,1)],1);x0,y0=np.maximum(0,q.min(0)-60).astype(int);x1,y1=np.minimum((W,H),q.max(0)+60).astype(int)
    if x1<=x0 or y1<=y0:return
    m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.polylines(m,[((q-(x0,y0))*8).astype(np.int32)],False,255,w,cv2.LINE_AA,3);k=m.astype(f32)/255;gl=cv2.GaussianBlur(k,(0,0),w*1.2)*.9+cv2.GaussianBlur(k,(0,0),w*3)*.7;R=f[y0:y1,x0:x1];c=np.array(col,f32);R[:]=np.clip((R*(1-.25*np.minimum(1,gl)[...,None]*g))*(1-k*g)[...,None]+np.minimum(255,c*.75+70)*(k*g)[...,None]+c*(gl*g*.45)[...,None],0,255).astype(np.uint8);return tuple(q[-1])
def line3(f,C,P,col,w=9,u=1.,z=.06,g=1.):
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(np.array(P,float),axis=0).T))];n=max(2,int(d[-1]/.25));s=np.linspace(0,d[-1]*min(1,u),n);q=[w2(C,float(np.interp(a,d,[p[0] for p in P])),float(np.interp(a,d,[p[1] for p in P])),z) for a in s];seg=[];last=None
    for v in q:
        if v is None or v[2]<.4 or abs(v[0])>6000 or abs(v[1])>6000:
            if len(seg)>1:poly(f,seg,col,w,g)
            seg=[];continue
        seg.append(v[:2]);last=v
    if len(seg)>1:poly(f,seg,col,w,g)
    return last if q[-1] is last else None
def disc(f,x,y,r,col,g):
    if g<=0:return
    r=max(2,int(r));x0,y0,x1,y1=max(0,int(x)-r),max(0,int(y)-r),min(W,int(x)+r),min(H,int(y)+r)
    if x1<=x0 or y1<=y0:return
    X=(np.arange(x0,x1)-x)/r;Y=(np.arange(y0,y1)-y)/r;q=np.clip(1-(X[None]**2+Y[:,None]**2),0,1)**2*g;R=f[y0:y1,x0:x1];R[:]=np.clip(R+q[...,None]*np.array(col,f32),0,255).astype(np.uint8)
def pin(f,T,C,x,y,s,t0,t1=999,size=52,h=150,col=(255,150,40),z=.1,dx=0,tc=WHITE,sub=None):
    """map pin: foot, stalk, name plate"""
    if not t0<=T<t1:return
    v=w2(C,x,y,z)
    if v is None or not(-300<v[0]<W+300) or not(-200<v[1]<H+300):return
    a=min(1,(T-t0)/.35);a=eo(a)*(1-sm((T-(t1-.3))/.3));p=eo((T-t0)/.5);X,Y=v[0],v[1]
    for i in range(2):q=((T-t0)*.7+i*.5)%1;cv2.ellipse(f,(int(X*8),int(Y*8)),(int((14+46*q)*8),int((6+19*q)*8)),0,0,360,tuple(int(c) for c in col),2 if q<.6 else 1,cv2.LINE_AA,3)
    disc(f,X,Y,46,col,.7*a);im,pad,asc,w=spr(s,'X',size,tc,4,0);hh=int(size*1.5);top=Y-h*p-hh;cx=min(max(X+dx,w/2+60),W-w/2-60);cv2.line(f,(int(X),int(Y)),(int(cx if abs(cx-X)<w/2 else X),int(top+hh)),tuple(int(c) for c in col),5,cv2.LINE_AA)
    x0,x1=int(cx-w/2-30),int(cx+w/2+30);y0,y1=int(top),int(top+hh);m=np.zeros((hh+8,x1-x0+8),np.uint8);r=16;cv2.rectangle(m,(r+4,4),(x1-x0-r+4,hh+4),255,-1);cv2.rectangle(m,(4,r+4),(x1-x0+4,hh-r+4),255,-1);[cv2.circle(m,c,r,255,-1,cv2.LINE_AA) for c in((r+4,r+4),(x1-x0-r+4,r+4),(r+4,hh-r+4),(x1-x0-r+4,hh-r+4))]
    L=np.dstack([np.full_like(m,14),np.full_like(m,28),np.full_like(m,62),(m*.93).astype(np.uint8)]);blit(f,L,x0-4,y0-4,a);cv2.line(f,(x0+12,y1+1),(x1-12,y1+1),tuple(int(c) for c in col),5) if a>.9 else None;blit(f,im,cx-w/2-pad,y0+hh*.74-pad-asc,a)
# ---------- HyperFrames clip
def hf(name,t0=0.):
    def f(t,d,T):
        c=once('v_'+name,lambda:[cv2.VideoCapture(f'hf/out/{name}.mp4'),-1,None]);i=int(round((t+t0)*FPS))
        if i<c[1]:c[0].set(cv2.CAP_PROP_POS_FRAMES,i);c[1]=i-1
        if i-c[1]>40:c[0].set(cv2.CAP_PROP_POS_FRAMES,i);c[1]=i-1
        while c[1]<i:
            ok,q=c[0].read()
            if not ok:break
            c[2]=q[...,::-1].copy();c[1]+=1
        return c[2].copy() if c[2] is not None else np.full((H,W,3),30,np.uint8)
    f.cr=None;return f
# ---------- letters
SAF=(255,178,84)
def C1(f,t,s,t0,t1,size=92,y=985,col=WHITE,font='X',k=.62):cap(f,t,s,t0,t1,size,y,font,col,k=k)
def BG(f,t,s,t0,t1,size=170,y=930,sub=None,k=.55,ss=66):
    if not t0<=t<t1:return
    shade(f,'b',k*inout(t,t0,t1,.35,.3),.42);text(f,t,s,960,y-(ss*1.15 if sub else 0),size,t0,t1,'R',al='c',gold=True,mode='pop',i=.4,sh=20)
    if sub:text(f,t,sub,960,y+20,ss,t0+.3,t1,'X',WHITE,'c',mode='rise')
def SIDE(f,t,rows,t0,t1,x=110,y=560,size=100):
    """left column: (text, size, colour, start)"""
    if not t0<=t<t1:return
    shade(f,'l',.72*inout(t,t0,t1,.5,.35),.72) if x<600 else shade(f,'x',.42*inout(t,t0,t1,.5,.35));yy=y
    for s,z,c,a in rows:
        if t>=a:text(f,t,s,x,yy,z,a,t1,'X' if c!='g' else 'R',WHITE if c=='g' else c,gold=c=='g',mode='wipe')
        yy+=int(z*1.22)
def stamp(f,t,s,t0,t1,size=150,y=560,col=(226,46,24)):
    if not t0<=t<t1:return
    p=min(1,(t-t0)/.22);k=3-2*p if p<1 else 1;a=min(1,p*1.5)*(1-sm((t-t1+.25)/.25));im=once('sp'+s+str(size),lambda:_st(s,size,col));h,w=im.shape[:2];q=im if k==1 else cv2.resize(im,None,fx=k,fy=k);sh=10*math.exp(-(t-t0-.22)*9)*math.sin((t-t0)*70) if t>t0+.22 else 0
    blit(f,q,960-q.shape[1]/2+sh,y-q.shape[0]/2,a)
def _st(s,size,col):
    ft=F('X',size);bb=ImageDraw.Draw(Image.new('L',(8,8))).textbbox((0,0),s,font=ft,anchor='ls');w=bb[2]-bb[0]+150;h=int(size*1.75);im=Image.new('RGBA',(w,h),(0,0,0,0));d=ImageDraw.Draw(im);d.rounded_rectangle((8,8,w-9,h-9),34,fill=(24,6,4,215),outline=(*col,255),width=15);d.text((w/2,h*.70),s,font=ft,fill=(255,236,226,255),anchor='ms');im=im.rotate(4,expand=True,resample=Image.BICUBIC);return np.array(im)
RTE=[*D.KP[0:1],*D.KP[1:3],(-1.5,1.2),(.6,3.2),(3.2,3.4),(7.2,8.65),(10.6,13.4),(11.15,15),(11.4,22),(11.36,29.2),(11.0,31),(10.5,34.4),(9.36,39.2),(8.0,42.8),(7.0,46.2),(8.6,47.5)]
STAD=(6.93,-.72)
exec(open('rparts.py').read())
def frame(n,t,PT_={}):
    if n not in PT_:PT_[n]=globals()[f'P{n}']()
    S,ov=PT_[n];i=max(j for j,s in enumerate(S) if s[0]<=t or j==0);t0,fn,xf=S[i];end=S[i+1][0] if i+1<len(S) else DU[n]+tail(n);t0r=max(t0,-lead(n));z=len(S[i])>3
    S_=S[i];xf=S_[2];f=fn(t-t0r,end-t0r,t)
    if i and xf and t<t0+xf:
        q=S[i-1];q0=max(q[0],-lead(n));g=q[1](t-q0,t0-q0+xf,t);a=sm((t-t0)/xf);f=cv2.addWeighted(f,a,g,1-a,0)
    f=np.ascontiguousarray(f);ov(f,t);cr=getattr(fn,'cr',None)
    if n and not(n==20 and t>DU[20]+.4):banner(f)
    if cr and not(n==20 and t>DU[20]+.4):credit(f,t,cr,-9,999)
    return f
def render(n,out):
    o=Out(out);N=frames(n)
    for i in range(N):
        t=i/FPS-lead(n);f=finish(frame(n,t),i+n*997,grain=2.2,vig=.22);k=1.
        if n==1:k=min(1,i/8)
        if n==20 and i>N-35:k=max(0,(N-1-i)/35)
        if k<1:f=(f*k).astype(np.uint8)
        o.w(f)
    o.end();print('PART',n,N,flush=True)
if __name__=='__main__':
    if sys.argv[1]=='prev':
        O=[]
        for a in sys.argv[3:]:
            n,t=a.split(':')
            try:f=frame(int(n),float(t))
            except Exception:
                import traceback;traceback.print_exc();f=np.zeros((H,W,3),np.uint8)
            f=cv2.resize(finish(f,3),(640,360),interpolation=cv2.INTER_AREA);cv2.putText(f,a,(560,18),0,.5,(255,255,0),1);O.append(f)
        while len(O)%3:O.append(np.zeros_like(O[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(O[i:i+3]) for i in range(0,len(O),3)])[...,::-1],[1,88])
    else:render(int(sys.argv[1]),sys.argv[2])
