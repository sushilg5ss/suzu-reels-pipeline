from film import *
_NX=None
def nx():
    global _NX
    if _NX is None:
        g=np.random.default_rng(7);a=cv2.GaussianBlur(np.tile(g.normal(size=(540,960)).astype(f32),(1,2)),(0,0),50)*46+cv2.GaussianBlur(np.tile(g.normal(size=(540,960)).astype(f32),(1,2)),(0,0),16)*8;a=(a-a.min())/(a.max()-a.min());b=cv2.normalize(cv2.GaussianBlur(g.normal(size=(H,W)).astype(f32),(0,0),2.4)*3+cv2.GaussianBlur(g.normal(size=(H,W)).astype(f32),(0,0),18)*26,None,0,1,cv2.NORM_MINMAX);_NX=(a,b)
    return _NX
class Part:
    """additive drifting particles on uint8"""
    def __init__(s,n,seed,col,vx,vy,size=1.7,sway=22):r=np.random.default_rng(seed);s.p=r.uniform(0,1,(n,2))*(W+160,H+80);s.z=r.uniform(.2,1,n)**1.3;s.ph=r.uniform(0,6.3,n);s.c=np.array(col,float);s.v=(vx,vy);s.s=size;s.w=sway
    def draw(s,f,T,g=1.):
        l=np.zeros((H//2,W//2,3),np.uint8)
        for i in range(len(s.z)):
            z=s.z[i];x=(s.p[i,0]+s.v[0]*T*(.4+z)+s.w*math.sin(s.ph[i]+T*1.1*z))%(W+160)-80;y=(s.p[i,1]+s.v[1]*T*(.4+z)+.5*s.w*math.sin(s.ph[i]*2+T*.9))%(H+80)-40;b=g*(.35+.65*math.sin(s.ph[i]*3+T*2.3)**2)*(.4+.6*z);c=tuple(float(v)*b for v in s.c);dx,dy=s.v[0]*.012*(.4+z),s.v[1]*.012*(.4+z);cv2.line(l,(int(x*4),int(y*4)),(int((x-dx)*4),int((y-dy)*4)),c,max(1,int(.6+s.s*z*z)),cv2.LINE_AA,3)
        l=cv2.add(l,cv2.GaussianBlur(l,(0,0),3.2));cv2.add(f,cv2.resize(l,(W,H),interpolation=cv2.INTER_LINEAR),f)
PT=lambda k:once('pt_'+k,lambda:{'ember':Part(95,3,(255,120,30),26,-130),'ash':Part(150,4,(120,116,110),-150,-26,1.5),'dust':Part(80,5,(210,170,110),22,-9,1.3),'spark':Part(170,6,(255,135,40),-60,-210,1.6)}[k])
def hot(f,T,g=.16):
    """fire light breathes"""
    s=cv2.resize(f,(W//8,H//8),interpolation=cv2.INTER_AREA).astype(f32);m=np.clip((s[...,0]-s[...,2]-70)/110,0,1)*np.clip((s[...,0]-120)/90,0,1);m=cv2.resize(cv2.GaussianBlur(m,(0,0),5),(W,H));k=.55*math.sin(T*9.1)+.3*math.sin(T*17.3+1)+.25*math.sin(T*5.2+2);return np.clip(f*(1+m*k*g)[...,None].astype(f32),0,255).astype(np.uint8)
def mist(f,T,g=.18,col=(210,216,226),y0=.35,sp=26):
    a=nx()[0];d=int(T*sp)%960;m=a[:,d:d+960];d2=int(T*sp*.55+300)%960;m=np.clip((m*a[:,d2:d2+960]*4-.62)*1.9,0,1);ramp=np.clip((np.linspace(0,1,540)-y0)/(1-y0),0,1)[:,None]**.8;m=cv2.resize((m*ramp*g).astype(f32),(W,H))[...,None];return (f*(1-m)+np.array(col,f32)*m).astype(np.uint8)
def water(f,T,mask,amp=2.6):
    """mask(X,Y) 0..1 in screen fractions"""
    k=('w',id(mask))
    X,Y=once('grid',lambda:np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32)));M=once(k,lambda:cv2.GaussianBlur(mask(X/W,Y/H).astype(f32),(0,0),14))
    d=np.sin(Y*.085+T*2.3+np.sin(X*.011+T*.8)*1.6)+.6*np.sin(Y*.19-T*3.1+X*.02);return cv2.remap(f,X+d*amp*M,Y+np.sin(X*.03+T*2)*amp*.4*M,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)
def ash(f,g,u,T=0,left=True):
    """f turns to ash and blows away, g is behind"""
    if u<=0:return f
    b=nx()[1];x=once('ax',lambda:np.linspace(0,1,W,dtype=f32)[None]);thr=b*.55+.45*(x if left else 1-x);q=u*1.12;keep=np.clip((thr-q+.05)/.05,0,1)[...,None];ed=np.exp(-((thr-q)/.022)**2)[...,None]*min(1,u*8)*min(1,(1-u)*8+.0)
    o=g*(1-keep)+f*keep+ed*np.array([255,120,30],f32)*.9;o=np.clip(o,0,255).astype(np.uint8)
    P_=once('ashp',lambda:(lambda r:(r.integers(0,W,5200),r.integers(0,H,5200),r.uniform(0,1,5200),r.uniform(0,6.3,5200)))(np.random.default_rng(9)));px,py,s,p=P_;tt=thr[py,px];age=q-tt;ok=(age>0)&(age<.42);l=np.zeros((H,W,3),np.uint8);sg=-1 if left else 1
    X=px+sg*age*(500+900*s)+22*np.sin(p+age*20);Y=py-age*(140+420*s)*(.3+age*2)+14*np.sin(p*2+age*16);cf_=f[py,px]
    for i in np.where(ok)[0]:
        a=1-age[i]/.42;c=cf_[i].astype(float)*.75+(np.array([255,110,20])*.8 if s[i]>.72 else np.array([60,58,54]));c=c*a;xi,yi=int(X[i]*8),int(Y[i]*8);cv2.circle(l,(xi,yi),int((.7+2.1*s[i]**2)*8),tuple(float(min(255,v)) for v in c),-1,cv2.LINE_AA,3)
    return cv2.max(o,l)
def st(name,a,b,fx=(),ex=1.,cr=None,dx=.05,mis=.16,**k):
    """still that breathes. fx letters: e embers, a ash, d dust, h fire light, m mist, s snow, S storm, k sparks"""
    base=ph(name,a,b,dx=dx,ex=ex,**k)
    def f(t,d,T):
        u=base(t,d,T)
        if 'h' in fx:u=hot(u,T)
        if 'm' in fx:u=mist(u,T,mis)
        u=np.ascontiguousarray(u)
        for c,n in(('e','ember'),('a','ash'),('d','dust'),('k','spark')):
            if c in fx:PT(n).draw(u,T,.8)
        if 's' in fx:SN(230,5,wind=36,fall=80).draw(u,T,.8)
        if 'S' in fx:SN(560,9,wind=330,fall=190).draw(u,T,.9)
        return u
    f.ai=cr is None;f.cr=cr;return f
class Fly(Ind):
    """real terrain flight with satellite texture"""
    def __init__(s,geo,keys,routes=(),pts=(),look='gold',ex=1.25,beam=2000,snl=4900,sna=0.,det=.55,cloud=None,fd=None):
        s.k=keys;s.names=list(pts);g=lambda n:P[n] if isinstance(n,str) else n;s.sc=TR.Scene(geo,look,ex=ex,det=det,routes=routes,pts=[],snl=snl,sna=sna,cloud=cloud,fd=fd);s.ex=ex
        s.sc.pts=[(*s.sc.xy(*g(n)),s.sc.alt(*g(n))*ex+z) for z in(0,beam) for n in s.names];L_=open(s.sc.f).read().split('\n');nr=int(L_[1]);L_=L_[:2+nr]+[str(len(s.sc.pts))]+['%f %f %f'%p for p in s.sc.pts]+(L_[3+nr:] if len(L_)>3+nr and L_[3+nr].strip() else []);open(s.sc.f,'w').write('\n'.join(L_)+'\n');s.p=None
P.update(dict(prayag=(81.88,25.43),kashi=(83.01,25.31),noida=(77.45,28.56),rohtak=(76.61,28.89),jun=(70.52,21.52),nasik=(73.53,19.93),ujjain=(75.77,23.18),gokul=(77.72,27.44),dev=(78.598,30.146),delhi=(77.21,28.61),kull=(77.2,32.0)))
P['hari']=(78.17,29.956)
def panel(f,x0,y0,x1,y1,a=.62,r=26,col=(8,14,24)):
    if a<=0:return
    m=np.zeros((y1-y0,x1-x0),np.uint8);w,h=x1-x0,y1-y0;cv2.rectangle(m,(r,0),(w-r,h),255,-1);cv2.rectangle(m,(0,r),(w,h-r),255,-1);[cv2.circle(m,c,r,255,-1,cv2.LINE_AA) for c in((r,r),(w-r-1,r),(r,h-r-1),(w-r-1,h-r-1))];q=(m.astype(f32)/255*a)[...,None];s=f[y0:y1,x0:x1];s[:]=(s*(1-q)+np.array(col,f32)*q).astype(np.uint8)
def sit(f,x,y,s,col,a=1.,fill=True):
    """small seated ascetic mark"""
    if a<=0:return
    x0,y0,x1,y1=[int(v) for v in(x-s*1.3,y-s*2.1,x+s*1.3,y+s*.6)];x0,y0,x1,y1=max(0,x0),max(0,y0),min(W,x1),min(H,y1)
    if x1<=x0 or y1<=y0:return
    m=np.zeros((y1-y0,x1-x0),np.uint8);q=lambda p:[(int((x+p_[0]*s-x0)*8),int((y+p_[1]*s-y0)*8)) for p_ in p]
    body=[(-.95,.35),(-.80,.02),(-.42,-.10),(-.40,-.55),(-.30,-.80),(.30,-.80),(.40,-.55),(.42,-.10),(.80,.02),(.95,.35)]
    if fill:cv2.fillPoly(m,[np.array(q(body))],255,cv2.LINE_AA,3);cv2.circle(m,q([(0,-1.12)])[0],int(.30*s*8),255,-1,cv2.LINE_AA,3);cv2.circle(m,q([(0,-1.50)])[0],int(.19*s*8),255,-1,cv2.LINE_AA,3)
    else:cv2.polylines(m,[np.array(q(body))],True,255,2,cv2.LINE_AA,3);cv2.circle(m,q([(0,-1.12)])[0],int(.30*s*8),255,2,cv2.LINE_AA,3);cv2.circle(m,q([(0,-1.50)])[0],int(.19*s*8),255,2,cv2.LINE_AA,3)
    k=(m.astype(f32)/255*a)[...,None];r=f[y0:y1,x0:x1];g=(cv2.GaussianBlur(m,(0,0),s*.16).astype(f32)/255*a*.6)[...,None];c=np.array(col,f32);r[:]=np.clip(r*(1-k)+c*k+c*g*(1-k)*.8,0,255).astype(np.uint8)
def road(f,t,n,kind,name,t0,t1):
    """chapter card: which road, its name"""
    if not t0<=t<t1:return
    a=inout(t,t0,t1,.4,.4);shade(f,'l',.72*a,.75);shade(f,'b',.45*a,.5);text(f,t,str(n),110,760,420,t0,t1,'R',gold=True,mode='pop',i=.4,sh=22);text(f,t,kind,360,610,60,t0+.15,t1,'X',GOLD);text(f,t,name,356,760,150,t0+.25,t1,'R',WHITE,i=.7,sh=16);rule(f,t,362,800,520,t0+.4,t1)
