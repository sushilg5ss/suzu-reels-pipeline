import sys,subprocess,numpy as np,wave
sys.path.insert(0,'/home/claude/kumbh')
import music as M
from edl import *
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;N=int((TOTAL+.05)*SR);rng=np.random.default_rng(5)
def load(f,a=0,d=None):
    c=['ffmpeg','-v','quiet','-ss',str(a)]+(['-t',str(d)] if d else [])+['-i',f,'-ar',str(SR),'-ac','2','-f','f32le','-']
    return np.frombuffer(subprocess.run(c,capture_output=True).stdout,np.float32).reshape(-1,2).astype(float)
def rms(x): return np.sqrt((x**2).mean()+1e-12)
def env_rms(m,w=.05):
    k=int(SR*w);return np.sqrt(np.convolve(m**2,np.ones(k)/k,'same')+1e-12)
def fade(x,a=.02,b=.04):
    x=x.copy();n=int(a*SR);m=int(b*SR);x[:n]*=np.linspace(0,1,n)[:,None];x[-m:]*=np.linspace(1,0,m)[:,None];return x
def add(o,y,t,g=1.):
    i=int(t*SR)
    if y.ndim==1:y=np.stack([y,y],1)
    if i<0:y=y[-i:];i=0
    y=y[:max(0,len(o)-i)];o[i:i+len(y)]+=y*g
nat=np.zeros((N,2));dlg=np.zeros((N,2))
def comp(x,th=.10,r=3.):   # gentle levelling of speech
    e=env_rms(x.mean(1),.03);g=np.where(e>th,(e/th)**(1/r-1),1.);k=int(.02*SR);g=np.convolve(g,np.ones(k)/k,'same');return x*g[:,None]
for (n,a,b,*_),t in zip(E,T):
    if n[0]=='P': continue
    x=load(f'raw/{n}_720.mp4',max(0,a-.05),b-a+.12);sp=[(p,q) for c,p,q,_,_ in SUB if c==n and p<b and q>a]
    if sp:     # clip that holds speech: bring the voice to one common level
        m=x.mean(1);act=[];
        for p,q in sp:
            s=x[int((max(p,a)-a+.05)*SR):int((min(q,b)-a+.05)*SR)];e=env_rms(s.mean(1));act.append(s[e>.35*e.max()])
        g=.135/rms(np.concatenate(act));add(dlg,comp(fade(x*g)),t-.05)
    else: add(nat,fade(x)*min(6,.030/max(rms(x),.004)),t-.05)
nar=load('raw/nar.mp4');e=env_rms(nar.mean(1));nar=comp(fade(nar*(.14/rms(nar[e>.35*e.max()]))));P0=T[[x[0] for x in E].index('P1')];add(dlg,nar[:int(8.95*SR)],P0+.05)
# ---- score
mus=np.zeros((N,2));fx=np.zeros((N,2));hz=M.hz
def piz(m,d=.5): y=M.pluck(m,d,.35,.985);n=len(y);return y*np.exp(-np.arange(n)/SR*6)
def bas(m,d=.7):
    n=int(SR*d);t=np.arange(n)/SR;f=hz(m);return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t))*np.exp(-t*4.2)*np.minimum(1,t/.004)
