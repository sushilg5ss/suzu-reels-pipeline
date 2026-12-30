import numpy as np,subprocess,soundfile as sf
from scipy.signal import oaconvolve,butter,sosfilt
import tl
from tl import AT,DUR,S,L as LN,TEMPO
SR=48000;NS=int(round(DUR*SR));rng=np.random.default_rng(5);f4=np.float32;VP='/home/claude/kh/vo';AS='/home/claude/rp/assets/sfx'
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
mus=np.zeros((NS,2),f4);G=dict(low=2.0,str=1.75,solo=3,perc=1.9,brass=1.25,choir=1.6,bell=1.6,ost=2.6,tan=.85,ban=.34,sar=.36,om=.85,rit=.46);W_=dict(low=.22,str=.5,solo=.6,perc=.35,brass=.5,choir=.75,bell=.7,ost=.32,tan=.25,ban=.75,sar=.7,om=.7,rit=.45)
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

a=AT
def rainy(t,d,v=.14):
    y=flt(nz(d),(1200,7500),'band');k=np.zeros_like(y)
    for q in range(int(d*42)):
        j=int(rng.uniform(0,len(y)-700));k[j:j+500]+=rng.normal(size=(500,1)).astype(f4)*np.exp(-np.arange(500)/45)[:,None]*rng.uniform(.2,1.2)
    put(fx,nrm(y*.5+flt(k,900,'high'))*env(d,[(0,0),(.1,1),(.9,1),(1,0)]),t,v)
def anklet(t,v=.5,near=1.):
    x=np.arange(int(.42*SR))/SR;y=np.zeros((len(x),2))
    for q in range(11):z=rng.uniform(0,.05);f=rng.uniform(3600,7800);e=np.sin(2*np.pi*f*x)*np.exp(-np.maximum(0,x-z)*rng.uniform(16,34))*(x>z);p=rng.uniform(.3,1);y+=np.stack([e*p,e*(1.3-p)],1)
    put(fx,wet(np.concatenate([y/6,np.zeros((SR*2,2))]).astype(f4),BIG,.9/near),t,v);put(fx,thump(.5,70,.18),t,v*.5)
def breath(t,d=1.7,v=.3,inn=True):
    y=flt(nz(d),(500,2600),'band')+.6*flt(nz(d),(2600,6800),'band');e=env(d,[(0,0),(.55,1),(.9,.5),(1,0)] if inn else [(0,0),(.15,1),(.5,.4),(1,0)]);put(fx,wet(nrm(y)*e,ROOM,.3),t,v)
def whisper(t,d,v=.12):
    """many mouths, no words"""
    o=np.zeros((int(d*SR),2),f4)
    for q in range(int(d*9)):
        L_=rng.uniform(.10,.30);c=rng.choice([700,1100,1700,2400,3600]);y=flt(rng.normal(size=(int(L_*SR),1)).astype(f4),(c*.7,c*1.5),'band')*np.hanning(int(L_*SR))[:,None];i_=int(rng.uniform(0,len(o)-len(y)));p=rng.uniform(0,1);o[i_:i_+len(y)]+=nrm(y)*np.array([[p,1-p]],f4)
    put(fx,wet(nrm(o)*env(d,[(0,0),(.4,1),(.85,.9),(1,0)]),BIG,.5),t,v)
def birds(t,d,v=.05):
    for q in range(int(d*1.5)):
        x=np.arange(int(rng.uniform(.08,.2)*SR))/SR;f=rng.uniform(2200,4300);y=np.sin(2*np.pi*(f*x+rng.uniform(-3000,3000)*x*x))*np.hanning(len(x));T0=t+rng.uniform(0,d-.6)
        for r in range(rng.integers(2,5)):put(fx,wet(np.concatenate([np.stack([y,y],1),np.zeros((SR,2))]).astype(f4),HALL,.6),T0+r*.17,v*rng.uniform(.4,1))
def sneeze(t,v=.5):
    d=.42;y=flt(nz(d),(300,4200),'band')*env(d,[(0,0),(.05,1),(.3,.5),(1,0)]);x=np.arange(len(y))/SR;y=nrm(y)+.5*(np.sign(np.sin(2*np.pi*(210*x-120*x*x)))*np.exp(-x*9))[:,None].astype(f4)*.5;put(fx,wet(flt(y.astype(f4),4200,'low'),ROOM,.4),t,v)
