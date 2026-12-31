from core import *
import terra as TR
SW='/home/claude/vd/fonts/';_F={}
def F(n,s):
    k=(n,s)
    if k not in _F:_F[k]=ImageFont.truetype(SW+{'R':'RozhaOne-Regular','M':'Mukta-Bold','S':'Mukta-SemiBold','X':'Mukta-ExtraBold','T':'TiroDevanagariHindi-Regular'}[n]+'.ttf',s,layout_engine=ImageFont.Layout.RAQM)
    return _F[k]
GOLD=(255,206,116);WHITE=(250,246,238);DIM=(214,208,198);RED=(255,92,72);ICE=(170,220,245);GREEN=(150,226,160)
_S={}
def spr(t,f,size,col=WHITE,sh=10,sa=235,gold=False,pad=40):
    """text sprite rgba with soft shadow"""
    k=(t,f,size,col,sh,gold)
    if k in _S:return _S[k]
    ft=F(f,size);d=ImageDraw.Draw(Image.new('L',(8,8)));x0,y0,x1,y1=d.textbbox((0,0),t,font=ft,anchor='ls');w=int(x1-min(0,x0))+2*pad;asc=int(size*1.12);h=asc+int(size*.55)+2*pad;m=Image.new('L',(w,h));ImageDraw.Draw(m).text((pad-min(0,x0),pad+asc),t,font=ft,fill=255,anchor='ls');a=np.array(m).astype(f32)/255
    if gold:
        ys=np.where(a.max(1)>.5)[0];v=np.clip((np.arange(h)-ys[0])/max(1,ys[-1]-ys[0]),0,1);st=np.array([[255,247,214],[255,220,136],[224,164,62],[255,226,150],[176,112,34]],f32);c=np.stack([np.interp(v,[0,.3,.52,.62,1],st[:,i]) for i in range(3)],1)[:,None,:];e=cv2.GaussianBlur(a,(0,0),max(.8,size*.014));gx=cv2.Sobel(e,cv2.CV_32F,1,0,ksize=5);gy=cv2.Sobel(e,cv2.CV_32F,0,1,ksize=5);c=np.clip(np.repeat(c,w,1)+np.clip(-(gx*.5+gy),-1,1)[...,None]*80,0,255)
    else:c=np.broadcast_to(np.array(col,f32),(h,w,3))
    s=np.clip(cv2.GaussianBlur(a,(0,0),sh)*1.9,0,1)*(sa/255)*.8+np.clip(cv2.GaussianBlur(a,(0,0),3)*1.2,0,1)*.35;s=np.clip(s,0,.92);al=a+s*(1-a);rgb=c*(a/np.maximum(al,1e-4))[...,None];o=np.dstack([rgb,al*255]).astype(np.uint8);_S[k]=(o,pad,asc,w-2*pad);return _S[k]
