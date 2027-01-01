import numpy as np,subprocess,soundfile as sf
from scipy.signal import oaconvolve,butter,sosfilt
from tl import *
SR=48000;NS=int(round(DUR*SR));rng=np.random.default_rng(5);f4=np.float32;VP='vo';AS='/home/claude/rp/assets/sfx'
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
mus=np.zeros((NS,2),f4);G=dict(low=2.0,str=1.75,solo=9,perc=1.9,brass=1.25,choir=1.6,bell=1.6,ost=2.6,tan=.5,ban=.34,sar=.5,om=.85,rit=.30,kit=1.0,bnd=1.5,bnd2=1.0,pipe=.9);W_=dict(low=.22,str=.5,solo=.6,perc=.35,brass=.5,choir=.75,bell=.7,ost=.32,tan=.25,ban=.75,sar=.7,om=.7,rit=.28,kit=.30,bnd=.45,bnd2=.5,pipe=.45)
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
def gun(t,v=.6,far=.5):
    """a ceremonial field gun: crack, body, long roll over the city"""
    d=3.2;x=np.arange(int(SR*d))/SR;nb=nz(d);y=np.stack([np.sin(2*np.pi*(34*x+52*(1-np.exp(-x*9))/9))*np.exp(-x*3.0)]*2,1)*1.1+flt(nb,420,'low')*np.exp(-x*5)[:,None]*3.0+flt(nb,(500,3200),'band')*np.exp(-x*34)[:,None]*.9+flt(nb,160,'low')*(np.minimum(1,x/.25)*np.exp(-x*1.3))[:,None]*3.2*far;put(fx,wet(nrm(y).astype(f4),BIG,.45),t,v)
def jet(t,d,v=.5,pn=1):
    """fly-past: rises, tears over at the middle, falls away in pitch"""
    m=int(d*SR);u=np.linspace(-1,1,m);a=(1/(1+(u*3.2)**2))**1.25;z=nz(d);lo=flt(z,(50,420),'band');hi=flt(z,(700,5200),'band');wn=flt(z,(1500,2600),'band');f=620*(1-.22*np.tanh(u*4));w=np.sin(2*np.pi*np.cumsum(f)/SR)*.05;y=lo*1.5+hi*(a**1.6)[:,None]*.9+wn*(a**2.5)[:,None]*.5+w[:,None]*a[:,None]
    p=np.clip(.5+.45*pn*u,0,1);y=nrm(y*a[:,None])*np.stack([np.sqrt(1-p),np.sqrt(p)],1)*1.25;put(fx,wet(y.astype(f4),BIG,.18),t-d/2,v)
def boots(t,d,v=.3,p=1/1.9):
    """many boots on the road, one beat"""
    k=0
    while k*p<d:
        y=np.zeros((int(.24*SR),2),f4)
        for q in range(7):z=nz(.11);e=np.exp(-np.arange(len(z))/SR*55)[:,None].astype(f4);j=int(rng.uniform(0,.016)*SR);y[j:j+len(z)]+=(flt(z,(120,900),'band')+.35*flt(z,(1400,5200),'band'))*e*rng.uniform(.5,1)
        a=min(1,(k*p+.25)/.8)*min(1,(d-k*p)/.8);put(fx,wet(nrm(y),HALL,.20),t+k*p,v*a*(1 if k%2==0 else .84));k+=1
def metro(t,d,v=.3):
    y=flt(nz(d),(60,520),'band');m=np.arange(len(y))/SR;f=np.interp(m,[0,d*.6,d],[180,420,160]);w=np.sin(2*np.pi*np.cumsum(f)/SR)+.5*np.sin(2*np.pi*np.cumsum(f*2.01)/SR);put(fx,(nrm(y)+.10*w[:,None].astype(f4))*env(d,[(0,0),(.25,1),(.75,1),(1,0)]),t,v);k=.2
    while k<d-.3:
        for q in(0,.10):u=flt(nz(.09),(200,2400),'band')*env(.09,[(0,1),(.2,.3),(1,0)]);put(fx,nrm(u),t+k+q,v*.35)
        k+=.55
