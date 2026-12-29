"""Original score for 'Kishkindha': written note by note here, played with FluidR3 GM (MIT licence)."""
import mido,subprocess,numpy as np,random,sys
from edl import *
random.seed(7)
STEMS={}   # stem -> list of (prog,bank,pitch,t,dur,vel)
def n(st,pr,p,t,d,v,h=.006): STEMS.setdefault(st,[]).append((pr,p,max(0,t+random.uniform(-h,h)),d,int(max(1,min(127,v)))))
def ch(st,pr,ps,t,d,v,sp=0):
    for i,p in enumerate(ps): n(st,pr,p,t+i*sp,d,v)
def sw(st,pr,ps,t,d,v0,v1,k=6):          # swell by restriking softly louder layers
    for i in range(k):
        x=i/(k-1); 
        for p in ps: n(st,pr,p,t+d*i/k,d*(1-i/k),(v0+(v1-v0)*x)*(.75 if i else 1))
STR,TRM,CEL,CB,PIZ,HRN,BRS,TBN,TUB,CHA,CHO,TIM,TAI,TOM,BEL,FLU,PAN,SHK,SIT,SHN,HRP,SLO,ENS=48,44,42,43,45,60,61,57,58,52,53,47,116,117,14,73,75,77,104,111,46,49,50
def hit(t,v=120,deep=True):
    n('perc',TAI,38,t,2,v);n('perc',TAI,45,t,2,v*.9);n('perc',TIM,38,t,2.5,v*.9);n('perc',TOM,36,t,1.5,v*.8)
    if deep: ch('brass',TUB,(26,38),t,1.6,v*.8);ch('low',CB,(26,38),t,2,v*.8)
def theme(st,pr,t,b,v,tr=0,oct=0):       # the 'Kishkindha' motif
    for p,x,d in((62,0,1.5),(69,1.5,.5),(70,2,1),(69,3,1),(74,4,1.5),(77,5.5,.5),(76,6,1),(72,7,1),(74,8,3)): n(st,pr,p+tr+12*oct,t+x*b,d*b*1.05,v)
def themeD(st,pr,t,b,v,oct=0):           # the same motif turned to light (D major)
    for p,x,d in((62,0,1.5),(69,1.5,.5),(71,2,1),(69,3,1),(74,4,1.5),(78,5.5,.5),(76,6,1),(73,7,1),(74,8,3)): n(st,pr,p+12*oct,t+x*b,d*b*1.05,v)
def ost(t0,t1,b,root,v,dens=4,prs=(CEL,STR)):
    pat=(0,0,7,0,8,0,7,3) if root!=62 else (0,)
    k=0;t=t0
    while t<t1-.02:
        a=v*(1.15 if k%dens==0 else .8)
        for pr,o in zip(prs,(0,12)): n('ost',pr,root+o+pat[k%8],t,b/dens*1.15,a)
        k+=1;t=t0+k*b/dens
def drums(t0,t1,b,v,style=0):
    P={0:((0,38,1),(.75,45,.6),(1.5,43,.75),(2,38,.9),(2.75,45,.55),(3,43,.8),(3.5,47,.7)),
       1:((0,38,1),(.5,45,.5),(1,43,.8),(1.5,45,.55),(2,38,1),(2.25,38,.6),(2.5,45,.7),(3,43,.85),(3.25,43,.5),(3.5,47,.8),(3.75,47,.6)),
       2:((0,38,1),(2,43,.7),(3,45,.5))}[style]
    t=t0
    while t<t1-.05:
        for x,p,a in P:
            if t+x*b<t1-.03: n('perc',TAI,p,t+x*b,1,v*a);n('perc',TOM,p,t+x*b,.8,v*a*.55)
        t+=4*b

