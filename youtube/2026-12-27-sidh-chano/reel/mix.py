import numpy as np,subprocess,soundfile as sf,os
from scipy.signal import oaconvolve,butter,sosfilt,sosfiltfilt
from edl import *
import importlib.util
SR=48000;NS=int((DUR+.01)*SR);rng=np.random.default_rng(5)
def load(f,af='anull',ss=None,t=None):
    c=['ffmpeg','-v','error']+(['-ss',f'{ss:.4f}'] if ss is not None else [])+(['-t',f'{t:.4f}'] if t else [])+['-i',f,'-af',af,'-ac','2','-ar',str(SR),'-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True,check=True).stdout,np.float32).reshape(-1,2).copy()
def flt(x,f,k,o=2): return sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0).astype(np.float32)
def ir(d,dec,cut,pre=.0,seed=1):
    r=np.random.default_rng(seed);m=int(SR*d);y=r.normal(size=(m,2))*np.exp(-np.arange(m)/SR*dec)[:,None];y=flt(flt(y,cut,'low'),130,'high');y/=np.sqrt((y**2).sum(0));return np.concatenate([np.zeros((int(pre*SR),2)),y]).astype(np.float32)
HALL=ir(3.4,1.9,5200,.02,1);BIG=ir(5,1.1,3600,.03,2);ROOM=ir(1.1,6.5,4200,.012,3)
def wet(x,i,w): return x+w*oaconvolve(x,i,axes=0)[:len(x)].astype(np.float32)
def put(o,y,t,g=1.):
    i=int(round(t*SR))
    if i<0: y=y[-i:];i=0
    y=y[:len(o)-i]
    if y.ndim==1: y=np.stack([y,y],1)
    if len(y): o[i:i+len(y)]+=y*g
def rms(x): return float(np.sqrt((x**2).mean())+1e-9)
db=lambda d:10**(d/20)
A=lambda k,o=0:T[k]+o
mus=np.zeros((NS,2),np.float32)
G={'low':1.5,'str':1.25,'solo':2.1,'perc':1.05,'brass':.95,'choir':1.0,'bell':1.35,'ost':1.7}
W={'low':.25,'str':.5,'solo':.6,'perc':.35,'brass':.5,'choir':.75,'bell':.7,'ost':.3}
for st in G:
    y,_=sf.read(f'mu_{st}.wav',dtype='float32');y=y[:NS]
    if st in('str','brass','ost'): y=flt(y,7500,'low')            # take the plastic edge off
    if st=='perc': y=y+.6*flt(y,110,'low')
    if st=='solo': y=flt(y,6500,'low')
    y=wet(y,HALL,W[st]);mus[:len(y)]+=y*G[st];del y
# own dhol and nagara
def dha(v=1,f=78): 
    m=int(SR*.55);t=np.arange(m)/SR;y=np.sin(2*np.pi*(f*t+f*.09*(1-np.exp(-t*30))))*np.exp(-t*7)+.25*np.sin(2*np.pi*f*2.3*t)*np.exp(-t*16)+.3*flt(rng.normal(size=m).astype(np.float32),1400,'low')*np.exp(-t*60);return (y*v).astype(np.float32)
def na(v=1,f=330):
    m=int(SR*.22);t=np.arange(m)/SR;y=.5*np.sin(2*np.pi*f*t)*np.exp(-t*26)+.3*np.sin(2*np.pi*f*1.59*t)*np.exp(-t*32)+.7*flt(rng.normal(size=m).astype(np.float32),(900,5200),'band')*np.exp(-t*46);return (y*v).astype(np.float32)
dh=np.zeros((NS,2),np.float32)
def dhol(t0,t1,b,v=1,pat='D.nnD.n.DDnnD.nn'):
    k=0;s=b/4
    while t0+k*s<t1-.03:
        c=pat[k%16];t=t0+k*s+rng.normal()*.004
        if c=='D': put(dh,dha(.9),t,v);put(dh,na(.5,300),t,v)
        elif c=='n': put(dh,na(.62,345+15*(k%3)),t,v*(1 if k%4==0 else .75))
        k+=1

