import numpy as np,subprocess,soundfile as sf
from scipy.signal import oaconvolve,butter,sosfilt
from tl import *
SR=48000;NS=int(round(DUR*SR));rng=np.random.default_rng(5);f4=np.float32;VP='/home/claude/rp/youtube/2027-01-01-naga-sadhu/parts';AS='/home/claude/rp/assets/sfx'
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
# 1
fire(A(1,-1.2),1.4,.2);boom(.3,1.0);crowd(A(1,0),4.5,.14);river(A(1,2.1),7,.16);crowd(A(1,2.2),7.2,.2);steps(A(1,3.2),5.5,.12,.31);swish(A(1,7.75),.6);swish(A(1,9.35),.6);fire(A(1,9.35),2.0,.16);riser(A(1,13.5),2.4,.9);ashy(A(1,12.9),2.0,.34);boom(A(1,13.55),.8);wind(A(1,14.0),6,.13,330);[puff(A(1,x),.12) for x in(14.6,15.7)]
swish(A(1,19.7),.5);wind(A(1,19.6),7.4,.34,480);creak(A(1,25.7),1.0,.25,110,160);slam(A(1,25.85),.45);fire(A(1,26.6),4.0,.2);wind(A(1,26.6),7.4,.16,380);steps(A(1,30.6),2.2,.2,.75);riser(ST[0]+.1,2.4,1.0)
boom(ST[0]+.12,1.1);thunder(ST[0]+.12,.4);bell(ST[0]+.12,147,.6,7);fire(ST[0],3.6,.14)
# 2
flap(A(2,-.3),4.2,.22);creak(A(2,3.6),1.6,.34,70,110);flap(A(2,5.5),4.2,.26);crowd(A(2,9.5),4,.16);fire(A(2,9.5),3.8,.08);creak(A(2,14.6),1.7,.4,80,60);slam(A(2,16.45),.45);swish(A(2,17.9),.6);swish(A(2,20.4),.5,1.4,800);river(A(2,24.1),7.4,.18);bell(A(2,24.4),392,.16,4);bell(A(2,26.0),392,.12,4);crowd(A(2,28.8),2.6,.13);swish(A(2,31.2),.7);[swish(A(2,31.9+.3*i),.3) for i in range(4)];swish(A(2,36.6),.5);[puff(A(2,36.7+.22*i),.22) for i in range(4)];wind(A(2,38),2.8,.24)
# 3
crowd(A(3,-.3),5.2,.13);river(A(3,-.3),5,.10);ashy(A(3,4.8),2.6,.16);wind(A(3,7.1),3.3,.14,330);fire(A(3,10.2),6.2,.10);[tick(A(3,10.6+i*.5),.07,1500) for i in range(8)];river(A(3,18.3),4,.14);bubbles(A(3,22.1),2.3,.4)
x=22.15
g=.34
while x<24.2:plunge(A(3,x),.34);x+=g;g=max(.10,g*.88)
river(A(3,24.3),13.2,.09);heart(A(3,25.0),A(3,31.8),1.15,.44);bell(A(3,29.9),98,.42,8);[swish(A(3,x),.5,.5,1800) for x in(36.5,36.62,36.74)];boom(A(3,36.6),.45);river(A(3,37.4),4.6,.18);plunge(A(3,38.6),.5);sparkle(A(3,39.4),2.0,.05);fire(A(3,41.8),5.5,.2);ashy(A(3,43),3,.12);wind(A(3,47.1),5.2,.12,330);swish(A(3,52.2),.6);[boom(A(3,x),.4) for x in(56.7,58.9,60.9,63.0)]
# 4
fire(A(4,-.3),4,.1);swish(A(4,.05),.7);fire(A(4,3.8),5.4,.16);wind(A(4,3.8),5.2,.12);slam(A(4,8.0),.9);ashy(A(4,9.3),3.4,.14);fire(A(4,13),1.8,.14);riser(A(4,16.4),1.6,.6);boom(A(4,16.75),.9);city(A(4,16.75),1.2,.24);river(A(4,17.8),2,.14);plunge(A(4,18.6),.3);city(A(4,19.6),2.8,.2);broom(A(4,19.7),2.6,.22);crowd(A(4,22.3),14.4,.07);fire(A(4,30.6),2.2,.22);[swish(A(4,x),.5) for x in(28.4,30.65,32.85)];fire(A(4,36.7),4.3,.14);wind(A(4,40.9),5.1,.24);river(A(4,46),3,.14);train(A(4,48.9),7.0,.30);crowd(A(4,49),6.6,.15)
# 5
swish(A(5,.05),.7);steps(A(5,-.2),16.4,.18,.52);flap(A(5,-.3),16.6,.16);crowd(A(5,0),12.6,.07);river(A(5,12.6),3.8,.14);swish(A(5,16.3),.6);tick(A(5,19.9),.25,1500,.08);tick(A(5,22.8),.25,1500,.08);swish(A(5,23.0),.5,1.6,800);fire(A(5,25.3),4.1,.32);crowd(A(5,25.3),4,.07);crowd(A(5,29.2),3.5,.32);bell(A(5,29.6),349,.24,4)
# 6
fire(A(6,-.3),3.6,.14);wind(A(6,-.3),3.6,.2);swish(A(6,3.2),.6);boom(A(6,5.0),.8);horses(A(6,6.4),5.7,.34);thunder(A(6,6.6),.5);wind(A(6,6.4),10,.26,300);crowd(A(6,11.9),4.7,.2);slam(A(6,11.95),.7);riser(A(6,16.4),2.6,.7);metal(A(6,16.42),.3);wind(A(6,16.4),11.4,.24,330);flap(A(6,16.5),7,.14);fire(A(6,23.3),4.4,.2);river(A(6,27.6),3.2,.09);bell(A(6,29.5),262,.34,6);steps(A(6,30.8),8,.16,.58);swish(A(6,38.9),.5);slam(A(6,39.0),.6);fire(A(6,38.9),5.2,.07);wind(A(6,44),5,.18,330);flap(A(6,44.1),4.5,.12)
# 7
swish(A(7,.05),.7);swish(A(7,1.8),.6,2.0,700);wind(A(7,4.5),5.2,.22);bell(A(7,8.2),262,.22,5);ashy(A(7,9.7),2.6,.10);[swish(A(7,x),.4) for x in(14.6,15.4,16.5)];crowd(A(7,18.7),6.5,.3);fire(A(7,18.7),6.5,.24);steps(A(7,18.8),6,.2,.44);river(A(7,24.1),1.4,.10);plunge(A(7,25.7),.5);bubbles(A(7,25.6),8.2,.14);heart(A(7,28.6),A(7,33.8),1.2,.38);[drop(A(7,x),.26) for x in(27.2,29.9,31.3,32.7,33.5)];plunge(A(7,30.0),.34);wind(A(7,34),3.4,.18);crowd(A(7,37.2),5,.14);fire(A(7,37.2),5,.12)
# 8
swish(A(8,.05),.7);wind(A(8,-.3),20,.30,460);swish(A(8,2.6),.5,2.6,700);boom(A(8,6.5),.5);creak(A(8,11.7),1.0,.3,110,160);slam(A(8,12.4),.5);[tick(A(8,20.5+.05*i),.12,1500) for i in range(22)];[tick(A(8,24.2+.06*i),.13,2100) for i in range(13)];[tick(A(8,26.0+.06*i),.10,1200) for i in range(7)];wind(A(8,28.0),3.9,.5,400);boom(A(8,30.0),.5);fire(A(8,31.5),9,.22);wind(A(8,31.5),9,.10,330);bell(A(8,39.2),98,.3,8);wind(A(8,40.4),6.2,.32);steps(A(8,40.8),5.4,.15,.8);wind(A(8,46.2),5,.14,330)
# 9
[swish(A(9,x),.4) for x in(1.4,2.7,4.1)];swish(A(9,6.2),.5,2.2,700);fire(A(9,9.7),3.2,.28);fire(A(9,12.7),8.6,.12);ding(A(9,14.05),.5);[ding(A(9,x),.16) for x in(18.7,20.0)];steps(A(9,21.3),3.6,.18,.52);flap(A(9,21.3),3.6,.14);swish(A(9,24.8),.5);tick(A(9,27.9),.25,1500,.08);swish(A(9,29),.5,2.0,700);riser(A(9,32),2,.6);crowd(A(9,31.9),17.6,.28);steps(A(9,32),11,.12,.46);bell(A(9,32.0),349,.24,4);[boom(A(9,x),.4) for x in(33.3,35.35)];flap(A(9,37.1),6,.16)
# 10
fire(A(10,-.3),3.7,.16);city(A(10,3.3),1.3,.2);steps(A(10,4.6),1.3,.2,.5);crowd(A(10,5.9),1.2,.2);wind(A(10,7.0),2.8,.34);[swish(A(10,x),.45) for x in(1.5,3.3,4.55,5.85,7.05)];wind(A(10,9.5),6,.16,330);boom(A(10,15.5),1.0);fire(A(10,15.4),1.2,.2);swish(A(10,18.0),.6,2.2,700);river(A(10,22.0),2.2,.26);ashy(A(10,25.5),1.7,.3);boom(A(10,26.0),.4);river(A(10,25.8),2,.18);crowd(A(10,26),8.4,.14);[bell(A(10,x),f,.22,4) for x,f in((31.25,294),(32.15,349),(33.25,392))];river(A(10,34.3),6.4,.12)
# 11
fire(A(11,-.3),5,.18);wind(A(11,4.7),3,.2,330);river(A(11,7.2),5,.1);bell(A(11,8.2),98,.34,8);river(A(11,12),4.4,.16);crowd(A(11,12),4.4,.18);ashy(A(11,14.2),2.2,.32);train(A(11,16.2),6,.2);crowd(A(11,16.3),5.6,.12);steps(A(11,21.9),2.2,.18,.52);bell(A(11,24.2),262,.2,5);crowd(A(11,24),5.4,.1);riser(A(11,29.55),2.2,1.0);boom(A(11,29.55),1.0);bell(A(11,29.56),147,.6,8);fire(A(11,29.4),4,.16);ashy(A(11,30.9),2.8,.3);wind(A(11,33),12,.12,330)
print('fx',rms(fx),flush=True)
# ---- narrator
nar=np.zeros((NS,2),f4);CH='highpass=f=62,equalizer=f=125:t=q:w=.9:g=3,equalizer=f=330:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,treble=g=1.2:f=9000,acompressor=threshold=-24dB:ratio=3:attack=6:release=140:makeup=5dB'
WET={6:.10,8:.10}
for n in range(1,12):
    y=load(f'{VP}/{n}.mp3',CH);g=np.abs(y).max(1);act=g>db(-38);y*=db(-17.5)/np.sqrt((y[act]**2).mean());y=np.tanh(y*1.2)/1.2;y=np.concatenate([y,np.zeros((int(1.3*SR),2),f4)]);y=wet(y,ROOM,.13);y=wet(y,HALL,WET.get(n,.06));put(nar,y,A(n))
