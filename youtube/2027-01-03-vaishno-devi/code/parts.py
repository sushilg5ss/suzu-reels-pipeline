from fx2 import *
import fx2
def part(n):return globals()[f'P{n}']()
def ter(m,key=None,over=None,t0=0,prog=None,lab='असली पहाड़, सैटेलाइट 3D नक्शा'):
    """scene from a map factory; the clock is the part clock T"""
    def f(t,d,T):
        M=once(key,m);u=M(T,prog(T) if prog else 1.)
        if over:over(u,T,M)
        return u
    f.lab=lab;return f
ROUTE=lambda **k:[(G.OLD,OLDC,1,4.)]
def barefoot(t0,dt=.45):
    def f(o,T,C):
        for i in range(12):
            y,z=(-.62+.30*i,.004) if i<2 else (.36*(i-2)+.20,.16*(i-2)+.004);g=sm((T-t0-i*dt)/.4);v=proj(C,(-.10+(.11 if i%2 else -.11),y,z))
            if v and g>0 and v[2]>.5:foot2(o,v[0],v[1],v[3]*.25,0,.62*g*(.9+.1*math.sin(T*2+i)),(255,196,110),max(.18,min(.6,(C[2]-z)/v[2]*1.25)),1 if i%2 else -1)
        return o
    return f
# ------------------------------------------------ 1 hook
def P1():
    go=opening(.92,.0)
    S=[(-9,mouth(0,2.4,.25),0),(5.35,pho('bh3',(.42,.42,.46),(.44,.40,.80),'d',ex=1.15),.4),(9.6,mouth(2.2,4,lambda T:.4+.9*sm((T-10)/2.5)),.3),(13.25,cave(.3,2.2),.35),(17.0,cave(3.1,6.2),.35),(20.55,pho('seen',(.62,.80,.50),(.56,.62,.92)),.4),(23.3,pho('bh9',(.52,.74,.52),(.52,.62,.94)),.4),(26.15,mouth(3.2,4,.22,red=.2),.35),(28.55,go,.2)]
    def ov(f,t):
        cap(f,t,'वैष्णो देवी का एक दरवाज़ा',.9,2.7,96,985,'R');cap(f,t,'हर साल 90 लाख+ लोग पास से गुज़रते हैं',2.9,6.6,84,988,'R',GOLD);cap(f,t,'...और पता भी नहीं चलता',7.0,9.4,92,985,'R')
        bigc(f,t,'माता की असली, पुरानी गुफा',10.5,13.2,140,900,k=.15);cap(f,t,'झुककर...',15.2,16.9,100,985,'R');cap(f,t,'ठंडे पानी में पैर रखकर',17.1,19.3,96,985,'R')
        cap(f,t,'आज का रास्ता?',20.8,22.3,96,985,'R');cap(f,t,'इंसान की बनाई सुरंग',22.8,26.0,110,980,'R',GOLD);bigc(f,t,'असली गुफा बंद क्यों?',26.35,28.5,150,930,k=.1)
        cap(f,t,'जनवरी में ऐसा क्या होता है?',29.1,32.7,104,985,'R')
    return S,ov
def P0():
    g=cave(13.6,14.6,gl=.5)
    def ov(f,t):
        a=inout(t,.1,3.6,.4,.35);shade(f,'x',.35*a);shade(f,'l',.45*a,.9);text(f,t,'वैष्णो देवी',110,560,230,.12,3.55,'R',gold=True,mode='pop',i=.4,sh=22);text(f,t,'पुरानी गुफा और पूरी यात्रा',118,690,88,.7,3.55,'X',WHITE,i=.6);rule(f,t,120,730,700,.9,3.55)
    return [(0,g,0)],ov
# ------------------------------------------------ 2 when does it open
def P2():
    S=[(-1,pho('rt9',(.42,.46,.50),(.45,.50,.92),dx=.04),0),(2.9,mouth(1,3.4,lambda T:.3+.6*sm((T-3)/3)),.4),(6.25,hf('date'),.35),(18.3,opening(.26,.0,34),.3),(22.95,hf('cond'),.35)]
    def ov(f,t):
        cap(f,t,'सीधा जवाब',.3,1.6,100,985,'R',GOLD);cap(f,t,'मकर संक्रांति पर कपाट खुलते हैं',4.0,6.3,92,985,'R');cap(f,t,'रुकिए! कपाट खुलना, दर्शन की गारंटी नहीं',19.1,22.9,80,990,'R')
    return S,ov
def P3():
    def en(t,d,T):return cave(-.0,1.1)(t,d,T)
    en.lab='सांकेतिक 3D दृश्य'
    S=[(-1,hf('kab'),0),(8.6,setf('steps',0,3.6,{'a':1},1.5,barefoot(11.6,.42),mo=.3),.4),(17.4,opening(1.1,.6),.35)]
    def ov(f,t):
        cap(f,t,'एक राजा, जो चुपचाप यहाँ आया',9.6,14.4,92,985,'R');cap(f,t,'क्यों? आख़िर में बताऊँगा',15.6,17.6,96,985,'R',GOLD)
    return S,ov
# ------------------------------------------------ 4 inside
def P4():
    def drops(f,T,C,k):
        for i in range(4):
            y=6.2+ (i*2.3+T*.0);u=(T*.7+i*.37)%1;v=proj(C,(path_(y)+.1*(i%2*2-1),y,.18))
            if v and v[2]>.8:
                r=u*.42*v[3];l=np.zeros((H,W),np.uint8);cv2.ellipse(l,(int(v[0]),int(v[1])),(int(r)+1,int(r*.26)+1),0,0,360,int(150*(1-u)),2,cv2.LINE_AA);f[:]=np.clip(f+cv2.GaussianBlur(l,(0,0),1.2)[...,None]*np.array([.75,.75,.6]),0,255).astype(np.uint8)
    def torso(f,T,C,k):
        g=sm((T-6.4)/.6)*(1-sm((T-13.8)/.6));a,b=proj(C,(path_(2.6)-.42,.95,.30)),proj(C,(path_(2.6)-.30,4.7,.30))
        if a and b and g>0 and T<11.4:poly(f,[a[:2],b[:2]],(255,205,110),5,.8*g,sm((T-6.4)/1.2))
    br=cave(5.0,5.9,over=drops,ex=2.5)
    def cold(t,d,T):
        f=br(t,d,T);f=(f*np.array([.84,.95,1.12],f32)).clip(0,255).astype(np.uint8);return mist(f,T,.16,(205,220,240),.3,40)
    cold.lab='सांकेतिक 3D दृश्य'
    S=[(-1,hf('sect1'),0),(3.0,cave(.0,.75,over=torso),.35),(9.0,cave(.75,1.35),.4),(15.4,cave(2.5,4.0,over=drops),.35),(20.3,cave(4.0,5.3,over=drops,ex=2.1),.35),(25.7,cold,.4)]
    def ov(f,t):
        cap(f,t,'14 फ़ुट लंबी चट्टान',6.9,9.2,110,980,'R',GOLD);cap(f,t,'मान्यता: ये भैरवनाथ का धड़ है',9.6,12.9,92,985,'R');bigc(f,t,'चरण गंगा',18.0,20.2,190,940,k=.05);cap(f,t,'माता के चरणों से निकली धारा',20.6,23.3,92,985,'R');cap(f,t,'जनवरी की ठंड में, सोचिए!',26.3,28.9,100,985,'R',ICE)
    return S,ov