for a,b,v,pt in((A('army0'),A('gs'),.5,'D.nnD.n.DDnnD.nn'),(A('title',.05),A('title',1.9),.5,'D.nDn.D.D.nDnnnn'),(A('swords'),A('throw'),.42,'D...D.n.D...DDnn'),(A('throw',.8),A('witness'),.45,'D...n.D.D.n.nnn.'),(A('trans',1.52),A('down'),.5,'D.nDn.D.D.nDnnnn'),(A('upp'),A('throne'),.42,'D...D.n.D...DDnn'),(A('army'),A('roar'),.6,'D.nnD.n.DDnnD.nn'),(A('end',.4),A('end',4.7),.42,'D.nnD.n.DDnnD.nn')): dhol(a,b,.4,v,pt)
dhol(A('push'),A('eye',-.1),(A('eye')-A('push'))/36,.66)
mus+=wet(dh,HALL,.3)*.42;print('music',rms(mus),flush=True)
fx=np.zeros((NS,2),np.float32)
def thump(v=1,f=46):
    m=int(SR*.5);t=np.arange(m)/SR;return (np.sin(2*np.pi*(f*t+f*.05*(1-np.exp(-t*40))))*np.exp(-t*11)*np.minimum(1,t/.004)*v).astype(np.float32)
def heart(t0,t1,p,v):
    t=t0
    while t<t1: put(fx,thump(1),t,v);put(fx,thump(.7,42),t+.24,v);t+=p
def boom(t,v=1,d=3.2):
    m=int(SR*d);x=np.arange(m)/SR;y=np.sin(2*np.pi*(28*x+34*(1-np.exp(-x*5))/5))*np.exp(-x*1.7)+.5*flt(rng.normal(size=m).astype(np.float32),260,'low')*np.exp(-x*3)*3;put(fx,wet(np.stack([y,y],1).astype(np.float32),BIG,.35),t,v*.62)
def riser(t1,d,v=1,hi=6000):
    m=int(SR*d);x=np.linspace(0,1,m);z=rng.normal(size=(m,2)).astype(np.float32);o=np.zeros_like(z);K=12
    for i in range(K):
        a,c=int(m*i/K),int(m*(i+1)/K);f=180*(hi/180)**((i+.5)/K);w=max(0,a-2400);seg=flt(z[w:c],(f*.6,min(20000,f*1.6)),'band');o[a:c]=seg[a-w:]
    put(fx,o*(x**2.4)[:,None],t1-d,v*.5)
def swish(t,v=1,d=.6,f=1500): 
    m=int(SR*d);x=np.linspace(0,1,m);y=flt(rng.normal(size=(m,2)).astype(np.float32),(f*.5,f*2.2),'band')*(np.sin(np.pi*x**.6)**2)[:,None];put(fx,y,t-d*.5,v*.5)
def temple(t,f=196,v=1,d=6):
    m=int(SR*d);x=np.arange(m)/SR;y=sum(a*np.sin(2*np.pi*f*r*x+q)*np.exp(-x*k) for r,k,a,q in((.5,.45,.45,0),(1,.6,1,1),(1.003,.62,.6,2),(1.19,1.0,.5,.3),(1.5,1.4,.35,1.1),(2,1.6,.5,2),(2.74,2.4,.35,.5),(3.76,3.6,.22,1.7),(5.4,6,.15,.2)));y+=.3*flt(rng.normal(size=m).astype(np.float32),(2500,8000),'band')*np.exp(-x*60);put(fx,wet(np.stack([y,y*.95],1).astype(np.float32)/3,BIG,.35),t,v)

heart(.0,A('kw'),.62,.5);heart(A('gs'),A('palm',.8),.85,.5);heart(A('gopen'),A('gopen',4.2),.95,.36);heart(A('recog'),A('recog',3),1.1,.3)
for t,v in((.0,.9),(.6,.8),(A('army0'),.8),(A('title'),1.15),(A('throw',.8),1.05),(A('gopen',4.5),1.),(A('shiva',1.1),.7),(A('trans',1.52),1.),(A('down'),.7),(A('throne'),.8),(A('army'),.7),(A('army',2.9),.9),(A('roar',2.15),.7),(A('push'),.8),(A('clash'),.6),(A('arm'),.6),(A('creat',.75),.7),(A('roost',.2),1.),(A('end'),1.)): boom(t,v,2.4)
for t,d,v in((A('kw'),.9,.5),(A('title'),2.1,.85),(A('throw',.8),.8,.6),(A('trans',1.52),1.4,.7),(A('upp',2.7),2.4,.6),(A('push'),.9,.6),(A('eye'),2.2,.85),(A('end'),1.1,.7)): riser(t,d,v)
for s in S[1:]: 
    if s[0] not in('storm','eye','recog'): swish(T[s[0]],.55,.42)