def cheer(t,d,v=.2):
    y=sum(flt(nz(d),(a,b),'band')*(1+.5*np.sin(np.arange(int(d*SR))/SR*w+p))[:,None].astype(f4) for a,b,w,p in((420,900,5.1,0),(900,1700,6.3,1),(1700,3200,7.7,2)));cl=np.zeros((int(d*SR),2),f4)
    for q in range(int(d*120)):j=int(rng.uniform(0,len(cl)-1300));cl[j:j+1200]+=rng.normal(size=(1200,1)).astype(f4)*np.exp(-np.arange(1200)/160)[:,None].astype(f4)*rng.uniform(.1,1,(1,2)).astype(f4)
    put(fx,wet((nrm(y)*.6+nrm(flt(cl,(700,6000),'band'))*.55)*env(d,[(0,0),(.22,1),(.6,.8),(1,0)]),HALL,.25),t,v)
def birds(t,d,v=.06):
    k=t
    while k<t+d:
        f=rng.uniform(2300,4200);n_=rng.integers(2,5)
        for q in range(n_):x=np.arange(int(.09*SR))/SR;y=np.sin(2*np.pi*(f*x+rng.uniform(-6000,7000)*x*x))*np.sin(np.pi*x/.09)**2;s=rng.uniform(.2,1);put(fx,np.stack([y*s,y*(1.2-s)],1).astype(f4),k+q*.13,v*rng.uniform(.4,1))
        k+=rng.uniform(.5,1.6)
