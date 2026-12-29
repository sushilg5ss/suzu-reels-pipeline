import numpy as np,subprocess,soundfile as sf
from scipy.signal import oaconvolve,butter,sosfilt
from tl import *
from parts import wt,W4
SR=48000;NS=int(round(DUR*SR));rng=np.random.default_rng(5);f4=np.float32;VP='/home/claude/rp/youtube/2026-12-30-char-dham/parts';AS='/home/claude/rp/assets/sfx'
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
mus=np.zeros((NS,2),f4);G=dict(low=1.35,str=1.3,solo=2.3,perc=1.0,brass=.85,choir=1.05,bell=1.5,ost=1.75);W_=dict(low=.22,str=.5,solo=.6,perc=.35,brass=.5,choir=.75,bell=.7,ost=.32)
for st in G:
    y,_=sf.read(f'mu/{st}.wav',dtype='float32');y=y[:NS]
    if st in('str','brass','ost'):y=flt(y,7200,'low')
    if st=='perc':y=y+.6*flt(y,110,'low')
    if st=='solo':y=flt(y,6500,'low')
    y=wet(y,HALL,W_[st]);mus[:len(y)]+=y*G[st];del y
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
# 1
fire(A(1,-.8),4.2,.10);wind(A(1,-.9),4.6,.13);[swish(A(1,x),.42) for x in(3.35,5.55,6.7,7.6,8.45)];fire(A(1,9.1),5.9,.10);wind(A(1,9.0),7.2,.14);[puff(A(1,x),.42) for x in(14.02,14.47,14.92)];slam(A(1,18.68),.75);fire(A(1,18.7),4,.06);creak(A(1,18.5),1.6,.22);wind(A(1,22.6),11.6,.16,330);sparkle(A(1,27.6),2.4,.10);[tick(A(1,30.4+i*.5),.10) for i in range(7)];riser(ST[0]+.35,2.4,.8)
boom(ST[0]+.35,.9);bell(ST[0]+.36,147,.6,7);wind(ST[0],4.6,.14)
# 2
wind(A(2,-.3),5,.15);crowd(A(2,4.6),6,.10);swish(A(2,4.6));swish(A(2,8.1));swish(A(2,10.7),.6);riser(A(2,13.3),1.6,.4);wind(A(2,15.4),3.4,.14);swish(A(2,18.7),.6);fire(A(2,23.2),5.4,.08);swish(A(2,28.6),.5);wind(A(2,28.5),2.6,.14,330)
# 3
[(swish(A(3,x-.35),.6),bell(A(3,x),y,.22,4)) for x,y in((2.4,294),(4.1,330),(5.7,392),(7.8,440))];boom(A(3,9.75),.6);river(A(3,11.6),6.9,.06);steps(A(3,18.5),5.6,.16);fire(A(3,24.2),2.9,.08);[swish(A(3,x),.5) for x in(27.05,29.0,30.9,32.5)];crowd(A(3,32.4),2.2,.08)
# 4
riser(A(4,8.8),6.6,.7);boom(A(4,8.8),.7);bell(A(4,8.82),220,.3,5);tick(A(4,11.6),.25,1500,.08);swish(A(4,14.6),.6);[swish(A(4,16.6+i*1.15),.35) for i in range(4)];slam(A(4,24.3),.7);swish(A(4,25.4),.45);swish(A(4,29.3),.6);wind(A(4,29.3),8.6,.08);bell(A(4,34.3),147,.28,5)
# 5
wind(A(5,-.3),4,.18);swish(A(5,3),.4);river(A(5,7.2),10.8,.20);wind(A(5,7.2),10.8,.12);riser(A(5,14.8),4.2,.6);boom(A(5,14.8),.6);bell(A(5,14.85),196,.4,6);crowd(A(5,17.8),11,.07);[swish(A(5,x),.4) for x in(17.8,20.9,25.4,28.9)];boom(A(5,33.65),.5);wind(A(5,33.5),6.6,.08)
# 6
sea(A(6,-.3),3.4,.16);swish(A(6,2.9),.4);sea(A(6,4.6),5.4,.40,3.2);wind(A(6,5.6),4.4,.34,300);riser(A(6,9.6),3.6,1.0);thunder(A(6,7.4),.5);boom(A(6,9.6),1.0);bubbles(A(6,9.8),21.6,.17);bubbles(A(6,9.7),2.2,.3);sea(A(6,31.1),4.4,.18)
# 7
crowd(A(7,-.3),3.8,.09);bell(A(7,.3),330,.18,4);swish(A(7,3.4),.4);fire(A(7,7.1),6.2,.08)
t=7.9
while t<13.0:chisel(A(7,t),.26);t+=.56 if int(t*2)%5 else .9
swish(A(7,13.1),.4);t=16.6
while t<22.0:chisel(A(7,t),.24*(1 if t<20.8 else .8));t+=.56 if int(t*2)%5 else .85
chisel(A(7,22.15),.10);fire(A(7,16.2),6.2,.07);creak(A(7,24.35),.5,.3,120,210);slam(A(7,24.70),1.0);riser(A(7,24.72),1.0,.5);wind(A(7,24.8),4.9,.18,520);sparkle(A(7,25.2),3,.05);swish(A(7,29.6),.4);crowd(A(7,34.2),5,.08)
# 8
swish(A(8,3.1),.4);crowd(A(8,7.7),2.6,.12);boom(A(8,7.85),.5);wind(A(8,10.2),8,.12,260);[(put(fx,thump(1,60),A(8,x),.7),tick(A(8,x),.35,900,.09)) for x in(15.7,16.15,16.6,17.05,17.55)];heart(A(8,18.1),A(8,35.6),1.12,.42);fire(A(8,17.8),13,.06);bell(A(8,27.85),110,.34,7);puff(A(8,30.3),.3);wind(A(8,36.0),4.6,.12,260)
# 9
crowd(A(9,-.3),3,.06);bell(A(9,.2),262,.22,5);sea(A(9,6.0),5.4,.20);swish(A(9,11.1),.9);wind(A(9,11.1),3.8,.26,620);riser(A(9,13.4),2.2,.6);sea(A(9,14.6),5.6,.20);swish(A(9,20),.4);fire(A(9,26.9),2.5,.08);bell(A(9,27.05),196,.42,6);bell(A(9,27.7),220,.32,6);swish(A(9,29.1),.7);steps(A(9,29.4),6,.10,.58);[tick(A(9,31.0+i*.07),.10,1300) for i in range(22)]
# 10
Xs=W4(10,'रामेश्वरम','बदरीनाथ','पुरी','द्वारका');sea(A(10,Xs[0]-.2),1.8,.2,2);wind(A(10,Xs[1]-.2),2.2,.18);fire(A(10,Xs[2]-.2),2.0,.2);fire(A(10,14.1),4.4,.22);river(A(10,14.1),4.4,.05);[swish(A(10,x-.1),.35) for x in Xs];swish(A(10,18.3),.5);bell(A(10,27.1),262,.2,4);fire(A(10,30),9,.05);[tick(A(10,30.2+i),.09,1500) for i in range(9)]
# 11
wind(A(11,-.3),3.6,.2);swish(A(11,3.2),.5);swish(A(11,7.0),.5);wind(A(11,9.2),6,.2);bell(A(11,12.4),196,.34,6);wind(A(11,15),12,.42,380);steps(A(11,15.4),4.2,.14,.8);[thunder(A(11,x),v) for x,v in((20.1,.7),(23.5,.65),(25.6,.55))];boom(A(11,19.75),.9)
d=6.6;y=flt(nz(d),75,'low');put(fx,nrm(y)*env(d,[(0,0),(.1,1),(.8,.8),(1,0)]),A(11,19.9),.34);bell(A(11,26.9),262,.24,5);bell(A(11,33.1),147,.34,7)
# 12
river(A(12,-.3),11.4,.17);swish(A(12,5),.6);wind(A(12,5),6,.18);river(A(12,10.9),6.8,.24);riser(A(12,14.6),3,.3);river(A(12,17.4),8.8,.12);river(A(12,26),8,.14);bubbles(A(12,26),8,.14)
# 13
wind(A(13,-.3),2.6,.15,330);[swish(A(13,2.4+.35*i),.3) for i in range(4)];[tick(A(13,7.9+i*.5),.13,1700) for i in range(15)];fire(A(13,7.8),7.8,.05);river(A(13,15.5),3.9,.10);steps(A(13,15.7),3.6,.17);wind(A(13,19.2),4.4,.34,300);slam(A(13,19.9),1.0);thunder(A(13,20.0),.5);[put(fx,thump(1,70,.3),A(13,23.4+i*.71),.35) for i in range(12)];[swish(A(13,28.6+.3*i),.35) for i in range(4)];wind(A(13,36.6),3.6,.14,330);riser(A(14,3.0),5.2,.9)
# 14
boom(A(14,3.0),1.0);bell(A(14,3.0),196,.5,6);crowd(A(14,4),4.6,.12);wind(A(14,8.6),5.4,.17,330);sparkle(A(14,10.2),2.6,.16);swish(A(14,11.0),.6,2.0,900);crowd(A(14,14),11.6,.13);riser(A(14,18.15),3.0,.6);boom(A(14,18.15),.7);[tick(A(14,21.6+i*.07),.08,1500) for i in range(15)];[tick(A(14,23.5+i*.07),.08,1300) for i in range(15)];boom(A(14,26.9),.5)
# 15
swish(A(15,4.6),.4);swish(A(15,7.4),.9,1.6,700);boom(A(15,8.8),.5);swish(A(15,12.6),.5);[swish(A(15,x),.35) for x in(15.9,17.5,20.8,23.7)];train(A(15,26.8),9.6,.30);[tick(A(15,29.9+i*.07),.10,1400) for i in range(26)];tick(A(15,32.6),.2,1200,.1);wind(A(15,36.7),5.2,.12);[puff(A(15,37.2+.75*i),.22) for i in range(4)];fire(A(15,37.3),4.6,.10)
# 16
[(swish(A(16,x-.5),.5),slam(A(16,x),.36)) for x in(3.75,9.85,13.15)];wind(A(16,18),15,.24,360);boom(A(16,20.4),.4);[tick(A(16,x),.18,1200,.1) for x in(27.1,28.6,30.4)]
# 17
river(A(17,-.3),6,.10);swish(A(17,5.5),.5);river(A(17,5.6),5.2,.14);sea(A(17,9.4),5.2,.17);steps(A(17,14.8),9.8,.14,.56);[tick(A(17,15.6+i*.3),.05) for i in range(28)];river(A(17,24.7),3,.2);sea(A(17,27.4),1.8,.2,2);bell(A(17,28.9),262,.28,4);riser(A(17,31.75),2.4,.9);boom(A(17,31.75),.8);bell(A(17,31.77),147,.5,7);bell(A(17,37.6),196,.45,7);wind(A(17,31.6),7,.07)
# 18
wind(A(18,-.3),16.4,.12);X18=[wt(18,'1,'),wt(18,'2,'),wt(18,'3,'),wt(18,'चारों')];[puff(A(18,x-.05),.26) for x in X18];fire(A(18,X18[0]),12,.10);swish(A(18,16),.5);wind(A(18,16),8,.14);creak(A(18,23.6),1.2,.16);fire(A(18,23.8),4,.06);bell(A(18,27.1),147,.5,8);bell(A(18,28.0),196,.3,7);wind(A(18,28),15,.10)
print('fx',rms(fx),flush=True)
# ---- narrator
nar=np.zeros((NS,2),f4);CH='highpass=f=62,equalizer=f=125:t=q:w=.9:g=3,equalizer=f=330:t=q:w=1.2:g=-2,equalizer=f=3200:t=q:w=1:g=2,treble=g=1.2:f=9000,acompressor=threshold=-24dB:ratio=3:attack=6:release=140:makeup=5dB'
WET={8:.20,1:.10,7:.13}
for n in range(1,19):
    y=load(f'{VP}/{n}.mp3',CH);g=np.abs(y).max(1);act=g>db(-38);y*=db(-17.5)/np.sqrt((y[act]**2).mean());y=np.tanh(y*1.2)/1.2;y=np.concatenate([y,np.zeros((int(1.3*SR),2),f4)]);y=wet(y,ROOM,.13);y=wet(y,HALL,WET.get(n,.06));put(nar,y,A(n))
