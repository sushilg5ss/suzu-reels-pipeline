from fx import *
import geo_vd as G
CRJ=json.load(open(f'{R_}/credits.json')) if os.path.isfile(f'{R_}/credits.json') else {}
def CR(n):
    c=CRJ.get(n)
    return f"फ़ोटो: {c['by'][:44]}, {c['lic'].replace('Public domain','Public domain')} / Wikimedia Commons" if c else ''
def pho(n,a,b,x='',**k):return st(n,a,b,x,cr=CR(n),**k)
P.update(G.P);P.update(dict(jammu=(74.857,32.726),nagrota=(74.915,32.795),deva=(74.897,32.955),jkatra=(74.9318,32.9925),jbhawan=(74.949,33.0311),lahore=(74.33,31.56)))
OLDC=(.22,.66,1.30);NEWC=(1.35,.80,.28);RED_=(.20,.22,1.3)      # b,g,r for the map engine
class Ter:
    """real terrain flight. keys (t, lon, lat, dist km, height km, azimuth, fov); pts names get beams; ex_ = extra 3D points (lon,lat,up m)"""
    def __init__(s,geo,keys,routes=(),pts=(),extra=(),look='gold',ex=1.3,beam=260,snl=4900,sna=0.,det=.42,cloud=None,fd=None,t0=0.,t1=None):
        g=lambda n:P[n] if isinstance(n,str) else n;s.k=[(k[0],*g(k[1]),*k[2:]) if isinstance(k[1],str) else k for k in keys];s.names=list(pts);s.sc=TR.Scene(geo,look,ex=ex,det=det,routes=routes,pts=[],snl=snl,sna=sna,cloud=cloud,fd=fd);sc=s.sc;s.t0,s.t1=t0,t1
        s.sc.pts=[(*sc.xy(*g(n)),sc.alt(*g(n))*ex+z) for z in(0,beam) for n in s.names]+[(*sc.xy(a,b),sc.alt(a,b)*ex+z) for a,b,z in extra];L_=open(sc.f).read().split('\n');nr=int(L_[1]);L_=L_[:2+nr]+[str(len(sc.pts))]+['%f %f %f'%p for p in sc.pts]+(L_[3+nr:] if len(L_)>3+nr and L_[3+nr].strip() else []);open(sc.f,'w').write('\n'.join(L_)+'\n');s.p=None
    def __call__(s,t,prog=1.):
        if s.p is None:s.p=s.sc.proc(W,H)
        lo,la,D_,Hh,az,fov=catm(s.k,t);c=s.sc.orbit(lo,la,D_*1000,Hh*1000,az);c=s.sc.safe(c,90) if s.sc.geo in('trik','trib','tri2') else c;f,p=TR.frame(s.p,(*c,fov,t,prog,0,-1e4,0),W,H,len(s.sc.pts));n=len(s.names);s.q={(m if isinstance(m,str) else i):(p[i],p[n+i]) for i,m in enumerate(s.names)};s.e=p[2*n:];return f[...,::-1].copy()
def cave(k0,k1,ex=1.75,over=None,gl=0.,e=1,bob=1.):
    """walk through the cave between anchors k0 and k1"""
    def f(t,d,T):
        u=t/max(d,.1);u=u*.7+.3*sm(u);k=lerp(k0,k1,u);w=T*3.6;r,z,C=BL('cave').at(k,{'a':1+.05*math.sin(T*9.3)+.035*math.sin(T*21+1)},dpos=(.018*bob*math.sin(w*.5),0,.016*bob*abs(math.sin(w*.5))),dto=(.02*bob*math.sin(w*.5+.4),0,0),fov=BL('cave').cam(k)[2]*.88)
        if gl:v=proj(C,(float(path_(28.9)),28.9,1.0));v and glow(r,v[0],v[1],v[3]*1.6*(1+.04*math.sin(T*3)),(1,.72,.34),gl)
        MO(130,31,up=7,col=(255,205,140)).draw(r,T,.34);f_=tone(bloom(r,1.15,.42),ex)
        if over:over(f_,T,C,k)
        return f_
    f.lab='सांकेतिक 3D दृश्य';return f
