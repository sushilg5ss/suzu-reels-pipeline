"""Original score for the vertical short: own march in D, strings, brass, snare, bugle, bansuri. No anthem, no known tune. Written here; GM parts played with FluidR3 (MIT)."""
import mido,subprocess,numpy as np,random
A=lambda x:x+.3
DUR=94.3

random.seed(11);STEMS={}
def n(st,pr,p,t,d,v,h=.008):STEMS.setdefault(st,[]).append((pr,p,max(0,t+random.uniform(-h,h)),d,int(max(1,min(127,v)))))
def ch(st,pr,ps,t,d,v,sp=0):
    for i,p in enumerate(ps):n(st,pr,p,t+i*sp,d,v)
def sw(st,pr,ps,t,d,v0,v1,k=6):
    for i in range(k):
        x=i/(k-1)
        for p in ps:n(st,pr,p,t+d*i/k,d*(1-i/k),(v0+(v1-v0)*x)*(.75 if i else 1))
STR,TRM,CEL,CB,PIZ,HRN,BRS,TBN,TUB,CHA,CHO,TIM,TAI,TOM,BEL,FLU,PAN,SHK,SIT,HRP,SLO,MAR,GTR,WAR,GLK,VIB,CLA,DUL=48,44,42,43,45,60,61,57,58,52,53,47,116,117,14,73,75,77,104,46,49,12,24,89,9,11,71,15
def hit(t,v=110,low=26):
    n('perc',TAI,38,t,2,v);n('perc',TAI,45,t,2,v*.8);n('perc',TIM,38,t,2.5,v*.85);n('perc',TOM,36,t,1.5,v*.7);n('low',CB,low,t,2.4,v*.7);n('brass',TUB,low,t,1.6,v*.55)

C=dict(D=(38,50,57,62,66),DM=(38,50,57,62,66),G=(43,55,59,62,67),A=(45,57,61,64,69),Bm=(47,54,59,62,66),Em=(40,52,59,64,67),Ds=(38,50,57,62,64),Dm=(38,50,57,62,65),Eb=(39,51,58,63,67),Gm=(43,55,58,62,67),Bb=(46,53,58,62,65),C=(36,48,55,60,64),F=(41,53,60,65))
def pad(seq,t,L,v,ins=SLO,low=True):
    for i,c in enumerate(seq):
        ch('str',ins,C[c][1:],t+i*L,L*1.07,v)
        if low:n('low',CB,C[c][0] if C[c][0]>=36 else C[c][0]+12,t+i*L,L*1.05,v*.95)
# raga Pahadi for the walk and the shrine, Bhairav for the cave
TH=((62,0,1.5),(66,1.5,.5),(69,2,1.5),(71,3.5,.5),(74,4,2),(73,6,1),(71,7,1),(69,8,1.5),(67,9.5,.5),(66,10,1),(64,11,1),(62,12,4))
LAM=((69,0,2),(70,2,.5),(69,2.5,1),(65,3.5,1),(67,4.5,1.5),(65,6,.5),(64,6.5,1),(62,7.5,3.5))
AR=((66,0,2),(69,2,1),(67,3,1),(66,4,1.5),(64,5.5,.5),(62,6,2),(59,8,1.5),(62,9.5,.5),(64,10,2),(66,12,1),(64,13,3))
BAN,SAR,CON,DAM,OM,GHU=[],[],[],[],[],[]
def ban(t,b,v=.5,T_=TH,o=1,upto=99,to=BAN):to.append(([(p+12*o,t+x*b,min(d,upto-x)*b) for p,x,d in T_ if x<upto],v))
def sar(t,b,v=.5,T_=LAM,o=-1,upto=99):ban(t,b,v,T_,o,upto,SAR)
def conch(t,d=2.6,v=.6,p=62):CON.append((t,d,v,p))
def damru(t,d,v=.5,r0=5,r1=11):DAM.append((t,d,v,r0,r1))
def om(t,d,v=.5,ps=(38,50,57)):OM.append((t,d,v,ps))
def mel(st,pr,t,b,v,T_=TH,o=0,upto=99):
    for p,x,d in T_:
        if x<upto:n(st,pr,p+12*o,t+x*b,d*b*1.04,v*(1.06 if x%4==0 else 1))
