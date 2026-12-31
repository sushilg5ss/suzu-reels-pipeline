"""film.py N [out]         render part N (0 = title card)
   film.py prev OUT.jpg n:t n:t ...   contact sheet"""
from kit import *
LEAD=.35;TAILS={1:.9,3:.5,5:.6,6:.7,9:.9,10:.7,15:.6,18:.9,19:19.};D={n:words(n)[-1]["end"] for n in range(1,20)};D[0]=3.6
def lead(n):return 1.0 if n==1 else 0. if n==0 else LEAD
def tail(n):return TAILS.get(n,.45)
def frames(n):return int(round((lead(n)+D[n]+tail(n))*FPS)) if n else int(D[0]*FPS)
_o={}
def once(k,f):
    if k not in _o:_o[k]=f()
    return _o[k]
BL=lambda n:once('b_'+n,lambda:Blen(n))
PH=lambda n,**k:once('p_'+n+str(k),lambda:Pho(n,**k))
SN=lambda n,s=1,**k:once(f's_{n}_{s}_{k}',lambda:Snow(n,s,**k))
MO=lambda n,s=1,**k:once(f'm_{n}_{s}_{k}',lambda:Motes(n,s,**k))
def has(n):return os.path.isfile(f'{R_}/ph/{n}.jpg')
def pick(*n):
    for x in n:
        if has(x):return x
    return n[-1]
def ph(name,a,b,dx=.06,ex=1.,d=None,mot=0,**k):
    """photo move from crop a to crop b (cx,cy,width)"""
    def f(t,d_,T):
        u=t/max(d_,.1);u=u*.8+.2*sm(u);p=PH(name,**k);hm=p.h*W/H/p.w;q=min(1,.965*min(1,hm)/max(a[2],b[2]));A_,B_=[(min(max(c[0],c[2]*q*.505),1-c[2]*q*.505),min(max(c[1],c[2]*q/hm*.51),1-c[2]*q/hm*.51),c[2]*q) for c in(a,b)];r=p.at(*[lerp(x,y,u) for x,y in zip(A_,B_)],dx=lerp(-dx,dx,u),dz=.12*u)
        if mot:MO(70,3).draw(r,T,mot)
        return gam(r*ex)
    return f
def curve(u):return u*.85+.15*sm(u)
# ---------- 3D sets
LP=[(-1.05,0),(-.35,.03),(.35,-.02),(1.05,.02)]
def lamps(k,on,T,dead=(None,)*4,ex=1.6,snow=1.):
    b=BL('lamps');fl=[o*(1+.05*math.sin(T*11+i*2)+.03*math.sin(T*23+i)) for i,o in enumerate(on)];r,z,C=b.at(k,{'amb':1,**{f'l{i}':fl[i] for i in range(4)}})
    for i,q in enumerate(LP):
        for j in range(5):
            w=(q[0]+.131*math.cos(2*math.pi*j/5),q[1]+.131*math.sin(2*math.pi*j/5),.545);v=proj(C,w)
            if v:
                flame(r,v[0],v[1],v[3]*.075*(.35+.65*min(1,on[i])),T+j*.7,i*5+j,min(1,on[i]*1.2));glow(r,v[0],v[1]-v[3]*.03,v[3]*.26,(1,.5,.18),.035*on[i])
                if dead[i] is not None and j%2==0:Smoke().draw(r,v[0],v[1],v[3]*.09,dead[i]-.08*j,i*5+j)
    f=tone(bloom(r,1.2,.4),ex)
    if snow:SN(240,3).draw(f,T,.8*snow)
    return f
def doors(k,gold,T,ex=1.4):
    r,z,C=BL('doors').at(k,{'amb':1,'gold':max(gold,1e-4)*(1+.03*math.sin(T*2.3))*np.array([1.,.53,.64],f32)})
    for j in range(5):   # light shafts on the floor haze
        v=proj(C,(-4.8,-.5,1.8));glow(r,v[0],v[1],v[3]*(1.6+.9*j),(1,.62,.25),.030*gold)
    MO(110,5,up=14).draw(r,T,.55*gold);f=tone(bloom(r,1.3,.5),ex);SN(120,8).draw(f,T,.55);return f
