"""Original score, synthesised in code: moods per chapter, plucked mountain melody, pads, frame drum, bells."""
import numpy as np, sys, json, wave
from scipy.signal import lfilter, fftconvolve, butter, sosfilt
SR=48000; BPM=84; B=60/BPM; BAR=4*B; rng=np.random.default_rng(11)
def hz(m): return 440*2**((m-69)/12)
def lp(x,f): return sosfilt(butter(2,f,"low",fs=SR,output="sos"),x)
def hp(x,f): return sosfilt(butter(2,f,"high",fs=SR,output="sos"),x)
def pluck(m,d=2.6,b=.5,g=.996):
    f=hz(m);N=int(SR/f-.5);n=int(SR*d);x=np.zeros(n);x[:N]=lp(rng.uniform(-1,1,N+400),2200+4200*b)[400:];a=np.zeros(N+2);a[0]=1;a[N]=-g*.5;a[N+1]=-g*.5;y=lfilter([1],a,x);y*=np.exp(-np.arange(n)/SR*1.1);return y/np.abs(y).max()
def pad(ms,d,cut=1100,at=1.6):
    n=int(SR*d);t=np.arange(n)/SR;y=np.zeros((n,2))
    for m in ms:
        for i,dt in enumerate((-.07,0,.06)):
            f=hz(m+dt);v=sum(np.sin(2*np.pi*f*k*t+rng.random()*6)/k**1.5 for k in range(1,7));p=.5+.35*(i-1);y[:,0]+=v*(1-p);y[:,1]+=v*p
    e=np.minimum(1,t/at)*np.minimum(1,(d-t)/at);y=np.stack([lp(y[:,0],cut),lp(y[:,1],cut)],1)*e[:,None];return y/np.abs(y).max()
def drum(f=62,d=1.0,g=1):
    n=int(SR*d);t=np.arange(n)/SR;y=np.sin(2*np.pi*(f*t+f*.055*(1-np.exp(-t*28))))*np.exp(-t*6.5)+lp(rng.normal(size=n),900)*np.exp(-t*42)*.35;return y/np.abs(y).max()*g
def shaker(): n=int(SR*.09);t=np.arange(n)/SR;y=hp(rng.normal(size=n),5200)*np.sin(np.pi*np.minimum(1,t/.09))**2;return y/np.abs(y).max()
def bell(m,d=5): n=int(SR*d);t=np.arange(n)/SR;f=hz(m);return sum(np.sin(2*np.pi*f*r*t)*np.exp(-t*k)*a for r,k,a in((.5,.5,.5),(1,.8,1),(2.01,1.5,.5),(2.76,2.2,.38),(5.4,4,.18)))/2.2
def flute(m,d):
    n=int(SR*d);t=np.arange(n)/SR;v=.006*np.sin(2*np.pi*5.2*t)*np.minimum(1,t/.5);ph=2*np.pi*np.cumsum(hz(m)*(1+v))/SR;y=np.sin(ph)+.28*np.sin(2*ph)+.09*np.sin(3*ph)+lp(hp(rng.normal(size=n),900),4200)*.05;return y*np.minimum(1,t/.14)*np.minimum(1,(d-t)/.22)/1.3