temple(A('title'),147,.9,5);temple(A('title',.02),98,.6,5);temple(A('shiva'),110,.5);temple(A('eye',.02),392,.35);temple(A('end'),147,.9,6);temple(A('end',4.8),220,.6,5)
GA=dict(feet=-11,kw0=-14,army0=-8,gs0=-6,palmA=-9,palmB=-8,host1=1.5,kingdom=-8,swords=2,mother=3.5,jeal=5,riders=-6,bow=4,throw=-5,elefly=-6,witness=6,court=5.5,gs1=-4,gopen=-1,storm=2,shiva=-7,trA=-8,trB=-12,boulder=-7,garland=-2,throne=.5,army=-7,armyB=-14,frA=5,frB=-6,aerial=-6,kwalk=-2,roar=0,push=-10,clash=-8,arm=-8,rain=-6,lapse=-6,feet2=-7,ksA=3,ksB=-8,luna=2.5,down=-5,upp=-6,creat=-9,sparrow=-8,roost=-8,eye=0,recog=7,surr=7,bless=2.5,bells=-8,farmer=4,host2=3.5)
CH=('highpass=f=55,rubberband=pitch=0.935:formant=shifted,equalizer=f=115:t=q:w=.9:g=4.5,equalizer=f=320:t=q:w=1.2:g=-2,equalizer=f=3300:t=q:w=1:g=2.5,treble=g=1.5:f=9000,'
    'acompressor=threshold=-24dB:ratio=3.5:attack=6:release=140:makeup=6dB')

sp=importlib.util.spec_from_file_location('fe','../build/edl.py');fe=importlib.util.module_from_spec(sp);sp.loader.exec_module(fe)
def fs(c,a): return min((s for s in fe.S if s[1]==c),key=lambda s:0 if s[2]<=a<s[3] else abs(s[2]-a))[0]
nat=np.zeros((NS,2),np.float32);dlg=np.zeros((NS,2),np.float32);du=np.zeros(NS,np.float32);DS={d[0] for d in D}
for n,c,a,b_,v,_,_ in S:
    if c in(None,'STILL'): continue
    y=load(f'src/{c}.mp4','anull',a,b_-a);m=int(L[n]*SR);y=np.pad(y,((0,max(0,m-len(y))),(0,0)))[:m].copy();g=GA.get(fs(c,a),-7)
    if n in('throne','roar'): z=load(f'src/{c}.mp4','rubberband=pitch=0.84:formant=preserved',a,b_-a)[:m];y[:len(z)]=y[:len(z)]*.72+z*.62;y+=.5*flt(y,180,'low')
    if n=='recog': z=load(f'src/{c}.mp4','rubberband=pitch=0.86',a,b_-a)[:m];y[:len(z)]=z*.95+.25*y[:len(z)];y+=.45*flt(y,200,'low')
    if n in DS:                                               # level the spoken line itself
        d=[x for x in D if x[0]==n];i,j=int((d[0][1]-a)*SR),int((d[-1][2]-a)*SR);w=y[i:j];ac=np.abs(w).max(1)>db(-34)*np.abs(w).max()*3;y*=db(-15.5)/max(1e-4,np.sqrt((w[ac]**2).mean()));g=0;du[int(T[n]*SR)+max(0,i-6000):int(T[n]*SR)+j]=1
        y=np.tanh(y*1.1)/1.1;y=wet(y,BIG if n!='gopen' else ROOM,.22)
    f=int(.02*SR);y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None];put(dlg if n in DS else nat,y,T[n],db(g))