SGN=[(-1.70,-.040,2.17),(1.70,-.040,2.17),(1.70,-.040,1.04),(-1.70,-.040,1.04)]
_nz=None
def sign(k,T,parts,ex=1.3,fog=.022):
    """parts: list of (text, x centre 0..1, width scale, alpha, dissolve 0..1, blur)"""
    global _nz
    r,z,C=BL('sign').at(k,{'amb':np.array([.62,.72,.86],f32),'warm':3.2+.2*math.sin(T*9)+.1*math.sin(T*23)});q=[proj(C,p) for p in SGN];dst=np.float32([[a[0],a[1]] for a in q]);w,h=1360,452
    if _nz is None:g=np.random.default_rng(2);_nz=cv2.normalize(cv2.GaussianBlur(g.normal(size=(h,w)).astype(f32),(0,0),2.2)+1.6*cv2.GaussianBlur(g.normal(size=(h,w)).astype(f32),(0,0),14)*4,None,0,1,cv2.NORM_MINMAX)
    dust=[];A=np.zeros((h,w),f32)
    for s,cx,sz,al,ds,bl in parts:
        ft=F('R',int(sz));m=Image.new('L',(w,h));ImageDraw.Draw(m).text((cx*w,h*.63),s,font=ft,fill=255,anchor='ms');m=np.array(m).astype(f32)/255
        if bl:m=cv2.GaussianBlur(m,(0,0),bl)*1.5
        if ds>0:
            thr=_nz*.75+.25*np.linspace(0,1,w)[None];keep=np.clip((thr-ds*1.12+.06)/.06,0,1);dust.append((m,ds,thr));m=m*keep
        A=np.maximum(A,np.clip(m,0,1)*al)
    A*=.90-.28*_nz;M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),dst);a=cv2.warpPerspective(A,M,(W,H),flags=cv2.INTER_LINEAR)[...,None];lum=r.mean(-1,keepdims=True);r=r*(1-a)+(np.array([1.,.90,.66],f32)*(lum*4.6+.05))*a
    r=fogmix(r,z,(.26,.32,.39),fog)
    for m,ds,thr in dust:
        ys,xs=np.where(m>.5);g=np.random.default_rng(5);i=g.choice(len(xs),min(2600,len(xs)),replace=False)
        for x,y in zip(xs[i],ys[i]):
            b=(ds*1.12-.06-thr[y,x])
            if b<=0 or b>.85:continue
            v=M@np.array([x,y,1.]);px,py=v[0]/v[2],v[1]/v[2];s=(x*7+y*13)%17/17;px+=b*(190+260*s)+18*math.sin(b*9+s*6);py-=b*(60+190*s)*(.4+b)+12*math.sin(b*7+s*9);c=(1-b/.85)*.9;xi,yi=int(px),int(py)
            if 1<xi<W-2 and 1<yi<H-2:r[yi-1:yi+1,xi-1:xi+1]+=np.array([1.,.80,.46],f32)*c*(.5+s)
    MO(60,9,col=(220,230,240),up=3).draw(r,T,.28);return tone(bloom(r,1.0,.3),ex)
