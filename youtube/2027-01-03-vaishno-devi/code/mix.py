import numpy as np,subprocess,soundfile as sf
from scipy.signal import oaconvolve,butter,sosfilt
from tl import *
SR=48000;NS=int(round(DUR*SR));rng=np.random.default_rng(5);f4=np.float32;VP='/home/claude/rp/youtube/2027-01-03-vaishno-devi/parts';AS='/home/claude/rp/assets/sfx'
def load(f,af='anull'):return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout,f4).reshape(-1,2).copy()
def flt(x,f,k,o=2):return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0).astype(f4)
def ir(d,dec,cut,pre=.0,seed=1):r=np.random.default_rng(seed);m=int(SR*d);y=r.normal(size=(m,2))*np.exp(-np.arange(m)/SR*dec)[:,None];y=flt(flt(y,cut,'low'),130,'high');y/=np.sqrt((y**2).sum(0));return np.concatenate([np.zeros((int(pre*SR),2)),y]).astype(f4)
HALL=ir(3.4,1.9,5200,.02,1);BIG=ir(5,1.1,3600,.03,2);ROOM=ir(1.1,6.5,4200,.012,3)
def wet(x,i,w):return x+w*oaconvolve(x,i,axes=0)[:len(x)].astype(f4)
def put(o,y,t,g=1.):
    i=int(round(t*SR))
    if i<0:y=y[-i:];i=0
    y=y[:max(0,len(o)-i)]
    if y.ndim==1:y=np.stack([y,y],1)
    if len(y):o[i:i+len(y)]+=y*g
db=lambda d:10**(d/20);rms=lambda x:float(np.sqrt((x**2).mean())+1e-9)
# ---- music
mus=np.zeros((NS,2),f4);G=dict(low=2.0,str=1.75,solo=9,perc=1.9,brass=1.25,choir=1.6,bell=1.6,ost=2.6,tan=.85,ban=.34,sar=.36,om=.85,rit=.46);W_=dict(low=.22,str=.5,solo=.6,perc=.35,brass=.5,choir=.75,bell=.7,ost=.32,tan=.25,ban=.75,sar=.7,om=.7,rit=.45)
for st in G:
    y,_=sf.read(f'mu/{st}.wav',dtype='float32');y=y[:NS]
    if st in('str','brass','ost'):y=flt(y,7200,'low')
    if st=='perc':y=y+.6*flt(y,110,'low')
    if st=='solo':y=flt(y,6500,'low')
    y=wet(y,BIG if st in('ban','sar','om') else HALL,W_[st]);mus[:len(y)]+=y*G[st];del y
print('music',rms(mus),flush=True)
# ---- designed sound
fx=np.zeros((NS,2),f4);nz=lambda d,c=2:rng.normal(size=(int(SR*d),c)).astype(f4)
def env(d,p):x=np.linspace(0,1,int(SR*d));return np.interp(x,[a for a,_ in p],[b for _,b in p]).astype(f4)[:,None]
def nrm(y):return y/(np.abs(y).max()+1e-9)
def wind(t,d,v=.2,f=420):
    y=nz(d);a=flt(y,(f*.5,f*1.6),'band');b=flt(y,(f*1.8,f*4),'band');m=np.arange(len(y))/SR;e=(.55+.45*np.sin(m*.9+rng.uniform(0,6))*np.sin(m*.37+1))[:,None];put(fx,nrm(a*e+.35*b*e**2).astype(f4)*env(d,[(0,0),(.18,1),(.8,1),(1,0)]),t,v)
def fire(t,d,v=.12):
    y=flt(nz(d),(90,700),'band')*.5;k=np.zeros_like(y)
    for i in range(int(d*13)):
        j=int(rng.uniform(0,len(y)-900));q=rng.normal(size=(700,1)).astype(f4)*np.exp(-np.arange(700)/90)[:,None];k[j:j+700]+=q*rng.uniform(.3,1.3)
    put(fx,nrm(y+flt(k,1200,'high')*1.2)*env(d,[(0,0),(.08,1),(.92,1),(1,0)]),t,v)