def moo(t,v=.2):x=np.linspace(0,1,int(1.5*SR));f=105+35*np.sin(np.pi*x);ph=np.cumsum(f)/SR*2*np.pi;y=sum(np.sin(h*ph)/h for h in range(1,12));y=flt(y.astype(f4),(130,900),'band')*np.sin(np.pi*x)**.7;put(fx,wet(np.stack([nrm(y)]*2,1).astype(f4),HALL,.4),t,v)
def under(t,d,v=.3):y=flt(nz(d),(30,140),'band');put(fx,nrm(y)*env(d,[(0,0),(.25,1),(.8,1),(1,0)]),t,v)
# hook
wind(0,11,.30,330);swish(a['take']+3.0,.22,.8,900);under(a['ridge'],4.6,.16);breath(a['eyes0']+.2,1.5,.22);boom(a['eyes0']+1.95,1.);bird_=birds(a['oxen0'],2.6,.05);whisper(a['play0']+.2,2.5,.10);steps(a['run0'],2.8,.32,.27);breath(a['run0']+.2,.9,.34,False);breath(a['run0']+1.3,.9,.34,False);wind(a['turn']-.2,6.6,.36,360);flap(a['turn'],5,.24)
riser(a['title']+.62,2.0,1.);boom(a['title']+.62,1.2,4);river(a['title'],7.4,.12);thunder(a['title']+.75,.4);wind(a['title']+2,5.4,.2)
# village
wind(a['land'],5.2,.22,380);birds(a['land'],9,.06);river(a['vil'],5,.07);moo(a['vil']+2.2,.12);fire(a['ma'],2.2,.12);birds(a['jee'],2.2,.05);fire(a['king1'],3.8,.09);birds(a['lip1'],6,.05);rainy(a['rain'],3.4,.30);thunder(a['rain']+.7,.42);rainy(a['patra'],6.5,.16);fire(a['patra'],6.4,.07);river(a['sob1'],4.7,.10);crowd(a['sob1'],4.6,.05);wind(a['way'],11.4,.36,330);under(a['way'],11,.2);boom(a['khait']+.42,.7)
# omen
creak(a['thr']+.1,1.4,.16,110,150);birds(a['thr'],2.8,.05);sneeze(a['goat1']+.28,.7);breath(a['goat2']+.2,1.6,.12);wind(a['goat2'],3.6,.16);river(a['mdial'],7.2,.05);steps(a['leave'],5.2,.16,.66);birds(a['leave'],5,.06);wind(a['leave'],5.2,.10)
# nine notes: sound leaves the world step by step
birds(a['for'],7.5,.08);steps(a['for'],5.2,.18,.58);wind(a['for'],5.4,.16,420);wind(a['mead'],9.2,.14,480);steps(a['mead'],6.2,.10,.62);birds(a['mead'],5.4,.07);birds(a['play1'],2.8,.0) ;wind(a['play1']-.2,3.1,.16,500)
river(a['fall']-.2,3.3,.42);[drop(a['fall']+x,.16) for x in(3.2,3.9,5.0)];heart(a['lip2']+.2,a['lip2']+4.2,.95,.5);whisper(a['lip2']+1,3.4,.10);whisper(a['nine1'],3.8,.22);boom(a['nine1']+1.95,.6);breath(a['eyes1']+.1,1.45,.40);boom(a['eyes1']+1.55,1.1);whisper(a['eyes1']+2.0,3.4,.12)
# aachari
wind(a['sis'],7.4,.2,300);[anklet(a['sis']+.5+k*.92,.16) for k in range(7)];whisper(a['sis']+3.4,4,.10);under(a['circ'],3.7,.3);wind(a['circ'],3.7,.18);boom(a['name']+1.7,.9);wind(a['talk'],6.9,.12,330)
heart(a['hand1'],a['bre'],.72,.62);breath(a['hand1']+.4,1.0,.30,False);breath(a['hand1']+1.8,1.0,.30,False);whisper(a['ear'],1.4,.34);swish(a['bli']+.02,.5);breath(a['bre']+.2,3.0,.46);breath(a['bre']+3.1,2.7,.52);heart(a['bre'],a['bre']+3.4,.95,.50);heart(a['bre']+3.7,a['bre']+5.6,1.4,.40)
thunder(a['bell']-.02,1.0);boom(a['bell']+.02,1.1);[bell(a['bell']+x,440,.42,5) for x in(.28,.95,1.6,2.35,3.2)];thunder(a['bell']+3.55,.8);wind(a['bell'],4.7,.4,420);fire(a['bell'],4.6,.14);swish(a['back']+.1,.8,1.8,700);wind(a['back'],2.9,.4)
# promise
wind(a['p1'],12,.12,330);heart(a['p1'],a['p4'],1.0,.30);steps(a['run'],3.7,.42,.26);[breath(a['run']+x,.8,.36,False) for x in(.1,1.0,1.9,2.8)];wind(a['run'],6.8,.24)
# countdown
fire(a['hea'],10.6,.20);crowd(a['hea'],8.6,.10)
for k in('n5','n3','n1'):boom(a[k]+.08,1.);drop(a[k]+.12,.4);bubbles(a[k]+.3,2.2,.05)
wind(a['pri'],10.6,.18,330);[anklet(a['pri']+x,v) for x,v in((.15,.10),(.75,.13),(1.35,.17),(1.95,.23),(2.55,.30))];creak(a['door']-.1,1.1,.5,80,130);swish(a['door']+1.2,.5,1.6,500);under(a['door'],4.3,.24);[drop(a['pri2']+x,.16) for x in(.7,1.9)]
fire(a['thw'],3.5,.34);swish(a['thw']+1.0,.4);puff(a['thw']+1.5,.7);fire(a['brn'],2.4,.55);birds(a['pil'],3,.04);breath(a['pil2']+.1,.8,.4)
wind(a['sha'],7,.16,300);creak(a['sha']+3.6,1.6,.2,60,80);heart(a['sha']+2,a['sha']+7,.9,.42)
for i,x in enumerate((.55,1.0,1.45,1.9,2.35,2.8,3.25,3.7,4.15)):anklet(a['fee']+x,.34+.045*i,2.2)
under(a['fee'],7,.26);breath(a['fee']+5.0,1.6,.3)
# the day
river(a['pla'],20,.09);crowd(a['pla'],19,.14);birds(a['pla'],12,.04);[plunge(a['sob']+x,.18) for x in(.3,1.4)];moo(a['plo']+.9,.22);[plunge(a['plo']+x,.20) for x in(.2,1.0,1.9,2.9,3.9,4.9,5.8,7.2,8.3,9.7)];rainy(a['dru']+.62,4.0,.10);wind(a['dru']+.7,10.3,.10,300)
bubbles(a['ris']+.8,5.6,.34);whisper(a['ris']+1.6,4.9,.30);under(a['ris'],6.4,.34);[drop(a['ris']+x,.3) for x in(1.2,2.0,2.9)];riser(a['tim'],3.0,.9);under(a['tim'],6,.10)
plunge(a['ank']+3.3,.5);bubbles(a['ank'],4.7,.4);boom(a['ank']+3.5,.8);moo(a['blk2']+.4,.4);under(a['blk2'],2.7,.4);boom(a['whi']+1.2,1.3,4);river(a['whi'],5.4,.46);under(a['whi'],5.3,.6);thunder(a['whi']+1.3,.8);crowd(a['whi']+1.4,3.6,.20)
river(a['snk'],7.6,.14);bubbles(a['snk'],7.8,.5);under(a['snk'],7.8,.3);moo(a['snk']+2.2,.24);[drop(a['emp']+x,.34) for x in(1.9,4.4,7.4)];wind(a['emp']+1.4,8.2,.10,330)
# the god
wind(a['alo'],9.8,.18,330);fire(a['alo'],9.6,.08);puff(a['lmp']+2.1,.6);fire(a['lmp']+2.1,2.6,.3);breath(a['lmp']+1.2,1.3,.2);fire(a['kng'],4.7,.10);whisper(a['kng']+1.6,3,.08);bell(a['shr']+.4,440,.30,5);bell(a['shr']+1.6,440,.22,5);fire(a['shr'],4.4,.10);birds(a['shr'],4,.03);fire(a['dan'],8.2,.34);crowd(a['dan'],8.2,.34);wind(a['q1'],12,.14,330);whisper(a['q1'],3,.10);boom(a['q3']+2.6,.5);bubbles(a['q3']+2.4,2.2,.16)
# today
wind(a['khn'],10.4,.34,430);steps(a['trk'],6.4,.20,.62);bell(a['trk']+.7,523,.10,4);bell(a['trk']+3.6,523,.08,4);steps(a['now'],7.2,.22,.60);wind(a['now'],7.4,.28,360);[anklet(a['now']+x,.16) for x in(3.3,4.2,5.1,6.0)];under(a['now']+3,4.4,.24);wind(a['end'],7.2,.16,300);breath(a['end']+2.5,1.7,.24);wind(a['card']+.5,12.4,.12,330)