RIFF=(0,12,0,16,19,12,14,12);RIFP=(0,12,16,12,19,16,12,9)
def ost(t,t1,b,v,roots=(38,),bar=8,pr=CEL,rf=RIFF):
    k=0
    while t+k*b<t1-.05:r=roots[(k//(bar*2))%len(roots)];n('ost',pr,r+rf[k%len(rf)],t+k*b,b*1.1,v*(1.2 if k%8==0 else 1 if k%4==0 else .74));k+=1
def pz(t,t1,b,v,roots=(50,50,55,48),g=.35):
    k=0
    while t+k*b<t1-.05:
        r=roots[(k//8)%len(roots)]
        if k%8 in(0,3,4,6,7):n('ost',PIZ,r+RIFP[k%8],t+k*b,.3,v*(1.15 if k%8==0 else .85))
        if k%4==2:GHU.append((t+k*b,g))
        k+=1
def drum(t0,t1,b,v,p='slow',g=.0,cres=None):
    """b = quarter note"""
    P_=dict(slow=((0,36,1),(1.5,43,.45),(2,41,.6),(3.5,43,.4)),walk=((0,36,1),(1,45,.42),(1.5,45,.35),(2,38,.8),(2.75,45,.35),(3,45,.5),(3.5,47,.3)),war=((0,36,1),(.5,41,.55),(.75,41,.5),(1,38,.85),(1.5,43,.5),(1.75,43,.45),(2,36,1),(2.5,41,.6),(3,38,.9),(3.25,43,.5),(3.5,45,.65),(3.75,45,.6)),pulse=((0,36,1),(2,36,.7)),march=((0,36,1),(1,43,.28),(2,36,.85),(3,43,.28),(3.5,43,.34)))[p];t=t0
    while t<t1-.05:
        for x,k,a in P_:
            T=t+x*b
            if T<t1-.03:q=v if cres is None else cres+(v-cres)*(T-t0)/(t1-t0);n('perc',TAI,k,T,1,q*a);n('perc',TOM,k-2,T,.8,q*a*.6)
        if g:
            for x in(0,1,2,3):
                if t+x*b<t1:GHU.append((t+x*b,g*(1 if x%2 else .7)))
        t+=4*b
def lift(t,d,v=90):sw('str',TRM,(50,57,62,66),t,d,18,v,8);sw('low',CB,(38,),t,d,26,v,8);sw('perc',TIM,(38,),t+d*.35,d*.65,18,v,max(6,int(d*4)))
def epic(T0,b,seq,v=94,per=3,m=True):
    for i,c in enumerate(seq):ch('choir',CHA,C[c][1:],T0+i*per*b,per*b*1.03,v);ch('brass',HRN,C[c][1:4],T0+i*per*b,per*b,v*.72);ch('low',CB,(C[c][0],),T0+i*per*b,per*b,v*.9);ch('str',STR,C[c][1:],T0+i*per*b,per*b*1.02,v*.7)
    if m:mel('brass',HRN,T0,b,v);mel('str',STR,T0,b,v,o=1);mel('brass',TBN,T0,b,v*.8,o=-1)
TAN=[]   # (time, level) drone automation
def dr(t,l):TAN.append((t,l))
def gb(t,p=50,v=74,d=6):n('bell',BEL,p,t,d,v)
def road(t):hit(t+.1,112);conch(t+.15,2.2,.34,57);gb(t+.12,50,90);damru(t+.9,1.3,.34)
def bells(t,k=3,v=70,g=.7):
    for i in range(k):gb(t+i*g,(62,66,69,74)[i%4],v-i*4,5)
def san(t,b,v,T_=TH,o=0,upto=99):          # santoor with its shiver on long notes
    for p,x,d in T_:
        if x>=upto:continue
        n('solo',DUL,p+12*o,t+x*b,d*b+1.2,v)
        if d>=1:
            for k in range(int(d*b/.105)):n('solo',DUL,p+12*o,t+x*b+.105*(k+1),.6,v*(.42-.02*min(k,12)))
def walk(t,t1,v=54,b=.52,seq=('D','G','A','D'),low=34,g=.3,riff=True):
    pz(t,t1,b/2,v,(50,50,55,57),g);drum(t,t1,b,v,'walk',0);L=max(1.6,(t1-t)/max(1,round((t1-t)/(b*4))));k=int(round((t1-t)/L));pad([seq[i%len(seq)] for i in range(k)],t,L,low)
def myst(t,t1,v=26,low=38,ps=(50,57,62)):ch('str',TRM,ps,t,t1-t,v);n('low',CB,low-12 if low>=38 else low,t,t1-t,v*1.9);dr(t,.35)

TRP,OBO,BSN=56,68,70
SN=[]   # snare hits (time, level, kind)
def roll(t,d,v0,v1,r=17):
    k=int(d*r)
    for i in range(k):x=i/max(1,k-1);SN.append((t+d*i/k,v0+(v1-v0)*x*x,0))
    SN.append((t+d,v1*1.25,1))
CAD=((0,1,1),(1,.62,0),(1.5,.45,0),(1.75,.5,0),(2,.9,1),(3,.6,0),(3.25,.42,0),(3.5,.55,0),(3.75,.42,0))
def cad(t0,t1,b,v):
    t=t0
    while t<t1-.05:
        for x,a,k in CAD:
            if t+x*b<t1-.03:SN.append((t+x*b,v*a,k))
        t+=4*b
def march(t,t1,v=62,b=.5,seq=('D','G','A','D'),sn=.34,mel_=None,o=0,ins=STR,lowv=1):
    """the walking pulse of the film"""
    k=max(1,round((t1-t)/(b*4)));L=(t1-t)/k;b=L/4;pad([seq[i%len(seq)] for i in range(k)],t,L,v*.62);drum(t,t1,b,v*.95,'march');cad(t,t1,b,sn)
    kmarch(t,t1,b,v*1.25)
    q=0
    while t+q*b<t1-.05:
        r=C[seq[(q//4)%len(seq)]][0];r=r if r>=36 else r+12;n('ost',CEL,r+(0,7,12,7)[q%4],t+q*b,b*.55,v*lowv*(1 if q%2==0 else .8));q+=1
    if mel_:mel('str' if ins==STR else 'brass' if ins in(HRN,TRP) else 'solo',ins,t,b,v*.92,mel_,o,int((t1-t)/b))
    return b
def info(t,t1,v=50,b=.52,seq=('D','Bm','G','A'),sn=.0):
    k=max(1,round((t1-t)/(b*4)));L=(t1-t)/k;b=L/4;pz(t,t1,b/2,v,(50,47,55,57),0);drum(t,t1,b,v*.8,'pulse');pad([seq[i%len(seq)] for i in range(k)],t,L,v*.60)
    if sn:cad(t,t1,b,sn)
def tens(t,t1,b=.5,v=58):myst(t,t1,26,38,(50,53,57));ost(t,t1,b/2,v,(38,38,41,36),rf=(0,12,7,12,0,12,8,7));drum(t,t1,b,v*.8,'pulse')
def soar(T0,b,seq=('D','Bm','A','D'),v=92,m=True):
    epic(T0,b,seq,v,4,m);crash(T0,v*1.15)
    if m and len(seq)>1:band(T0,b,seq,v*.86)
    for i in range(len(seq)*4):KT.append((36,T0+i*b,v*(1.1 if i%2==0 else .7)))
def glock(t,ps=(86,90,93),v=58,g=.09):
    for i,p in enumerate(ps):n('bell',GLK,p,t+i*g,1.6,v)
GHU.clear()
PIC,PIPE,TPT=72,109,56
KT=[]   # real drum kit: (note, time, velocity)
def crash(t,v=104):KT.append((49,t,v));KT.append((57,t+.006,v*.8))
def band(T0,b,seq,v=88,mel_=TH,pipe=False,bars=None):
    """full parade band: trumpets and trombones on the tune, tuba um-pa, piccolo above, pipes if asked"""
    L=len(seq)
    for i,c in enumerate(seq):
        r=C[c][0];r=r if r>=36 else r+12;ch('bnd',TUB,(r,),T0+i*4*b,b*.8,v);ch('bnd',TUB,(r+7,),T0+(i*4+2)*b,b*.8,v*.86)
        for q in(1,3):ch('bnd',HRN,[x for x in C[c][2:5]],T0+(i*4+q)*b,b*.42,v*.62)
    u=L*4;mel('bnd',TPT,T0,b,v,mel_,0,u);mel('bnd',TPT,T0,b,v*.72,tuple((p-(3 if p in(62,69,74) else 4),x,d) for p,x,d in mel_),0,u);mel('bnd',TBN,T0,b,v*.86,mel_,-1,u);mel('bnd2',PIC,T0,b,v*.62,mel_,1,u)
    if pipe:mel('pipe',PIPE,T0,b,v*.8,mel_,1,u);n('pipe',PIPE,50,T0,u*b,v*.42);n('pipe',PIPE,57,T0,u*b,v*.36)
def kmarch(t,t1,b,v=92):
    q=0
    while t+q*b<t1-.05:
        KT.append((36,t+q*b,v*(1 if q%2==0 else .62)))
        if q%4 in(1,3):KT.append((42 if q%8!=7 else 46,t+q*b,v*.42))
        q+=1
    crash(t,v)

b=.47
# hook: full band from the first frame
crash(0,118);hit(.02,120);soar(.02,b,('D','Bm'),92);kmarch(.02,3.7,b,112);cad(.02,2.6,b,.5);roll(A(2.0),.72,.1,.7);hit(A(2.75),127);ch('brass',TBN,(38,45,50),A(2.75),1.2,92);crash(A(2.75),120)
# 1950
t=A(4.05);dr(0,.2);hit(t,104);myst(t,t+1.6,26,38,(50,53,57));march(t+1.5,t+5.8,64,b,('D','G'),.34,TH,0,HRN);hit(A(7.6),98)
# ticket
t=A(10);info(t,t+4.0,58,b,('G','A'),.2);roll(t+3.1,.95,.06,.5);hit(A(14.08),122);crash(A(14.08),110);ch('brass',HRN,(50,57,62,66),A(14.08),1.3,88);glock(A(14.1),(86,90,93,98),70)
# sale
t=A(15.75);hit(t,104);march(t,t+3.9,60,b,('Bm','G'),.26);hit(A(18.7),96);march(A(19.7),A(24.9),62,b,('D','G','A'),.30,AR,0);[(n('perc',TAI,40,A(x),1.4,92),glock(A(x+.05),(86,90),54)) for x in(20.65,22.65,23.75)]
tens(A(24.9),A(28.6),b,58);roll(A(27.4),1.25,.05,.5);hit(A(28.65),122);ch('brass',TBN,(38,44,50),A(28.65),1.0,86);march(A(29.55),A(33.9),64,b,('Bm','G','A'),.34);hit(A(31.65),96);roll(A(33.3),.95,.06,.5)
# free
t=A(34.35);hit(t,110);glock(A(35.0),(86,90,93,98),66);bb=(A(41.15)-A(36.35))/12;band(A(36.35),bb,('D','G','A'),84,TH,True);kmarch(A(36.35),A(41.15),bb,112);cad(A(36.35),A(41.15),bb,.46);hit(A(41.15),104);walk(A(41.2),A(46.1),60,.45,('D','G','A'));ban(A(41.2),.40,.5,TH,0,11);san(A(43.4),.34,46,AR,0,8)
# metro, gate
t=A(46.15);march(t,A(53.8),60,b,('D','G','Bm','A'),.28);[(hit(A(x),88),glock(A(x+.03),(86,93),54)) for x in(50.4,52.2)];hit(A(53.95),104);tens(A(53.95),A(58.2),.42,62);[n('perc',TAI,38,A(x),1.1,100) for x in(55.5,56.1,56.5,57.1)];roll(A(57.6),1.0,.06,.55)
# flag and the 21 guns
t=A(58.65);hit(t,122);crash(t,112);soar(t,.40,('G','DM'),98,False);n('brass',TRP,62,t+.1,.5,70);n('brass',TRP,66,t+.6,.5,72);n('brass',TRP,69,t+1.1,1.6,76);sw('str',TRM,(50,57,62),A(61.9),6.1,22,104,14);sw('choir',CHA,(50,57,62,66),A(63.5),4.5,26,104,12);roll(A(62.0),2.4,.03,.26);roll(A(67.4),1.35,.08,.9)
# the sky
t=A(68.8);hit(t,127);crash(t,124);bb=(A(75.85)-t)/16;band(t,bb,('D','G','A','DM'),108,TH,True);epic(t,bb,('D','G','A','DM'),96,4,False);kmarch(t,A(75.85),bb,124);cad(t,A(75.85),bb,.62);hit(A(72.75),124);crash(A(72.75),118)
# retreat
t=A(75.9);ch('str',SLO,(50,57,62,66),t,2.0,58)
for p,x,d in((62,0,.4),(66,.4,.4),(69,.8,.9)):n('brass',TRP,p,t+.1+x,d,64)
lift(A(77.2),1.8,104);roll(A(78.2),.8,.05,.5);hit(A(79.0),124);crash(A(79.0),112);soar(A(79.0),.46,('D','G'),94,False);glock(A(79.05),(86,90,93,98,102),74)
# end
t=A(82.75);hit(t,110);march(t,A(88.3),62,b,('G','A','D'),.38,AR,0,HRN);roll(A(87.5),1.0,.08,.8);T0=A(88.55);hit(T0,127);crash(T0,124);band(T0,.40,('D','A'),104,TH,True);epic(T0,.40,('D','A'),100,4,False);kmarch(T0,T0+3.2,.40,122);cad(T0,T0+3.2,.40,.6);hit(T0+3.2,124);crash(T0+3.2,120);ch('str',STR,C['DM'][1:],T0+3.2,2.2,84);ch('choir',CHA,C['DM'][1:],T0+3.2,2.2,84);ch('brass',HRN,C['DM'][1:4],T0+3.2,1.9,84)
for tt,v,k in SN:KT.append((38 if not k else 40,tt,min(127,30+v*104)))
GHU.clear();TAN[:]=[(0,.2),(DUR-1,.2),(DUR,0)]
TPS=960
def render(st,ev):
    pr=sorted({e[0] for e in ev});cm={p:(i if i<9 else i+1) for i,p in enumerate(pr)};assert len(pr)<16;tr=mido.MidiTrack();mf=mido.MidiFile(ticks_per_beat=480);mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000,time=0))
    ms=[(0,0,mido.Message('program_change',channel=c,program=p)) for p,c in cm.items()]+[(0,1,mido.Message('control_change',channel=c,control=91,value=0)) for c in cm.values()]
    for p,k,t,d,v in ev:ms.append((int(t*TPS),3,mido.Message('note_on',channel=cm[p],note=int(k),velocity=v)));ms.append((int((t+max(.05,d))*TPS),2,mido.Message('note_off',channel=cm[p],note=int(k))))
    ms.sort(key=lambda x:(x[0],x[1]));last=0
    for a,_,m in ms:tr.append(m.copy(time=a-last));last=a
    tr.append(mido.MetaMessage('end_of_track',time=TPS*4));mf.save(f'mu/{st}.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.35','-r','48000','-O','float','-T','wav','-F',f'mu/{st}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'mu/{st}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

def render_kit():
    tr=mido.MidiTrack();mf=mido.MidiFile(ticks_per_beat=480);mf.tracks.append(tr);ms=[(0,0,mido.Message('program_change',channel=9,program=48))]
    for k,t,v in KT:
        t=max(0,t+random.uniform(-.004,.004));ms.append((int(t*TPS),3,mido.Message('note_on',channel=9,note=k,velocity=int(max(1,min(127,v))))));ms.append((int((t+.3)*TPS),2,mido.Message('note_off',channel=9,note=k)))
    ms.sort(key=lambda x:(x[0],x[1]));last=0
    for a,_,m in ms:tr.append(m.copy(time=a-last));last=a
    tr.append(mido.MetaMessage('end_of_track',time=TPS*3));mf.save('mu/kit.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.5','-r','48000','-O','float','-T','wav','-F','mu/kit.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2','mu/kit.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
    import soundfile as sf;y,_=sf.read('mu/kit.wav',dtype='float32');print('kit',len(KT),float(np.sqrt((y**2).mean())),float(np.abs(y).max()))
SR=48000;NS=int(DUR*SR)+SR*2
def syn():
    import soundfile as sf
    from scipy.signal import butter,sosfilt,lfilter
    f4=np.float32;R=np.random.default_rng(3);hz=lambda p:440*2**((p-69)/12)
    fl=lambda x,f,k,o=2:sosfilt(butter(o,f,k,fs=SR,output='sos'),x,axis=0)
    def put(o,y,t,g=1.,pan=0.):
        i=int(t*SR)
        if i<0:y=y[-i:];i=0
        y=y[:max(0,len(o)-i)];o[i:i+len(y),0]+=y*g*(1-max(0,pan));o[i:i+len(y),1]+=y*g*(1+min(0,pan))
    # tanpura: plucked strings, buzzing bridge
    def pluck(p,d):
        f=hz(p);m=int(d*SR);x=np.arange(m)/SR;y=np.zeros(m)
        for h in range(1,34):
            if f*h>9000:break
            pk=.10+.016*h                                   # jivari: harmonics bloom one after another
            y+=np.sin(2*np.pi*f*h*(1+.00006*h*h)*x+R.uniform(0,6))*(x/pk)**.8*np.exp(-(x/pk-1)*.35)*np.exp(-x*(.42+.05*h))/(h**.55)
        y*=np.minimum(1,x/.006)*np.minimum(1,(d-x)/.4);return (y/np.abs(y).max()).astype(f4)
    S={p:pluck(p,5.5) for p in(45,50,38)};o=np.zeros((NS,2),f4);t=0;tx,ty=zip(*sorted(TAN));lev=lambda t:float(np.interp(t,tx,ty))
    while t<DUR:
        for x,p,a,pn in((0,45,.8,-.25),(.95,50,.75,.2),(1.75,50,.7,.3),(2.5,38,1,-.1)):
            if t+x<DUR:put(o,S[p],t+x,a*.2,pn)
        t+=3.55
    e=np.interp(np.arange(NS)/SR,tx,ty).astype(f4)[:,None];sf.write('mu/tan.wav',o*e,SR,subtype='FLOAT')
    # gliding lead voices
    def lead_(nt,v,kind):
        t0=nt[0][1];t1=max(a+d for _,a,d in nt)+.5;m=int((t1-t0)*SR);x=np.arange(m)/SR;pc=np.zeros(m);am=np.zeros(m)
        for i,(p,a,d) in enumerate(nt):
            j,k=int((a-t0)*SR),int((a-t0+d)*SR);pc[j:]=p;am[j:k]=1
        gl=.055 if kind=='b' else .085;al=1-np.exp(-1/(gl*SR));pc=lfilter([al],[1,-(1-al)],pc,zi=[pc[0]*(1-al)])[0];am=lfilter([1/(.05*SR)],[1,-(1-1/(.05*SR))],am);
        vb=np.zeros(m)
        for p,a,d in nt:
            j,k=int((a-t0)*SR),int((a-t0+d)*SR);u=np.arange(k-j)/SR;vb[j:k]=np.clip((u-.22)/.35,0,1)
        vb=lfilter([.0006],[1,-.9994],vb);pc=pc+vb*(.16 if kind=='b' else .24)*np.sin(2*np.pi*(5.1 if kind=='b' else 5.6)*x);ph=2*np.pi*np.cumsum(hz(pc))/SR;nz=R.normal(size=m)
        if kind=='b':y=np.sin(ph)+.34*np.sin(2*ph)+.20*np.sin(3*ph)+.05*np.sin(4*ph)+.03*np.sin(5*ph);y=y*(1+.06*np.sin(2*np.pi*5.1*x)*vb)+.11*fl(nz,(900,5200),'band');y=fl(y,5200,'low')
        else:
            y=sum(np.sin(h*ph+h*.4)/h**.85 for h in range(1,22));y=y*(1+.10*fl(nz,30,'low')*8);b=.35*y+1.0*fl(y,(280,560),'band')+.8*fl(y,(900,1500),'band')+.5*fl(y,(2200,3300),'band');y=fl(b,5200,'low')
        y=y*am;return (y/(np.abs(y).max()+1e-9)*v).astype(f4),t0
    for nm,L,k in(('ban',BAN,'b'),('sar',SAR,'s')):
        o=np.zeros((NS,2),f4)
        for nt,v in L:y,t0=lead_(nt,v,k);put(o,y,t0,.5,.1 if k=='b' else -.12)
        sf.write(f'mu/{nm}.wav',o,SR,subtype='FLOAT')
    # low chant: Om, a small choir of formant voices
    o=np.zeros((NS,2),f4)
    for t,d,v,ps in OM:
        m=int(d*SR);x=np.arange(m)/SR;u=x/d
        for p in ps:
            for q in range(4):
                f=hz(p)*(1+R.normal()*.0035);ph=2*np.pi*np.cumsum(f*(1+.004*np.sin(2*np.pi*R.uniform(4.2,5.4)*x+R.uniform(0,6))+.002*np.sin(2*np.pi*.7*x+q)))/SR;s=sum(np.sin(h*ph)/h**.8 for h in range(1,int(min(40,3600/f))))
                a=fl(s,(330,520),'band')+.75*fl(s,(680,900),'band')+.16*fl(s,(2300,2900),'band')+.25*fl(s,200,'low');mm=.9*fl(s,260,'low')+.10*fl(s,(900,1200),'band');w=np.clip((u-.55)/.2,0,1);y=a*(1-w)+mm*w
                y*=np.minimum(1,x/.45)*np.minimum(1,(d-x)/.7)**1.2;put(o,(y/np.abs(y).max()).astype(f4),t+R.uniform(0,.06),v*.12*(1.2 if p<45 else .8),R.uniform(-.6,.6))
    sf.write('mu/om.wav',o,SR,subtype='FLOAT')
    # conch, damru, ankle bells
    o=np.zeros((NS,2),f4)
    for t,d,v,p in CON:
        m=int(d*SR);x=np.arange(m)/SR;u=x/d;pc=p-3.2*np.exp(-x*7)-1.2*np.clip((u-.86)/.14,0,1)+.10*np.sin(2*np.pi*4.6*x)*np.clip(x-.5,0,1);ph=2*np.pi*np.cumsum(hz(pc))/SR;br=np.minimum(1,x/.35)*np.minimum(1,(1-u)/.16)
        y=sum(np.sin(h*ph)*g*br**(1+.35*h) for h,g in((1,1),(2,.62),(3,.42),(4,.20),(5,.12),(6,.06),(7,.04)))+.05*fl(R.normal(size=m),(500,2600),'band')*br;put(o,(y/np.abs(y).max()).astype(f4),t,v*.5)
    x=np.arange(int(.13*SR))/SR;hits=[(np.sin(2*np.pi*(f*x+f*.05*(1-np.exp(-x*60))))*np.exp(-x*46)+.35*np.sin(2*np.pi*f*1.59*x)*np.exp(-x*70)+.25*fl(R.normal(size=len(x)),(900,4200),'band')*np.exp(-x*130)).astype(f4) for f in(325,262)]
    for t,d,v,r0,r1 in DAM:
        a=0;k=0
        while a<d:put(o,hits[k%2],t+a+R.uniform(-.006,.006),v*(.75+.25*np.sin(np.pi*a/d))*(1 if k%2==0 else .85),-.2 if k%2 else .2);a+=1/(r0+(r1-r0)*a/d);k+=1
    x=np.arange(int(.16*SR))/SR
    for t,v in GHU:
        y=np.zeros(len(x))
        for q in range(7):z=R.uniform(0,.03);f=R.uniform(4200,8600);y+=np.sin(2*np.pi*f*x)*np.exp(-np.maximum(0,x-z)*55)*(x>z)
        put(o,(y/7).astype(f4),t+R.uniform(-.006,.006),v*.34,R.uniform(-.5,.5))
    x=np.arange(int(.22*SR))/SR
    for t,v,k in SN:
        nb=R.normal(size=(len(x),2));y=(fl(nb,(1400,8200),'band')*np.exp(-x*(26 if k else 38))[:,None]+.55*fl(nb,(260,900),'band')*np.exp(-x*48)[:,None])+(.55*np.sin(2*np.pi*(186*x+9*(1-np.exp(-x*60))/60*10))*np.exp(-x*34))[:,None];put(o,(y*.34*np.minimum(1,x/.0012)[:,None]).astype(f4)*(.9+.2*R.random()),t+R.uniform(-.004,.004),v*1.1,0) if False else None
        i=int((t+R.uniform(-.004,.004))*SR)
        if i<0:continue
        y=(y*.34*np.minimum(1,x/.0012)[:,None]*v*(.9+.2*R.random())).astype(f4);y=y[:max(0,len(o)-i)];o[i:i+len(y)]+=y
    sf.write('mu/rit.wav',o,SR,subtype='FLOAT')
if __name__=='__main__':
    import soundfile as sf
    syn();print('synth ok',flush=True)
    render_kit()
    for st,ev in STEMS.items():render(st,ev);y,sr=sf.read(f'mu/{st}.wav',dtype='float32');print(st,len(ev),round(len(y)/sr,1),'rms',round(float(np.sqrt((y**2).mean())),4),flush=True)
    for st in('tan','ban','sar','om','rit'):y,_=sf.read(f'mu/{st}.wav',dtype='float32');print(st,'rms',round(float(np.sqrt((y**2).mean())),4),'pk',round(float(np.abs(y).max()),2))