nar=np.zeros((NS,2),np.float32)
for i,(f,a,b_,s,_) in enumerate(N):
    p='cta.mp3' if f=='cta' else f'../vo/{f}.mp3';y=load(p,f'atempo={Q},'+CH,a,b_-a);k=int(.01*SR);y[:k]*=np.linspace(0,1,k)[:,None];k=int(.04*SR);y[-k:]*=np.linspace(1,0,k)[:,None]
    g=np.abs(y).max(1);act=g>db(-38);y*=db(-16.5)/np.sqrt((y[act]**2).mean());y=np.tanh(y*1.3)/1.3;y=y+.28*flt(y,140,'low')
    y=np.concatenate([y,np.zeros((int(1.0*SR),2),np.float32)]);y=wet(y,ROOM,.14);y=wet(y,HALL,.10);put(nar,y,s)
def env(x,a=.05,r=.45,th=.02):
    h=480;e=np.sqrt((x[:len(x)//h*h]**2).mean(1).reshape(-1,h).mean(1));o=np.zeros_like(e);c=0;ka,kr=1-np.exp(-.01/a),1-np.exp(-.01/r)
    for i,v in enumerate(np.clip((e-th*.4)/(th*2.2),0,1)): c+=(v-c)*(ka if v>c else kr);o[i]=c
    return np.interp(np.arange(len(x))/h,np.arange(len(o))+.5,o).astype(np.float32)[:,None]

k=int(.2*SR);du=np.convolve(du[::48],np.ones(k//48)/(k//48),'same');du=np.interp(np.arange(NS)/48,np.arange(len(du)),du).astype(np.float32)[:,None]
en=env(nar);DK=np.maximum(en,du);mus*=(1-.72*DK);fx*=(1-.52*DK);nat*=(1-.66*en)
out=mus*.92+fx*.68+nat*.85+dlg*1.0+nar*1.15
def hush(t0,t1,g,a=.05,r=.15):
    e=np.ones(NS,np.float32);i,j=int(t0*SR),int(t1*SR);e[i:j]=g;k=int(a*SR);e[i-k:i]=np.linspace(1,g,k);k=int(r*SR);e[j:j+k]=np.linspace(g,1,len(e[j:j+k]));return e[:,None]
bed=out-nar*1.15;dip=np.ones(NS//480+2,np.float32)
bq=lambda x,t0,t1:20*np.log10(rms(flt(x[int(t0*SR):int(t1*SR)],(300,4000),'band')))
for f,a,b_,s,_ in N:
    e=s+(b_-a)/Q;r=bq(nar*1.15,s,e)-bq(bed,s,e)
    if r<9: i,j=int(max(0,s-.08)*100),int((e+.05)*100);dip[i:j]=np.minimum(dip[i:j],10**((max(r,-1)-9)/20))
dip=np.convolve(np.pad(dip,12,mode='edge'),np.hanning(25)/np.hanning(25).sum(),'valid');bed*=np.interp(np.arange(NS)/480,np.arange(len(dip)),dip).astype(np.float32)[:,None]
bed*=hush(A('gopen',4.95),A('storm',.0),.25,.1,.3);bed*=hush(A('eye',.12),A('eye',1.3),.10,.06,.7);out=bed+nar*1.15
k=int(.5*SR);out[-k:]*=np.linspace(1,0,k)[:,None]**1.3
sf.write('raw.wav',out*.6,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af','highpass=f=26,acompressor=threshold=-14dB:ratio=2:attack=20:release=220:makeup=1.5dB,loudnorm=I=-13.5:TP=-1.3:LRA=9:linear=false,aresample=48000','-ar','48000','mix.wav'],check=True)
for nme,x in(('bed',bed),('nar',nar*1.15)): sf.write(f'z_{nme}.wav',x,SR)
bp=lambda x:flt(x,(300,4000),'band')
b=lambda x,t0,t1:20*np.log10(rms(bp(x[int(t0*SR):int(t1*SR)])))
for i,(f,a,b_,s,_) in enumerate(N): e=s+(b_-a)/Q;print(f,round(s,1),'voice-bed dB',round(b(nar*1.15,s,e)-b(bed,s,e),1))
for g,a,b_,w,x in D: s=T[g]+a-[z for z in S if z[0]==g][0][2];e=s+b_-a;print(g,x,'dialogue-rest dB',round(b(dlg,s,e)-b(bed-dlg,s,e),1))
print(subprocess.run("ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12",shell=True,capture_output=True,text=True).stdout)