print('fx',rms(fx),flush=True)
nar=np.zeros((NS,2),f4);own=np.zeros((NS,2),f4);CH='highpass=f=70,equalizer=f=150:t=q:w=.9:g=2.5,equalizer=f=330:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,treble=g=1.5:f=9000,acompressor=threshold=-26dB:ratio=3.2:attack=5:release=140:makeup=5dB'
RAW={f:load(f'{VP}/{f}.mp3',CH) for f in 'abcdefghz'};SCALE={}
for f,y in RAW.items():g=np.abs(y).max(1);act=g>db(-38);SCALE[f]=db(-17.5)/np.sqrt((y[act]**2).mean())
def tempo(y,k):
    p=subprocess.run(['ffmpeg','-v','error','-f','f32le','-ac','2','-ar',str(SR),'-i','-','-af',f'atempo={k}','-f','f32le','-'],input=y.astype(f4).tobytes(),capture_output=True,check=True).stdout;return np.frombuffer(p,f4).reshape(-1,2).copy()
SPOKEN={'k1','k2','k3','k4','k5','k7','k6'}
for q in S:
    for n,o in q['say']:
        f,x0,x1=LN[n];y=RAW[f][int(max(0,x0-.02)*SR):int(x1*SR)].copy()*SCALE[f];k=int(.02*SR);y[:k]*=np.linspace(0,1,k)[:,None];k=int(.05*SR);y[-k:]*=np.linspace(1,0,k)[:,None]
        if n in TEMPO:y=tempo(y,TEMPO[n])
        y=np.tanh(y*1.2)/1.2;y=np.concatenate([y,np.zeros((int(2.2*SR),2),f4)])
        if n in SPOKEN or n in('h8','c6','d9','e10'):                    # her voice in the open: a breath of it comes first
            r=wet(y,BIG,.34);rev=oaconvolve(y[::-1],BIG,axes=0)[:len(y)][::-1].astype(f4);r=r+rev*.16
        else:r=wet(wet(y,ROOM,.12),HALL,.07)
        put(nar,r.astype(f4),q['t']+o)
    if q['own']:
        y=load(tl.__file__.replace('tl.py','')+f"c/{q['clip']}.mp4",'highpass=f=90,lowpass=f=9000,afftdn=nr=10:nf=-42,acompressor=threshold=-24dB:ratio=2.6:attack=6:release=150:makeup=3dB');m=np.ones(len(y),f4)
        for b,e in q.get('mute',()):m[int(max(0,b)*SR):int(max(0,e)*SR)]=0
        m=np.convolve(m,np.ones(1200)/1200,'same').astype(f4);y=y*m[:,None];y=y[int(q['a']*SR):int((q['a']+q['dur'])*SR)];g=np.abs(y).max(1);act=g>db(-30);y*=db(-17.0)/np.sqrt((y[act]**2).mean()+1e-9)
        gate=np.convolve((np.abs(y).max(1)>db(-34)).astype(f4),np.ones(9600)/9600,'same');y*=np.clip(gate*6,.12,1)[:,None].astype(f4);k=int(.12*SR);y[:k]*=np.linspace(0,1,k)[:,None];y[-k:]*=np.linspace(1,0,k)[:,None]
        put(own,wet(np.concatenate([np.tanh(y),np.zeros((SR,2),f4)]),HALL,.10),q['t'])