print('nar',rms(nar),flush=True)
def envl(x,a=.05,r=.45,th=.02):
    h=480;e=np.sqrt((x[:len(x)//h*h]**2).mean(1).reshape(-1,h).mean(1));o=np.zeros_like(e);c=0;ka,kr=1-np.exp(-.01/a),1-np.exp(-.01/r)
    for i,v in enumerate(np.clip((e-th*.4)/(th*2.2),0,1)):c+=(v-c)*(ka if v>c else kr);o[i]=c
    return np.interp(np.arange(len(x))/h,np.arange(len(o))+.5,o).astype(f4)[:,None]
en=envl(nar);mus*=(1-.64*en);fx*=(1-.42*en)
def hush(t0,t1,g,a=.3,r=.05):
    e=np.ones(NS,f4);i,j=int(t0*SR),int(t1*SR);e[i:j]=g;k=int(a*SR);e[max(0,i-k):i]=np.linspace(1,g,min(k,i));k=int(r*SR);e[j:j+k]=np.linspace(g,1,k);return e[:,None]
q=hush(A(1,13.62),A(1,14.5),.22)*hush(A(3,29.6),A(3,31.9),.40,1.,.5)*hush(A(4,16.38),A(4,16.74),.05,.1,.01)*hush(A(7,31.5),A(7,33.8),.30,.8,.5)*hush(A(9,13.8),A(9,14.12),.08,.12,.01)*hush(A(10,15.1),A(10,15.46),.08,.12,.01);mus*=q;fx*=np.maximum(q,.45)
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
