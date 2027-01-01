import numpy as np,subprocess,soundfile as sf
from scipy.signal import oaconvolve,butter,sosfilt
A=lambda x:x+.3
DUR=94.3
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
S=lambda a,v=.5:[swish(A(x),v) for x in a]
crowd(0,4.2,.16);boots(0,3.9,.40,.47);cheer(0,2.6,.14);jet(1.2,3.4,.45);riser(A(2.75),1.2,.6);slam(A(2.9),.75);S((4.05,5.5,10.0,15.75,34.35,41.15,46.15,53.9,58.65,61.8,75.9,82.75),.7);horses(A(4.0),2.0,.20);crowd(A(4.0),6,.10);wind(A(5.5),4.5,.12);tring(A(5.9),.14);boom(A(7.6),.5)
h=A(10.0);swish(h+.4,.7);[tick(h+3.1+.05*i,.14,1500+40*i,.03) for i in range(20)];boom(h+4.08,.8);tring(h+4.12,.24);ding(h+4.3,.3)
h=A(15.75);slam(h+1.6,.35);S((19.45,24.6,29.3),.7);[slam(A(x),.24) for x in(20.75,22.75,23.85)];[tick(h+9.9+.045*i,.12,2100,.03) for i in range(22)];swish(h+12.2,.9,1.8,1500);boom(h+12.9,.9);clock(h+14.1,2.0,.18,.16);ding(h+15.9,.34);clock(h+16.4,2.0,.14,.25)
ding(A(35.0),.3);boots(A(36.3),4.9,.46);crowd(A(34.3),11.8,.15);S((36.35,38.95,43.1,44.75),.5);cheer(A(41.2),4.8,.18)
metro(A(46.0),2.4,.42);h=A(46.15);[(swish(h+x,.5),tring(h+x+.3,.13)) for x in(3.45,4.25,5.3,6.05)];metro(h+5.7,2.2,.34)
h=A(53.9);boom(h+.05,.6);ding(h+.2,.28);[(slam(h+x,.34),tick(h+x+.3,.3,420,.12)) for x in(1.6,2.2,2.6,3.2)];boom(h+3.9,.5)
flap(A(58.6),3.3,.34);gun(A(58.7),.7);h=A(61.8);[gun(h+2.75+3.3*i/20,.88*(1 if i in(0,20) else .72+.12*rng.random()),.25) for i in range(21)]
heli(A(68.6),2.2,.40);sparkle(A(68.8),1.3,.05);crowd(A(68.7),7.3,.18);boots(A(70.1),2.9,.5,.44);S((70.15,71.25,72.75,74.55),.5);cheer(A(71.2),4.7,.24);jet(A(73.3),3.0,1.0);jet(A(74.6),2.6,.7,-1)
birds(A(75.8),2,.05);wind(A(75.8),3,.10);riser(A(79.0),1.2,.7);boom(A(79.0),.8);sparkle(A(79.0),2.8,.07);cheer(A(79.2),3.4,.22)
ding(A(86.2),.3);tring(A(86.25),.2);riser(A(88.55),1.2,.6);gun(A(88.55),.9);jet(A(89.0),4.2,.7);cheer(A(88.6),5,.24)
print('fx',rms(fx),flush=True)
# ---- narrator
nar=np.zeros((NS,2),f4);CH='highpass=f=70,equalizer=f=140:t=q:w=.9:g=2.5,equalizer=f=330:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=3,treble=g=1.5:f=9000,acompressor=threshold=-24dB:ratio=3.4:attack=5:release=120:makeup=5dB'
y=load('v.mp3',CH);g=np.abs(y).max(1);act=g>db(-38);y*=db(-17.5)/np.sqrt((y[act]**2).mean());y=np.tanh(y*1.2)/1.2;y=wet(y,ROOM,.08);put(nar,y,.3)
print('nar',rms(nar),flush=True)
def envl(x,a=.05,r=.45,th=.02):
    h=480;e=np.sqrt((x[:len(x)//h*h]**2).mean(1).reshape(-1,h).mean(1));o=np.zeros_like(e);c=0;ka,kr=1-np.exp(-.01/a),1-np.exp(-.01/r)
    for i,v in enumerate(np.clip((e-th*.4)/(th*2.2),0,1)):c+=(v-c)*(ka if v>c else kr);o[i]=c
    return np.interp(np.arange(len(x))/h,np.arange(len(o))+.5,o).astype(f4)[:,None]
mus*=1.35
en=envl(nar);mus*=(1-.62*en);fx*=(1-.58*en)
def hush(t0,t1,g,a=.3,r=.05):
    e=np.ones(NS,f4);i,j=int(t0*SR),int(t1*SR);e[i:j]=g;k=int(a*SR);e[max(0,i-k):i]=np.linspace(1,g,min(k,i));k=int(r*SR);e[j:j+k]=np.linspace(g,1,k);return e[:,None]
q=hush(A(2.4),A(2.72),.25,.2,.02)*hush(A(13.7),A(14.05),.3,.2,.02)*hush(A(78.6),A(78.96),.3,.25,.02);mus*=q;fx*=np.maximum(q,.5)
sp=en[:,0]>.6;d_=lambda x:20*np.log10(np.sqrt((x[sp]**2).mean())+1e-9);print('in speech dB: voice',d_(nar*1.1),'music',d_(mus*1.10),'fx',d_(fx*.76))
for k0 in range(0,90,6):   # voice at least 7 dB over the music, six seconds at a time
    a_,b_=int((k0+.3)*SR),int(min(DUR,k0+6.3)*SR);s_=sp[a_:b_]
    if s_.sum()<SR:continue
    g_=20*np.log10(np.sqrt((nar[a_:b_][s_]**2).mean())/np.sqrt((mus[a_:b_][s_]**2).mean()));k_=min(1,10**((g_-7)/20));mus[a_:b_]*=(1-(1-k_)*np.clip(en[a_:b_]*1.3,0,1)).astype(f4);print(k0,'%.1f'%g_)
ga=np.ones(NS,f4)
out=(mus*1.10+fx*.76)*ga[:,None]+nar*1.1;k=int(1.2*SR);out[-k:]*=np.linspace(1,0,k)[:,None].astype(f4)**1.4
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
