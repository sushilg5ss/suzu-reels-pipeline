import numpy as np,subprocess,soundfile as sf,os
from scipy.signal import oaconvolve,butter,sosfilt,sosfiltfilt
from edl import *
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
# ---------------------------------------------------------------- music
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
b=(A('lapse')-A('push'))/60
dhol(A('army'),A('army',5.6),.4,.55);dhol(A('aerial'),A('aerial',3.45),.4,.45,'D...D.n.D...DDnn')
dhol(A('push'),A('lapse',-.3),b,.62);dhol(A('trA',2.42),A('trB',3.7),.4,.5);dhol(A('creat'),A('freeze'),.375,.55,'D.nDn.D.D.nDnnnn');dhol(A('throw',2.77),A('elefly',.8),.52,.4,'D...n.D.D.n.nnn.')
mus+=wet(dh,HALL,.3)*.42;del dh
np.save('m_mus.npy',mus);print('music rms',rms(mus),flush=True)
# ---------------------------------------------------------------- designed sound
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
heart(.12,A('army0'),1.05,.62);heart(A('gs0'),A('palmB',-.4),.92,.5);heart(A('gs1'),A('gopen',4.3),1.05,.36);heart(A('storm',1.6),A('shiva',.3),1.3,.34);heart(A('surr'),A('bless',1),1.15,.3)
for t,v in((A('army0',2.1),.7),(A('palmB'),1.1),(A('title'),.9),(A('throw',2.25),1.),(A('gopen',4.75),1.),(A('shiva',4.6),.8),(A('trA',2.42),1.),(A('throne',5),.6),(A('army',5.95),1.),(A('roar',2.55),.6),(A('push'),.8),(A('clash',2.6),.6),(A('arm',4.3),.8),(A('feet2',.05),.7),(A('feet2',1.4),.9),(A('down',4.9),.7),(A('upp',.35),.6),(A('upp',6.1),.6),(A('creat',1.5),.7),(A('roost',1.15),.8),(A('bells',2.75),.8),(A('end'),.6)): boom(t,v)
for t,d,v in((A('palmB'),2.6,.8),(A('throw',2.25),1.4,.7),(A('shiva',4.6),3,.6),(A('trA',2.42),1.8,.7),(A('army',5.95),2,.7),(A('push'),1.2,.6),(A('feet2'),2.2,.7),(A('upp',.35),1,.5),(A('upp',6.1),2.6,.6),(A('bells',2.75),1.6,.5)): riser(t,d,v)
for k in('kw0','army0','kingdom','riders','throne','aerial','clash','arm','rain','sparrow','roost','elefly'): swish(A(k),.5)
temple(A('title'),147,.95,7);temple(A('title',.02),98,.6,7);temple(A('shiva',.1),110,.5);temple(A('bells',.0),196,.6);temple(A('bells',2.75),147,.95,7);temple(A('bells',2.8),220,.5);temple(A('bells',3.6),294,.45);temple(A('bells',4.8),196,.5);temple(A('end'),147,.7,7)
np.save('m_fx.npy',fx);print('fx',rms(fx),flush=True)
# ---------------------------------------------------------------- the clips' own sound
C='../c7/%s.mp4'
# gain dB for native sound; d = it carries dialogue
GA=dict(feet=-11,kw0=-14,army0=-8,gs0=-6,palmA=-9,palmB=-8,host1=1.5,kingdom=-8,swords=2,mother=3.5,jeal=5,riders=-6,bow=4,throw=-5,elefly=-6,witness=6,court=5.5,gs1=-4,gopen=-1,storm=2,shiva=-7,trA=-8,trB=-12,boulder=-7,garland=-2,throne=.5,army=-7,armyB=-14,frA=5,frB=-6,aerial=-6,kwalk=-2,roar=0,push=-10,clash=-8,arm=-8,rain=-6,lapse=-6,feet2=-7,ksA=3,ksB=-8,luna=2.5,down=-5,upp=-6,creat=-9,sparrow=-8,roost=-8,eye=0,recog=7,surr=7,bless=2.5,bells=-8,farmer=4,host2=3.5)
VO=('host1','mother','jeal','bow','court','gopen','throne','frA','roar','ksA','luna','recog','surr','bless','host2')
KANS=('throne','frA','roar');BABA=('recog','surr')
nat=np.zeros((NS,2),np.float32);dlg=np.zeros((NS,2),np.float32)
for n,c,a,b_,v in S:
    if c is None or v==0: continue
    af='anull' if v==1 else f'atempo={max(.5,v)}'
    y=load(C%c,af,a,b_-a);m=int(L[n]*SR)
    if len(y)<m: y=np.concatenate([y,np.zeros((m-len(y),2),np.float32)])
    y=y[:m+int(.05*SR)]
    if n in KANS: z=load(C%c,'rubberband=pitch=0.84:formant=preserved',a,b_-a)[:len(y)];y=y.copy();y[:len(z)]=y[:len(z)]*.72+z*.62;y+=.5*flt(y,180,'low')
    if n in BABA: z=load(C%c,'rubberband=pitch=0.86',a,b_-a)[:len(y)];y=y.copy();y[:len(z)]=z*.95+.25*y[:len(z)];y+=.45*flt(y,200,'low')
    f=int(.035*SR);y=y.copy();y[:f]*=np.linspace(0,1,f)[:,None];y[-f:]*=np.linspace(1,0,f)[:,None]
    put(dlg if n in VO else nat,y,T[n],db(GA[n]))