print('nar',rms(nar),flush=True)
def envl(x,a=.05,r=.45,th=.02):
    h=480;e=np.sqrt((x[:len(x)//h*h]**2).mean(1).reshape(-1,h).mean(1));o=np.zeros_like(e);c=0;ka,kr=1-np.exp(-.01/a),1-np.exp(-.01/r)
    for i,v in enumerate(np.clip((e-th*.4)/(th*2.2),0,1)):c+=(v-c)*(ka if v>c else kr);o[i]=c
    return np.interp(np.arange(len(x))/h,np.arange(len(o))+.5,o).astype(f4)[:,None]
en=envl(nar);mus*=(1-.64*en);fx*=(1-.42*en)
def hush(t0,t1,g,a=.3,r=.05):
    e=np.ones(NS,f4);i,j=int(t0*SR),int(t1*SR);e[i:j]=g;k=int(a*SR);e[max(0,i-k):i]=np.linspace(1,g,min(k,i));k=int(r*SR);e[j:j+k]=np.linspace(g,1,k);return e[:,None]
q=hush(A(7,22.4),A(7,24.3),.10)*hush(A(8,33.6),A(8,36.0),.35,1.2,.4);mus*=q;fx*=np.maximum(q,.45)
sp=en[:,0]>.6;d_=lambda x:20*np.log10(np.sqrt((x[sp]**2).mean())+1e-9);print('in speech dB: voice',d_(nar*1.1),'music',d_(mus*1.0),'fx',d_(fx*.8))
out=mus*1.0+fx*.8+nar*1.1;k=int(2.6*SR);out[-k:]*=np.linspace(1,0,k)[:,None].astype(f4)**1.4
sf.write('raw.wav',out*.6,SR,subtype='FLOAT')
pre='highpass=f=24,acompressor=threshold=-14dB:ratio=1.8:attack=25:release=260'
import re
def lufs(f,af='anull'):o=subprocess.run(['ffmpeg','-hide_banner','-i',f,'-af',af+',ebur128','-f','null','-'],capture_output=True,text=True).stderr;return float(re.findall(r'I:\s+(-?[\d.]+) LUFS',o)[-1])
g=-14-lufs('raw.wav',pre)
for _ in range(3):
    lim=f'{pre},volume={g:.2f}dB,aresample=192000,alimiter=limit=0.84:attack=3:release=60:level=false,aresample=48000';e=-14-lufs('raw.wav',lim);g+=e
    if abs(e)<.15:break
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af',lim,'-ar','48000','mix.wav'],check=True);print('gain',g)
print(subprocess.run("ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12",shell=True,capture_output=True,text=True).stdout)