# ------------------------------------------------ 5 roof, paw, darshan
def P5():
    def naag(f,T,C,k):
        g=sm((T-2.8)/.8)*(1-sm((T-7.4)/.6))
        if g<=0:return
        for j,t0 in enumerate((-.86,-.43,0,.43,.86)):
            q=[]
            for s in np.linspace(14.6,9.9,34):
                fan=min(1,max(.18,(15.0-s)/5.5));w,u=rad_(s);th=math.pi/2+t0*fan*1.05;v=proj(C,(path_(s)+(w-.06)*math.cos(th),s,pz_(s)+(u-.08)*math.sin(th)))
                if v is None or v[2]<.25:break
                q.append(v[:2])
            if len(q)>4:poly(f,q,(255,190,90),4,.55*g,sm((T-3.0-.18*abs(j-2))/1.6))
    def paw(f,T,C,k):
        g=sm((T-10.2)/.5);w,u=rad_(18.0);v=proj(C,(path_(18.0)+w*.96,18.0,pz_(18.0)+.42))
        if v and g>0:
            R=v[3]*.34;ring(f,v[0],v[1],R*(1.25-.25*g),(255,210,120),.85*g,4);
            for j,(a,b,ra,rb) in enumerate([(0,-.05,.105,.075)]+[(d,.10-abs(d)*.45,.036,.05) for d in(-.125,-.043,.043,.125)]):
                q=[proj(C,(path_(18.0+a+ra*math.cos(k))+w*.97,18.0+a+ra*math.cos(k),pz_(18.0)+.42+b+rb*math.sin(k))) for k in np.linspace(0,6.4,26)]
                if all(q):poly(f,[z[:2] for z in q],(255,190,90),3,.8*g,sm((T-10.5-.12*j)/.6))
            for i in range(2):u_=((T-10.2)*.55+i*.5)%1;ring(f,v[0],v[1],R*(1+.7*u_),(255,210,120),.4*g*(1-u_),2)
    three=[(-.36,(255,120,96)),(0,(255,222,150)),(.36,(236,240,255))]
    def dar(f,T,C,k):
        for i,(dx,c) in enumerate(three):
            t0=(16.9,18.0,18.8)[i];g=sm((T-t0+.2)/.8);v=proj(C,(path_(29.0)+dx,29.0,1.02+(.10 if i==1 else 0)))
            if v:halo(f,v[0],v[1],v[3]*.42,g*(.75+.06*math.sin(T*3+i)),c);halo(f,v[0],v[1],v[3]*.13,g*.9,(255,250,235))
    S=[(-1,cave(6.0,7.3,over=naag,ex=2.0),0),(7.55,cave(9.4,10.5,over=paw,ex=1.9),.4),(13.6,cave(12.6,15.72,gl=.25),.45),(16.6,cave(15.72,16,gl=.4,over=dar),.5),(25.4,hf('sect2'),.4)]
    def ov(f,t):
        cap(f,t,'गुफा की छत, जैसे शेषनाग के फन',2.9,7.3,92,985,'R');cap(f,t,'59 फ़ुट पर: शेर का पंजा',8.8,12.4,100,985,'R',GOLD);cap(f,t,'माता की सवारी',12.5,13.7,100,985,'R');cap(f,t,'और सबसे अंत में...',14.2,16.5,96,985,'R')
        for i,(s,x) in enumerate((('महाकाली',480),('महालक्ष्मी',960),('महासरस्वती',1440))):
            a=(16.95,18.05,18.85)[i]
            if a<=t<20.0:shade(f,'b',.55*inout(t,16.95,20.0),.62);text(f,t,s,x,975,92,a,20.0,'R',WHITE,'c',gold=True,mode='pop',i=.35)
        cap(f,t,'कोई मूर्ति नहीं, प्राकृतिक पिंडी रूप में पूजा',20.3,25.3,82,988,'R')
    return S,ov
# ------------------------------------------------ 6 how old
def P6():
    m=lambda:Ter('trib',[(15,'bhawan',7.5,2.4,20,40),(24.6,'bhawan',5.2,1.5,34,40)],pts=['bhawan'],look='dawn',ex=1.45,beam=900,det=.7,fd=2.2e-5)
    peak=lambda:Ter('tri2',[(36,'bhawan',7.6,1.7,26,40),(40.5,'bhawan',6.4,1.3,32,40)],pts=['bhawan'],look='gold',ex=1.7,beam=500)
    def o1(f,T,M):beam(f,M.q['bhawan'],sm((T-16.6)/1.2),t=T)
    def o2(f,T,M):
        pk=[(560,560),(690,330),(790,470),(960,210),(1130,470),(1230,330),(1360,560)];poly(f,pk,(255,206,110),7,.95,sm((T-37.4)/1.3));[halo(f,x,y,80,1.1*sm((T-37.8-.35*i)/.4)) for i,(x,y) in enumerate((pk[1],pk[3],pk[5]))]
    dk=setf('desk',0,3.4,{'day':.8,'lamp':1.},1.35,mo=.2,lab='सांकेतिक 3D दृश्य')
    def war(t,d,T):
        f=setf('mouth',.5,2.5,{'amb':.55},1.5)(t,d,T);return f
    S=[(-1,cave(8.0,9.2),0),(4.35,hf('age'),.4),(15.8,ter(m,'t6',o1),.45),(24.35,pho('rt1',(.5,.40,.70),(.52,.44,.96),'e',ex=1.05),.45),(29.6,dk,.45),(37.0,ter(peak,'t6b',o2),.45)]
    def ov(f,t):
        cap(f,t,'ये गुफा कितनी पुरानी है?',1.5,4.3,104,985,'R');cap(f,t,'पूजा कब से? पक्का कहना मुमकिन नहीं',16.5,20.7,84,988,'R')
        if 20.8<=t<24.3:shade(f,'b',.6*inout(t,20.8,24.3),.55);text(f,t,'ऋग्वेद',960,925,150,20.95,24.2,'R',al='c',gold=True,mode='pop');text(f,t,'त्रिकूट पर्वत का नाम',960,1010,62,21.7,24.2,'X',WHITE,'c',mode='rise')
        if 24.5<=t<29.5:shade(f,'b',.6*inout(t,24.5,29.5),.55);text(f,t,'महाभारत',960,925,150,24.6,29.4,'R',al='c',gold=True,mode='pop');text(f,t,'युद्ध से पहले, अर्जुन की प्रार्थना',960,1010,62,25.5,29.4,'X',WHITE,'c',mode='rise')
        cap(f,t,'ये बात बहुत कम लोग जानते हैं',30.0,32.4,88,985,'R')
        if 32.6<=t<36.9:shade(f,'x',.30*inout(t,32.6,36.9));text(f,t,'1842',960,470,300,32.75,36.8,'R',al='c',gold=True,mode='pop',sh=22);text(f,t,'एक यूरोपीय यात्री ने नाम लिखा:',960,610,66,34.2,36.8,'X',WHITE,'c',mode='rise');text(f,t,'त्रिकुटा देवी',960,760,150,36.0,36.95,'R',al='c',gold=True,mode='pop',i=.3)
        cap(f,t,'त्रिकुटा: 3 चोटियों वाली देवी',37.2,40.3,92,985,'R')
    return S,ov
