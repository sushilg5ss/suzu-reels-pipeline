"""3D sets: the gorge with the dam growing (real terrain + dam from its published size) and an imagined old Bilaspur on the real ground."""
import json,math,sys,numpy as np,cv2
g=json.load(open("geo/bil.json"));h0=np.fromfile("geo/bil_h.f32",np.float32).reshape(g["hh"],g["hw"]);t0=np.memmap("geo/bil_t.bgr",np.uint8,"r",shape=(g["th"],g["tw"],3));b=g["b"]
m=lambda q:math.asinh(math.tan(math.radians(q)))
def px(lo,la,W,H): return (lo-b[0])/(b[2]-b[0])*W,(m(b[3])-m(la))/(m(b[3])-m(b[1]))*H
def crop(B,res,tres):
    lo0,la0,lo1,la1=B;wm=(lo1-lo0)*111320*math.cos(math.radians((la0+la1)/2));hm=(la1-la0)*110900;W,H=int(wm/res),int(hm/res);TW,TH=int(wm/tres),int(hm/tres)
    def sm(src,w,h,W_,H_,it):
        x0,y1=px(lo0,la0,W_,H_);x1,y0=px(lo1,la1,W_,H_);M=np.float32([[(x1-x0)/w,0,x0],[0,(y1-y0)/h,y0]]);return cv2.warpAffine(src,M,(w,h),flags=it|cv2.WARP_INVERSE_MAP,borderMode=cv2.BORDER_REPLICATE)
    return sm(h0,W,H,g["hw"],g["hh"],cv2.INTER_CUBIC),sm(np.asarray(t0),TW,TH,g["tw"],g["th"],cv2.INTER_CUBIC),wm,hm
def noise(w,h,c,seed): return cv2.resize(np.random.default_rng(seed).normal(0,1,(max(2,int(h/c)),max(2,int(w/c)))).astype(np.float32),(w,h),interpolation=cv2.INTER_CUBIC)
def save(n,B,h,t,wm,hm):
    h.astype(np.float32).tofile(f"geo/{n}_h.f32");t.tofile(f"geo/{n}_t.bgr");json.dump({"b":B,"hw":h.shape[1],"hh":h.shape[0],"tw":t.shape[1],"th":t.shape[0],"wm":wm,"hm":hm},open(f"geo/{n}.json","w"))
def rich(t,k,seed):
    H,W=t.shape[:2];n=noise(W,H,3,seed)*k+noise(W,H,9,seed+1)*k*1.2+noise(W,H,30,seed+2)*k*.9;return np.clip(t.astype(np.float32)*(1+n[...,None]/100),0,255)