ir_n=int(SR*2.8);ir=np.stack([rng.normal(size=ir_n),rng.normal(size=ir_n)],1)*np.exp(-np.arange(ir_n)/SR*2.1)[:,None];ir=np.stack([lp(ir[:,0],4200),lp(ir[:,1],4200)],1);ir/=np.sqrt((ir**2).sum(0))
def rev(x,w): return x*(1-w*.4)+w*np.stack([fftconvolve(x[:,c],ir[:,c])[:len(x)] for c in(0,1)],1)*.55
SC=[0,2,4,7,9]  # pahadi / bhupali pentatonic on D
def note(k): return 62+12*(k//5)+SC[k%5]
CH={"travel":[(50,57,62,66),(47,54,59,62),(43,50,55,59),(45,52,57,61)],"epic":[(47,54,59,62),(43,50,55,62),(50,57,62,66),(45,52,57,64)],"sacred":[(38,45,50,57)]*4,"dream":[(43,50,57,62),(47,54,57,62),(50,57,61,66),(45,52,59,64)],"dark":[(38,45,50,57),(38,45,50,58),(36,43,51,55),(38,45,50,57)],"chase":[(38,45,50,53),(38,45,50,56),(41,48,53,57),(36,43,48,52)],"tense":[(38,45,50,53),(38,45,51,53),(36,43,50,53),(38,45,50,53)]}
def put(o,y,t,g=1,p=.5):
    i=max(0,int(t*SR))
    if i>=len(o):return
    y=y[:len(o)-i];
    if y.ndim==1:o[i:i+len(y),0]+=y*g*(1-p)*1.4;o[i:i+len(y),1]+=y*g*p*1.4
    else:o[i:i+len(y)]+=y*g
def loop(mood,seed):
    global rng;rng=np.random.default_rng(seed);bars=8;L=bars*BAR;o=np.zeros((int(L*SR),2));dr=np.zeros_like(o)
    for b in range(bars):
        c=CH[mood][(b//2)%4 if mood!="travel" else b%4];
        if mood!="travel" and b%2: pass
        else: put(o,pad(c,(BAR*2 if mood!="travel" else BAR)+1.4,{"travel":1000,"epic":1300,"sacred":600,"dream":1500,"tense":700,"dark":520,"chase":900}[mood]),b*BAR,{"travel":.17,"epic":.26,"sacred":.24,"dream":.24,"tense":.26,"dark":.30,"chase":.22}[mood])
    ph=[rng.integers(0,8) for _ in range(6)];k=int(rng.integers(3,7))
    if mood in("travel","epic"):
        for b in range(bars):
            c=CH[mood][b%4 if mood=="travel" else (b//2)%4];arp=[c[1],c[2],c[3],c[2]+12,c[3],c[2],c[3]+12,c[2]]
            for j in range(8): put(o,pluck(arp[(j+b)%8]+(0 if j%2 else 0),1.8,.35),(b*4+j*.5)*B+rng.normal()*.004,.15+.05*(j%4==0),.28 if j%2 else .72)
        for b in range(0,bars):
            for j in ((0,1.5,2.5) if b%2==0 else (0,1,3)):
                k=int(np.clip(k+rng.integers(-2,3),1,10));put(o,pluck(note(k)+12*(mood=="travel"),2.8,.8),(b*4+j)*B,.26,.45)
        for b in range(bars):
            for j,f,g in((0,58,.5),(1.5,74,.22),(2,58,.30),(3,74,.26),(3.5,90,.18)): put(dr,drum(f,.9),(b*4+j)*B,g*(1.35 if mood=="epic" else 1))
            for j in range(8): put(dr,shaker(),(b*4+j*.5)*B,.045+.03*(j%2),.65)
        if mood=="epic":
            for b in (0,4): put(o,flute(note(5+int(rng.integers(0,4))),BAR*1.6),b*BAR+B,.16)
    if mood=="sacred":
        for t in (0,3*BAR,5.5*BAR): put(o,bell(62+int(rng.choice([0,7,12])),6),t,.15,.4)
        for b in(1,4,6):put(o,flute(note(int(rng.integers(3,8))),BAR*1.1),b*BAR+B*.5,.11,.6)
    if mood=="dream":
        for b in range(bars):
            for j in range(4):
                if rng.random()<.75:put(o,pluck(note(int(rng.integers(5,13))),3.2,.55),(b*4+j+.5*rng.integers(0,2))*B,.13,rng.random()*.7+.15)
        for b in(0,2,5):put(o,flute(note(int(rng.integers(5,9))),BAR*1.5),b*BAR+B,.13,.5)
    if mood=="dark":
        n=len(o);t=np.arange(n)/SR;w=2*np.pi/L
        for f,a,k in((36.71,.30,1),(55.06,.16,2),(73.42,.10,3)): v=np.sin(2*np.pi*round(f*L)/L*t)*(.6+.4*np.sin(w*k*t+k));o+=v[:,None]*a
        for b in range(bars): put(dr,drum(40,1.1),b*BAR,.34);put(dr,drum(40,1.1),b*BAR+.36,.20)
        for b in(1,5): put(o,bell(50+int(rng.choice([0,3,10])),6),b*BAR+B*2,.10,rng.random()*.6+.2)
        put(o,flute(62+int(rng.choice([-2,1,3])),BAR*1.6),3*BAR,.07,.65)
        for b in(2,6): put(o,flute(74+int(rng.choice([0,1])),BAR*1.8),b*BAR+B,.028,.3)
    if mood=="chase":
        for b in range(bars):
            c=CH[mood][(b//2)%4]
            for j in range(16): m=c[0] if j%4 in(0,3) else c[1] if j%4==1 else c[2];put(o,pluck(m,.55,.7,.990),(b*4+j*.25)*B,.20+.10*(j%4==0),.35 if j%2 else .65)
            for j,f,g in((0,46,.75),(.75,60,.30),(1.5,60,.42),(2,46,.62),(3,60,.42),(3.5,72,.36)): put(dr,drum(f,1.0),(b*4+j)*B,g)
            for j in range(16): put(dr,shaker(),(b*4+j*.25)*B,.035+.03*(j%4==0),.6)
        for b in(3,7): put(o,flute(note(int(rng.integers(4,8))),BAR*.9),b*BAR,.10)
    if mood=="tense":
        for b in range(bars):put(dr,drum(44,1.4),b*BAR,.55);put(dr,drum(44,1.4),b*BAR+.42,.32)
        for b in(2,6):put(o,flute(62+int(rng.choice([1,3])),BAR*1.3),b*BAR,.10)
    w={"travel":.42,"epic":.6,"sacred":1.0,"dream":.95,"tense":.8,"dark":1.0,"chase":.45}[mood];tail=rev(np.concatenate([o,np.zeros((int(SR*3),2))]),w);n=len(o);y=tail[:n].copy();y[:len(tail)-n]+=tail[n:];y+=dr*.8;return y/np.sqrt((y**2).mean())*.09
def score(secs,total):
    """secs = [(start, mood)] -> stereo array"""
    out=np.zeros((int((total+1)*SR),2),np.float32);cache={}
    for i,(a,m) in enumerate(secs):
        e=secs[i+1][0] if i+1<len(secs) else total;x0=max(0,a-1.2);x1=min(total,e+1.2);n=int((x1-x0)*SR);y=[];k=0
        while sum(map(len,y))<n:
            q=(m,k%3)
            if q not in cache:cache[q]=loop(m,100+k%3*7+len(m)*31)
            y.append(cache[q]);k+=1
        y=np.concatenate(y)[:n];t=np.arange(n)/SR;f=np.minimum(1,t/2.4)*np.minimum(1,(n/SR-t)/2.4);j=int(x0*SR);out[j:j+n]+=(y*np.sin(np.pi/2*f)[:,None])[:len(out)-j]
    return out