path_=lambda s:.42*math.sin(s*.33)+.22*math.sin(s*.71+1)
pz_=lambda s:.95+.16*math.sin(s*.27+.6)
def rad_(s):return .80+.16*math.sin(s*.9+.4)+.10*math.sin(s*2.1),.92+.14*math.sin(s*.8)
def mouth(k0,k1,gold=0.,ex=1.45,snow=.8,red=0.):
    """closed door of the cave; gold = light that leaks through the seam"""
    def f(t,d,T):
        g=gold(T) if callable(gold) else gold;u=t/max(d,.1);k=lerp(k0,k1,u*.8+.2*sm(u));r,z,C=BL('mouth').at(k,{'amb':np.array([1,1-.45*red,1-.55*red],f32)*(1-.35*red)});
        if g>0:
            pu=1+.10*math.sin(T*2.6);a,b=proj(C,(0,-.06,.04)),proj(C,(0,-.06,2.04))
            l=np.zeros((H//2,W//2),f32);cv2.line(l,(int(a[0]*4),int(a[1]*4)),(int(b[0]*4),int(b[1]*4)),1.,2,cv2.LINE_AA,3);c,e=proj(C,(-.74,-.06,.03)),proj(C,(.74,-.06,.03));cv2.line(l,(int(c[0]*4),int(c[1]*4)),(int(e[0]*4),int(e[1]*4)),.8,1,cv2.LINE_AA,3)
            l=l*1.6+cv2.GaussianBlur(l,(0,0),7)*4+cv2.GaussianBlur(l,(0,0),34)*9;r+=cv2.resize(l,(W,H))[...,None]*np.array([1,.68,.30],f32)*g*pu
            glow(r,a[0],a[1]+20,a[3]*2.0,(1,.60,.22),.10*g*pu)
        f_=tone(bloom(r,1.1,.4),ex)
        if snow:SN(190,8,wind=26,fall=70).draw(f_,T,snow)
        return f_
    f.lab='सांकेतिक 3D दृश्य';return f
def opening(speed=1.,t0=0.,hold=59):
    """rendered frames of the doors swinging open"""
    def f(t,d,T):
        i=min(hold,max(0,(t*speed+t0)*25));a=int(i);b=min(hold,a+1);g=lambda j:once(f'op{j}',lambda:cv2.imread(f'{R_}/r/open/{j}.jpg')[...,::-1]);im=cv2.addWeighted(g(a),1-(i-a),g(b),i-a,0) if b>a else g(a)
        z=1+.035*t+(.02*max(0,t*speed+t0-2.4));w,h=im.shape[1]/z,im.shape[0]/z;M=np.float32([[W/w,0,-(im.shape[1]-w)/2*W/w],[0,H/h,-(im.shape[0]*.98-h*.98)/2*H/h]]);o=cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT);r=o.astype(f32);op=i/59
        # shafts of light toward the viewer
        s=cv2.resize(r,(W//8,H//8),interpolation=cv2.INTER_AREA);m=np.maximum(s-190,0);acc=np.zeros_like(m);cx,cy=W/16,H/8*.56
        for k in range(14):q=1+.10*k;acc+=cv2.warpAffine(m,np.float32([[q,0,cx*(1-q)],[0,q,cy*(1-q)]]),(W//8,H//8))*(1-k/14)
        r+=cv2.resize(cv2.GaussianBlur(acc,(0,0),2),(W,H))*np.array([.20,.145,.075],f32)*op;MO(150,5,up=16).draw(r,T,60*op);o=np.clip(r,0,255).astype(np.uint8);SN(120,8,wind=26,fall=70).draw(o,T,.6);return o
    f.lab='सांकेतिक 3D दृश्य';return f
def setf(name,k0,k1,ps,ex,after=None,mo=0.,bl=(1.1,.4),lab='सांकेतिक 3D दृश्य',fl=1.):
    def f(t,d,T):
        u=t/max(d,.1);k=lerp(k0,k1,u*.8+.2*sm(u));g=ps(T) if callable(ps) else dict(ps);g={a:np.maximum(b*(1+fl*(.05*math.sin(T*9.7)+.03*math.sin(T*22))),1e-4) for a,b in g.items()};r,z,C=BL(name).at(k,g,fov=BL(name).cam(k)[2]*(.88 if name=='garbh' else 1))
        if mo:MO(110,17,up=12,col=(255,200,130)).draw(r,T,mo)
        o=tone(bloom(r,*bl),ex)
        if after:o2=after(o,T,C);o=o if o2 is None else o2
        return o
    f.lab=lab;return f
def halo(f,x,y,r,g,col=(255,205,120)):disc(f,x,y,r,col,g)
def foot2(f,x,y,s,rot,g,col=(255,206,110),sq=.55,mir=1):
    """glowing footprint on the ground plane, s = length px"""
    if g<=.01:return
    n=int(s*1.5)+8;m=np.zeros((n*2,n*2),np.uint8);a=math.radians(rot);c,q=math.cos(a),math.sin(a);tr=lambda u,v:(int((n+(u*c-v*q)*s)*8),int((n+(u*q+v*c)*s*sq)*8))
    def el(u,v,ru,rv):cv2.fillPoly(m,[np.array([tr(u+ru*math.cos(k),v+rv*math.sin(k)) for k in np.linspace(0,6.283,28)])],255,cv2.LINE_AA,3)
    out=[(-.02,.52),(.09,.49),(.125,.38),(.10,.24),(.085,.10),(.13,-.04),(.185,-.16),(.17,-.27),(.09,-.31),(-.02,-.33),(-.13,-.33),(-.19,-.25),(-.175,-.12),(-.12,.02),(-.115,.16),(-.135,.32),(-.125,.44)]
    P_=np.array([(mir*u,v) for u,v in out]);t_=np.linspace(0,len(P_),90,endpoint=False);i_=t_.astype(int);w_=(t_-i_)[:,None];g_=lambda k:P_[(i_+k)%len(P_)];q_=.5*(2*g_(0)+(g_(1)-g_(-1))*w_+(2*g_(-1)-5*g_(0)+4*g_(1)-g_(2))*w_**2+(3*g_(0)-g_(-1)-3*g_(1)+g_(2))*w_**3);cv2.fillPoly(m,[np.array([tr(u,v) for u,v in q_])],255,cv2.LINE_AA,3)
    for u,v,r1,r2 in((-.135,-.455,.062,.075),(-.035,-.475,.044,.058),(.048,-.455,.039,.052),(.120,-.415,.035,.046),(.180,-.355,.031,.040)):el(mir*u,v,r1,r2)
    k=m.astype(f32)/255;k=(k*.60+cv2.GaussianBlur(k,(0,0),s*.03)*.35+cv2.GaussianBlur(k,(0,0),s*.12)*.40)*g;x0,y0=int(x)-n,int(y)-n;A,B,C_,D_=max(0,x0),max(0,y0),min(W,x0+2*n),min(H,y0+2*n)
    if C_>A and D_>B:R=f[B:D_,A:C_];R[:]=np.clip(R+k[B-y0:D_-y0,A-x0:C_-x0][...,None]*np.array(col,f32),0,255).astype(np.uint8)
def poly(f,pts,col,w,g=1.,u=1.):
    """glowing polyline drawn up to fraction u"""
    if g<=0 or u<=0:return
    p=np.array(pts,float);d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))];L_=d[-1]*min(1,u);s=np.linspace(0,L_,max(2,int(L_/6)));q=np.stack([np.interp(s,d,p[:,i]) for i in(0,1)],1);x0,y0=np.maximum(0,q.min(0)-60).astype(int);x1,y1=np.minimum((W,H),q.max(0)+60).astype(int)
    if x1<=x0 or y1<=y0:return
    m=np.zeros((y1-y0,x1-x0),np.uint8);cv2.polylines(m,[((q-(x0,y0))*8).astype(np.int32)],False,255,w,cv2.LINE_AA,3);k=m.astype(f32)/255;gl=cv2.GaussianBlur(k,(0,0),w*1.6)*1.5+cv2.GaussianBlur(k,(0,0),w*4.5)*1.6;R=f[y0:y1,x0:x1];c=np.array(col,f32);core=np.minimum(255,c*.4+165);R[:]=np.clip(R*(1-k*g)[...,None]+core*(k*g)[...,None]+c*(gl*g)[...,None],0,255).astype(np.uint8)
def trident(f,x,y,s,g,col=(255,196,96),u=1.):
    """line of light in the shape of a trident; y = tip"""
    c=lambda L_:[(x+a*s,y+b*s) for a,b in L_]
    poly(f,c([(0,2.6),(0,0)]),col,9,g,u);side=[(.0,.92),(.18,.90),(.32,.78),(.36,.58),(.31,.36),(.36,.12)]
    for m in(-1,1):poly(f,c([(m*a,b) for a,b in side]),col,8,g,max(0,u*1.6-.6))
def zig(a,b,seed,n=14,j=.10):
    r=np.random.default_rng(seed);a,b=np.array(a,float),np.array(b,float);d=b-a;nrm=np.array([-d[1],d[0]]);u=np.linspace(0,1,n);o=r.uniform(-j,j,n)*np.sin(np.pi*u)**.5;return [tuple(a+d*x+nrm*y) for x,y in zip(u,o)]
_H={}
def helicopter(f,x,y,w,k,T,g=1.,tilt=0.):
    """model render pasted at x,y; w = pixel width of the 1600 px render"""
    if k not in _H:
        c,z=load('heli',k,'a');c=np.pad(c,((0,0),(500,500),(0,0)));z=np.pad(z,((0,0),(500,500)),constant_values=4000);a=(z<900).astype(f32);im=tone(np.ascontiguousarray(c),.8);ys,xs=np.where(a>0);b=(xs.min()-6,ys.min()-190,xs.max()+7,ys.max()+7);b=(max(0,b[0]-420),max(0,b[1]),min(2600,b[2]+420),b[3]);C=json.load(open(f'{R_}/r/heli/cams.json'))[k];v=proj(camv(*C),(0,.1,2.66),1600,900);t=proj(camv(*C),(-.03,5.95,2.25),1600,900);v=(v[0]+500,v[1],v[2],v[3]);t=(t[0]+500,t[1],t[2],t[3]);_H[k]=(im[b[1]:b[3],b[0]:b[2]],a[b[1]:b[3],b[0]:b[2]],(v[0]-b[0],v[1]-b[1],v[3]),(t[0]-b[0],t[1]-b[1],t[3]))
    im,a,m,tl=_H[k];im=im.astype(f32).copy();al=a.copy()
    d=np.zeros(a.shape,f32);R=m[2]*4.6;cv2.ellipse(d,(int(m[0]*8),int(m[1]*8)),(int(R*8),int(R*.27*8)),0,0,360,.20,-1,cv2.LINE_AA,3)
    for q in range(3):
        an=T*41+q*2.094
        for j in range(5):an2=an-j*.10;cv2.line(d,(int(m[0]*8),int(m[1]*8)),(int((m[0]+R*math.cos(an2))*8),int((m[1]+R*.27*math.sin(an2))*8)),.62-.11*j,7,cv2.LINE_AA,3)
    d=cv2.GaussianBlur(d,(0,0),2.2);dt=np.zeros(a.shape,f32);cv2.circle(dt,(int(tl[0]*8),int(tl[1]*8)),int(tl[2]*.62*8),.35,-1,cv2.LINE_AA,3);d=np.maximum(d,dt);im=im*(1-d[...,None])+np.array([38,40,46],f32)*d[...,None];al=np.maximum(al,d);s=w/1600.;h_,w_=a.shape;M=cv2.getRotationMatrix2D((m[0],m[1]+70),tilt,s);M[:,2]+=np.array([x,y])-np.array([m[0],m[1]+70]);
    if s<.6:q=max(1,int(1/s/1.6));im=cv2.blur(im,(q,q));al=cv2.blur(al,(q,q))
    o=cv2.warpAffine(im*al[...,None],M,(W,H),flags=cv2.INTER_AREA if s<1 else cv2.INTER_CUBIC);A=cv2.warpAffine(al,M,(W,H),flags=cv2.INTER_LINEAR)*g;f[:]=np.clip(f*(1-A[...,None])+o*g,0,255).astype(np.uint8)
def smap(f,q,on,T,names,size=54):
    """beams with name tags: names = {key:(text,t_on)}"""
    for k,(s,t0) in names.items():
        g=sm((T-t0+.15)/.4)
        if g>0:beam(f,q[k],g,t=T);tag(f,T,s,q[k],t0,999,size)
def bigc(f,t,s,t0,t1,size=150,y=600,gold=True,col=WHITE,sub=None,k=.45):
    """big centred line with optional second line"""
    if not t0<=t<t1:return
    shade(f,'x',k*inout(t,t0,t1,.4,.3));text(f,t,s,960,y,size,t0,t1,'R',col,'c',gold=gold,mode='pop',i=.4,sh=20)
    if sub:text(f,t,sub,960,y+int(size*.62),int(max(52,size*.40)),t0+.3,t1,'X',WHITE,'c',mode='rise')