# ---------------------------------------------------------------- gorge
GB=[76.404,31.390,76.456,31.4315];A=(76.43262,31.41305);C=(76.43485,31.40895);CR=518.2
def gorge():
    h,t,wm,hm=crop(GB,3.0,1.5);H,W=h.shape;X,Y=np.meshgrid((np.arange(W)+.5)*wm/W,(np.arange(H)+.5)*hm/H)
    xy=lambda p:((p[0]-GB[0])/(GB[2]-GB[0])*wm,(m(GB[3])-m(p[1]))/(m(GB[3])-m(GB[1]))*hm);a,c=np.array(xy(A)),np.array(xy(C));L=np.hypot(*(c-a));u=(c-a)/L;dn=np.array([-u[1],u[0]]);dn=dn if dn[0]<0 else -dn
    S=(X-a[0])*u[0]+(Y-a[1])*u[1];Q=(X-a[0])*dn[0]+(Y-a[1])*dn[1]
    lake=(h>474)&(h<487);n,lb,st,_=cv2.connectedComponentsWithStats(lake.astype(np.uint8));lake=lb==1+st[1:,4].argmax();n2,l2,s2,_=cv2.connectedComponentsWithStats((~lake).astype(np.uint8));lake|=np.isin(l2,[i for i in range(1,n2) if s2[i,4]*(wm/W)**2<2.2e5])
    foot=(Q>-60)&(Q<230)&(S>10)&(S<L-10);riv=(h<366)&(X<a[0]+300);V=(lake|foot|riv).astype(np.uint8);V=cv2.morphologyEx(V,cv2.MORPH_CLOSE,np.ones((9,9)));d=cv2.distanceTransform(V,cv2.DIST_L2,5)*wm/W
    wall=np.where(foot|lake,1-np.clip(d/125,0,1),0)**1.25;fl=351+np.clip(-Q,0,4000)*.004;old=np.where(foot|lake,np.minimum(h,fl+(490-fl)*wall),h);old=np.where(riv,np.minimum(old,352),old);old=cv2.GaussianBlur(old.astype(np.float32),(0,0),1.6)+noise(W,H,4,4)*.7
    TH,TW=t.shape[:2];T=rich(t,7,1);V2=cv2.GaussianBlur(cv2.resize(((lake|foot)).astype(np.float32),(TW,TH)),(0,0),5)[...,None];oh=cv2.resize(old,(TW,TH));base=np.array([58,92,98],np.float32)+noise(TW,TH,14,7)[...,None]*np.array([9,13,12])+noise(TW,TH,60,8)[...,None]*np.array([8,14,8]);T=T*(1-V2)+rich(np.clip(base,20,190),6,5)*V2
    river=cv2.GaussianBlur((oh<354.5).astype(np.float32),(0,0),2)[...,None];T=T*(1-river)+np.array([128,132,84],np.float32)*river
    # dam colours: concrete with lift lines and block joints
    XX,YY=np.meshgrid((np.arange(TW)+.5)*wm/TW,(np.arange(TH)+.5)*hm/TH);S2=(XX-a[0])*u[0]+(YY-a[1])*u[1];Q2=(XX-a[0])*dn[0]+(YY-a[1])*dn[1]
    lift=(Q2-9)/.8;con=np.full((TH,TW,3),(168,176,180),np.float32)+noise(TW,TH,5,21)[...,None]*7+noise(TW,TH,40,22)[...,None]*9;con*=(1-.16*(np.mod(lift,18)<2.2)-.20*(np.mod(S2,30)<2.0))[...,None]
    sp=(abs(S2-L/2)<42);con=np.where((sp&(Q2>8))[...,None],con*.86+np.array([26,26,22]),con);con=np.where((Q2<9)[...,None],np.array([150,154,156],np.float32),con)
    prof=np.where((Q>=0)&(Q<=9),CR,CR-(Q-9)/.8);prof=np.where((Q<0)&(Q>-5),CR,prof);prof=np.where((abs(S-L/2)<40)&(Q<30),np.minimum(prof,CR-5),prof);inside=(Q>-5)&(Q<215)&(S>-60)&(S<L+60);prof=np.where(inside,prof,-1e3)
    p2=np.where((Q2>-6)&(Q2<215)&(S2>-60)&(S2<L+60),np.where(Q2>=9,CR-(Q2-9)/.8,CR),-1e3)
    return old,T,con,prof,p2,oh,S,S2,wm,hm,L
def dam_state(G,lev,rng_off):
    old,T,con,prof,p2,oh,S,S2,wm,hm,L=G;k=np.clip((S/15).astype(int),0,60);k2=np.clip((S2/15).astype(int),0,60);top=lev+rng_off[k]*(1 if lev<CR else 0);top2=lev+rng_off[k2]*(1 if lev<CR else 0)
    D=np.minimum(prof,top);h=np.maximum(old,D);D2=np.minimum(p2,top2);w=(D2>oh+.5).astype(np.float32);flat=(p2>top2+1)[...,None];c=np.where(flat,con*1.06,con);w=cv2.GaussianBlur(w,(0,0),.7)[...,None];return h,(T*(1-w)+np.clip(c,0,255)*w).astype(np.uint8)
def build_gorge(levels):
    G=gorge();r=np.random.default_rng(5);off=r.uniform(-9,7,61)
    for i,l in enumerate(levels): h,t=dam_state(G,l,off);save(f"g{i:02d}",GB,h,t,G[8],G[9])
    print("gorge",len(levels),G[0].shape,"axis m",round(G[10]))