# ------------------------------------------------ 7 Shridhar
def steps2(f,T,C,t0,n,x0,y0,dy,z=.03,sw=.10,dt=.42,rot=0,col=(255,206,110),hold=99,s_=.24):
    for i in range(n):
        g=sm((T-t0-i*dt)/.35)*(1-sm((T-t0-hold-i*dt)/.8))
        if g<=0:continue
        v=proj(C,(x0+sw*(1 if i%2 else -1),y0+dy*i,z))
        if v and v[2]>.5:foot2(f,v[0],v[1],v[3]*s_,rot if dy>0 else 180+rot,g,col,.42,1 if i%2 else -1)
def P7():
    m=lambda:Ter('trib',[(-1,'jkatra',9.5,3.2,18,40),(8.6,'jkatra',5.4,1.7,8,40)],look='gold',ex=1.35,pts=['katra'],beam=500,det=.8,fd=2.0e-5)
    def o1(f,T,M):beam(f,M.q['katra'],sm((T-6.4)/.5),t=T);tag(f,T,'कटरा',M.q['katra'],6.4,99,66)
    up=lambda:Ter('tri2',[(31,'katra',6.6,2.1,10,42),(37.6,'adh',5.2,1.8,14,42)],look='dawn',ex=1.4,pts=['katra','adh','bhawan'],extra=[(*G.at(G.OLD,s),130+120*math.sin(s/900)) for s in np.linspace(200,11500,60)],beam=300)
    def o2(f,T,M):
        u=sm((T-33.6)/3.4);n=int(u*59);
        if u>0:
            pts=[M.e[i][:2] for i in range(max(0,n-26),n+1) if M.e[i][2]>0]
            if len(pts)>2:poly(f,pts,(255,214,130),7,.9)
            if pts:halo(f,*pts[-1],90,1.2);halo(f,*pts[-1],26,1.4,(255,250,235))
    ps=lambda T:{'empty':1-sm((T-23.0)/1.6),'full':sm((T-23.0)/1.6)}
    def kanya(o,T,C):steps2(o,T,C,12.6,9,.0,4.0,-.58);v=proj(C,(0,1.0,.5));return o
    def food(o,T,C):
        for i in range(11):
            for sx in(-1.05,1.05):
                g=sm((T-22.8-.10*i)/.3)*(1-sm((T-24.2-.10*i)/1.0));v=proj(C,(sx,-1.2+.66*i,.08))
                if v and v[2]>.4 and g>0:halo(o,v[0],v[1],v[3]*.34,.65*g)
        return o
    def dark(o,T,C):
        g=sm((T-26.6)/.6);w=o.astype(f32)*np.array([1.,1-.42*g,1-.5*g],f32)*(1-.28*g);v=proj(C,(0,6.4,.9));o=np.clip(w,0,255).astype(np.uint8);
        if v:halo(o,v[0],v[1],v[3]*3.4,.26*g*(1+.2*math.sin(T*9)),(255,46,22))
        steps2(o,T,C,31.2,10,.0,1.2,.55,dt=.2,hold=1.2);return o
    S=[(-1,ter(m,'t7',o1),0),(8.6,setf('pangat',0,1.6,{'empty':.8},1.6,mo=.2),.45),(11.9,setf('pangat',1.0,1.9,{'empty':1.},1.7,kanya,mo=.35),.35),(18.1,setf('pangat',2.4,3.0,{'empty':.65},1.5),.35),(22.2,setf('pangat',1.2,2.8,ps,1.7,food,mo=.4),.4),(26.5,setf('pangat',2.8,3.6,{'full':1.},1.6,dark),.3),(33.4,ter(up,'t7b',o2),.4)]
    def ov(f,t):
        cap(f,t,'गुफा को ढूँढा किसने?',.5,2.6,110,985,'R');cap(f,t,'मान्यता: करीब 700 साल पहले',3.0,6.3,92,985,'R');cap(f,t,'पंडित श्रीधर',10.3,11.9,130,975,'R',GOLD);cap(f,t,'पूरे गाँव को भंडारे पर बुलाओ!',15.6,18.1,96,985,'R');cap(f,t,'घर में अनाज का दाना नहीं',18.5,20.2,92,985,'R');cap(f,t,'...और न्योता पूरे गाँव को',20.3,21.9,92,985,'R');cap(f,t,'सबको भरपेट खाना मिला',23.8,26.2,100,985,'R',GOLD);cap(f,t,'भैरवनाथ: मुझे मांस और शराब चाहिए',27.4,31.0,84,988,'R',RED);cap(f,t,'कन्या ओझल हो गई, पहाड़ की ओर',34.3,37.1,92,985,'R')
    return S,ov