# her words echo inside the long dive
e=load(C%'luna','anull',3.35,1.75);put(dlg,wet(e*.55,BIG,1.1),A('down',.9),.75)
e=load(C%'luna','anull',5.70,1.6);put(dlg,wet(e*.55,BIG,1.1),A('upp',3.4),.75)
dlg_dry=dlg.copy()
for ks,w,I in((KANS,.5,BIG),(BABA,.45,BIG),(('bless','ksA'),.35,HALL),(('court','jeal'),.3,HALL)):
    for k in ks: i,j=int(T[k]*SR),int((T[k]+L[k])*SR);dlg[i:j]=wet(dlg[i:j],I,w*.6)
np.save('m_nat.npy',nat);np.save('m_dlg.npy',dlg);print('nat',rms(nat),'dlg',rms(dlg),flush=True)
# ---------------------------------------------------------------- the narrator
nar=np.zeros((NS,2),np.float32)
CH=('highpass=f=55,rubberband=pitch=0.935:formant=shifted,equalizer=f=115:t=q:w=.9:g=4.5,equalizer=f=320:t=q:w=1.2:g=-2,equalizer=f=3300:t=q:w=1:g=2.5,treble=g=1.5:f=9000,'
    'acompressor=threshold=-24dB:ratio=3.5:attack=6:release=140:makeup=6dB')
QUIET={0:-.5,4:-1,10:-1.5,14:-2,15:-2,16:-1,17:1.5,22:-1,26:2.5,27:-1,29:1.5,30:1.5,32:1.5,33:-1.5,34:2}
for i,(f,a,b_,s) in enumerate(N):
    y=load(f'../vo/{f}.mp3',CH,a,b_-a);k=int(.012*SR);y[:k]*=np.linspace(0,1,k)[:,None];k=int(.05*SR);y[-k:]*=np.linspace(1,0,k)[:,None]
    g=np.abs(y).max(1);act=g>db(-38);y*=db(-17.5)/np.sqrt((y[act]**2).mean())*db(QUIET.get(i,0))
    y=np.tanh(y*1.25)/1.25;y=y+.30*flt(y,140,'low')
    y=np.concatenate([y,np.zeros((int(1.4*SR),2),np.float32)]);y=wet(y,ROOM,.16)+.0;y=wet(y,HALL,.10 if i not in(3,4,16,17,18,34) else .24);put(nar,y,s)
np.save('m_nar.npy',nar);print('nar',rms(nar),flush=True)
# ---------------------------------------------------------------- balance
def env(x,a=.05,r=.45,th=.02):
    h=480;e=np.sqrt((x[:len(x)//h*h]**2).mean(1).reshape(-1,h).mean(1));o=np.zeros_like(e);c=0;ka,kr=1-np.exp(-.01/a),1-np.exp(-.01/r)
    for i,v in enumerate(np.clip((e-th*.4)/(th*2.2),0,1)): c+=(v-c)*(ka if v>c else kr);o[i]=c
    return np.interp(np.arange(len(x))/h,np.arange(len(o))+.5,o).astype(np.float32)[:,None]
dv=dlg_dry.mean(1);voice=np.zeros(NS,np.float32)
# only the spoken seconds of the clips duck the music
SP=dict(host1=(.8,7.7),mother=(.5,6.5),jeal=(.6,5.1),bow=(.4,4.0),court=(.5,6.2),gopen=(.4,3.7),throne=(.7,6.6),frA=(0,5.5),roar=(.4,2.4),ksA=(1.3,4.3),luna=(.6,7.2),recog=(1.6,5),surr=(.7,3.2),bless=(1.1,5.6),host2=(.9,6.1))
du=np.zeros(NS,np.float32)
for k,(x,y) in SP.items(): du[int((T[k]+x)*SR):int((T[k]+y)*SR)]=1
k=int(.25*SR);du=np.convolve(du[::48],np.ones(k//48)/(k//48),'same');du=np.interp(np.arange(NS)/48,np.arange(len(du)),du).astype(np.float32)[:,None]
en=env(nar);D=np.maximum(en,du*.95)
AUTO=[(0,-2),(A('title'),-1),(A('host1'),-3),(A('kingdom'),0),(A('mother'),-2),(A('jeal'),0),(A('gopen'),0),(A('shiva'),0),(A('luna'),0),(A('recog'),0),(A('bells'),1),(A('farmer'),0),(DUR,0)]
au=db(np.interp(np.arange(NS)/SR,[x for x,_ in AUTO],[g for _,g in AUTO])).astype(np.float32)[:,None]
mus=mus*au*(1-.60*D)*1.0;nat*=(1-.45*en);fx*=(1-.25*D);dlg*=(1-.4*en*(1-du))
out=mus*1.05+fx*.75+nat*.85+dlg+nar*1.12
# four silences: before the throw, after the gate, time stop, the knee
def hush(t0,t1,g,a=.05,r=.15):
    e=np.ones(NS,np.float32);i,j=int(t0*SR),int(t1*SR);e[i:j]=g;k=int(a*SR);e[max(0,i-k):i]=np.linspace(1,g,min(k,i));k=int(r*SR);e[j:j+k]=np.linspace(g,1,k);return e[:,None]
out*=hush(A('gopen',5.35),A('storm',.0),.12,.5,.6);out*=hush(A('freeze',.04),A('eye',.9),.05,.02,.9)
k=int(1.2*SR);out[-k:]*=np.linspace(1,0,k)[:,None]**1.5
sf.write('raw.wav',out*.6,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af','highpass=f=24,acompressor=threshold=-14dB:ratio=1.8:attack=25:release=260:makeup=1.5dB,loudnorm=I=-14:TP=-1.3:LRA=15:linear=false,aresample=48000','-ar','48000','mix.wav'],check=True)
print(subprocess.run("ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12",shell=True,capture_output=True,text=True).stdout)