def under(k,T,torch=1.,sea=1.,dark=0):
    r,z,C=BL('under').at(k,{'sea':.62*sea,'torch':1.15*torch})
    # caustics on world xy
    h2,w2=H//2,W//2;zz=cv2.resize(z,(w2,h2),interpolation=cv2.INTER_NEAREST);ft=C[12]*H/4;X=(np.arange(w2)-w2/2)[None]/ft;Y=-(np.arange(h2)-h2/2)[:,None]/ft;wx=C[0]+zz*(X*C[3]+Y*C[6]+C[9]);wy=C[1]+zz*(X*C[4]+Y*C[7]+C[10]);c=np.zeros((h2,w2),f32)
    for i,(a,b,s) in enumerate(((1.9,.7,1.1),(-1.1,1.8,.9),(.6,-2.1,1.3),(2.4,1.6,.8))):c+=np.sin(wx*a+wy*b+T*s+1.7*np.sin(wx*b*.6-wy*a*.5+T*.6+i))
    c=np.exp(-np.abs(c)*1.7);c=cv2.resize(c.astype(f32),(W,H))*np.exp(-np.minimum(z,60)*.10);r*=(1+1.5*c*sea)[...,None]
    r=r*np.exp(-np.minimum(z,400)[...,None]*np.array([.20,.075,.060],f32))+np.array([.010,.115,.150],f32)*(1-np.exp(-np.minimum(z,400)*.095))[...,None]*sea*(1-.6*dark)
    # shafts from the surface
    x=np.linspace(-1,1,W//4)[None];y=np.linspace(0,1,H//4)[:,None];u=x*1.0/(y*.85+.75);g=np.zeros((H//4,W//4),f32)
    for i in range(5):g+=np.clip(np.sin(u*(7+4.3*i)+i*2.1+T*(.10+.05*i)*(-1)**i),0,1)**5
    g=g*(1-y)**1.4*.055*sea;r+=cv2.resize(cv2.GaussianBlur(g,(0,0),2),(W,H))[...,None]*np.array([.45,1,.95],f32)
    MO(150,11,col=(170,230,220),up=5,size=1.9).draw(r,T,.40);return tone(bloom(r,.9,.35),1.45)
def city(k,T,lev,amp,sw=None,ex=.50,fade=0):
    r,z,C=BL('city').at(k,{'a':1});r,z=ocean(r,z,C,'belfast_sunset_puresky',T*1.15,lev,amp,.085,sw or(0,0,1,0,-1),(.004,.045,.055),(-26,-22,20),(1.6,.9,.45),200/360,.55,1.,.22);k_=.0016+.004*fade;r=fogmix(r,np.where(z>3000,0,z),(.95,.62,.42),k_);return tone(bloom(r,1.2,.35),ex)
def pool(k,T,lev,gl,day=1.,ex=1.0,clar=1.1,wv=.055):
    r,z,C=BL('pool').at(k,{'day':day,'glow':max(gl,1e-4)});r,z=ocean(r,z,C,'kloppenheim_06_puresky',T,lev,wv,1.5,(0,0,1,0,-1),(.010,.075,.095),(-6,-4,5),(1.0,.8,.6),10/360,.42*day+.03,.8,clar);v=proj(C,(.05,3.2,min(lev+.02,.15)));sq=gl*(1 if lev>.1 else .55);glow(r,v[0],v[1],v[3]*1.5,(1,.62,.22),.42*sq);glow(r,v[0],v[1],v[3]*.6,(1,.72,.34),.75*sq);r=fogmix(r,np.where(z>3000,0,z),(.55,.62,.72),.006*day);f=tone(bloom(r,1.1,.35),ex);SN(260,6,wind=46).draw(f,T,.85);return f
def wkfl(r,C,loc,h,T,g,s0=0):
    k=h/.625
    for j in range(5):
        v=proj(C,(loc[0]+.132*k*math.cos(2*math.pi*j/5),loc[1]+.132*k*math.sin(2*math.pi*j/5),loc[2]+.547*k))
        if v:flame(r,v[0],v[1],v[3]*.078*k,T+j*.7,s0+j,g);glow(r,v[0],v[1],v[3]*.34*k,(1,.5,.18),.04*g)
def work(k,T,day,lmp,ex=1.3):
    fl=1+.07*math.sin(T*10)+.05*math.sin(T*21);b=BL('work');r,z,C=b.at(k,{'day':max(day,1e-4)*np.array([1.,.76,.66],f32),'lmp':max(1.7*lmp*fl,1e-4)},);wkfl(r,C,(2.35,3.1,0),.75,T,lmp)
    r=fogmix(r,z,(.055*day,.040*day,.022*day),.03);MO(140,13,up=9).draw(r,T,.09+.40*min(1,day));return tone(bloom(r,1.2,.55),ex)
def sanct(k,T,lamp,gl,amb=.55,ex=1.7):
    fl=1+.07*math.sin(T*10)+.05*math.sin(T*21);r,z,C=BL('sanct').at(k,{'amb':amb,'lamp':max(1.9*lamp*fl,1e-4),'glow':max(gl,1e-4)*np.array([1.,.72,.40],f32)});wkfl(r,C,(-1.0,.35,0),.62,T,lamp,3);v=proj(C,(0,1.5,.92));glow(r,v[0],v[1],v[3]*.75,(1,.72,.32),.16*gl);MO(90,15,up=7).draw(r,T,.11+.24*gl);return tone(bloom(r,1.0,.6),ex)
def town(k,T,g,amb=1.,ex=1.6):
    r,z,C=BL('town').at(k,{'amb':amb,**{f'g{i}':max(v,1e-4) for i,v in enumerate(g)}});r=fogmix(r,np.where(z>3000,0,z),(.020,.028,.045),.0016);return tone(bloom(r,.9,.5),ex)
def beach(k,T,ex=.82):
    r,z,C=BL('beach').at(k,{'a':1});r,z=ocean(r,z,C,'belfast_sunset_puresky',T*.9,-.165+.028*math.sin(T*.75),.075,.55,(0,0,1,0,-1),(.02,.07,.075),(-6,9,7),(1.5,.9,.5),175/360,.36,1.,2.2);return tone(bloom(r,1.0,.45),ex)
def linga2(k,T,ex=1.45):
    fl=1+.05*math.sin(T*10)+.04*math.sin(T*19);r,z,C=BL('linga2').at(k,{'lamp':fl,'sky':1.})
    for i,(x,y) in enumerate(((-2.5,-.5),(2.5,-.5),(0,-.9),(-3.3,.9),(3.3,.9))):wkfl(r,C,(x,y,0),.62 if i==2 else .85,T,1,i*7)
    for i,x in enumerate((-1.9,-.4,.4,1.9)):
        v=proj(C,(x,-1.21,.035));flame(r,v[0],v[1],v[3]*.07,T+i,40+i,1);glow(r,v[0],v[1],v[3]*.3,(1,.5,.18),.05)
    MO(80,17,up=10).draw(r,T,.3);return tone(bloom(r,1.1,.45),ex)
def corr(k,T,ex=1.05):
    r,z,C=BL('corridor').at(k,{'a':1});r=fogmix(r,np.minimum(z,90),(.55,.36,.18),.010);MO(80,19).draw(r,T,.22);return tone(bloom(r,1.2,.45),ex)
def pots(k,T,ex=1.2):
    fl=1+.12*math.sin(T*8)+.09*math.sin(T*17+1);r,z,C=BL('pots').at(k,{'fire':fl,'day':.85})
    for j,(y,n) in enumerate(((1.4,4),(3.6,5),(5.6,6))):
        for i in range(n):
            x=(i-(n-1)/2)*1.75+.5*(j%2)-.2
            for q in range(5):
                v=proj(C,(x+(q-2)*.11,y-.22,.06))
                if v:flame(r,v[0],v[1],v[3]*(.26+.10*math.sin(T*3+q+i)),T*1.2+q,i*9+j*31+q,.55)
            v=proj(C,(x,y,2.3))
            if v and j<2:
                for s in range(7):
                    a=(T*.32+s/7+i*.37)%1;glow(r,v[0]+v[3]*.22*math.sin(a*5+i+s)*a,v[1]-v[3]*1.0*a,v[3]*(.14+.42*a),(.75,.68,.60),.055*(1-a)*min(1,a*5))
    r=fogmix(r,z,(.075,.045,.026),.030);MO(110,21,up=30,col=(255,150,60)).draw(r,T,.5);return tone(bloom(r,1.1,.45),ex)
BK=[]
def desk(k,T,lines=(),ex=1.4):
    """lines: (text,y 0..1,size,alpha) gold stamped on the cover"""
    fl=1+.05*math.sin(T*10)+.03*math.sin(T*23);r,z,C=BL('desk').at(k,{'lamp':fl,'day':.8})
    if lines:
        a=math.radians(-8);R2=lambda x,y:(x*math.cos(a)-y*math.sin(a),x*math.sin(a)+y*math.cos(a),.0685);q=[proj(C,R2(*p)) for p in((-.126,.222),(.151,.222),(.151,-.222),(-.126,-.222))];w,h=560,900;m=Image.new('L',(w,h));d=ImageDraw.Draw(m);A=np.zeros((h,w),f32)
        for s,y,sz,al in lines:
            m=Image.new('L',(w,h));ImageDraw.Draw(m).text((w/2,h*y),s,font=F('R',sz),fill=255,anchor='ms');A=np.maximum(A,np.array(m).astype(f32)/255*al)
        M=cv2.getPerspectiveTransform(np.float32([[0,0],[w,0],[w,h],[0,h]]),np.float32([[v[0],v[1]] for v in q]));A=cv2.warpPerspective(A,M,(W,H))[...,None];l=r.mean(-1,keepdims=True);r=r*(1-A)+np.array([1.0,.70,.28],f32)*(l*4.2+.02)*A
    MO(60,23).draw(r,T,.22);return tone(bloom(r,1.0,.35),ex)
def kalash(k,T,ex=1.0):
    r,z,C=BL('kalash').at(k,{'a':1});MO(70,25).draw(r,T,.35);return tone(bloom(r,1.0,.45),ex)
def bull(k,T,gold,flash=0,ex=1.35):
    r,z,C=BL('bull').at(k,{'amb':1,'gold':max(gold,1e-4),'flash':max(flash,1e-4)});r=fogmix(r,np.where(z>3000,60,z),(.030+.22*flash,.040+.26*flash,.062+.34*flash),.020)
    for x,y,zz in((-.42,-1.95,2.65),(.62,-1.55,2.70)):
        pass
    f=tone(bloom(r,1.0,.45),ex);SN(620,9,wind=330,fall=210).draw(f,T,.95);SN(160,10,wind=560,fall=300).draw(f,T,.7);return f
def terr(n,k,T,ex=.95,haze=.010,hc=(.62,.68,.76),snow=0,pas=None,cloud=0):
    r,z,C=BL(n).at(k,pas or {'a':1});r=fogmix(r,np.where(z>3000,0,z),hc,haze);f=tone(bloom(r,1.0,.25),ex)
    if snow:SN(420,7,wind=210,fall=170).draw(f,T,snow)
    return f
def hf(name):
    """clip made in HyperFrames"""
    def f(t,d,T):
        c=once('v_'+name,lambda:[cv2.VideoCapture(f'{R_}/hf/out/{name}.mp4'),-1,None]);i=int(round(t*FPS))
        if i<c[1]:c[0].set(cv2.CAP_PROP_POS_FRAMES,i);c[1]=i-1
        while c[1]<i:
            ok,q=c[0].read()
            if not ok:break
            c[2]=q[...,::-1].copy();c[1]+=1
        return c[2].copy() if c[2] is not None else np.full((H,W,3),24,np.uint8)
    return f
HIM=None
def himpt(C,lon,lat,up=0):
    global HIM
    if HIM is None:
        g=json.load(open('geo/him.json'));HIM=(g,np.fromfile('geo/him_h.f32',f32).reshape(g['hh'],g['hw']))
    g,h=HIM;b=g['b'];mm=lambda q:math.asinh(math.tan(math.radians(q)));wm,hm=g['wm'],g['hm'];sc=.0002;x=(lon-b[0])/(b[2]-b[0])*wm;y=(mm(b[3])-mm(lat))/(mm(b[3])-mm(b[1]))*hm;x0=(79.0-b[0])/(b[2]-b[0])*wm;y0=(mm(b[3])-mm(30.75))/(mm(b[3])-mm(b[1]))*hm
    i=int(np.clip(x/wm*(g['hw']-1),0,g['hw']-1));j=int(np.clip(y/hm*(g['hh']-1),0,g['hh']-1));return proj(C,((x-x0)*sc,(y0-y)*sc,(float(h[j,i])*1.5+up)*sc))
HN={'yam':'यमुनोत्री','gang':'गंगोत्री','ked':'केदारनाथ','badri':'बदरीनाथ'};DN={'badri':'बदरीनाथ','dwar':'द्वारका','puri':'जगन्नाथ पुरी','rame':'रामेश्वरम'}
def him(k,T,night=0.,on=(1,1,1,1),names=0,road=0.,ex=1.1,snow=0,t0=0,link=0.):
    r,z,C=BL('t_him').at(k,{'day':max(1-night,1e-4),'night':max(night,1e-4)});r=fogmix(r,np.where(z>3000,0,z),(.10*(1-night)+.02,.12*(1-night)+.03,.17*(1-night)+.05),.022);f=tone(bloom(r,1.0,.25),ex)
    if road>0:
        RT=once('rt',lambda:json.load(open('routes.json')))
        for n in('yam','gang','ked','badri'):
            q=RT[n];q=q[::max(1,len(q)//420)];m=int(len(q)*road);pp=[himpt(C,a,b,60) for a,b in q[:max(2,m)]];l=np.zeros((H,W),np.uint8)
            for a,b in zip(pp[:-1],pp[1:]):
                if a and b and max(abs(a[0]),abs(b[0]))<4000 and max(abs(a[1]),abs(b[1]))<4000:
                    x,y=int(b[0]),int(b[1])
                    vis=1 if not(0<=x<W and 0<=y<H) or z[y,x]>b[2]*.93 else 0
                    cv2.line(l,(int(a[0]*8),int(a[1]*8)),(int(b[0]*8),int(b[1]*8)),255 if vis else 70,3,cv2.LINE_AA,3)
            s=l.astype(f32)/255;gl=cv2.resize(cv2.GaussianBlur(cv2.resize(s,(W//2,H//2)),(0,0),4),(W,H));f=np.clip(f.astype(f32)*(1-s*.8)[...,None]+(s[...,None]*np.array([255,226,150],f32)+gl[...,None]*np.array([255,150,40],f32)*1.3),0,255).astype(np.uint8)
    tp=[]
    for i,n in enumerate(('yam','gang','ked','badri')):
        a,b=himpt(C,*P[n]),himpt(C,*P[n],up=9000)
        if a and b:
            beam(f,((a[0],a[1],1),(b[0],b[1],1)),on[i],t=T+i);tp.append(b)
            if names:tag(f,T-t0-i*names,HN[n],((0,0,1),(b[0],b[1],1)),0,99,50)
    if link>0 and len(tp)==4:
        for i in range(3):
            u=min(1,max(0,link*3-i));a,b=tp[i],tp[i+1]
            if u>0:ln(f,a[:2],(lerp(a[0],b[0],u),lerp(a[1],b[1],u)),(255,210,120),3,.8)
    if snow:SN(420,7,wind=210,fall=170).draw(f,T,snow)
    return f