S=lambda n,a:[swish(A(n,x),.5) for x in a]
T=lambda n,a,v=.14:[tring(A(n,x),v) for x in a]
# 1
crowd(0,5.6,.16);boots(.1,4.9,.34);cheer(.2,3.5,.13);swish(A(1,4.3),.9,1.1,900);tring(A(1,8.5),.15);S(1,(10.45,18.9,20.45,21.95,25.4));wind(A(1,10.4),8.4,.12,360);riser(A(1,18.3),2,.7);boom(A(1,18.3),.9);crowd(A(1,20.3),5,.10);metro(A(1,25.3),2.0,.26);jet(A(1,28.6),4.4,.85);riser(A(1,27.15),1.8,.6);boom(A(1,27.15),.7)
gun(ST[0]+.05,.9);jet(ST[0]+2.3,3.6,.34,-1);cheer(ST[0]+.3,3.3,.16)
# 2
flap(A(2,-.3),3.4,.16);h=A(2,2.85);[(swish(h+x,.6,.6),slam(h+x+.55,.26)) for x in(.1,5.2)];swish(h+4.7,.4);tring(h+5.05,.14);river(A(2,10.7),19.2,.13);wind(A(2,10.7),19,.10,380);crowd(A(2,17.6),11.8,.13);fire(A(2,17.6),12,.05);boom(A(2,19.55),.9);cheer(A(2,20.2),4.0,.20);h=A(2,29.9);swish(h,.5);[tick(h+.5+.23*i,.15,1500+20*i) for i in range(17)];swish(h+8.3,.5,1.5,900);boom(h+10.35,.6);tring(h+10.4,.14)
# 3
bell(A(3,.3),196,.12,7);crowd(A(3,-.2),11.3,.045);swish(A(3,6.1),.4);h=A(3,11.4);clock(h,3.9,.15,.25);ding(h+2.5,.18);crowd(A(3,15.2),4.4,.05);[gun(A(3,19.9+i/9*1.0)+rng.uniform(-.02,.02),.62*(1 if i%3==0 else .6)) for i in range(0,31,2)];wind(A(3,19.7),4.5,.10)
# 4
horses(A(4,-.3),9.0,.36);crowd(A(4,-.2),8.8,.13);metal(A(4,1.4),.06);S(4,(8.35,19.8,28.6,33.0,36.3));boom(A(4,11.5),.5);tring(A(4,17.9),.14);boots(A(4,19.7),8.9,.30);crowd(A(4,19.7),8.9,.15);cheer(A(4,22.3),3.2,.10);wind(A(4,28.5),7.6,.14,380);boom(A(4,33.05),.5);boom(A(4,42.3),.7)
# 5
h=A(5,0);[(swish(h+x,.5),slam(h+x+.3,.16)) for x in(1.0,4.9,8.0)];ding(h+4.1,.2);h=A(5,11.3);[tick(h+.2+.12*i,.15,1300+60*i) for i in range(15)];boom(h+4.2,.6);tring(h+4.25,.2);crowd(A(5,17.3),7,.15);cheer(A(5,17.6),3.6,.15);boots(A(5,17.6),6.2,.10,.6)
# 6
birds(A(6,0),3.4,.05);h=A(6,3.4);swish(h+.1,.6);swish(h+4.5,.6);[[tick(h+t0+.03*i,.07,1700+40*i,.03) for i in range(10)] for t0 in(6.7,10.2,12.6)];[(tring(h+x,.15),thump and boom(h+x,.22)) for x in(8.3,11.3,13.6)];boom(h+15.7,.5);h=A(6,21.45);[tick(h+4.4+.05*i,.10,2100,.03) for i in range(22)];clock(h+2.4,6.2,.13,.22);swish(h+8.2,.8,2.0,1500);boom(h+8.95,.9)
# 7
h=A(7,0);clock(h+.2,4.7,.15,.25);boom(h+1.5,.5);ding(h+6.0,.22);riser(h+9.0,1.8,.4);slam(h+9.0,.45);h=A(7,10.25);swish(h,.6);[tick(h+x+.05*i,.10,2300,.03) for x in(2.2,3.0) for i in range(7)];tick(h+5.3,.3,1200,.08);ding(h+5.75,.28);S(7,(10.45,16.95,20.95));ding(h+10.8,.16);birds(A(7,24.4),5.3,.05);crowd(A(7,24.3),5.5,.07)
# 8
h=A(8,0);[(swish(h+x,.5),slam(h+x+.3,.18),tring(h+x+.35,.13)) for x in(2.2,3.2,4.6,6.5)];wind(A(8,9.0),13.8,.10,400);[(tick(A(8,x),.24,1500,.08),tring(A(8,x+.03),.08)) for x in(12.2,13.1,14.1,15.1,16.9,18.9)];h=A(8,22.75);swish(h,.5);[swish(h+x,.3) for x in(2.0,4.3,8.4)];ding(h+3.3,.2);boom(h+5.7,.5);riser(h+11.45,1.2,.5);slam(h+11.5,.85)
# 9
crowd(A(9,-.3),7.6,.10);wind(A(9,-.3),7.4,.08);tring(A(9,6.35),.2);boots(A(9,7.2),7.9,.36);crowd(A(9,7.2),7.9,.14);S(9,(7.3,12.25,13.05,13.95,15.2,20.0));tring(A(9,15.9),.16);crowd(A(9,20.9),11.6,.19);cheer(A(9,21.2),3.5,.10);fire(A(9,28.0),4.5,.06)
# 10
birds(A(10,-.2),5,.08);wind(A(10,-.3),5,.10,330);crowd(A(10,4.6),7.5,.11);metro(A(10,6.0),5.9,.36);ding(A(10,10.9),.24);wind(A(10,12.2),8.4,.10,400);[tring(A(10,x),.13) for x in(13.0,14.2)];river(A(10,20.3),13.8,.08);h=A(10,20.5);[(tick(h+x,.18,1300+70*i),drop(h+x,.10)) for i,x in enumerate((.1,.8,1.5,2.2,3.0,6.9,7.7,8.4,9.1,9.8))];[ding(h+x,.22) for x in(5.3,12.2)];boom(A(10,34.3),.5);steps(A(10,34.6),3.0,.16,.42)
# 11
creak(A(11,0),1.3,.16,90,130);crowd(A(11,-.2),7.8,.20);steps(A(11,.5),6.5,.12,.5);metal(A(11,.5),.08);h=A(11,7.5);swish(h,.5)
BT=[3.23, 5.43, 6.03, 7.13, 8.03, 8.83, 9.63, 10.43, 11.13, 11.93, 12.83]
[(slam(h+x,.24),tick(h+x,.22,420,.10)) for x in BT];boom(A(11,20.9),.6);ding(A(11,22.5),.24);crowd(A(11,22),5,.06)
# 12
gust(A(12,-.3),10.4,.30);crowd(A(12,6.0),3.8,.08);h=A(12,9.7);[(swish(h+x,.4),tick(h+x+.1,.2,900,.07)) for x in(0,.7,1.5,4.0)];swish(h+7.8,.5);[tick(h+9.9+.1*i,.09,3000,.03) for i in range(13)]
# 13
wind(A(13,-.3),8.6,.20,340);birds(A(13,4.2),3.8,.03);boots(A(13,7.9),17.1,.40);wind(A(13,7.8),17,.10,340);S(13,(7.9,16.1,21.1,25.1));crowd(A(13,24.9),4.2,.16);cheer(A(13,25.2),3.8,.12)
# 21
t_=ST[21];boots(t_-.1,12.0,.60,.5);crowd(t_,12,.12);[swish(t_+i,.35,.35,2200) for i in range(1,9)];jet(t_+8.9,4.0,.85);cheer(t_+8.0,4.4,.30);horses(t_+3,1.1,.18);horses(t_+5,1.1,.2);bikes_=None
# 14
wind(A(14,-.3),6.8,.13,360);fire(A(14,-.3),6.6,.09);horses(A(14,6.1),5.4,.34);metal(A(14,7.2),.05);flap(A(14,11.0),4.0,.24);crowd(A(14,11.0),3.9,.10);gun(A(14,14.65),.95)
h=A(14,14.6);[gun(h+5.2+6.6*i/20,.80*(1 if i in(0,20) else .74+.1*rng.random()),.25) for i in range(21)];cheer(A(14,27.0),4.6,.14)
# 15
heli(A(15,-1.7),9.4,.40);sparkle(A(15,1.6),4.6,.03);crowd(A(15,-.3),31.5,.16);cheer(A(15,1.0),4.5,.14);boots(A(15,7.2),11.0,.42);S(15,(7.25,10.9,12.7,14.45,17.75,21.0));horses(A(15,17.8),3.4,.20);cheer(A(15,21.1),5.5,.20);cheer(A(15,27.5),3.8,.14)
# 16
def bikes(t,d,v=.3):
    m=np.arange(int(d*SR))/SR;y=np.zeros((len(m),2),f4)
    for f0,pn in((27,.3),(31,.6),(35,.8),(29,.45)):
        f=f0*(1+.05*np.sin(m*1.3+f0));ph=np.mod(np.cumsum(f)/SR,1);s=(np.exp(-ph*9)*np.sin(2*np.pi*ph*3.1)).astype(f4);y+=np.stack([s*(1-pn),s*pn],1)
    y=flt(y,(40,900),'band');put(fx,nrm(y+.15*flt(nz(d),(90,700),'band'))*env(d,[(0,0),(.25,1),(.7,1),(1,0)]),t,v)