# ---------------------------------------------------------------- old town
TB=[76.7405,31.3185,76.7615,31.3345]
def town():
    h,t,wm,hm=crop(TB,.85,.7);H,W=h.shape;r=np.random.default_rng(12);h=cv2.GaussianBlur(h,(0,0),14);res=wm/W
    lo=lambda x:(x-TB[0])/(TB[2]-TB[0])*W;la=lambda y:(m(TB[3])-m(y))/(m(TB[3])-m(TB[1]))*H
    h=np.where(h<484.5,h-1.5,h);TH,TW=t.shape[:2];f=TW/W;X,Y=np.meshgrid(np.arange(W),np.arange(H))
    T=rich(t,6,1);hb=cv2.resize(h,(TW,TH));low=cv2.GaussianBlur((hb<514).astype(np.float32),(0,0),12)[...,None]
    grass=np.array([62,112,112],np.float32)+noise(TW,TH,10,3)[...,None]*np.array([8,14,12])+noise(TW,TH,70,4)[...,None]*np.array([8,16,18]);T=T*(1-low)+rich(np.clip(grass,20,190),7,6)*low
    # terraced fields between river and town
    fx=np.mod((X*.35+Y+noise(W,H,60,9)*9)/(22*1.4),1);fld=((hb<497)&(hb>484))
    q=cv2.resize((fx<.09).astype(np.float32),(TW,TH));pal=np.array([[60,140,120],[52,120,96],[70,150,160],[58,110,120]],np.float32);ids=((np.arange(TH)[:,None]*1.0/(22*f)+np.arange(TW)[None]*.35/(22*f)).astype(int)+(np.arange(TW)[None]/(70*f)).astype(int)*3)%4
    T=np.where(fld[...,None],T*.45+pal[ids]*.55,T);T=np.where((fld&(q>.5))[...,None],T*.72,T)
    # water edge sand
    sd=np.exp(-((hb-485)/1.1)**2)[...,None];T=T*(1-.7*sd)+np.array([140,170,180])*.7*sd
    Z=np.zeros((H,W),np.float32);Cc=np.zeros((H,W,3),np.float32);cw=np.zeros((H,W),np.float32)
    cx,cy=lo(76.7512),la(31.3262)
    Kq=1.2/res;mx0,mx1,my0,my1=cx-150*Kq,cx+110*Kq,cy-95*Kq,cy+75*Kq       # the maidan
    occ=np.zeros((H,W),bool);occ[int(my0-6):int(my1+6),int(mx0-6):int(mx1+6)]=1
    roads=[]
    for k in range(-5,7): roads.append(((cx-330*Kq,cy+(k*62-30)*Kq),(cx+330*Kq,cy+(k*62-18)*Kq)))
    for k in range(-4,6): roads.append(((cx+(k*78-12)*Kq,cy-360*Kq),(cx+(k*78+18)*Kq,cy+360*Kq)))
    rd=np.zeros((H,W),np.uint8)
    for a,c in roads: cv2.line(rd,tuple(int(v) for v in a),tuple(int(v) for v in c),255,7,cv2.LINE_AA)
    dens=np.exp(-(((X-cx)/(300.*Kq))**2+((Y-cy)/(300.*Kq))**2)**1.6)*((h>486.5)&(h<508));rd=(rd*np.clip(dens*2.2,0,1)).astype(np.uint8)
    houses=[]
    def house(x,y,w,l,ht,an,roof,wall,kind="gable"):
        R=int(max(w,l)*.8)+3;x,y=int(x),int(y)
        if x-R<0 or y-R<0 or x+R>=W or y+R>=H:return
        yy,xx=np.mgrid[-R:R+1,-R:R+1];ca,sa=math.cos(an),math.sin(an);u=xx*ca+yy*sa;v=-xx*sa+yy*ca;I=(abs(u)<=l/2)&(abs(v)<=w/2)
        sl=(slice(y-R,y+R+1),slice(x-R,x+R+1));g0=float(np.median(h[sl]));z=g0+ht+(3.0*(1-abs(v)/(w/2)) if kind=="gable" else 0)
        cur=Z[sl];zz=np.where(I,z,0);new=zz>cur;cur[new]=zz[new];c=np.array(roof,np.float32)*(1.10 if True else 1);cc=np.repeat(c[None,None],2*R+1,0).repeat(2*R+1,1)*(1+.16*np.sign(v)[...,None]*(kind=="gable"));ed=(abs(u)>l/2-1.3)|(abs(v)>w/2-1.0);cc=np.where(ed[...,None],np.array(wall,np.float32),cc);Cc[sl][new]=cc[new];cw[sl][new]=1
    slate=[(66,62,58),(54,52,52),(80,74,68),(52,60,84),(60,74,104),(88,82,76)];walls=[(214,230,238),(176,208,228),(226,232,234),(150,184,214)]
    n=0;tries=0
    while n<620 and tries<60000:
        tries+=1;x,y=cx+r.normal()*230*Kq,cy+r.normal()*230*Kq;ix,iy=int(x),int(y)
        if not(20<ix<W-20 and 20<iy<H-20) or occ[iy,ix] or not 487<h[iy,ix]<507 or r.random()>dens[iy,ix]*1.3 or rd[iy,ix]>40:continue
        w,l=r.uniform(6,8.5)/res,r.uniform(8,14)/res;R=int(max(w,l)*.62)
        if occ[iy-R:iy+R,ix-R:ix+R].any():continue
        house(x,y,w,l,r.uniform(4.5,7.5),.05+(math.pi/2 if r.random()<.35 else 0)+r.normal()*.06,slate[r.integers(6)],walls[r.integers(4)]);occ[iy-R:iy+R,ix-R:ix+R]=1;houses.append((ix,iy));n+=1
    # Rang Mahal and new palace (imagined shapes)
    def palace(x,y,s):
        for dx,dy,w,l,ht in((0,-20,9,44,13),(0,20,9,44,13),(-20,0,9,44,13),(20,0,9,44,11)): house(x+dx*s/res,y+dy*s/res,w*s/res,l*s/res,ht,0 if dx==0 else math.pi/2,(196,206,214),(214,226,232),"flat")
        for dx in(-1,1):
            for dy in(-1,1): shik(x+dx*21*s/res,y+dy*21*s/res,4.6*s,19,(190,204,216),dome=1)
    def shik(x,y,rad,ht,col,dome=0):
        R=int(rad/res)+2;x,y=int(x),int(y);yy,xx=np.mgrid[-R:R+1,-R:R+1]*res;q=np.maximum(abs(xx),abs(yy))*.8+np.hypot(xx,yy)*.2 if not dome else np.hypot(xx,yy);k=np.clip(q/rad,0,1);sl=(slice(y-R,y+R+1),slice(x-R,x+R+1));g0=float(np.median(h[sl]))
        z=g0+ht*np.where(k<.16,1.0,(1-((k-.16)/.84)**(2.1 if not dome else 3.2))*.9+(.10 if dome else .04));I=q<=rad;cur=Z[sl];zz=np.where(I,z,0);new=zz>cur;cur[new]=zz[new];c=np.array(col,np.float32)*(.8+.3*(np.mod(k*9,1)>.35))[...,None];Cc[sl][new]=c[new];cw[sl][new]=1
    tx,ty=mx0-70*Kq,cy-10;st=(96,108,118)
    for dx,dy,rd_,ht in((0,0,8.2,21),(-24,-3,5.6,13.5),(26,2,5.6,13.5),(-6,-27,4.6,10.5),(8,27,4.6,10.5)): shik(tx+dx/res,ty+dy/res,rd_,ht,st)
    shik(cx+165*Kq,cy+130*Kq,7.0,18,(176,196,214));shik(cx-120*Kq,cy+170*Kq,5.4,13,st);shik(cx+40*Kq,cy-190*Kq,5.4,13,st);shik(cx-230*Kq,cy-120*Kq,5.2,12,st);palace(cx+200*Kq,cy-90*Kq,1.0);palace(cx+30*Kq,cy+185*Kq,.8)
    for _ in range(2600):   # trees
        x,y=r.uniform(8,W-9),r.uniform(8,H-9);ix,iy=int(x),int(y)
        if h[iy,ix]<487 or occ[iy,ix] or cw[iy,ix]>0 or rd[iy,ix]>40 or r.random()<dens[iy,ix]*.55:continue
        rad=r.uniform(2.2,4.6);R=int(rad/res)+1;yy,xx=np.mgrid[-R:R+1,-R:R+1]*res;q=np.hypot(xx,yy)/rad;sl=(slice(iy-R,iy+R+1),slice(ix-R,ix+R+1))
        if Z[sl].shape!=q.shape:continue
        z=h[iy,ix]+r.uniform(4,8)*np.sqrt(np.clip(1-q*q,0,1))+r.normal(0,.35,q.shape);I=(q<1)&(cw[sl]==0);Z[sl][I]=z[I];cw[sl][I]=1;Cc[sl][I]=(np.array([34,78,60])*r.uniform(.75,1.35)+r.normal(0,7,q.shape+(1,)))[I]
    hh=np.where(cw>0,np.maximum(Z,h),h)
    rr=cv2.resize(rd,(TW,TH))[...,None]/255.;T=T*(1-.8*rr)+np.array([132,160,176])*.8*rr
    M=np.zeros((TH,TW),np.float32);M[int(my0*f):int(my1*f),int(mx0*f):int(mx1*f)]=1;M=cv2.GaussianBlur(M,(0,0),4)[...,None];T=T*(1-M)+(np.array([66,142,128],np.float32)+noise(TW,TH,12,30)[...,None]*8)*M
    a=cv2.resize(cw,(TW,TH),interpolation=cv2.INTER_LINEAR)[...,None];a=np.clip((a-.3)/.4,0,1);T=T*(1-a)+cv2.resize(Cc,(TW,TH),interpolation=cv2.INTER_NEAREST)*a
    save("town",TB,hh,np.clip(T,0,255).astype(np.uint8),wm,hm)
    ll=lambda x,y:[TB[0]+x/W*(TB[2]-TB[0]),math.degrees(math.atan(math.sinh(m(TB[3])-y/H*(m(TB[3])-m(TB[1])))))]
    json.dump({"temple":ll(tx,ty),"maidan":ll((mx0+mx1)/2,(my0+my1)/2),"palace":ll(cx+200*Kq,cy-90*Kq),"gopal":ll(cx+165*Kq,cy+130*Kq),"centre":ll(cx,cy),"houses":[ll(*q) for q in houses]},open("geo/town_pts.json","w"));print("town",hh.shape,"houses",n,"ground",h[int(cy),int(cx)],"temple ground",h[int(ty),int(tx)])
if __name__=="__main__":
    if "town" in sys.argv: town()
    if "gorge" in sys.argv: build_gorge([330,CR])