def blit(fr,im,x,y,a=1.):
    if a<=.004:return
    h,w=im.shape[:2];x=int(round(x));y=int(round(y));y0,x0,y1,x1=max(0,y),max(0,x),min(H,y+h),min(W,x+w)
    if y1<=y0 or x1<=x0:return
    s=im[y0-y:y1-y,x0-x:x1-x];r=fr[y0:y1,x0:x1];al=(s[...,3:4].astype(np.uint16)*int(min(1,a)*256)>>8);r[:]=((r.astype(np.uint16)*(255-al)+s[...,:3].astype(np.uint16)*al)//255).astype(np.uint8)
def inout(t,t0,t1,i=.45,o=.35):return min(eo((t-t0)/i),1-sm((t-(t1-o))/o)) if t0<=t<t1 else 0
def text(fr,t,s,x,y,size,t0,t1,f='M',col=WHITE,al='l',gold=False,mode='wipe',i=.6,o=.35,sh=10,g=1.):
    """baseline at y; the thin display face is only used large"""
    if f=="R" and size<108:f,size="X",int(size*.92)
    if not t0<=t<t1:return
    im,pad,asc,w=spr(s,f,size,col,sh,gold=gold);X=x-pad-(w/2 if al=='c' else w if al=='r' else 0);Y=y-pad-asc;p=eo((t-t0)/i);a=(1-sm((t-(t1-o))/o))*g
    if mode=='wipe':
        n=im.shape[1];e=int(n*min(1,(t-t0)/i*1.15));
        if e<n:
            q=im.copy();m=np.clip((e-np.arange(n))/90.,0,1);q[...,3]=(q[...,3]*m).astype(np.uint8);im=q
        blit(fr,im,X-14*(1-p),Y,a)
    elif mode=='rise':blit(fr,im,X,Y+34*(1-p),a*min(1,p*1.3))
    elif mode=='pop':
        k=1+.55*(1-p)
        if k>1.004:
            h,w_=im.shape[:2];q=cv2.resize(im,None,fx=k,fy=k);blit(fr,q,X-(q.shape[1]-w_)/2,Y-(q.shape[0]-h)/2,a*min(1,p*1.6))
        else:blit(fr,im,X,Y,a)
    else:blit(fr,im,X,Y,a*p)
def rule(fr,t,x,y,w,t0,t1,col=GOLD,h=3):
    if not t0<=t<t1:return
    p=eo((t-t0)/.7);a=1-sm((t-(t1-.35))/.35);n=int(w*p)
    if n>2:
        r=fr[y:y+h,x:x+n].astype(f32);m=(np.clip((n-np.arange(n))/60.,0,1)*a)[None,:,None];fr[y:y+h,x:x+n]=(r*(1-m)+np.array(col,f32)*m).astype(np.uint8)
def shade(fr,side='b',k=.62,y0=.55):
    """soft dark gradient behind lettering"""
    if side=='b':g=np.clip((np.linspace(0,1,H)-y0)/(1-y0),0,1)**1.2*k;fr[:]=(fr*(1-g)[:,None,None]).astype(np.uint8)
    elif side=='l':g=np.clip(1-np.linspace(0,1,W)/y0,0,1)**1.1*k;fr[:]=(fr*(1-g)[None,:,None]).astype(np.uint8)
    else:fr[:]=(fr*(1-k)).astype(np.uint8)
def title(fr,t,k,s,t0,t1,x=120,y=900,size=150,gold=True):
    if not t0<=t<t1:return
    a=inout(t,t0,t1,.5,.4);shade(fr,'b',.70*a,.5);text(fr,t,k,x+4,y-size*.98,46,t0,t1,'M',GOLD,mode='wipe',i=.5);text(fr,t,s,x,y,size,t0+.15,t1,'R',WHITE,gold=gold,i=.8,sh=16);rule(fr,t,x+4,y+46,430,t0+.35,t1)
def cap(fr,t,s,t0,t1,size=62,y=985,f='M',col=WHITE,al='c',x=960,k=.6):
    """caption line, lower centre"""
    if not t0<=t<t1:return
    shade(fr,'b',k*inout(t,t0,t1),.62);text(fr,t,s,x,y,size,t0,t1,f,col,al,mode='rise',i=.45)
def credit(fr,t,s,t0,t1):
    if t0<=t<t1:text(fr,t,s,1880,1052,25,t0,t1,'S',DIM,'r',mode='fade',i=.5,sh=5,g=.85)
def symb(fr,s='सांकेतिक 3D दृश्य'):
    im,pad,asc,w=spr(s,'S',25,DIM,5);blit(fr,im,1880-w-pad,1052-pad-asc,.8)
_B=None
def banner(fr):
    global _B
    if _B is None:
        a=spr('भारत दर्शन','M',34,GOLD,7);b=spr('Suzu Travels','S',28,WHITE,7);c=spr('|','S',28,GOLD,5);_B=(a,b,c)
    x=54;y=78
    for (im,pad,asc,w),dx in((_B[0],18),(_B[2],18),(_B[1],0)):blit(fr,im,x-pad,y-pad-asc,.92);x+=w+dx
def num(v):
    s=str(int(round(v)));
    if len(s)<=3:return s
    h,t_=s[:-3],s[-3:];o=''
    while len(h)>2:o=','+h[-2:]+o;h=h[:-2]
    return h+o+','+t_
# ------------ India map
P={'badri':(79.4937,30.7447),'dwar':(68.9674,22.2376),'puri':(85.8179,19.8049),'rame':(79.3174,9.2881),'ked':(79.0669,30.7352),'gang':(78.9398,30.9947),'yam':(78.46,31.014),'sring':(75.2520,13.4180),'kalady':(76.4390,10.1670),'kailash':(81.3119,31.0675),'jyoti':(79.5640,30.5560),'hari':(78.16,29.95)}
TR.LOOK['m1']=dict(sun=(305,32),sr=(1.05,1.30,1.55),am=(.42,.36,.30),fg=(.055,.026,.008),fd=1e-9,s0=(.030,.012,.003),s1=(.062,.030,.010),night=0)
TR.LOOK['m2']=dict(sun=(305,34),sr=(.62,.52,.40),am=(.30,.20,.13),fg=(.03,.014,.005),fd=1e-9,s0=(.016,.007,.002),s1=(.040,.019,.007),night=0)
G1=(.16,.62,1.25);R1=(.10,.14,1.2);I1=(1.1,.85,.35);W1=(.9,1.0,1.1)
def catm(K,u):
    us=[k[0] for k in K]
    if u<=us[0]:return list(K[0][1:])
    if u>=us[-1]:return list(K[-1][1:])
    i=max(j for j in range(len(us)) if us[j]<=u);a,b=K[i],K[i+1];t=sm5((u-a[0])/(b[0]-a[0]))*.55+(u-a[0])/(b[0]-a[0])*.45;return [lerp(x,y,t) for x,y in zip(a[1:],b[1:])]
def seg(*k,n=60):
    """straight on the map (constant bearing) polyline through named points, 3rd column = progress 0..1 by length"""
    q=[P[x] if isinstance(x,str) else x for x in k];o=[]
    for a,b in zip(q[:-1],q[1:]):o+=[(lerp(a[0],b[0],i/n),lerp(a[1],b[1],i/n)) for i in range(n)]
    o.append(q[-1]);return np.array(o,float)
class Ind:
    """golden relief map. keys (t, lon,lat, dist km, height km, azimuth, fov); routes (poly, bgr colour, progress 0/1, width)"""
    def __init__(s,keys,routes=(),pts=(),look='m1',ex=12,beam=230):
        s.k=keys;s.names=list(pts);q=[(*(P[n] if isinstance(n,str) else n),0) for n in s.names]+[(*(P[n] if isinstance(n,str) else n),beam*1000/1.0) for n in s.names];s.sc=TR.Scene('ind2',look,ex=ex,det=0,routes=routes,pts=[]);s.ex=ex
        s.sc.pts=[(*s.sc.xy(a,b),s.sc.alt(a,b)*ex+z) for a,b,z in q];L_=open(s.sc.f).read().split('\n');nr=int(L_[1]);L_=L_[:2+nr]+[str(len(s.sc.pts))]+['%f %f %f'%p for p in s.sc.pts];open(s.sc.f,'w').write('\n'.join(L_)+'\n');s.p=None
    def __call__(s,t,prog=1.):
        if s.p is None:s.p=s.sc.proc(W,H)
        lo,la,D,Hh,az,fov=catm(s.k,t);c=s.sc.orbit(lo,la,D*1000,Hh*1000,az);f,p=TR.frame(s.p,(*c,fov,t,prog,0,-1e4,0),W,H,len(s.sc.pts));n=len(s.names);s.q={(m if isinstance(m,str) else i):(p[i],p[n+i]) for i,m in enumerate(s.names)};return f[...,::-1].copy()
def beam(fr,q,g,col=(255,205,110),w=9,r=46,t=0):
    """light column from ground to top"""
    if g<=0:return
    (x0,y0,_),(x1,y1,_)=q
    if not(-200<x0<W+200 and -900<y0<H+400):return
    n=70;l=np.zeros((H//2,W//2),f32);pl=.88+.12*math.sin(t*3.1+x0)
    for i in range(n):
        u=i/n;a=(lerp(x0,x1,u)*.5,lerp(y0,y1,u)*.5);b=(lerp(x0,x1,(i+1)/n)*.5,lerp(y0,y1,(i+1)/n)*.5);cv2.line(l,(int(a[0]*8),int(a[1]*8)),(int(b[0]*8),int(b[1]*8)),float((1-u)**1.35*g*pl),max(1,int(w*.5*(1+.5*u))),cv2.LINE_AA,3)
    x=int(min(x0,x1)*.5)-60;X=int(max(x0,x1)*.5)+60;a,b=max(0,x),min(W//2,X)
    if b-a>4:
        s=l[:,a:b];s=cv2.GaussianBlur(s,(0,0),1.6)*1.0+cv2.GaussianBlur(s,(0,0),9)*1.5;big=cv2.resize(s,((b-a)*2,H//2*2));o=fr[:H//2*2,a*2:b*2].astype(f32)+big[...,None]*np.array(col,f32);fr[:H//2*2,a*2:b*2]=np.clip(o,0,255).astype(np.uint8)
    e=fr.astype(f32)[max(0,int(y0)-r):int(y0)+r,max(0,int(x0)-r):int(x0)+r] if False else None
    rr=np.zeros((1,1));disc(fr,x0,y0,r,col,g*pl)
def disc(fr,x,y,r,col,g):
    r=int(r);a,b,c,d=max(0,int(x)-r),max(0,int(y)-r),min(W,int(x)+r),min(H,int(y)+r)
    if c<=a or d<=b or g<=0:return
    X=(np.arange(a,c)-x)/r;Y=(np.arange(b,d)-y)/r;R2=X[None]**2+(Y[:,None]*1.0)**2;q=np.clip(1-R2,0,1)**3*.8+np.clip(1-R2*9,0,1)**2*1.1;fr[b:d,a:c]=np.clip(fr[b:d,a:c].astype(f32)+(q[...,None]*np.array(col,f32)*g),0,255).astype(np.uint8)
def tag(fr,t,s,q,t0,t1,size=54,dy=-24,col=WHITE,top=True,dx=0,sub=None):
    """name at the head of a beam"""
    x,y=(q[1] if top else q[0])[:2];text(fr,t,s,x+dx,y+dy-(size*.72 if sub else 0),size,t0,t1,'X',col,'c',mode='rise',i=.4)
    if sub:text(fr,t,sub,x+dx,y+dy+8,int(size*.62),t0+.15,t1,'S',GOLD,'c',mode='rise',i=.4)
def ring(fr,x,y,r,col,g,w=3):
    if g<=0:return
    l=fr.copy();cv2.circle(l,(int(x*8),int(y*8)),int(r*8),col,w,cv2.LINE_AA,3);cv2.addWeighted(l,g,fr,1-g,0,fr)
def ln(fr,a,b,col,w=4,g=1.,glow_=True):
    x0,y0,x1,y1=[int(v) for v in(min(a[0],b[0])-40,min(a[1],b[1])-40,max(a[0],b[0])+40,max(a[1],b[1])+40)];x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0:return
    l=np.zeros((y1-y0,x1-x0),np.uint8);cv2.line(l,(int((a[0]-x0)*8),int((a[1]-y0)*8)),(int((b[0]-x0)*8),int((b[1]-y0)*8)),255,w,cv2.LINE_AA,3);m=l.astype(f32)/255
    r=fr[y0:y1,x0:x1].astype(f32);gl=cv2.GaussianBlur(m,(0,0),7)*1.3 if glow_ else 0*m;c=np.array(col,f32);fr[y0:y1,x0:x1]=np.clip(r*(1-m*g)[...,None]+c*(m*g)[...,None]+c*(gl*g*.6)[...,None],0,255).astype(np.uint8)
def desat(u,k,d=1.):
    g=u.mean(-1,keepdims=True);return np.clip((g+(u-g)*(1-k))*d,0,255).astype(np.uint8)
def warm(u,r=1.04,b=.94):o=u.astype(f32);o[...,0]*=r;o[...,2]*=b;return np.clip(o,0,255).astype(np.uint8)
class Smoke:
    """thin puff from a dead wick"""
    def draw(s,rgb,x,y,sc,t,seed):
        if t<0 or t>3.2:return
        for i in range(26):
            u=i/26;a=t*1.2-u*1.4
            if a<0:continue
            yy=y-sc*1.5*a;xx=x+sc*.18*math.sin(a*4+seed+u*3)*a;glow(rgb,xx,yy,sc*(.10+.16*a),(.5,.55,.62),.10*max(0,1-t/3.2)*(1-u))
def fogmix(rgb,z,col,k,hor=None):
    a=np.exp(-np.minimum(z,3000)*k)[...,None].astype(f32);return rgb*a+np.array(col,f32)*(1-a)
def words(n):
    d=json.load(open(f'/home/claude/rp/youtube/2027-01-03-vaishno-devi/parts/{n}.json'));d=d if isinstance(d,list) else d.get('words',d);return [w for w in d if w.get('type','word')=='word' and not w['text'].startswith('[')]
def wt(n,s,k=0):
    c=[w['start'] for w in words(n) if s in w['text']]
    return c[k]