bikes(A(16,-.4),4.6,.42);cheer(A(16,.6),3.3,.20);crowd(A(16,-.3),18,.13);riser(A(16,6.65),2.6,.8);heli(A(16,6.2),4.2,.42);jet(A(16,5.6),4.6,.75);jet(A(16,10.6),3.0,.9);jet(A(16,11.6),3.0,.75,-1);jet(A(16,12.6),2.8,.85);heli(A(16,12.7),2.9,.30);cheer(A(16,14.0),3.6,.30);boom(A(16,14.05),.6);wind(A(16,21.4),8.4,.12,400);boots(A(16,21.8),6.0,.12);crowd(A(16,29.7),6.5,.16);steps(A(16,32),3,.10,.5);metro(A(16,33.6),2.8,.22)
# 17
birds(A(17,-.2),7,.05);wind(A(17,-.3),8.6,.08);boom(A(17,7.0),.4);wind(A(17,8.2),9.2,.14,340);crowd(A(17,13.4),4,.06);S(17,(8.3,17.35,19.85,22.95));boots(A(17,17.4),3.0,.26);crowd(A(17,17.3),15,.09);riser(A(17,26.0),2.4,.7);boom(A(17,26.0),.8);sparkle(A(17,26.0),4.5,.06);cheer(A(17,26.4),5.0,.26)
# 18
h=A(18,0);[(swish(h+x,.5),slam(h+x+.35,.17)) for x in(2.5,4.6,7.0,7.25)];boom(h+5.9,.4);tring(h+8.9,.16);boots(A(18,10.2),5,.28);S(18,(10.3,15.25,17.8,19.5,21.1,23.0,25.8));birds(A(18,15.3),6,.05);crowd(A(18,21.0),2.2,.16);fire(A(18,23),2.8,.05);crowd(A(18,23),2.8,.13);metro(A(18,25.5),3.6,.26)
# 19
h=A(19,0);boom(h+1.5,.5);[(swish(h+x,.8,.5,1600),slam(h+x+.28,.36),tick(h+x+.3,.2,420,.12)) for x in(6.2,9.3,13.0,16.2,19.6)];boom(h+23.4,.4);ding(h+4.2,.16)
# 20
boots(A(20,.2),5.4,.16);crowd(A(20,-.2),9.6,.14);cheer(A(20,5.6),3.8,.16);swish(A(20,9.3),.7,1.0,900);tring(A(20,10.9),.16);birds(A(20,12.2),4.4,.05);S(20,(5.5,12.3,16.6,22.1));boots(A(20,16.6),5.6,.36);flap(A(20,22.0),3.6,.18);ding(A(20,22.4),.3);jet(A(20,24.9),4.6,.7);gun(A(20,24.25),.9);cheer(A(20,24.4),6,.26);wind(A(20,26),14,.06,330)
print('fx',rms(fx),flush=True)
# ---- narrator
nar=np.zeros((NS,2),f4);CH='highpass=f=62,equalizer=f=125:t=q:w=.9:g=3,equalizer=f=330:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,treble=g=1.2:f=9000,acompressor=threshold=-24dB:ratio=3:attack=6:release=140:makeup=5dB'
WET={3:.09,13:.08,20:.07}
for n in range(1,21):
    y=load(f'{VP}/f{n}.wav',CH);g=np.abs(y).max(1);act=g>db(-38);y*=db(-17.5)/np.sqrt((y[act]**2).mean());y=np.tanh(y*1.2)/1.2;y=np.concatenate([y,np.zeros((int(1.3*SR),2),f4)]);y=wet(y,ROOM,.10);y=wet(y,HALL,WET.get(n,.045));put(nar,y,A(n))