def sea(t,d,v=.2,p=5.5):m=np.arange(int(d*SR))/SR;y=flt(nz(d),(110,2600),'band')*(.35+.65*np.sin(np.pi*m/p)**4)[:,None].astype(f4)+.5*flt(nz(d),(1800,7000),'band')*(np.sin(np.pi*(m-.5)/p)**10)[:,None].astype(f4);put(fx,nrm(y)*env(d,[(0,0),(.1,1),(.9,1),(1,0)]),t,v)
def river(t,d,v=.16):y=flt(nz(d),(350,3800),'band');put(fx,nrm(y+.6*flt(nz(d),(90,300),'band'))*env(d,[(0,0),(.12,1),(.88,1),(1,0)]),t,v)
def puff(t,v=.4):d=.7;y=flt(nz(d),(500,5200),'band')*env(d,[(0,0),(.05,1),(.2,.35),(1,0)]);put(fx,nrm(y),t,v)
def thump(v=1,f=46,d=.5):x=np.arange(int(SR*d))/SR;return (np.sin(2*np.pi*(f*x+f*.05*(1-np.exp(-x*40))))*np.exp(-x*11)*np.minimum(1,x/.004)*v).astype(f4)
def heart(t0,t1,p,v):
    t=t0
    while t<t1:put(fx,thump(),t,v);put(fx,thump(.7,42),t+.24,v);t+=p
def boom(t,v=1,d=3.4):x=np.arange(int(SR*d))/SR;y=np.sin(2*np.pi*(28*x+34*(1-np.exp(-x*5))/5))*np.exp(-x*1.7)+1.5*flt(nz(d,1)[:,0],260,'low')*np.exp(-x*3);put(fx,wet(np.stack([y,y],1).astype(f4),BIG,.35),t,v*.55)
def riser(t1,d,v=1,hi=6000):
    m=int(SR*d);x=np.linspace(0,1,m);z=nz(d);o=np.zeros_like(z);K=12
    for i in range(K):a,c=int(m*i/K),int(m*(i+1)/K);f=180*(hi/180)**((i+.5)/K);w=max(0,a-2400);o[a:c]=flt(z[w:c],(f*.6,min(20000,f*1.6)),'band')[a-w:]
    put(fx,o*(x**2.4)[:,None].astype(f4),t1-d,v*.45)
def swish(t,v=.5,d=.7,f=1200):x=np.linspace(0,1,int(SR*d));y=flt(nz(d),(f*.5,f*2.2),'band')*(np.sin(np.pi*x**.6)**2)[:,None].astype(f4);put(fx,y,t-d*.45,v*.45)
def bell(t,f=196,v=1,d=6):x=np.arange(int(SR*d))/SR;y=sum(a*np.sin(2*np.pi*f*r*x+q)*np.exp(-x*k) for r,k,a,q in((.5,.45,.45,0),(1,.6,1,1),(1.003,.62,.6,2),(1.19,1.0,.5,.3),(1.5,1.4,.35,1.1),(2,1.6,.5,2),(2.74,2.4,.35,.5),(3.76,3.6,.22,1.7),(5.4,6,.15,.2)));put(fx,wet(np.stack([y,y*.95],1).astype(f4)/3,BIG,.35),t,v)
def tick(t,v=.3,f=1900,d=.05):x=np.arange(int(SR*d))/SR;put(fx,(np.sin(2*np.pi*f*x)*np.exp(-x*120)).astype(f4),t,v)
def chisel(t,v=.3):
    x=np.arange(int(SR*.28))/SR;y=(np.sin(2*np.pi*240*x)*np.exp(-x*38)+.6*np.sin(2*np.pi*2350*x)*np.exp(-x*70)+.5*np.sin(2*np.pi*3720*x)*np.exp(-x*95)+.5*flt(rng.normal(size=len(x)).astype(f4),(800,5000),'band')*np.exp(-x*85));put(fx,wet(np.concatenate([np.stack([y,y],1),np.zeros((SR,2))]).astype(f4),HALL,.6),t,v*rng.uniform(.8,1.1))
def creak(t,d,v=.3,f0=90,f1=150):
    x=np.linspace(0,1,int(SR*d));f=f0+(f1-f0)*x+14*np.sin(x*23);ph=np.cumsum(f)/SR;y=(np.mod(ph,1)-.5)*(1+.6*np.sin(x*140));y=flt(y.astype(f4),(250,2600),'band')*np.sin(np.pi*x)**.6;put(fx,wet(np.concatenate([np.stack([y,y],1),np.zeros((SR,2))]).astype(f4),HALL,.5),t,v)
def slam(t,v=.8):boom(t,v*.8,2.4);d=.5;y=flt(nz(d),(60,900),'band')*env(d,[(0,1),(.12,.4),(1,0)]);put(fx,wet(nrm(y),BIG,.4),t,v*.45)
def bubbles(t,d,v=.12):
    o=np.zeros((int(d*SR),2),f4)
    for i in range(int(d*9)):
        L_=rng.uniform(.03,.11);x=np.arange(int(L_*SR))/SR;f=rng.uniform(260,900);y=(np.sin(2*np.pi*(f*x+f*2.4*x*x))*np.sin(np.pi*x/L_)).astype(f4);j=int(rng.uniform(0,len(o)-len(y)));o[j:j+len(y)]+=np.stack([y*rng.uniform(.4,1),y*rng.uniform(.4,1)],1)*rng.uniform(.3,1)
    y=flt(nz(d),160,'low');put(fx,(nrm(y)*.8+nrm(flt(o,2600,'low'))*.7)*env(d,[(0,0),(.05,1),(.95,1),(1,0)]),t,v)