# ------------------------------------------------ 8 the stops
def P8():
    m=lambda:Ter('tri2',[(-1,'ban',7.6,3.0,2,42),(3.2,'ban',7.0,2.7,4,42),(9.0,'ban',4.2,1.3,8,42),(11.5,'ban',2.6,.7,14,42),(16.5,'charan',2.6,.8,10,42),(21,'charan',2.0,.62,4,42),(26.2,'charan',2.2,.8,0,42),(29.6,'adh',2.3,.75,-6,42)],routes=ROUTE(),pts=['katra','ban','charan','adh','bhawan'],beam=170,look='gold',ex=1.35)
    def o(f,T,M):
        q=M.q;[beam(f,q[k],.35*(1-sm((T-8)/1)),t=T+i) for i,k in enumerate(('ban','charan','adh','bhawan'))]
        smap(f,q,1,T,{'katra':('कटरा',8.6)} if T<12 else {});smap(f,q,1,T,{'ban':('बाणगंगा',10.0)} if T<16.8 else {});smap(f,q,1,T,{'charan':('चरण पादुका',17.4)} if T<26 else {});smap(f,q,1,T,{'adh':('अर्धकुंवारी',26.8)})
    pr=lambda T:min(1,.0+.55*sm((T-.6)/7)) if T<8.6 else .55
    def spring(t,d,T):
        on=T>=13.75;u=t/d;k=lerp(.4,3.6,u);r,z,C=BL('spring').at(k,{'a' if on else 'n':1});hit_=proj(C,(-.12,-.38,1.92));h2=proj(C,(-1.05,-2.5,2.85));base=proj(C,(-.05,-1.3,-.15));o=tone(bloom(r,1.2,.3),1.75)
        if 13.35<T<13.8:
            a=(T-13.35)/.4;p=[(lerp(-200,hit_[0],x),lerp(120,hit_[1],x)) for x in(max(0,a-.35),min(1,a))];poly(o,p,(255,206,110),7,1.)
        if T>13.72:
            e=T-13.72;halo(o,hit_[0],hit_[1],240,1.4*math.exp(-e*4));w=sm(e/.7);rg=once('wj',lambda:np.random.default_rng(3).uniform(0,1,(900,4)));l=np.zeros((H//2,W//2),np.uint8);S_=hit_[3]
            for a,b,c,q in rg:
                life=(e*1.15+a)%1.0
                if e*1.15+a<1:continue
                x=hit_[0]+S_*((b-.5)*.20+(b-.5)*.95*life+.12*life);y=hit_[1]+S_*((c-.5)*.10-.42*life+2.75*life*life);
                if y>base[1]+S_*.25*(q-.3):continue
                x0,y0=x-S_*((b-.5)*.95+.12)*.05,y-S_*(-.42+5.5*life)*.045;cv2.line(l,(int(x*4),int(y*4)),(int(x0*4),int(y0*4)),int((40+130*q)*w),1 if q<.6 else 2,cv2.LINE_AA,3)
            L2=cv2.resize(l,(W,H)).astype(f32);L2=cv2.GaussianBlur(L2,(0,0),1.3)*.55+cv2.GaussianBlur(L2,(0,0),7)*.45+cv2.GaussianBlur(L2,(0,0),26)*.4;o=np.clip(o+L2[...,None]*np.array([.86,.96,1.],f32),0,255).astype(np.uint8);bx,by=base[0]+S_*.1,base[1]+S_*.12;ms=mist(o,T,.5*w,(226,236,244),.0,60);X,Y=once('grid',lambda:np.meshgrid(np.arange(W,dtype=f32),np.arange(H,dtype=f32)));mk=np.exp(-(((X-bx)/(S_*1.0))**2+((Y-by)/(S_*.34))**2))[...,None];o=(o*(1-mk)+ms*mk).astype(np.uint8)
        return o
    spring.lab='सांकेतिक 3D दृश्य'
    def gar(f,T,C):
        g=sm((T-35.4)/.5)
        if g>0 and T<37.8:
            a,b=proj(C,(-.26,max(C[1]+1.0,2.6),.03)),proj(C,(-.20,5.2,.03))
        g=sm((T-37.9)/.5)
        if g>0:
            y=C[1]+1.5;a,b=proj(C,(.30*math.sin(y*.9)+.1*math.sin(y*2.3+1)-.33,y,.42)),proj(C,(.30*math.sin(y*.9)+.1*math.sin(y*2.3+1)+.33,y,.42))
            if a and b:m_=((a[0]+b[0])/2,(a[1]+b[1])/2);poly(f,[m_,(lerp(m_[0],a[0],g),a[1])],(255,206,110),6,1);poly(f,[m_,(lerp(m_[0],b[0],g),b[1])],(255,206,110),6,1);[poly(f,[(x,yy-26),(x,yy+26)],(255,206,110),6,g) for x,yy in(a[:2],b[:2])]
        return f
    S=[(-1,ter(m,'t8',o,prog=pr),0),(12.2,spring,.35),(17.05,ter(m,'t8',o,prog=pr),.35),(29.45,setf('garbh',0,11.2,{'a':1},2.8,gar,mo=.3),.4)]
    def ov(f,t):
        cap(f,t,'यात्रा का हर पड़ाव = कहानी की एक निशानी',5.3,8.7,78,990,'R');cap(f,t,'बाणगंगा  •  1 कि.मी.',10.3,12.4,100,985,'R',GOLD);cap(f,t,'बाण चला, और चट्टान से पानी फूटा',13.9,16.9,88,985,'R');cap(f,t,'चरण पादुका  •  2.5 कि.मी.',17.9,20.0,96,985,'R',GOLD);cap(f,t,'माता ने पीछे मुड़कर देखा',20.4,23.0,92,985,'R')
        if 20.6<=t<26.1:
            for i in range(2):foot2(f,860+i*190,690-i*70,250,-14,sm((t-22.9-i*.35)/.6)*(1-sm((t-25.7)/.4)),(255,206,110),.62,1 if i else -1)
        cap(f,t,'पत्थर पर चरणों के निशान',23.3,26.0,92,985,'R');cap(f,t,'अर्धकुंवारी  •  6 कि.मी.',26.8,29.4,96,985,'R',GOLD);cap(f,t,'इस गुफा में माता 9 महीने रहीं',30.3,33.0,92,985,'R');bigc(f,t,'गर्भजून',33.3,35.2,190,930,k=.05);cap(f,t,'सिर्फ़ 15 फ़ुट लंबी',35.4,37.4,104,985,'R');cap(f,t,'चौड़ाई: 2 फ़ुट से भी कम',37.6,40.3,104,985,'R',GOLD)
    return S,ov
# ------------------------------------------------ 9 the strike
def strike(t,d,T):
    f=mouth(1.5,3.6,lambda T:.15+.5*sm((T-15.5)/2),red=.85,snow=0,ex=1.35)(t,d,T);e=T-18.25;x,y=960,250;g=sm((T-16.2)/1.1)
    if T<18.25:trident(f,x,y-110*(1-g),200,g*(.85+.15*math.sin(T*14)),u=g)
    else:
        fl=math.exp(-e*3.2);f=np.clip(f.astype(f32)*(1-.35*sm(e/.4))+255*fl*np.array([1,.9,.72],f32),0,255).astype(np.uint8);trident(f,x,y+430*min(1,e*5),200,max(0,1-e*.75))
        for j in range(3):poly(f,zig((x+(j-1)*260,-20),(x+(j-1)*60,690),int(T*18)+j),(190,215,255),4,max(0,.9-e*1.3))
    return f
strike.lab='सांकेतिक 3D दृश्य'
def P9():
    bw,bh=P['bhawan'],P['bhairon']
    arc=[(lerp(bw[0],bh[0],u),lerp(bw[1],bh[1],u),40+640*4*u*(1-u)*.5) for u in np.linspace(0,1,40)]
    m=lambda:Ter('tri2',[(20.8,'bhairon',2.7,.95,62,42),(25.4,'bhairon',2.2,.75,72,42)],pts=['bhawan','bhairon'],extra=arc,look='dawn',ex=1.4,beam=200)
    dusk=lambda:Ter('tri2',[(10.6,'adh',4.8,1.3,20,42),(14.4,'bhawan',3.6,1.0,24,42)],routes=ROUTE(),pts=['adh','bhawan'],look='dawn',ex=1.4,beam=200)
    def od(f,T,M):
        f[:]=np.clip(f*np.array([1.02,.62,.55],f32),0,255).astype(np.uint8);c=M.q['adh'][0];halo(f,c[0],c[1],110,.9*(1+.2*math.sin(T*9)),(255,50,24))
    def oa(f,T,M):
        f[:]=np.clip(f*np.array([.98,.80,.78],f32),0,255).astype(np.uint8);smap(f,M.q,1,T,{'bhawan':('भवन',20.9)});u=sm((T-22.0)/1.7);n=int(u*39);p=[e[:2] for e in M.e[max(0,n-22):n+1]]
        if u>0 and len(p)>2:poly(f,p,(255,120,60),7,.95);halo(f,*p[-1],100,1.2*(1-.4*sm((T-23.8)/.5)),(255,110,50))
        smap(f,M.q,1,T,{'bhairon':('सामने की पहाड़ी',23.6)})
        e=T-23.7
        if e>0:halo(f,*M.q['bhairon'][0][:2],330,1.3*math.exp(-e*3),(255,190,120))
    S=[(-1,hf('slip'),0),(11.0,ter(dusk,'t9',od),.4),(13.6,strike,.4),(19.5,cave(.35,.9,ex=1.5),.3),(21.3,ter(m,'t9b',oa),.35)]
    def ov(f,t):
        cap(f,t,'पर भैरव, यहाँ भी पहुँच गया',11.3,13.5,96,985,'R',RED);cap(f,t,'महाकाली का रूप',15.9,17.9,120,980,'R',GOLD);cap(f,t,'धड़ यहीं, गुफा के मुँह पर',19.65,21.3,92,985,'R');cap(f,t,'...और सिर उड़कर सामने की पहाड़ी पर',21.7,24.9,84,988,'R')
    return S,ov
def P10():
    m=lambda:Ter('tri2',[(-1,'bhairon',2.0,.62,84,42),(5.5,'bhairon',2.6,.9,70,42),(12.6,'bhairon',2.7,.9,84,42),(22.6,'bhairon',2.0,.72,112,42)],routes=[(np.array([P['bhawan'],*[tuple(q) for q in G.TK[::-1]],*[tuple(q) for q in G.HT[::-1][:22]],P['bhairon']]) if 0 else G.RP,(.3,.7,1.3),1,.01)],pts=['bhawan','bhairon'],extra=[(lerp(P['bhawan'][0],P['bhairon'][0],u),lerp(P['bhawan'][1],P['bhairon'][1],u),30) for u in np.linspace(0,1,30)],look='gold',ex=1.4,beam=220)
    def o(f,T,M):
        beam(f,M.q['bhairon'],.35+.65*sm((T-4.2)/1.5),t=T)
        if T>8:smap(f,M.q,1,T,{'bhawan':('भवन',8.0),'bhairon':('भैरव मंदिर',10.2)})
        if T>16:u=sm((T-17.9)/1.6);poly(f,[e[:2] for e in M.e],(255,206,110),6,.9,u)
    S=[(-1,ter(m,'t10',o),0),(12.4,pho('bhr',(.46,.45,.60),(.46,.44,.96)),.4),(17.4,ter(m,'t10',o),.4)]
    def ov(f,t):
        cap(f,t,'भैरव ने माफ़ी माँगी',1.6,3.9,100,985,'R');cap(f,t,'माता ने माफ़ किया, और वरदान भी दिया',4.6,7.0,82,988,'R',GOLD);cap(f,t,'भैरव के दर्शन बिना, यात्रा अधूरी',7.6,12.2,88,985,'R');cap(f,t,'भैरव मंदिर: भवन से 1.5 कि.मी. ऊपर',13.4,17.3,86,985,'R',GOLD);cap(f,t,'जो पीछा कर रहा था, उसे भी यात्रा का हिस्सा बना लिया!',18.0,21.9,68,992,'X')
    return S,ov
# ------------------------------------------------ 11 the way today
def P11():
    m=lambda:Ter('tri2',[(-1,'adh',8.2,3.6,4,42),(5,'adh',7.4,3.0,10,42),(10.4,'adh',6.6,2.6,16,42),(23.6,'adh',4.4,1.7,14,42),(27.0,'sanji',3.6,1.3,20,42),(29.2,'sanji',3.0,1.0,26,42)],routes=[(G.OLD,OLDC,1,4.2)],pts=['katra','adh','sanji','bhawan'],look='day',ex=1.35,beam=260)
    def o(f,T,M):
        if T<12:smap(f,M.q,1,T,{'katra':('कटरा  2,500 फ़ुट',1.3),'bhawan':('भवन  5,200 फ़ुट',4.3)})
        else:smap(f,M.q,1,T,{'adh':('अर्धकुंवारी',23.9),'bhawan':('भवन',24.6),'sanji':('सांझीछत',27.4)})
    pr=lambda T:sm((T-4.2)/4.4) if T<12 else 1.
    S=[(-1,ter(m,'t11',o,prog=pr),0),(9.95,hf('two'),.4),(23.75,ter(m,'t11',o,prog=pr),.4),(28.55,hf('elev'),.4)]
    def ov(f,t):
        cap(f,t,'दूरी: करीब 13 कि.मी.',7.6,9.9,110,980,'R',GOLD);cap(f,t,'यहाँ एक मज़ेदार बात है',25.9,28.4,92,985,'R')
    return S,ov
def P12():
    m=lambda:Ter('tri2',[(-1,'himk',5.6,1.9,40,42),(6,'himk',4.4,1.5,30,42),(12.2,'himk',4.0,1.4,22,42)],routes=[(G.HK,NEWC,1,5.),(G.HT,(.16,.40,.8),0,2.6)],pts=['adh','himk','bhawan'],look='day',ex=1.35,beam=220)
    def o(f,T,M):smap(f,M.q,1,T,{'adh':('अर्धकुंवारी',.4),'himk':('हिमकोटि',.1),'bhawan':('भवन',1.6)})
    a,b=P['katra'],P['sanji'];fly=[(lerp(a[0],b[0],u),lerp(a[1],b[1],u),260+240*math.sin(math.pi*u)*1.0-170*u) for u in np.linspace(0,1,50)]
    h=lambda:Ter('tri2',[(13.8,'katra',4.6,1.7,30,44),(16.4,'adh',5.0,2.0,24,44),(19.6,'sanji',4.4,1.7,16,44)],pts=['katra','sanji'],extra=fly,look='gold',ex=1.35,beam=240)
    def oh(f,T,M):
        smap(f,M.q,1,T,{**({'katra':('कटरा',14.4)} if T<16.3 else {}),'sanji':('सांझीछत',17.0)});u=sm((T-14.6)/4.6);p=[e[:2] for e in M.e];poly(f,p,(150,215,255),3,.6,max(.01,u));i=u*49;j=min(48,int(i));x,y=lerp(M.e[j][0],M.e[j+1][0],i-j),lerp(M.e[j][1],M.e[j+1][1],i-j);helicopter(f,x,y,560,0,T,min(1,sm((T-14.2)/.4)),-6)
    land=pho('heli',(.46,.46,.52),(.47,.48,.80),ex=1.05)
    def lnd(t,d,T):
        f=np.ascontiguousarray(land(t,d,T));return f
    lnd.cr=CR('heli')
    l2=lambda:Ter('tri2',[(27.6,'sanji',2.6,.9,24,42),(32.6,'bhawan',2.6,.95,14,42)],routes=[(np.vstack([G.HT[int(np.argmax([G.alt(*q) for q in G.HT])):],G.TK]),(.2,.6,1.4),1,5.)],pts=['sanji','bhawan'],look='gold',ex=1.35,beam=180)
    def ol(f,T,M):smap(f,M.q,1,T,{'sanji':('हेलिपैड, सांझीछत',27.6),'bhawan':('भवन',30.0)})
    S=[(-1,ter(m,'t12',o,prog=lambda T:sm((T-.2)/3.2)),0),(8.4,pho('palki',(.55,.46,.92),(.55,.46,.98)),.4),(14.2,ter(h,'t12h',oh),.4),(18.95,hf('heli'),.4),(26.15,lnd,.4),(28.6,ter(l2,'t12l',ol,prog=lambda T:sm((T-29.0)/2.4)),.4)]
    def ov(f,t):
        cap(f,t,'500 मीटर छोटा, घोड़े नहीं, बैटरी कार भी',3.2,8.3,80,990,'R');cap(f,t,'बुज़ुर्ग या बच्चे साथ? यही चुनिए',9.0,11.5,90,985,'R',GOLD);cap(f,t,'चलना मुश्किल? 3 सहारे हैं',11.8,14.2,92,985,'R');cap(f,t,'1. हेलिकॉप्टर',14.7,18.8,120,980,'R',GOLD);cap(f,t,'ध्यान रहे, ये भवन तक नहीं जाता!',26.3,28.7,90,985,'R',RED);cap(f,t,'उतरकर करीब 2.5 कि.मी. बाकी',29.2,32.3,96,985,'R')
    return S,ov
def P13():
    cl=pho('cloud',(.55,.40,.74),(.50,.46,.96),'m',mis=.42,ex=.92)
    def bad(t,d,T):f=np.ascontiguousarray(cl(t,d,T));u=t/max(d,.1);helicopter(f,lerp(1180,760,u),lerp(430,500,u),620,1,T,1,3*math.sin(T*2.2));return mist(f,T+9,.45,(214,218,224),.0,60)
    bad.cr=CR('cloud')
    rp=lambda:Ter('tri2',[(26,'bhairon',2.1,.78,108,40),(32,'bhairon',1.7,.62,118,40)],pts=['bhawan','bhairon'],extra=[(lerp(G.RP[0][0],G.RP[-1][0],u),lerp(G.RP[0][1],G.RP[-1][1],u),lerp(25,25,u)+30*math.sin(math.pi*u)*-0.3+25) for u in np.linspace(0,1,40)],look='day',ex=1.35,beam=130)
    def orp(f,T,M):
        smap(f,M.q,1,T,{'bhawan':('भवन',28.2),'bhairon':('भैरव मंदिर',28.6)});p=[e[:2] for e in M.e];poly(f,p,(235,240,250),3,.8);u=.5-.5*math.cos((T-28.2)*1.25);i=u*39;j=min(38,int(i));x,y=lerp(p[j][0],p[j+1][0],i-j),lerp(p[j][1],p[j+1][1],i-j);cv2.line(f,(int(x),int(y)),(int(x),int(y)+22),(230,230,235),3,cv2.LINE_AA);panel(f,int(x)-26,int(y)+20,int(x)+26,int(y)+62,1.,9,(214,44,52));cv2.rectangle(f,(int(x)-18,int(y)+28),(int(x)+18,int(y)+44),(190,225,245),-1)
    S=[(-1,hf('site'),0),(9.25,bad,.4),(13.05,hf('batt'),.4),(26.4,pho('bh2',(.46,.44,.70),(.47,.46,.96)),.4),(28.35,ter(rp,'t13',orp),.4)]
    def ov(f,t):
        cap(f,t,'मौसम बिगड़ा, तो सबसे पहले उड़ान रुकती है',9.7,13.0,76,990,'R');cap(f,t,'3. रोपवे: भवन से भैरव मंदिर',26.7,28.5,92,985,'R',GOLD);cap(f,t,'आना और जाना, करीब ₹100',28.8,31.8,104,985,'R',GOLD)
    return S,ov
# ------------------------------------------------ 14 how to come
def P14():
    RT_=[([(77.21,28.61),(76.9,29.4),(76.8,30.35),(75.86,30.9),(75.6,31.35),(75.65,32.27),(74.86,32.72),(75.1,32.93),(74.935,32.983)],(.3,.75,1.4),1,3.4)];P.update(delhi=(77.21,28.61))
    m=lambda:Ind([(4.0,76.2,30.4,1000,760,-4,42),(8.6,75.4,31.8,560,420,-6,42),(11.0,74.95,32.80,230,170,-6,42),(14.6,74.93,32.80,190,140,-4,42)],routes=RT_,pts=['delhi','jkatra','jammu'],beam=34)
    def a(t,d,T):
        f=once('i14',m)(T,sm((T-4.7)/2.4));q=once('i14',m).q;beam(f,q['delhi'],1,t=T);tag(f,T,'दिल्ली',q['delhi'],4.4,6.4,72);beam(f,q['jkatra'],sm((T-5.9)/.4),t=T);tag(f,T,'कटरा',q['jkatra'],6.0,99,72,col=GOLD);g=sm((T-9.6)/.4);beam(f,q['jammu'],g,(150,215,255),t=T);tag(f,T,'जम्मू एयरपोर्ट',q['jammu'],9.8,99,60,dx=-190);return f
    S=[(-1,pho('stn',(.60,.40,.72),(.55,.46,.98)),0),(4.3,a,.4),(14.2,hf('rule'),.35),(30.35,pho('bh7',(.48,.52,.66),(.50,.50,.92),'d'),.35)]
    def ov(f,t):
        cap(f,t,'कटरा का अपना रेलवे स्टेशन',2.0,4.2,96,985,'R');cap(f,t,'वंदे भारत: दिल्ली से करीब 8 घंटे',5.2,8.6,88,985,'R',GOLD);cap(f,t,'जम्मू से कटरा: सड़क से करीब 50 कि.मी.',10.6,14.1,80,990,'R');cap(f,t,'दर्शन की भी कोई फ़ीस नहीं',30.5,33.0,100,985,'R',GOLD)
    return S,ov
def P15():
    m=lambda:Ter('tri2',[(-1,'bhawan',4.2,1.5,18,42),(8.4,'bhawan',2.9,1.0,32,42)],routes=ROUTE(),pts=['bhawan'],look='winter',ex=1.4,beam=220,snl=1250,sna=1.)
    def o(f,T,M):beam(f,M.q['bhawan'],1,(170,220,255),t=T);tag(f,T,'भवन',M.q['bhawan'],.4,99,70);SN(420,7,wind=90,fall=130).draw(f,T,.85)
    dr=mouth(1.0,3.6,.15,snow=0)
    def storm(t,d,T):f=np.ascontiguousarray(dr(t,d,T));SN(700,9,wind=260,fall=230).draw(f,T,.95);return mist(f,T,.22,(214,224,238),.0,120)
    storm.lab='सांकेतिक 3D दृश्य'
    S=[(-1,ter(m,'t15',o),0),(8.3,storm,.4),(13.7,pho('rt5',(.52,.50,.66),(.50,.50,.96),'mS',mis=.50,ex=1.15),.4),(18.85,hf('pack'),.4)]
    def ov(f,t):
        if 3.1<=t<6.2:shade(f,'x',.45*inout(t,3.1,6.2));text(f,t,'−2°C',960,900,250,4.1,6.15,'X',ICE,'c',mode='pop',sh=22);text(f,t,'सर्दी में भवन पर',960,1015,60,3.3,6.15,'X',WHITE,'c',mode='rise')
        if 7.7<=t<13.6:shade(f,'b',.5*inout(t,7.7,13.6),.5);text(f,t,'23 जनवरी 2026',960,925,150,9.3,13.5,'R',al='c',gold=True,mode='pop');text(f,t,'पहली बर्फ़',960,1010,62,8.3,11.6,'X',WHITE,'c',mode='rise');text(f,t,'और उसी दिन यात्रा रोक दी गई',960,1010,62,11.7,13.5,'X',RED,'c',mode='rise')
        cap(f,t,'दिसंबर 2026: 3 दिन यात्रा बंद रही',14.9,18.7,92,985,'R',RED)
    return S,ov
# ------------------------------------------------ 16 quick answers
def P16():
    S=[(-1,pho('rt3',(.42,.42,.70),(.48,.46,.98)),0),(3.7,pho('bh8',(.72,.62,.52),(.66,.60,.92),'d',ex=1.35),.4),(9.7,pho('mtn',(.55,.48,.72),(.52,.46,.98),'d'),.4),(12.4,pho('rv2',(.55,.50,.62),(.52,.52,.96)),.4),(18.7,pho('entry',(.5,.42,.60),(.5,.45,.96)),.4),(24.2,pho('bh5',(.45,.62,.62),(.5,.55,.96)),.4),(26.85,pho('rt2',(.40,.40,.60),(.42,.38,.72)),.4)]
    Q=[(3.6,12.2,'दिन में चढ़ें, या रात में?',[(5.9,'रास्ता रात में भी चलता है, रोशनी रहती है'),(9.9,'सर्दी में सुबह निकलना बेहतर')]),(12.4,18.6,'समय कितना लगेगा?',[(14.4,'ऊपर तक: 5 से 8 घंटे'),(17.0,'दर्शन की लाइन का समय अलग')]),(18.7,24.1,'खाना?',[(20.4,'मुफ़्त लंगर: ताराकोट, सांझीछत, भैरव मंदिर')]),(24.2,26.7,'सामान?',[(25.1,'भवन पर मुफ़्त क्लॉक रूम')]),(26.85,99,'सीढ़ियाँ चढ़ना ज़रूरी है?',[(28.9,'नहीं! ढलान वाला रास्ता साथ चलता है')])]
    def ov(f,t):
        cap(f,t,'सबसे ज़्यादा पूछे गए सवाल',.5,3.5,110,980,'R',GOLD)
        for i,(a,b,q,L_) in enumerate(Q):
            if a<=t<b:
                g=inout(t,a+.05,b,.35,.3);h=250+96*len(L_);x0=100;y1=1000;panel(f,x0,y1-h,1820,y1,.80*g,30,(46,8,16));text(f,t,'?',190,y1-h+165,190,a+.1,b,'R',gold=True,mode='pop',al='c');text(f,t,q,290,y1-h+140,96,a+.15,b,'X',GOLD)
                for j,(c,s) in enumerate(L_):text(f,t,s,290,y1-h+250+96*j,66,c,b,'X',WHITE,mode='rise')
    return S,ov
# ------------------------------------------------ 17 little known
def P17():
    m=lambda:Ter('jam',[(3.6,74.90,32.80,24,12,14,42),(8.4,'nagrota',15,7,12,42),(13,'deva',15,7.5,10,42),(15.6,'deva',13,6.5,8,42)],routes=[(np.array([(74.862,32.735),(74.885,32.765),P['nagrota'],(74.935,32.845),(74.925,32.90),P['deva'],(74.915,32.975),P['jkatra'],P['jbhawan']]),OLDC,1,5.)],pts=['nagrota','deva','jbhawan'],look='gold',ex=1.7,beam=1500,det=.5)
    def o(f,T,M):smap(f,M.q,1,T,{'nagrota':('1. कौल कंडोली, नगरोटा',8.5),'deva':('2. देवा माई',12.0),'jbhawan':('भवन',4.9)},58)
    S=[(-1,pho('rt9',(.45,.45,.92),(.44,.42,.60)),0),(4.0,ter(m,'t17',o,prog=lambda T:.12+.88*sm((T-5.0)/8.5)),.45),(10.3,pho('kk',(.52,.56,.74),(.50,.60,.98)),.4),(11.75,ter(m,'t17',o,prog=lambda T:.12+.88*sm((T-5.0)/8.5)),.4),(15.2,mouth(2.0,4,.3),.45),(20.15,hf('count'),.4)]
    def ov(f,t):
        cap(f,t,'जो ज़्यादातर गाइड नहीं बताते',.9,3.9,96,985,'R');cap(f,t,'पुरानी परंपरा: पहला दर्शन भवन का नहीं',4.6,8.2,84,988,'R');cap(f,t,'कौल कंडोली मंदिर, नगरोटा',10.4,11.75,80,990,'R',GOLD);cap(f,t,'असली गुफा बंद क्यों रखनी पड़ी?',16.0,20.1,96,985,'R',GOLD)
        if t>35.0:shade(f,'x',.78*sm((t-35)/.4));text(f,t,'गुफा इतने लोगों के लिए',960,500,120,35.1,99,'R',al='c',gold=True,mode='rise');text(f,t,'बनी ही नहीं थी',960,660,120,36.0,99,'R',al='c',gold=True,mode='rise')
    return S,ov
# ------------------------------------------------ 18 the king
def P18():
    m=lambda:Ter('jam',[(11.0,'jammu',14,6.5,16,42),(13.6,'nagrota',15,7.0,14,42),(16.2,'deva',14,6.5,12,42),(19.4,'jbhawan',10,4.2,12,42)],routes=[(np.array([(74.862,32.735),(74.885,32.765),P['nagrota'],(74.935,32.845),(74.925,32.90),P['deva'],(74.915,32.975),P['jkatra'],P['jbhawan']]),(.18,.5,1.2),1,4.)],pts=['jammu','jbhawan'],look='dawn',ex=1.8,beam=1100,det=.5)
    def o(f,T,M):f[:]=np.clip(f*np.array([.80,.86,1.0],f32),0,255).astype(np.uint8);smap(f,M.q,1,T,{**({'jammu':('जम्मू',11.4)} if T<12.7 else {}),'jbhawan':('त्रिकुटा',16.6)})
    dots=[(*G.at(G.OLD,s),8) for s in np.linspace(300,11800,46)]
    r=lambda:Ter('tri2',[(20.2,'adh',6.4,2.4,6,42),(26.6,'adh',4.8,1.7,18,42)],routes=[(G.OLD,OLDC,1,4.)],extra=dots,pts=['bhawan'],look='night',ex=1.4,beam=260)
    def ol(f,T,M):
        f[:]=np.clip(f.astype(f32)*1.6+6,0,255).astype(np.uint8);beam(f,M.q['bhawan'],.9,t=T)
        for i,e in enumerate(M.e):
            g=sm((T-22.8-.05*i)/.4)
            if g>0 and i%3==0:halo(f,e[0],e[1],34,1.1*g*(1+.12*math.sin(T*8+i)))
            g=sm((T-24.9-.03*i)/.4)
            if g>0 and i%3==1:halo(f,e[0],e[1],26,1.2*g,(110,200,255))
    S=[(-1,pho('bahu',(.5,.34,.60),(.52,.40,.92),'d'),0),(2.9,pho('jmap',(.36,.60,.62),(.42,.52,.98),'d'),.45),(11.3,ter(m,'t18',o,prog=lambda T:sm((T-12.0)/6.4)),.45),(18.5,cave(14.6,15.6,gl=.4),.45),(20.4,ter(r,'t18b',ol,prog=lambda T:sm((T-20.6)/2.2)),.45),(26.3,setf('steps',.0,4,{'a':1},1.55,barefoot(28.4,.36),mo=.35),.45),(32.2,pho('rt4',(.55,.50,.74),(.50,.48,.98),'d'),.45),(35.0,setf('steps',2.8,4,{'a':1},1.55,barefoot(20,.36),mo=.35),.45)]
    def ov(f,t):
        cap(f,t,'जम्मू का बाहु क़िला, आज',.5,2.7,72,990,'X');cap(f,t,'राजा रणजीत देव, 18वीं सदी',3.7,6.2,100,985,'R',GOLD);cap(f,t,'लाहौर से मीर मन्नू का बुलावा',7.4,11.0,92,985,'R',RED);cap(f,t,'शिकार का बहाना... और चुपचाप त्रिकुटा',12.7,17.6,84,988,'R');cap(f,t,'संकट टल गया',18.7,20.2,110,980,'R',GOLD);cap(f,t,'रास्ता साफ़',21.0,22.6,100,985,'R');cap(f,t,'झोपड़ियाँ',22.9,24.8,100,985,'R');cap(f,t,'और पानी का इंतज़ाम',24.95,26.4,100,985,'R');cap(f,t,'राजा होकर भी, हर साल नंगे पाँव',27.2,32.0,92,985,'R',GOLD);cap(f,t,'कोई नंगे पाँव दिखे, तो उस राजा को याद कीजिएगा',34.0,38.4,70,992,'X')
        if t<2.7:pass
    return S,ov
# ------------------------------------------------ 19 end
def P19():
    m=lambda:Ter('tri2',[(3.8,'adh',5.4,2.1,20,42),(8.2,'adh',4.6,1.8,28,42)],routes=[(G.HT,OLDC,1,5.),(G.HK,NEWC,1,5.),(G.A0,(.5,.6,.7),1,3.5),(G.TK,(.5,.6,.7),1,3.5)],pts=['adh','sanji','himk','bhawan'],look='day',ex=1.35,beam=220)
    def o(f,T,M):smap(f,M.q,1,T,{'sanji':('पुराना रास्ता',4.7),'himk':('नया रास्ता',6.6)});beam(f,M.q['bhawan'],1,t=T)
    n=pho('bh3',(.42,.42,.52),(.44,.40,.94),'d',ex=1.15)
    def fin(t,d,T):return n(t,d,T)
    fin.cr=None
    S=[(-1,opening(.8,.2),0),(4.0,ter(m,'t19',o),.4),(7.6,cave(11.6,14.4,gl=.3),.4),(12.9,pho('bh7',(.48,.52,.70),(.50,.50,.94),'d'),.45),(17.4,fin,.5)]
    def ov(f,t):
        cap(f,t,'उस बंद दरवाज़े के पीछे क्या है',.9,3.6,88,985,'R');cap(f,t,'आप कौन सा रास्ता चुनेंगे?',4.6,7.5,96,985,'R',GOLD);cap(f,t,'क्या आपने पुरानी गुफा से दर्शन किए हैं?',7.9,10.8,80,990,'R');cap(f,t,'कमेंट में ज़रूर लिखिए',11.0,12.9,104,985,'R',GOLD);cap(f,t,'उसे भेजिए, जिसके साथ दरबार जाना है',13.4,17.2,84,988,'R')
        if 17.6<=t<22.4:shade(f,'b',.55*inout(t,17.6,22.4),.5);text(f,t,'सब्सक्राइब कीजिए',960,930,130,20.0,22.35,'R',al='c',gold=True,mode='pop');text(f,t,'Suzu Travels',960,1015,60,18.5,22.35,'X',WHITE,'c',mode='rise')
        if t>=22.45:
            if t<26.2:shade(f,'b',.5,.5);text(f,t,'जय माता दी',960,960,210,22.55,26.1,'R',al='c',gold=True,mode='rise',i=.8,sh=22)
            else:shade(f,'x',.34*sm((t-26.2)/.8));text(f,t,'अगला वीडियो देखिए',960,170,72,26.4,99,'X',WHITE,'c',mode='rise');text(f,t,'+91 70874 88961   •   suzutravels.com',960,985,46,26.8,99,'M',DIM,'c');text(f,t,'नक्शे: ऊँचाई डेटा NASA/USGS, Sentinel-2 cloudless by EOX, रास्ते © OpenStreetMap   •   गुफा और कथा के दृश्य सांकेतिक 3D   •   फ़ोटो के नाम विवरण में',960,1042,25,27.2,99,'S',DIM,'c')
    return S,ov
# ------------------------------------------------ run
def frame(n,t,PT={}):
    if n not in PT:PT[n]=part(n)
    S,ov=PT[n];i=max(j for j,s in enumerate(S) if s[0]<=t or j==0);t0,fn,xf=S[i];end=S[i+1][0] if i+1<len(S) else D[n]+tail(n);t0r=max(t0,-lead(n))
    f=fn(t-t0r,end-t0r,t)
    if i and xf and t<t0+xf:
        q=S[i-1];q0=max(q[0],-lead(n));g=q[1](t-q0,t0-q0,t);a=sm((t-t0)/xf);f=cv2.addWeighted(f,a,g,1-a,0)
    f=np.ascontiguousarray(f)
    if n:banner(f)
    ov(f,t);cr=getattr(fn,'cr',None)
    if cr:credit(f,t,cr,-9,999)
    elif getattr(fn,'lab',None) and not(n==19 and t>26):symb(f,fn.lab)
    return f
def render(n,out):
    o=Out(out);N=frames(n)
    for i in range(N):
        t=i/FPS-lead(n);f=finish(frame(n,t),i+n*997);k=1.
        if n==1:k=min(1,i/6)
        if n==0:k=min(1,i/5)
        if n==19 and i>N-30:k=max(0,(N-1-i)/30)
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
            f=cv2.resize(finish(f,3),(640,360),interpolation=cv2.INTER_AREA);cv2.putText(f,a,(566,18),0,.5,(255,255,0),1);O.append(f)
        while len(O)%4:O.append(np.zeros_like(O[0]))
        cv2.imwrite(sys.argv[2],np.vstack([np.hstack(O[i:i+4]) for i in range(0,len(O),4)])[...,::-1],[1,88])
    else:render(int(sys.argv[1]),sys.argv[2])