print('nar',rms(nar),flush=True)
def envl(x,a=.05,r=.45,th=.02):
    h=480;e=np.sqrt((x[:len(x)//h*h]**2).mean(1).reshape(-1,h).mean(1));o=np.zeros_like(e);c=0;ka,kr=1-np.exp(-.01/a),1-np.exp(-.01/r)
    for i,v in enumerate(np.clip((e-th*.4)/(th*2.2),0,1)):c+=(v-c)*(ka if v>c else kr);o[i]=c
    return np.interp(np.arange(len(x))/h,np.arange(len(o))+.5,o).astype(f4)[:,None]
HERO={1:1.45,0:1.15,2:1.35,3:1.4,4:1.45,9:1.3,13:1.5,21:1.5,14:1.5,15:1.6,16:1.6,17:1.5,18:1.25,20:1.5}
hg=np.ones(NS,f4)
for n_ in ORDER:hg[int(ST[n_]*SR):int(END(n_)*SR)]=HERO.get(n_,1.2)
hg=sosfilt(butter(1,2,'low',fs=SR,output='sos'),hg).astype(f4);hg[:SR//2]=hg[SR];mus*=hg[:,None]
en=envl(nar);mus*=(1-.62*en);fx*=(1-.42*en)
def hush(t0,t1,g,a=.3,r=.05):
    e=np.ones(NS,f4);i,j=int(t0*SR),int(t1*SR);e[i:j]=g;k=int(a*SR);e[max(0,i-k):i]=np.linspace(1,g,min(k,i));k=int(r*SR);e[j:j+k]=np.linspace(g,1,k);return e[:,None]
q=hush(A(1,9.9),A(1,10.45),.2,.3,.04)*hush(A(2,19.1),A(2,19.5),.2,.2,.02)*hush(A(14,18.9),A(14,19.4),.5,.3,.3)*hush(A(16,6.2),A(16,6.6),.25,.2,.02)*hush(A(17,25.4),A(17,25.95),.3,.3,.02)*hush(A(20,23.9),A(20,24.2),.35,.1,.02);mus*=q;fx*=np.maximum(q,.5)
sp=en[:,0]>.6;d_=lambda x:20*np.log10(np.sqrt((x[sp]**2).mean())+1e-9);print('in speech dB: voice',d_(nar*1.1),'music',d_(mus*1.10),'fx',d_(fx*.76))
for n_ in ORDER:   # PARTDB keep the voice at least 6.5 dB over the music in every part
    a_,b_=int(ST[n_]*SR),int(END(n_)*SR);s_=sp[a_:b_]
    if s_.sum()<SR:continue
    g_=d_2=20*np.log10(np.sqrt((nar[a_:b_][s_]**2).mean())*1.1)-20*np.log10(np.sqrt((mus[a_:b_][s_]**2).mean())*1.1)
    k_=min(1,10**((g_-6.5)/20));mus[a_:b_]*=(1-(1-k_)*np.clip(en[a_:b_]*1.3,0,1)).astype(f4);print('part',n_,'voice over music %.1f dB'%g_,'duck more %.2f'%k_)
ga=np.ones(NS,f4)
for a_,b_ in((ST[0],END(0)),(A(20,25.4),DUR)):ga*=1-.24*np.interp(np.arange(NS)/SR,[a_-.1,a_+.05,b_-.1,b_+.1],[0,1,1,0]).astype(f4)
out=(mus*1.10+fx*.76)*(ga*(1-.15*np.interp(np.arange(NS)/SR,[ST[21]-.05,ST[21],END(21)-.2,END(21)],[0,1,1,0])).astype(f4))[:,None]+nar*1.1;k=int(2.6*SR);out[-k:]*=np.linspace(1,0,k)[:,None].astype(f4)**1.4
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
