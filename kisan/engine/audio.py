"""usage: python3 kisan/engine/audio.py EP_DIR  -> EP_DIR/mix.wav. Needs audio.json: {"seed":n,"key":-9..0,"bpm":88..116,"cuts":[whoosh times],"pops":[pop times],"reveals":[chime times]}
Optional place sounds: "rain":[[from,to,gain 0..1]], "water":[[from,to,gain]], "birds":[[from,to,gain]], "thuds":[times]
Music is synthesised here (no licence needed). Change seed, key and bpm for every reel."""
import numpy as np,subprocess
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
import sys,json,os
ep=sys.argv[1].rstrip('/');J=json.load(open(ep+'/audio.json'))
R=44100;D=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',ep+'/vo.mp3'],capture_output=True,text=True).stdout)+1.1;N=int(R*D);rg=np.random.default_rng(J.get('seed',3));mus=np.zeros((N,2));fx=np.zeros((N,2))
def pluck(f,d=1.6,b=.5):
    n=int(R*d);p=int(R/f);buf=rg.uniform(-1,1,p);buf=np.convolve(buf,np.ones(5)/5,'same');o=np.empty(n)
    k=0
    while k<n:
        m=min(p,n-k);o[k:k+m]=buf[:m];buf=.996*(b*buf+(1-b)*np.roll(buf,1));k+=p
    return o*np.exp(-np.arange(n)/R*2.2)
def add(t,x,g,pan,buf):
    i=int(t*R);x=x[:max(0,N-i)]
    if len(x):buf[i:i+len(x),0]+=x*g*np.cos(pan*np.pi/2);buf[i:i+len(x),1]+=x*g*np.sin(pan*np.pi/2)
base=220*2**(J.get('key',-5)/12)
sc=[0,2,4,7,9,12,14,16,19];f=lambda s:base*2**(sc[s]/12)*2
bt=60/J.get('bpm',104);pat=[0,3,5,4,3,2,4,3, 1,3,6,5,4,3,2,1, 2,4,7,5,4,3,5,4, 0,2,4,3,2,1,3,0]
i=0;t=0
off=J.get('seed',3)*5
while t<D-.8:
    add(t,pluck(f(pat[(i+off)%32])),.5 if i%4==0 else .32,.35+.3*(i%2),mus)
    if i%8==0:add(t,pluck(base*[1,2**(7/12),2**(9/12),1][(i//8)%4],2.6,.5),.6,.5,mus)
    # dholak-like
    if i%4 in(0,3):
        n=int(.22*R);q=np.arange(n)/R;add(t,np.sin(2*np.pi*(75*q+ (45/18)*(1-np.exp(-18*q))))*np.exp(-q*16),.55,.5,mus)
    if i%4==2:
        n=int(.09*R);q=np.arange(n)/R;add(t,(np.sin(2*np.pi*390*q)+.4*rg.normal(size=n))*np.exp(-q*55),.2,.6,mus)
    t+=bt/2;i+=1
def whoosh(t):
    n=int(.42*R);x=rg.normal(size=n);x=sosfilt(butter(2,[500,3800],'band',fs=R,output='sos'),x);add(t-.2,x*np.hanning(n),.33,.5,fx)
def pop(t,f0=620):
    n=int(.13*R);q=np.arange(n)/R;add(t,np.sin(2*np.pi*(f0*q+1600*q*q))*np.exp(-q*30),.36,.5,fx)
for c in J.get('cuts',[]):whoosh(c)
for p in J.get('pops',[]):pop(p)
for h in J.get('reveals',[]):
  for k,s in enumerate([3,5,7,8]):add(h+k*.07,pluck(f(s)*2,1.2),.5,.5,fx)
def bed(a,b,x,g0,pan=.5):
    n=min(len(x),int((b-a)*R));x=x[:n].copy();q=min(int(.3*R),n//2);x[:q]*=np.linspace(0,1,q);x[-q:]*=np.linspace(1,0,q);add(a,x/(np.abs(x).max()+1e-9),g0,pan,fx)
for a,b,g0 in J.get('rain',[]):
    n=int((b-a)*R);x=sosfilt(butter(2,[900,7500],'band',fs=R,output='sos'),rg.normal(size=n));d=np.zeros(n)
    for k in rg.integers(0,max(1,n-900),int((b-a)*55)):q=np.arange(800)/R;d[k:k+800]+=np.sin(2*np.pi*rg.uniform(1500,4200)*q)*np.exp(-q*260)*rg.uniform(.3,1)*2.2
    bed(a,b,x+d,g0)
for a,b,g0 in J.get('water',[]):
    n=int((b-a)*R);q=np.arange(n)/R;x=sosfilt(butter(2,[300,1500],'band',fs=R,output='sos'),rg.normal(size=n))*(1+.5*np.sin(2*np.pi*2.3*q))
    for k in rg.integers(0,max(1,n-4000),int((b-a)*16)):u=np.arange(3600)/R;f0=rg.uniform(380,900);x[k:k+3600]+=np.sin(2*np.pi*(f0*u+2600*u*u))*np.exp(-u*48)*rg.uniform(.3,.9)
    bed(a,b,x,g0)
for a,b,g0 in J.get('birds',[]):
    n=int((b-a)*R);x=np.zeros(n);k=int(.2*R)
    while k<n-R//2:
        for m in range(rg.integers(2,5)):
            u=np.arange(int(.075*R))/R;f0=rg.uniform(2600,3900);i=k+int(m*.11*R)
            if i+len(u)<n:x[i:i+len(u)]+=np.sin(2*np.pi*(f0*u+rg.uniform(-9000,9000)*u*u))*np.hanning(len(u))
        k+=int(rg.uniform(.7,1.5)*R)
    if n>R:bed(a,b,x,g0,.3)
for h in J.get('thuds',[]):
    n=int(.3*R);q=np.arange(n)/R;add(h,(np.sin(2*np.pi*(62*q+1.6*(1-np.exp(-30*q))))+.5*sosfilt(butter(2,900,fs=R,output='sos'),rg.normal(size=n)))*np.exp(-q*17),.75,.5,fx)
raw=subprocess.run(('ffmpeg -v error -i '+ep+'/vo.mp3 -ac 1 -ar 44100 -f f32le -').split(),capture_output=True).stdout
v=np.zeros(N);a=np.frombuffer(raw,np.float32);v[:len(a)]=a[:N];v/=np.abs(v).max()
e=sosfilt(butter(1,3,fs=R,output='sos'),np.abs(v));duck=1-.55*np.clip(e/.09,0,1)
mus/=np.abs(mus).max();fade=np.ones(N);fade[-int(1.2*R):]=np.linspace(1,0,int(1.2*R))
out=v[:,None]*.85+mus*.24*duck[:,None]*fade[:,None]+fx*.32
wavfile.write(ep+'/mix.wav',R,(np.tanh(out)*32000).astype(np.int16))