# ---- kingdom: whisper over a huge land
n('low',CB,26,K,6.6,66);n('low',CEL,38,K,6.6,48);sw('str',TRM,(50,57),K,6.2,16,58,6);sw('choir',CHO,(50,57,62),K+.5,5.6,20,72,6)
n('solo',HRN,50,K+.15,2.2,64);n('solo',HRN,57,K+2.3,3.4,72)
for x,v in((.02,96),(3.15,78),(4.95,104)): n('perc',TAI,36,x,3,v)
ch('brass',HRN,(50,57,62),K+4.95,1.5,80);ch('choir',CHA,(50,57,62,65),K+4.95,1.5,78)
# ---- face: almost nothing
n('low',CB,26,F,4.6,40);sw('str',TRM,(62,63),F+1.6,3.0,6,46,8);sw('low',TUB,(26,),F+2.6,2.0,20,70,5)
for i in range(18): n('perc',TIM,38,R-1.3+i*.072,.2,8+i*4.4)
# ---- roar
hit(R,127);ch('choir',CHA,(50,57,62,63,69),R,2.3,124);ch('brass',TBN,(38,45,50,51),R,2.2,122);ch('brass',HRN,(50,57,62),R,2.2,116);hit(R+1.15,118);hit(R+1.72,120)
# ---- the giant comes out
t=C
for k in range(3): hit(t+.2+k*1.0,78+k*10,False);n('low',CB,26,t+.2+k,1,80)
sw('choir',CHA,(38,45,50),t,3.2,24,92,6);sw('str',TRM,(62,63,69),t+1.2,2.2,10,80,7);n('bell',BEL,38,t+2.0,3,70)
hit(t+3.05,122);hit(t+3.65,126);hit(t+4.2,116);hit(t+6.5,127)
ost(t+3.0,P-.05,.6,38,84,4);theme('brass',HRN,t+3.65,.42,120);theme('brass',TBN,t+3.65,.42,106,oct=-1);theme('str',STR,t+3.65,.42,106,oct=1)
ch('choir',CHA,(50,57,62,65),t+3.65,1.8,114);ch('choir',CHA,(53,58,62,69),t+5.4,2.3,124);drums(t+3.65,P-.1,.42,110,1);sw('str',TRM,(62,69,74),t+5.2,2.4,50,114,6)
# ---- today: one thin line
for x,p,d in((3.55,74,1.1),(4.7,77,.45),(5.2,76,1.5)): n('solo',PAN,p,P+x,d,42)
ch('str',SLO,(50,57),P+3.2,3.8,24)
# ---- title
hit(E,126);n('bell',BEL,50,E,6,112);n('bell',BEL,38,E,6,96);ch('choir',CHA,(50,57,62,65,69),E,2.9,112);ch('brass',HRN,(50,57,62),E,2.8,104);ch('brass',TBN,(38,45),E,2.8,100);ch('str',STR,(62,69,74),E,3,92)
# ---- render each stem
TPS=960
def render(st,ev):
    progs=sorted({e[0] for e in ev});cm={p:(i if i<9 else i+1) for i,p in enumerate(progs)};assert len(progs)<16
    tr=mido.MidiTrack();mf=mido.MidiFile(ticks_per_beat=480);mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000,time=0))
    ms=[(0,0,mido.Message('program_change',channel=c,program=p)) for p,c in cm.items()]+[(0,1,mido.Message('control_change',channel=c,control=91,value=0)) for c in cm.values()]
    for p,k,t,d,v in ev: ms.append((int(t*TPS),3,mido.Message('note_on',channel=cm[p],note=int(k),velocity=v)));ms.append((int((t+max(.05,d))*TPS),2,mido.Message('note_off',channel=cm[p],note=int(k))))
    ms.sort(key=lambda x:(x[0],x[1]));last=0
    for a,_,m in ms: tr.append(m.copy(time=a-last));last=a
    tr.append(mido.MetaMessage('end_of_track',time=TPS*4));mf.save(f'mu_{st}.mid')
    subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.35','-r','48000','-O','float','-T','wav','-F',f'mu_{st}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'mu_{st}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
if __name__=='__main__':
    import soundfile as sf
    for st,ev in STEMS.items():
        render(st,ev);y,sr=sf.read(f'mu_{st}.wav',dtype='float32');print(st,len(ev),round(len(y)/sr,1),'peak',round(float(abs(y).max()),2),'rms',round(float(np.sqrt((y**2).mean())),3))