nar+=own;print('nar',rms(nar),flush=True)
def envl(x,a=.05,r=.45,th=.02):
    h=480;e=np.sqrt((x[:len(x)//h*h]**2).mean(1).reshape(-1,h).mean(1));o=np.zeros_like(e);c=0;ka,kr=1-np.exp(-.01/a),1-np.exp(-.01/r)
    for i,v in enumerate(np.clip((e-th*.4)/(th*2.2),0,1)):c+=(v-c)*(ka if v>c else kr);o[i]=c
    return np.interp(np.arange(len(x))/h,np.arange(len(o))+.5,o).astype(f4)[:,None]
en=envl(nar);mus*=(1-.72*en);fx*=(1-.56*en)
def hush(t0,t1,g,a=.3,r=.05):
    e=np.ones(NS,f4);i,j=int(t0*SR),int(t1*SR);e[i:j]=g;k=int(a*SR);e[max(0,i-k):i]=np.linspace(1,g,min(k,i));k=int(r*SR);e[j:j+k]=np.linspace(g,1,k);return e[:,None]
q=hush(a['eyes0']+1.55,a['eyes0']+1.92,.10,.25,.01)*hush(a['mead2']+.1,a['mead2']+2.3,.0,.5,.8)*hush(a['eyes1']+1.2,a['eyes1']+1.52,.12,.2,.01)*hush(a['bell']-.32,a['bell']-.02,.05,.1,.01)*hush(a['pil2']-.4,a['pil2']+.08,.1,.3,.01)*hush(a['dru']+.66,a['dru']+4.4,.55,.02,.6)*hush(a['tim']+.05,a['tim']+5.6,.5,.03,.3)*hush(a['emp']+.6,a['emp']+7.4,.6,1.,1.)*hush(a['blk9']-.15,a['blk9']+.3,.0,.05,.02);mus*=q;fx*=np.maximum(q,.0)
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