def sneaky(t0,t1,root=45,bpm=112,g=.13,seed=1):   # tip-toe comedy: pizzicato + bass + wood ticks
    r=np.random.default_rng(seed);b=60/bpm;ph=[[0,None,3,None,7,6,None,3],[0,None,3,None,8,7,None,None],[0,3,None,6,7,None,10,None],[12,None,10,7,6,None,3,None]]
    k=0;t=t0
    while t<t1-.1:
        q=ph[(k//8)%4][k%8]
        if q is not None: add(mus,np.stack([piz(root+12+q)*.9,piz(root+12+q)],1),t,g*(1.15 if k%4==0 else .85))
        if k%4==0: add(mus,bas(root-12+(0 if (k//8)%2==0 else -2 if k%8 else 0)),t,g*1.5)
        if k%4==2: add(mus,M.shaker(),t,g*.32)
        t+=b/2;k+=1
def drone(t0,t1,m=33,g=.06,up=0):
    n=int((t1-t0)*SR);t=np.arange(n)/SR;y=np.zeros(n)
    for k,a in((0,1),(7,.45),(12,.35),(13,.18)):
        f=hz(m+k)*(1+up*(t/t[-1])**2);y+=a*np.sin(2*np.pi*np.cumsum(f)/SR+k)*(.7+.3*np.sin(2*np.pi*(.17+k*.01)*t))
    ev=np.minimum(1,t/.8)*np.minimum(1,(t[-1]-t)/.25);add(mus,y*ev,t0,g)
def heart(t0,t1,bpm=66,g=.35):
    t=t0
    while t<t1-.3: add(mus,M.drum(42,.6),t,g);add(mus,M.drum(40,.5),t+.24,g*.6);t+=60/bpm
def boom(t,g=.6): n=int(1.9*SR);x=np.arange(n)/SR;y=np.sin(2*np.pi*(34*x+22*(1-np.exp(-x*9))/9*3))*np.exp(-x*2.6)+M.lp(rng.normal(size=n),260)*np.exp(-x*9)*2.2;add(fx,y/np.abs(y).max(),t,g)
def riser(t1,d=1.6,g=.16):
    n=int(d*SR);x=np.arange(n)/n;w=M.hp(rng.normal(size=n),700)*x**2.6;y=M.lp(w,5200)+.35*np.sin(2*np.pi*np.cumsum(120+520*x**2)/SR)*x**2;add(fx,y/np.abs(y).max()*np.minimum(1,(1-x)*40),t1-d,g)
def whoosh(t,g=.12):
    n=int(.34*SR);x=np.arange(n)/n;y=M.lp(M.hp(rng.normal(size=n),400),3200)*np.sin(np.pi*x)**2;add(fx,y/np.abs(y).max(),t-.17,g)
def sting(t,g=.22):   # comic low "dun-dunn"
    for dt,m in((0,45),(0,51),(0,57)): add(mus,M.pluck(m,1.2,.9,.994),t+dt,g*.7)
    add(mus,M.drum(50,.9),t,g*1.6)
def ding(t,m=86,g=.10): add(fx,M.bell(m,1.6),t,g)
def engine(t0,t1,g=.5,acc=0):   # slow single cylinder idle, my own synthesis
    t=t0;k=0
    while t<t1:
        n=int(.17*SR);x=np.arange(n)/SR;y=np.sin(2*np.pi*(58*x+.9*(1-np.exp(-x*60))))*np.exp(-x*26)+.5*M.lp(rng.normal(size=n),620)*np.exp(-x*55);u=min(1,(t-t0)/.7)
        add(fx,y/np.abs(y).max(),t,g*u*(1 if k%2==0 else .72));t+=(.215 if k%2==0 else .185)*(1-acc*(t-t0)/(t1-t0+1e-6))*(1+rng.normal()*.02);k+=1
A=lambda c,x: at(c,x)
boom(.38,.55);drone(0,4.7,33,.05);heart(.9,4.4,72,.22)
riser(4.72,1.2,.10);sting(A('s1b',9.15),.26)
s2=T[3];sneaky(s2+.05,T[5]-.05,45,104,.125,1);whoosh(s2);ding(A('s2',9.62))
s3=T[5];whoosh(s3);sneaky(s3+.05,T[7]-.55,47,116,.125,2);sting(A('s3',9.45),.22)
s4=T[7];whoosh(s4);sneaky(s4+.05,T[10]-.2,45,108,.115,3)
for x in(A('s4',.9),A('s4',3.35)): 
    for j in range(5): add(fx,M.hp(rng.normal(size=int(.05*SR)),2600)*np.exp(-np.arange(int(.05*SR))/SR*90)*.3,x+j*.075+rng.random()*.02,.12)
s5=T[10];drone(s5,T[12],33,.055,.0);heart(s5+2.35,T[13]-.2,78,.26);engine(A('s5',3.05),A('s5',5.0),.42);engine(A('s5',7.35),A('s5',9.78),.16)
s6=T[12];riser(s6+.05,1.0,.10);drone(s6,T[14]-.02,35,.055,.06);boom(A('s6',2.35),.42);riser(T[14],1.5,.17);heart(T[13]+.1,T[14]-.4,92,.22)
s7=T[14];boom(s7,.35)
ch=[(50,57,62,66),(47,54,59,62),(43,50,55,62)]
for i,c in enumerate(ch): add(mus,M.pad(c,3.9,1100,.9),s7+i*2.8-.1,.085)
for t,m,d in((s7+1.0,69,2.0),(s7+3.0,74,1.7),(s7+4.7,71,1.6),(s7+6.2,69,1.9)): add(mus,M.rev(np.stack([M.flute(m,d)]*2,1),.6),t,.060)
add(fx,M.bell(74,5),A('s7b',7.1),.09)
s8=T[17];sneaky(s8+.35,A('s8',2.30),45,96,.11,4);sting(A('s8',3.05),.34)
sneaky(A('s8',3.45),A('s8',7.0),45,152,.13,5);
for j,m in enumerate((69,73,76,81)): add(mus,piz(m,.8),A('s8',7.35)+j*.11,.15)
P=T[19];whoosh(P,.10)
for i,c in enumerate([(50,57,62,66),(43,50,55,59),(45,52,57,61),(50,57,62,66)]): add(mus,M.pad(c,3.6,1200,.8),P+i*2.35-.1,.075)
for i,(m,t) in enumerate(zip((62,66,69,74,71,69,66,69,74,78),np.arange(10)*.9)): add(mus,M.pluck(m,2.4,.45),P+.2+t,.085)
add(fx,M.bell(74,6),P+4.55,.12);add(fx,M.bell(81,5),P+7.75,.07)
S=T[21];sneaky(S+.05,S+5.6,50,100,.075,6);ding(S+5.5,86,.08)
for m in(50,57,62,66,74): add(mus,M.pluck(m,2.6,.6),S+6.55,.10)
mus=mus+0*M.rev(mus,.2);mus=M.rev(mus,.16)
# ---- duck the score under speech, master
sp=env_rms(dlg.mean(1),.12);duck=1-.52*np.clip((sp-.02)/.06,0,1);k=int(.12*SR);duck=np.convolve(duck,np.ones(k)/k,'same')
o=dlg+nat+(mus*.85)*duck[:,None]+fx*(.35+.65*duck)[:,None]
o=o[:int(TOTAL*SR)];o[-int(.35*SR):]*=np.linspace(1,0,int(.35*SR))[:,None]
def w(f,x): 
    x=np.clip(x,-1,1)
    with wave.open(f,'wb') as h: h.setnchannels(2);h.setsampwidth(2);h.setframerate(SR);h.writeframes((x*32767).astype('<i2').tobytes())
w('mix_raw.wav',np.tanh(o*.9)/.9*.8);w('dlg.wav',dlg*.7)