def thunder(t,v=.6):d=3.6;y=flt(nz(d),190,'low')*env(d,[(0,0),(.02,1),(.1,.5),(.2,.8),(.5,.3),(1,0)]);y+=.10*flt(nz(d),(600,4000),'band')*env(d,[(0,0),(.012,1),(.05,.15),(1,0)]);put(fx,wet(nrm(y),BIG,.3),t,v)
def sparkle(t,d,v=.1):
    for i in range(int(d*16)):x=np.arange(int(.5*SR))/SR;f=rng.choice([2349,2637,2960,3520,3951,4699]);put(fx,np.stack([np.sin(2*np.pi*f*x)*np.exp(-x*9)*a for a in rng.uniform(.3,1,2)],1).astype(f4),t+rng.uniform(0,d),v*rng.uniform(.2,.6))
def steps(t,d,v=.2,p=.62):
    k=0
    while k*p<d:y=flt(nz(.16),(300,3200),'band')*env(.16,[(0,0),(.1,1),(.4,.3),(1,0)]);put(fx,nrm(y),t+k*p+rng.uniform(-.02,.02),v*(1 if k%2 else .8));k+=1
def train(t,d,v=.2):
    y=flt(nz(d),(50,420),'band')*.5;m=np.zeros_like(y);k=0
    while k<d-.5:
        for q in(0,.13):j=int((k+q)*SR);u=flt(nz(.12),(150,2200),'band')*env(.12,[(0,1),(.2,.3),(1,0)]);m[j:j+len(u)]+=nrm(u)
        k+=.62
    put(fx,(nrm(y)*.45+m*.7)*env(d,[(0,0),(.25,1),(.75,1),(1,0)]),t,v);x=np.arange(int(SR*1.3))/SR;h=sum(np.sin(2*np.pi*f*x) for f in(311,370,466))*np.minimum(1,x/.06)*np.minimum(1,(1.3-x)/.35)/3;put(fx,wet(np.concatenate([np.stack([h,h],1),np.zeros((SR,2))]).astype(f4),HALL,.6),t+.5,v*.42)
def crowd(t,d,v=.1):
    y=sum(flt(nz(d),(a,b),'band')*(1+.6*np.sin(np.arange(int(d*SR))/SR*w+p))[:,None].astype(f4) for a,b,w,p in((180,420,2.1,0),(400,900,3.3,1),(900,1900,4.7,2)));put(fx,nrm(y)*env(d,[(0,0),(.2,1),(.8,1),(1,0)]),t,v)
