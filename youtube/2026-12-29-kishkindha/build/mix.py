import re
s=open('/home/claude/rp/youtube/2026-12-27-sidh-chano/build/mix.py').read()
h=s[:s.index('A=lambda k,o=0')];exec(h.replace("A=lambda","#"))
import json
g=s[s.index('# own dhol and nagara'):s.index("dh=np.zeros")];exec(g)
fx=np.zeros((NS,2),np.float32)
exec(s[s.index('def thump'):s.index("heart(.12")])
mus=np.zeros((NS,2),np.float32)
G={'low':1.5,'str':1.25,'solo':2.1,'perc':1.05,'brass':.95,'choir':1.0,'bell':1.35,'ost':1.7}
W={'low':.25,'str':.5,'solo':.6,'perc':.35,'brass':.5,'choir':.75,'bell':.7,'ost':.3}
for st in G:
    y,_=sf.read(f'mu_{st}.wav',dtype='float32');y=y[:NS]
    if st in('str','brass','ost'): y=flt(y,7500,'low')
    if st=='perc': y=y+.6*flt(y,110,'low')
    if st=='solo': y=flt(y,6500,'low')
    y=wet(y,HALL,W[st]);mus[:len(y)]+=y*G[st]
dh=np.zeros((NS,2),np.float32);k=0;b=.42/4                     # nagara under the giant
while C+3.65+k*b<P-.1:
    c='D.nnD.n.DDnnD.nn'[k%16];t=C+3.65+k*b
    if c=='D': put(dh,dha(.9),t,.55);put(dh,na(.5,300),t,.5)
    elif c=='n': put(dh,na(.62,345),t,.45)
    k+=1
mus+=wet(dh,HALL,.3)*.42
heart(F+.3,R-.9,1.0,.75)
for t,v in((K+4.95,.6),(R,1.1),(C+.2,.45),(C+1.2,.5),(C+2.2,.6),(C+3.05,.8),(C+3.65,1.),(C+6.5,1.1),(E,1.1)): boom(t,v)
riser(R,1.4,.7);riser(C+3.05,1.8,.6);riser(P,2.6,1.0);riser(E,1.6,.6);swish(F,.5)
temple(E,147,.95,7);temple(E+.02,98,.6,7)
# clips' own sound
nat=np.zeros((NS,2),np.float32)
def clip(f,a,b_,t,gdb,af='anull',fi=.05,fo=.15):
    y=load(f'../clips/{f}.mp4',af,a,b_-a).copy();n=int(fi*SR);y[:n]*=np.linspace(0,1,n)[:,None];n=int(fo*SR);y[-n:]*=np.linspace(1,0,n)[:,None];put(nat,y,t,db(gdb));return y
clip('king',0,6,K,-9,fo=.4);clip('roar',0,2.2,F,-8,'atempo=0.55')
ry=clip('roar',2.2,4.1+.6,F+4.0,1.5);z=load('../clips/roar.mp4','rubberband=pitch=0.72',2.2,2.5);put(nat,wet(z,BIG,.5),F+4.0,.75)
clip('cave',0,C and P-C,C,-1,fo=.02)
# today: birds and light wind, made in code
def bird(t,f,v,n=3):
    for i in range(n):
        m=int(.09*SR);x=np.arange(m)/SR;y=np.sin(2*np.pi*(f*x+(f*.22)*np.sin(2*np.pi*11*x)/22))*np.hanning(m)*v;put(fx,wet(np.stack([y*.6,y],1).astype(np.float32),HALL,.5),t+i*.13)
for t,f,v,n in((P+.55,3300,.05,3),(P+1.6,2700,.035,2),(P+2.9,3600,.045,4),(P+4.4,3000,.04,3),(P+5.6,3400,.05,3),(P+6.3,2600,.03,2)): bird(t,f,v,n)
m=int((E-P+.6)*SR);w=flt(rng.normal(size=(m,2)).astype(np.float32),(180,900),'band');lf=np.interp(np.arange(m),np.linspace(0,m,9),rng.uniform(.5,1,9));w*=lf[:,None];w[:SR]*=np.linspace(0,1,SR)[:,None];w[-SR//2:]*=np.linspace(1,0,SR//2)[:,None];put(fx,w,P,.035)
# narrator
CH=('highpass=f=55,rubberband=pitch=0.935:formant=shifted,equalizer=f=115:t=q:w=.9:g=4.5,equalizer=f=320:t=q:w=1.2:g=-2,equalizer=f=3300:t=q:w=1:g=2.5,treble=g=1.5:f=9000,acompressor=threshold=-24dB:ratio=3.5:attack=6:release=140:makeup=6dB')
nar=np.zeros((NS,2),np.float32)
N=[(.1,1.98,K+.45,-.5),(2.1,6.9,K+2.0,0),(7.18,9.32,F+.35,-1),(9.38,11.7,F+2.35,-.5),(12.42,13.95,C+5.6,3),(15.52,18.75,P+1.0,-1.5),(19.08,21.45,P+4.45,-1)]
for a,b_,t,g in N:
    y=load('../vo/v1.mp3',CH,a,b_-a).copy();k=int(.012*SR);y[:k]*=np.linspace(0,1,k)[:,None];k=int(.06*SR);y[-k:]*=np.linspace(1,0,k)[:,None]
    ac=np.abs(y).max(1)>db(-38);y*=db(-17.5)/np.sqrt((y[ac]**2).mean())*db(g);y=np.tanh(y*1.25)/1.25;y=y+.3*flt(y,140,'low')
    y=np.concatenate([y,np.zeros((int(2.2*SR),2),np.float32)]);y=wet(y,ROOM,.16);y=wet(y,BIG if t==C+5.6 else HALL,.5 if t==C+5.6 else .14);put(nar,y,t)
    print(round(t,2),round(t+b_-a,2))
exec(s[s.index('def env('):s.index('dv=dlg_dry')])
en=env(nar);mus*=(1-.55*en);nat*=(1-.4*en);fx*=(1-.2*en)
bus=mus*1.05+nat*.9+fx*.75                                         # everything of the past dies on the cut
i=int(P*SR);past=mus*1.05+nat*.9;past[i:i+int(3.1*SR)]=0;bus=past+fx*.75
f2=np.ones(NS,np.float32);f2[i:i+int(.0*SR)]=0
# booms and riser tails must not leak over the cut
tail=int(.5*SR);bus[i:i+tail]*=np.linspace(0.02,1,tail)[:,None]**2
out=bus+nar*1.14
k=int(1.3*SR);out[-k:]*=np.linspace(1,0,k)[:,None]**1.5
sf.write('raw.wav',out*.6,SR,subtype='FLOAT')
subprocess.run(['ffmpeg','-v','error','-y','-i','raw.wav','-af','highpass=f=24,acompressor=threshold=-14dB:ratio=1.8:attack=25:release=260:makeup=1.5dB,loudnorm=I=-14:TP=-1.3:LRA=18:linear=false,aresample=48000','-ar','48000','mix.wav'],check=True)
print(subprocess.run("ffmpeg -hide_banner -i mix.wav -af ebur128=peak=true -f null - 2>&1 | tail -12",shell=True,capture_output=True,text=True).stdout)