def ashy(t,d,v=.25):
    y=flt(nz(d),(2200,9000),'band');m=np.arange(len(y))/SR;gr=np.repeat(rng.uniform(0,1,(len(y)//240+1,1))**3,240,0)[:len(y)].astype(f4);put(fx,wet(nrm(y*(.25+gr)+.5*flt(nz(d),(500,1600),'band')*(.3+gr))*env(d,[(0,0),(.35,1),(.7,.7),(1,0)]),HALL,.4),t,v)
def flap(t,d,v=.2):
    y=flt(nz(d),(140,1300),'band');m=np.arange(len(y))/SR;e=(np.abs(np.sin(m*7.3+2*np.sin(m*1.7)))**5*(.6+.4*np.sin(m*2.3)))[:,None].astype(f4);put(fx,nrm(y*e)*env(d,[(0,0),(.08,1),(.92,1),(1,0)]),t,v)
def plunge(t,v=.4):d=.62;y=flt(nz(d),(300,5200),'band')*env(d,[(0,0),(.03,1),(.25,.45),(1,0)])+1.1*flt(nz(d),(90,420),'band')*env(d,[(0,0),(.05,1),(.4,.3),(1,0)]);put(fx,wet(nrm(y),HALL,.35),t,v)
def drop(t,v=.3):
    x=np.arange(int(.12*SR))/SR;y=(np.sin(2*np.pi*(780*x+3200*x*x))*np.exp(-x*34)).astype(f4);put(fx,wet(np.concatenate([np.stack([y,y],1),np.zeros((SR*2,2),f4)]),BIG,1.1),t,v)
def city(t,d,v=.2):
    y=flt(nz(d),(60,500),'band');put(fx,nrm(y)*env(d,[(0,0),(.1,1),(.9,1),(1,0)]),t,v)
    for q,f in((.25,392),(.55,392),(1.5,466)):
        if q<d-.3:x=np.arange(int(.2*SR))/SR;h=(np.sign(np.sin(2*np.pi*f*x))*.4+np.sin(2*np.pi*f*1.26*x))*np.minimum(1,x/.02)*np.minimum(1,(.2-x)/.04);put(fx,flt(h.astype(f4),(300,2400),'band'),t+q,v*.35)
def broom(t,d,v=.2):
    k=0
    while k<d-.5:y=flt(nz(.5),(1500,7000),'band')*env(.5,[(0,0),(.35,1),(1,0)]);put(fx,nrm(y),t+k,v);k+=.72
def horses(t,d,v=.3):
    o=np.zeros((int(d*SR),2),f4)
    for q in range(26):
        k=rng.uniform(0,.5);p=rng.uniform(.40,.52)
        while k<d-.4:
            for z,a in((0,1),(.09,.7),(.19,.9)):
                y=thump(.5*a,rng.uniform(62,105),.12)[:int(.12*SR)];put(o,y,k+z+rng.uniform(-.01,.01),1)
            k+=p
    y=flt(nz(d),(40,170),'band');put(fx,(nrm(o)*.9+nrm(y)*.3)*env(d,[(0,.15),(.5,.8),(.9,1),(1,0)]),t,v)
def metal(t,v=.3):x=np.arange(int(1.6*SR))/SR;y=sum(a*np.sin(2*np.pi*f*x)*np.exp(-x*k) for f,a,k in((1730,1,5),(2610,.7,7),(3890,.5,9),(5270,.3,12)));put(fx,wet(np.stack([y,y],1).astype(f4)/2,BIG,.5),t,v)
def ding(t,v=.4):
    for q,f in((0,1319),(.13,1760)):x=np.arange(int(.5*SR))/SR;put(fx,((np.sin(2*np.pi*f*x)+.3*np.sin(4*np.pi*f*x))*np.exp(-x*11)*np.minimum(1,x/.004)).astype(f4),t+q,v*.5)
def heli(t,d,v=.3,bp=11.5):
    m=np.arange(int(d*SR))/SR;ph=(m*bp)%1;y=flt(nz(d),(45,700),'band')*(np.exp(-ph*7)+.18)[:,None].astype(f4)+.5*np.stack([thumpt(m,bp)]*2,1);h=sum(np.sin(2*np.pi*f*m+q)*a for f,a,q in((620,.05,0),(1240,.03,1),(2070,.02,2)));y=nrm(y)+h[:,None].astype(f4);pan=np.linspace(-.6,.6,len(m));y=np.stack([y[:,0]*(1-np.maximum(0,pan)),y[:,1]*(1+np.minimum(0,pan))],1).astype(f4);put(fx,y*env(d,[(0,0),(.18,.8),(.5,1),(.85,.7),(1,0)]),t,v)
def thumpt(m,bp):ph=(m*bp)%1/bp;return (np.sin(2*np.pi*58*ph)*np.exp(-ph*26)).astype(f4)
def drips(t,d,v=.22,rate=.9):
    x=t+.3
    while x<t+d-.4:drop(x,v*rng.uniform(.4,1));x+=rng.exponential(rate)+.18
def cavewater(t,d,v=.12):y=flt(nz(d),(420,2600),'band');m=np.arange(len(y))/SR;y*=(.6+.4*np.sin(m*1.7)*np.sin(m*.63+1))[:,None].astype(f4);put(fx,wet(nrm(y)*env(d,[(0,0),(.12,1),(.88,1),(1,0)]),BIG,.35),t,v)
def wade(t,d,v=.26,p=.95):
    x=t
    while x<t+d:plunge(x,v*rng.uniform(.6,1));x+=p*rng.uniform(.85,1.15)
def clock(t,d,v=.16,p=.25):
    k=0
    while k*p<d:tick(t+k*p,v*(1 if k%2 else .7),2300 if k%2 else 1700,.05);k+=1
def tring(t,v=.2,f=2100):
    x=np.arange(int(1.6*SR))/SR;y=sum(a*np.sin(2*np.pi*f*r*x)*np.exp(-x*k) for r,a,k in((1,1,4),(2.41,.5,6),(3.9,.3,9)))
    put(fx,wet(np.stack([y,y],1).astype(f4)/2,HALL,.5),t,v)
def gust(t,d,v=.3):wind(t,d,v,560);ashy(t+.2,d-.3,v*.25)
def hum(t,d,v=.12):
    m=np.arange(int(d*SR))/SR;f=70+60*np.minimum(1,m/2);y=(np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(f*3.02)/SR)+.2*np.sin(2*np.pi*np.cumsum(f*8.1)/SR)).astype(f4)/1.7;put(fx,(np.stack([y,y],1)+.6*nrm(flt(nz(d),(200,1800),'band')))*env(d,[(0,0),(.1,1),(.85,1),(1,0)]),t,v)
def door_open(t,v=.5):creak(t,1.5,v,62,96);creak(t+.9,1.3,v*.7,96,70);thump_=thump(v,40,.6);put(fx,wet(np.stack([thump_]*2,1),BIG,.4),t);swish(t+1.0,.7,2.4,700);bell(t+1.1,294,v*.5,7)
def cave_(t,d,v=.12,dr_=.2):cavewater(t,d,v);drips(t,d,dr_)
# 1
gust(0,6.2,.26);bell(.3,196,.34,7);bell(A(1,2.9),262,.12,5);crowd(A(1,5.0),4.6,.15);[tring(A(1,x),.05,1800+200*i) for i,x in enumerate((5.6,6.4,7.3,8.4))];wind(A(1,9.5),3.8,.2,380);riser(A(1,10.5),1.6,.8);boom(A(1,10.5),.9);swish(A(1,13.25),.6);cave_(A(1,13.2),7.4,.15,.3);steps(A(1,13.6),3.2,.10,.6);wade(A(1,17.1),3.3,.34);swish(A(1,20.55),.6);crowd(A(1,20.5),5.7,.13);boom(A(1,26.25),.7);wind(A(1,26.1),2.6,.24);riser(A(1,28.7),2.0,.6);door_open(A(1,28.6),.62);sparkle(A(1,30.0),2.4,.05)
boom(ST[0]+.05,1.1);bell(ST[0]+.08,147,.5,8);bell(ST[0]+.9,220,.3,6);cave_(ST[0],3.6,.08,.14)
# 2
crowd(A(2,-.3),3.3,.12);swish(A(2,2.9),.5);wind(A(2,2.8),3.6,.18);bell(A(2,3.2),262,.14,5);h=A(2,6.25);[swish(h+x,.6) for x in(1.1,2.8,6.1)];[slam(h+x,.35) for x in(1.5,3.2,6.5)];[tring(h+x,.10) for x in(1.8,4.8)];boom(h+7.05,.6);swish(A(2,18.3),.5);creak(A(2,18.6),1.6,.34,62,90);wind(A(2,18.4),4.4,.16);h=A(2,22.95);swish(h,.5);swish(h+4.9,.5,1.2);tick(h+5.7,.25,1500,.08);swish(h+5.95,.4,1.2,700);tring(h+6.4,.12);riser(h+13.0,2.8,.6);boom(h+13.0,.6);[tick(h+12.3+i*.3,.22,900,.09) for i in range(4)]
# 3
h=A(3,0);[tick(h+.25+.07*i,.16,1500) for i in range(7)];[slam(h+x,.28) for x in(1.0,1.7)];[tring(h+3.25+.09*i,.05,1900+140*i) for i in range(5)];[swish(h+x,.5) for x in(4.6,5.5)];wind(A(3,8.5),9,.12,330);fire(A(3,8.6),8.8,.05);steps(A(3,9.6),4.6,.12,.7);door_open(A(3,17.4),.5)
# 4
h=A(4,0);swish(h+.3,.5,1.8,700);tick(h+1.7,.3,1500,.08);boom(h+1.75,.5);swish(A(4,3.0),.5);cave_(A(4,2.9),12.6,.07,.28);steps(A(4,3.4),5.2,.09,.72);boom(A(4,6.5),.4);cave_(A(4,15.3),13.4,.20,.26);wade(A(4,17.9),8.6,.34,1.05);bell(A(4,18.0),392,.10,4);gust(A(4,25.6),3.4,.30)
# 5
cave_(A(5,-.3),7.9,.09,.28);riser(A(5,4.2),2.2,.5);sparkle(A(5,3.2),2.6,.04);swish(A(5,7.55),.5);cave_(A(5,7.5),6.2,.07,.26);boom(A(5,10.2),.6);tick(A(5,10.25),.2,1200,.1);cave_(A(5,13.5),12,.06,.12);[bell(A(5,x),f,.34,7) for x,f in((17.0,294),(18.05,370),(18.85,440))];sparkle(A(5,17.0),4.5,.05);fire(A(5,16.6),8.8,.06);bell(A(5,22.3),294,.12,6);h=A(5,25.4);swish(h,.5);[tick(h+.1+.2*i,.2,1500,.07) for i in range(5)];swish(h+1.2,.4,3.0,600);tring(h+4.3,.12)
# 6
cave_(A(6,-.3),4.7,.08,.24);h=A(6,4.35);swish(h,.5);[tick(h+.6+.07*i,.07,1900) for i in range(48)];boom(h+3.75,1.);swish(h+6.4,.6,1.2);tring(h+6.8,.14);wind(A(6,15.7),8.8,.16,360);boom(A(6,20.95),.4);horses(A(6,24.3),5.4,.20);thunder(A(6,24.6),.26);crowd(A(6,24.4),5.2,.08);swish(A(6,29.6),.5);fire(A(6,29.6),7.4,.05);slam(A(6,32.8),.5);[chisel(A(6,34.3+.24*i),.07) for i in range(8)];tring(A(6,36.05),.12);wind(A(6,37),3.4,.14);[tring(A(6,37.8+.35*i),.09,1700+260*i) for i in range(3)]
# 7
wind(A(7,-.3),9,.16,360);boom(A(7,3.0),.35);crowd(A(7,6.4),2.3,.07);fire(A(7,8.6),18,.06);sparkle(A(7,12.6),4.0,.05);[tring(A(7,12.6+.42*i),.055,1500+90*i) for i in range(9)];metal(A(7,18.4),.12);wind(A(7,18.1),4,.10);riser(A(7,23.4),1.0,.4);[tring(A(7,22.8+.1*i),.04,1700+70*i) for i in range(11)];crowd(A(7,23.2),3.5,.17);metal(A(7,24.4),.08);boom(A(7,26.7),.9);thunder(A(7,26.8),.3);heart(A(7,27.2),A(7,31.0),.95,.4);fire(A(7,26.6),6.8,.16);swish(A(7,31.3),.6,1.6);sparkle(A(7,31.3),2,.07);swish(A(7,33.8),.7,3.2,900);wind(A(7,33.3),4,.22);sparkle(A(7,34),2.8,.06)
# 8
wind(A(8,-.3),12.6,.12,360);steps(A(8,.6),8,.09,.55);tring(A(8,10.0),.12);bell(A(8,10.1),262,.1,4);creak(A(8,12.6),.7,.22,120,210);swish(A(8,13.55),.95,.45,2600);boom(A(8,13.75),1.0);chisel(A(8,13.75),.5);river(A(8,13.75),3.6,.36);plunge(A(8,14.3),.5);wind(A(8,17),12.6,.12,360);tring(A(8,17.5),.12);[bell(A(8,x),f,.14,5) for x,f in((22.9,392),(23.3,440))];tring(A(8,26.5),.12);cave_(A(8,29.4),10.6,.05,.30);fire(A(8,29.6),10,.04);[ashy(A(8,x),1.0,.10) for x in(30.8,32.4,34.4,36.2)];boom(A(8,33.35),.5);[tick(A(8,x),.24,1500,.08) for x in(35.5,37.8)]
# 9
h=A(9,0);boom(h+1.75,.4);[swish(h+x,.5) for x in(3.2,8.5,9.6)];[tick(h+x,.22,1500,.08) for x in(3.4,8.7,9.8)];clock(h+5.8,2.4,.10);wind(A(9,11),3,.3,420);thunder(A(9,11.2),.5);heart(A(9,13.6),A(9,17.8),.7,.5);wind(A(9,13.5),4.8,.34,480);riser(A(9,18.24),2.6,1.2);metal(A(9,16.3),.2);swish(A(9,18.2),1.0,.5,3000);boom(A(9,18.27),1.5);thunder(A(9,18.3),1.0);metal(A(9,18.3),.6);slam(A(9,19.75),.9);cave_(A(9,19.5),2,.06,.2);swish(A(9,22.6),.9,2.2,700);boom(A(9,23.7),.9);wind(A(9,21.3),3.7,.24)
# 10
wind(A(10,-.3),5,.16,330);bell(A(10,4.9),294,.26,8);sparkle(A(10,5),3,.05);wind(A(10,5),7.6,.12);crowd(A(10,12.4),5.1,.15);[tring(A(10,x),.07) for x in(12.7,13.6,15.1)];bell(A(10,15.2),330,.14,5);wind(A(10,17.3),4.9,.14);swish(A(10,18.2),.5,1.8,900);bell(A(10,20.4),294,.24,7)
# 11
wind(A(11,-.3),10.3,.14,360);[tick(A(11,x),.22,1500,.08) for x in(1.3,4.3)];steps(A(11,4.4),4.6,.10,.5);h=A(11,9.95);[swish(h+x,.6) for x in(.8,8.1)];crowd(h+3,5,.08);horses(h+5.9,2.4,.12);[tick(h+x,.14,1500) for x in(3.2,4.6,6.0,10.0,12.0,12.7)];river(h+10,4,.06);wind(A(11,23.7),5,.14);tring(A(11,27.4),.1);h=A(11,28.55);swish(h+.2,.4,2.6,600);boom(h+3.4,.6);tring(h+3.45,.14);swish(h+5.6,.4,2.2,900);steps(h+8.9,2.6,.16,.32);swish(h+10.6,.6,1.4,700)
# 12
wind(A(12,-.3),8.8,.12,360);hum(A(12,6.4),2.2,.09);tick(A(12,.4),.2,1500,.08);crowd(A(12,8.4),6,.14);steps(A(12,8.6),3.4,.12,.45);heli(A(12,13.7),6.3,.52);h=A(12,18.95);swish(h+.1,.7);[slam(h+x,.3) for x in(3.0,5.0)];[tring(h+x,.12) for x in(3.05,5.05)];heli(A(12,26.0),2.9,.30);boom(A(12,26.25),.4);wind(A(12,28.6),3.8,.14);steps(A(12,29.2),2.8,.14,.5)
# 13
h=A(13,0);swish(h+.1,.5);[tick(h+.8+.09*i,.12,2000) for i in range(12)];ding(h+2.0,.2);swish(h+4.0,.5);swish(h+6.4,.6);[tick(h+8.0+.12*i,.22,700,.09) for i in range(5)];thunder(A(13,9.4),.6);gust(A(13,9.2),4,.34);heli(A(13,9.3),3.2,.24);h=A(13,13.05);boom(h+1.45,.4);hum(h+2.4,10,.16);[tick(h+x,.2,1500,.08) for x in(4.9,6.6,8.4)];crowd(A(13,26.4),2,.08);wind(A(13,26.4),5.5,.13);hum(A(13,28.3),3.4,.08);tring(A(13,28.9),.12)
# 14
crowd(A(14,-.3),4.7,.18);train(A(14,3.6),5.6,.34);[tick(A(14,x),.22,1500,.08) for x in(4.6,6.0,9.7)];swish(A(14,9.6),.6,1.8,1400);h=A(14,14.2);swish(h+.5,.7);slam(h+2.75,.35);tring(h+2.8,.14);[swish(h+x,.5) for x in(9.0,12.4)];clock(h+9.6,2.4,.17,.24);clock(h+13.2,2.8,.17,.18);ding(h+12.0,.2);ding(h+16.0,.2);bell(A(14,30.45),294,.2,6)
# 15
gust(A(15,-.3),8.8,.36);boom(A(15,4.15),.45);gust(A(15,8.2),5.6,.55);creak(A(15,10.6),1.4,.16,70,100);boom(A(15,9.35),.4);slam(A(15,11.8),.5);gust(A(15,13.6),5.4,.4);thunder(A(15,14.0),.4);h=A(15,18.85);[swish(h+x,.5) for x in(.4,5.1,6.4,8.2)];[puff(h+x,.3) for x in(5.4,6.7)];river(h+8.4,1.4,.10);swish(h+9.6,.7);tring(h+9.9,.16)
# 16
[ (swish(A(16,x),.5),ding(A(16,x+.12),.22)) for x in(3.6,12.4,18.7,24.2,26.9)];[tick(A(16,x),.2,1500,.08) for x in(5.9,9.9,14.4,17.0,20.4,25.1)];wind(A(16,3.6),6.3,.10,330);steps(A(16,12.6),5.6,.09,.5);crowd(A(16,18.6),5.6,.15);metal(A(16,20.6),.07);slam(A(16,28.95),.35);tring(A(16,29.0),.12);steps(A(16,30),2.4,.1,.5)
# 17
crowd(A(17,-.3),4.4,.08);wind(A(17,4),11.4,.12,360);[ (tring(A(17,x),.12),bell(A(17,x),294,.14,5)) for x in(8.5,12.0)];crowd(A(17,10.3),1.6,.10);wind(A(17,15.2),5,.22);creak(A(17,16.4),1.2,.18,70,90);h=A(17,20.15);boom(h+.25,.8);chisel(h+1.9,.3);chisel(h+2.3,.24);tick(h+8.9,.2,1500,.08);riser(h+12.4,1.7,.9);boom(h+12.45,1.0);crowd(h+11.4,4.2,.34);boom(A(17,35.1),.4);cave_(A(17,34.9),3,.05,.2)
# 18
wind(A(18,-.3),3.4,.12);metal(A(18,3.8),.14);horses(A(18,7.4),3.6,.18);horses(A(18,11.4),6.4,.24);wind(A(18,11.2),7.4,.14,330);cave_(A(18,18.4),2.2,.07,.16);bell(A(18,18.9),294,.26,7);wind(A(18,20.3),6,.10,330);[chisel(A(18,20.9+.33*i),.16) for i in range(6)];[tring(A(18,22.8+.16*i),.05,1500+60*i) for i in range(12)];river(A(18,24.8),2.0,.24);fire(A(18,26.2),12,.05);steps(A(18,28.2),4.0,.16,.8);bell(A(18,30.4),262,.12,6);crowd(A(18,32.2),3,.09);steps(A(18,35.0),3.2,.14,.8);bell(A(18,36.4),294,.18,6)
# 19
door_open(A(19,.0),.45);wind(A(19,3.9),4,.12);[tring(A(19,x),.1) for x in(4.7,6.6)];cave_(A(19,7.5),5.6,.09,.2);ding(A(19,11.0),.3);crowd(A(19,12.8),4.8,.12);riser(A(19,22.6),3,.9);ding(A(19,20.0),.3);boom(A(19,22.65),1.0);[bell(A(19,22.65+.85*i),f,.32,7) for i,f in enumerate((294,370,440,294))];crowd(A(19,22.6),4,.24);fire(A(19,26),14,.05);wind(A(19,26),15,.08,330)
print('fx',rms(fx),flush=True)
# ---- narrator
nar=np.zeros((NS,2),f4);CH='highpass=f=62,equalizer=f=125:t=q:w=.9:g=3,equalizer=f=330:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,treble=g=1.2:f=9000,acompressor=threshold=-24dB:ratio=3:attack=6:release=140:makeup=5dB'
WET={4:.13,5:.13,9:.08,18:.08}
for n in range(1,20):
    y=load(f'{VP}/{n}.mp3',CH);g=np.abs(y).max(1);act=g>db(-38);y*=db(-17.5)/np.sqrt((y[act]**2).mean());y=np.tanh(y*1.2)/1.2;y=np.concatenate([y,np.zeros((int(1.3*SR),2),f4)]);y=wet(y,ROOM,.13);y=wet(y,HALL,WET.get(n,.06));put(nar,y,A(n))
print('nar',rms(nar),flush=True)
def envl(x,a=.05,r=.45,th=.02):
    h=480;e=np.sqrt((x[:len(x)//h*h]**2).mean(1).reshape(-1,h).mean(1));o=np.zeros_like(e);c=0;ka,kr=1-np.exp(-.01/a),1-np.exp(-.01/r)
    for i,v in enumerate(np.clip((e-th*.4)/(th*2.2),0,1)):c+=(v-c)*(ka if v>c else kr);o[i]=c
    return np.interp(np.arange(len(x))/h,np.arange(len(o))+.5,o).astype(f4)[:,None]
en=envl(nar);mus*=(1-.64*en);fx*=(1-.42*en)
def hush(t0,t1,g,a=.3,r=.05):
    e=np.ones(NS,f4);i,j=int(t0*SR),int(t1*SR);e[i:j]=g;k=int(a*SR);e[max(0,i-k):i]=np.linspace(1,g,min(k,i));k=int(r*SR);e[j:j+k]=np.linspace(g,1,k);return e[:,None]
q=hush(A(1,28.0),A(1,28.55),.15,.3,.04)*hush(A(2,17.8),A(2,18.5),.25,.3,.05)*hush(A(4,26.4),A(4,28.6),.45,.6,.6)*hush(A(9,17.75),A(9,18.24),.03,.08,.01)*hush(A(10,-.35),A(10,1.2),.45,.1,1.)*hush(A(16,28.6),A(16,28.93),.1,.1,.02)*hush(A(17,31.9),A(17,32.5),.3,.2,.02);mus*=q;fx*=np.maximum(q,.5)
sp=en[:,0]>.6;d_=lambda x:20*np.log10(np.sqrt((x[sp]**2).mean())+1e-9);print('in speech dB: voice',d_(nar*1.1),'music',d_(mus*1.10),'fx',d_(fx*.76))
out=mus*1.10+fx*.76+nar*1.1;k=int(2.6*SR);out[-k:]*=np.linspace(1,0,k)[:,None].astype(f4)**1.4
sf.write('raw.wav',out*.6,SR,subtype='FLOAT')
pre='highpass=f=24,acompressor=threshold=-14dB:ratio=1.5:attack=25:release=260'
import re
def lufs(f,af='anull'):o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af',af+',ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
g=-14-lufs('raw.wav',pre)
for _ in range(3):
    lim=f'{pre},volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample=48000';e=-14-lufs('raw.wav',lim);g+=e
    if abs(e)<.15:break
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',lim,'-ar','48000','mix.wav'],check=True);print('gain',g)
print(subprocess.run("ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12",shell=True,capture_output=True,text=True).stdout)
