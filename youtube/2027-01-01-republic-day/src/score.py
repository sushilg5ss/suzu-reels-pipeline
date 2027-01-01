"""Original score for the 26 January film: own march in D, strings, brass, snare, bugle, bansuri. No anthem, no known tune. Written here; GM parts played with FluidR3 (MIT)."""
import mido,subprocess,numpy as np,random
from tl import *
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
# 1 hook
t=A(1);dr(0,.3);hit(.15,122);soar(.15,.50,('D','Bm'),88);roll(.15,.7,.2,.5,15);cad(1.1,t+4.1,.5,.42);drum(.15,t+4.1,.5,84,'march')
hit(t+4.15,84);info(t+4.2,t+10.3,54,.5,('G','A','Bm','A'));glock(t+8.3,(81,86,90,93));roll(t+9.6,.85,.06,.34)
hit(t+10.5,108);dr(t+10.5,.5);myst(t+10.6,t+18.2,26,38,(50,53,57));sar(t+11.0,.52,.40,LAM,-1);drum(t+14.3,t+18.2,.5,52,'pulse');sw('str',TRM,(50,53,57),t+16.4,1.8,20,86,7);hit(t+18.3,122);ch('brass',TBN,(38,45,50),t+18.3,1.5,78)
dr(t+20.3,.2);march(t+20.4,t+27.0,60,.5,('D','G','Bm','A'),.30);roll(t+26.0,1.1,.06,.5);lift(t+25.4,1.7,104);hit(t+27.15,126);soar(t+27.15,.44,('G','DM'),96);cad(t+27.15,END(1)-.1,.44,.44)
# 0 title
t=ST[0];hit(t+.05,127);soar(t+.05,.235,('D','Bm','A','DM'),106);roll(t+.05,.9,.5,.3);cad(t+1.0,t+3.3,.235,.44);gb(t+.1,50,104,8)
# 2 why this date
t=A(2);dr(t,.2);hit(t+.1,86);info(t+.1,t+10.7,50,.54,('D','G','Em','A'));hit(t+5.1,62);hit(t+7.6,82);roll(t+9.6,1.1,.04,.24)
dr(t+10.9,.6);hit(t+10.95,92);myst(t+11,t+17.6,20,38,(50,57,62));ban(t+11.6,.50,.50,AR,0,12);sw('str',SLO,(50,57,62,66),t+15.6,2.2,20,72,6);roll(t+18.2,1.3,.05,.5)
hit(t+19.55,126);soar(t+19.55,.42,('D','G','A'),96);cad(t+19.55,t+24.5,.42,.36);drum(t+19.55,t+24.5,.42,84,'march');march(t+24.6,t+34.5,58,.5,('D','G','A','Bm'),.26,AR,0,HRN)
dr(t+34.7,.5);pad(('G','Em'),t+34.7,1.9,40);ban(t+35.0,.44,.46,TH,-0,8);lift(t+38.6,2.4,92);roll(t+40.0,1.1,.05,.5);hit(t+41.2,118);soar(t+41.2,.40,('D','DM'),92)
# 3 10:18
t=A(3);dr(t,.5);pad(('D','Bm','G'),t+.1,2.0,42);mel('str',STR,t+.3,.50,52,AR,0,12);hit(t+6.4,82);ch('brass',HRN,(50,57,62),t+6.6,3.4,54);hit(t+9.0,96);sw('choir',CHA,(50,57,62,66),t+8.9,2.2,30,70,6)
dr(t+11.3,.2);ost(t+11.4,t+15.2,.25,52,(38,),rf=(0,12,7,12));hit(t+13.5,74);pad(('G','A'),t+15.3,1.9,44);sw('str',STR,(62,66,69,74),t+15.4,3.9,24,84,7);roll(t+18.2,1.6,.05,.5);hit(t+19.8,126);soar(t+19.8,.33,('D','G','DM'),96);cad(t+19.8,END(3)-.2,.33,.36)
# 4 first parade
t=A(4);dr(t,.2);march(t+.1,t+9.0,62,.5,('D','G','A','D'),.30,TH,0,HRN);hit(t+9.15,98);myst(t+9.2,t+13.4,24,38,(50,53,57));roll(t+10.4,1.0,.05,.34);hit(t+11.5,114);ch('brass',HRN,(50,57,62),t+11.5,2.2,70);pad(('G','Bm','A'),t+13.5,2.0,40);ban(t+13.8,.44,.40,AR,0,12);hit(t+17.9,90)
march(t+19.8,t+28.4,62,.48,('D','Bm','G','A'),.34,TH,0);hit(t+26.9,86);dr(t+28.6,.5);pad(('Em','A'),t+28.6,2.1,38);san(t+28.9,.42,38,AR,0,9);lift(t+31.0,2.0,92);hit(t+33.05,112);march(t+33.1,t+40.2,60,.5,('G','D','A','Bm'),.28,AR,0);roll(t+41.0,1.3,.06,.5);hit(t+42.3,122);soar(t+42.3,.36,('DM',),94,False)
# 5 2027
t=A(5);dr(t,.2);info(t+.1,t+11.0,54,.5,('D','G','Bm','A'),.14);hit(t+4.9,98);glock(t+4.95);hit(t+8.0,78);info(t+11.3,t+15.2,54,.48,('G','A'));[n('bell',GLK,(74,78,81,86)[i%4]+(i//4)*2,t+11.5+i*.12,.5,34) for i in range(15)];roll(t+14.6,.85,.05,.36);hit(t+15.5,120);soar(t+15.5,.42,('D',),88,False)
dr(t+17.5,.7);ban(t+17.4,.42,.58,AR,0,15);walk(t+17.5,t+24.0,48,.5,('Bm','G','Em','D'))
# 6 when
t=A(6);dr(t,.2);hit(t+.15,92);info(t+.2,t+8.8,48,.54,('Bm','G','Em','A'));hit(t+8.0,70);info(t+9.0,t+17.4,52,.5,('D','G','A','D'),.12);[(hit(t+x,76),glock(t+x,(86,91),50)) for x in(11.7,14.7,17.0)];lift(t+17.6,1.5,80);hit(t+19.1,108);soar(t+19.1,.36,('G','A'),76,False)
tens(t+21.4,t+28.9,.48,56);glock(t+25.9,(88,),50);roll(t+28.9,1.5,.05,.42);hit(t+30.4,120);ch('brass',TBN,(38,44,50),t+30.4,1.3,80)
# 7 rule
t=A(7);dr(t,.2);hit(t+1.5,104);tens(t+.1,t+4.9,.5,50);march(t+5.0,t+10.1,54,.5,('G','A'),.24);hit(t+9.0,80);info(t+10.3,t+22.4,54,.48,('D','G','Bm','A'),.14);[glock(t+x,(83,88),46) for x in(10.5,17.0)];hit(t+20.9,92);roll(t+22.6,.9,.06,.3);dr(t+24.5,.6);pad(('G','D'),t+24.6,2.3,40);ban(t+24.7,.40,.50,AR,0,13);glock(t+26.9)
# 8 prices
t=A(8);dr(t,.2);info(t+.1,t+8.9,52,.5,('D','G','A','D'),.12);[(n('perc',TAI,40,t+x,1.4,90),glock(t+x+.05,(86,90),50)) for x in(2.4,3.4,4.8,6.7)];hit(t+9.1,76);march(t+9.2,t+22.4,54,.5,('Bm','G','A','D'),.20);[n('perc',TAI,43,t+x,1,64) for x in(12.3,13.2,14.2,15.2,17.0,19.0)];tens(t+22.8,t+28.0,.5,44);hit(t+28.4,98);tens(t+28.4,t+34.0,.44,60);roll(t+33.1,1.1,.06,.5);hit(t+34.25,124);ch('brass',TBN,(38,44,50),t+34.25,1.4,84)
# 9 free
t=A(9);dr(t,.5);myst(t+.1,t+4.2,22);san(t+.5,.44,40,AR,0,9);roll(t+4.9,1.2,.04,.36);hit(t+6.3,112);glock(t+6.35,(86,90,93,98));march(t+7.3,t+15.0,64,.48,('D','G','A','D'),.36,TH,0,HRN);info(t+15.2,t+20.9,50,.5,('Bm','G','A'));hit(t+21.0,90);dr(t+21.0,.6);walk(t+21.1,t+32.4,54,.47,('D','G','A','D'));ban(t+21.3,.42,.50,TH,0);san(t+27.4,.34,44,AR,0,14)
# 10 that morning
t=A(10);dr(t,.7);ban(t+.2,.50,.54,AR,0,9);pad(('D','G'),t+.1,2.3,34);hit(t+4.75,80);info(t+4.8,t+12.2,52,.5,('G','A','D'),.14);glock(t+10.6);tens(t+12.35,t+16.8,.5,44);dr(t+17,.5);ban(t+17.0,.42,.46,TH,0,8);info(t+20.5,t+34.0,52,.5,('D','G','Bm','A'),.14)
[n('bell',GLK,p,t+20.5+x,1.1,46) for x,p in((.1,74),(.8,76),(1.5,78),(2.2,81),(3.0,83),(6.9,74),(7.7,76),(8.4,78),(9.1,81),(9.8,83))];[hit(t+20.5+x,76) for x in(5.3,12.2)];hit(t+34.2,106);myst(t+34.3,t+37.2,32,38,(50,51,57))
# 11 gate
t=A(11);dr(t,.2);march(t+.1,t+7.3,58,.5,('D','Bm','G','A'),.28);hit(t+3.0,82);tens(t+7.5,t+21.0,.46,54);hit(t+9.9,92);hit(t+20.9,110);dr(t+22,.5);pad(('G','D'),t+22.2,2.3,42);ban(t+22.3,.40,.44,AR,0,11)
# 12 cold
t=A(12);dr(t,.5);myst(t+.1,t+9.4,24,38,(62,69));san(t+.4,.52,42,LAM,1);hit(t+3.9,74);info(t+9.7,t+21.9,50,.5,('G','D','Em','A'));ban(t+16.8,.42,.48,AR,0,12)
# 13 soldiers
t=A(13);dr(t,.5);pad(('Bm','G'),t+.1,2.0,36);sar(t+.3,.50,.40,AR,-1,9);hit(t+6.0,70);myst(t+4.2,t+7.8,20);b=.526;cad(t+7.9,t+16.0,b,.13);drum(t+7.9,t+16.0,b,44,'march');pad(('Bm','G','Em','A'),t+7.9,2.03,38);mel('str',STR,t+8.0,b,46,AR,0,15)
cad(t+16.1,t+24.8,b,.26);drum(t+16.1,t+24.8,b,66,'march');pad(('D','G','Bm','A'),t+16.1,2.18,50);mel('brass',HRN,t+16.1,b,60,TH,0);mel('str',STR,t+16.1,b,58,TH,1);lift(t+22.8,2.1,86);hit(t+25.0,104);sw('choir',CHA,(50,57,62,66),t+25.0,3.2,70,34,5);ban(t+25.4,.46,.50,((74,0,1.5),(73,1.5,.5),(71,2,1),(69,3,4)),0)
# 14 the salute
t=A(14);dr(t,.4);hit(t+.1,78);ch('choir',CHO,(50,57,62),t+.3,5.6,40);n('brass',TRP,62,t+2.4,.9,44);n('brass',TRP,69,t+3.3,1.5,46);n('brass',TRP,66,t+4.9,1.2,40);march(t+6.3,t+11.2,62,.49,('D','G','A'),.32,TH,0,HRN);lift(t+10.0,1.5,96);hit(t+11.4,118);soar(t+11.4,.40,('G','DM'),90,False);roll(t+13.2,1.35,.05,.5)
hit(t+14.65,122);myst(t+14.8,t+19.4,24,38,(50,57,62));dr(t+19.4,.1);sw('str',TRM,(50,57,62),t+19.6,6.7,18,92,16);ost(t+19.6,t+26.3,.33,40,(38,),rf=(0,12,0,12));hit(t+26.35,116);ch('choir',CHA,(50,57,62,66),t+26.4,5.9,74);ch('str',STR,(57,62,66),t+26.4,6.2,60);ch('brass',HRN,(50,57,62),t+30.0,2.6,50)
# 15 parade
t=A(15);dr(t,.6);sw('choir',CHA,(57,62,66,69),t+.1,2.0,26,66,6);ban(t+.5,.44,.56,AR,1,10);pad(('D','G','D'),t+.2,2.3,42);sw('str',SLO,(62,66,69),t+4.4,2.4,40,76,5);hit(t+7.2,104);march(t+7.25,t+15.1,74,.49,('D','Bm','A','D'),.50,TH,0,HRN);hit(t+15.2,120);b=.49;soar(t+15.2,b,('D',),90,False);march(t+17.15,t+20.8,70,b,('G','A'),.46)
dr(t+21,.6);hit(t+21.0,100);walk(t+21.1,t+31.3,62,.46,('D','G','A','D'));ban(t+21.2,.44,.56,TH,0);san(t+28.3,.34,46,AR,0,10);mel('str',STR,t+21.2,.44,46,TH,1)
# 16 the sky
t=A(16);dr(t,.1);hit(t+.1,92);drum(t+.1,t+3.9,.42,84,'war',0);cad(t+.1,t+3.9,.42,.40);pad(('G','A'),t+.1,1.9,48);lift(t+4.0,2.5,112);roll(t+5.2,1.35,.05,.55);hit(t+6.65,127);soar(t+6.65,.44,('D','Bm'),102);cad(t+6.65,t+10.1,.44,.44);drum(t+6.65,t+10.1,.44,96,'war')
ost(t+10.2,t+14.0,.22,66,(38,),rf=(0,12,0,13,12,7,1,0));[(hit(t+x,112),ch('brass',TBN,(38,45,50),t+x,.5,78)) for x in(10.2,11.1,11.9,12.8)];hit(t+14.05,126);soar(t+14.05,.46,('G','DM'),100);cad(t+14.05,t+17.6,.46,.42);pad(('G','D'),t+17.8,1.8,46);hit(t+20.8,98);march(t+21.6,t+29.6,64,.5,('D','G','A','D'),.34,AR,0);dr(t+29.8,.5);pad(('G','Em','D'),t+29.9,2.1,36);ban(t+30.2,.46,.42,AR,0,12)
# 17 beating retreat
t=A(17);dr(t,.6);ban(t+.2,.50,.54,AR,0,13);pad(('D','Bm','G'),t+.1,2.25,38);hit(t+7.0,108);ch('str',SLO,(50,57,62,66),t+7.0,2.4,62);myst(t+9.2,t+17.2,16,38,(50,57))
BUG=((62,0,1),(66,1,1),(69,2,2.5),(66,4.6,.7),(69,5.4,.7),(74,6.2,2.6),(69,9.2,1),(66,10.2,1),(62,11.3,3.4))
for p,x,d in BUG:n('brass',TRP,p,t+10.0+x*.50,d*.50*1.05,58)
b=.5;march(t+17.4,t+21.2,66,b,('D','A'),.42,TH,0,HRN);dr(t+21.3,.5);pad(('G','Em'),t+21.3,1.15,40);lift(t+23.5,2.5,104);roll(t+24.9,1.1,.05,.45);hit(t+26.0,126);soar(t+26.0,.50,('D','G','DM'),92);glock(t+26.05,(86,90,93,98,102),70);pad(('D',),t+32.0,1.4,40)
# 18 four days
t=A(18);dr(t,.3);walk(t+.1,t+10.0,54,.5,('D','G','Bm','A'));san(t+.4,.40,44,TH,0);[glock(t+x,(86,91),54) for x in(2.5,4.6,7.0,8.9)];hit(t+5.9,88);march(t+10.3,t+15.1,60,.5,('G','A'),.32);dr(t+15.2,.7);hit(t+15.3,76);ban(t+15.4,.42,.54,TH,0);walk(t+15.3,t+25.7,54,.49,('D','Bm','G','A'));[hit(t+x,72) for x in(17.8,21.1,23.0)];info(t+25.8,t+31,48,.5,('G','A'))
# 19 mistakes
t=A(19);dr(t,.1);hit(t+1.5,96);tens(t+.1,t+6.0,.5,46);tens(t+6.1,t+22.3,.48,56);[hit(t+x,96) for x in(6.2,9.3,13.0,16.2,19.6)];pad(('G','A'),t+22.5,2.0,44);hit(t+22.5,88)
# 20 close
t=A(20);dr(t,.6);ban(t+.3,.46,.52,AR,0,11);pad(('Bm','G'),t+.1,2.6,38);roll(t+5.9,.95,.05,.4);hit(t+6.9,114);soar(t+6.9,.40,('D',),82,False);info(t+9.3,t+12.2,50,.48,('G','A'));dr(t+12.4,.5);pad(('Bm','G'),t+12.4,2.1,42);san(t+12.6,.40,44,AR,0,10);march(t+16.7,t+21.9,62,.47,('G','A','D'),.34);lift(t+21.6,2.6,112);roll(t+22.8,1.4,.06,.6)
T0=t+24.25;b=.46;hit(T0,127);soar(T0,b,('D','G','A','DM'),104);drum(T0,T0+16*b,b,96,'march');cad(T0,T0+16*b,b,.50);gb(T0,50,100,8);T1=T0+16*b;hit(T1,112);epic(T1,b,('G','D','A'),78,4,False);mel('str',STR,T1,b,70,AR,1);mel('brass',HRN,T1,b,62,AR,0);drum(T1,T1+12*b,b,74,'march');cad(T1,T1+12*b,b,.30);roll(T1+10*b,2*b,.05,.45)
T2=T1+12*b;hit(T2,122);ch('str',STR,C['DM'][1:],T2,DUR-T2-.3,76);ch('choir',CHA,C['DM'][1:],T2,DUR-T2-.3,70);ch('brass',HRN,C['DM'][1:4],T2,DUR-T2-.5,66);gb(T2,50,92,8);glock(T2,(86,90,93,98));dr(DUR-1.5,.4);dr(DUR,0)

# ---- 21: the march nobody talks over
t=ST[21];b=.5;dr(t,0);roll(t-1.0,.98,.10,.95);crash(t,124);hit(t,127);band(t,b,('D','Bm','A','D','G','DM'),108,TH+tuple((p,x+16,d) for p,x,d in ((74,0,1),(74,1,.5),(76,1.5,.5),(78,2,2),(76,4,1),(74,5,1),(74,6,2))),True);kmarch(t,t+12,b,124);cad(t,t+10,b,.95);roll(t+10,1.9,.3,1.0);epic(t,b,('D','Bm','A','D','G','DM'),92,4,False);crash(t+4,112);crash(t+8,124);hit(t+8,124);sw('choir',CHA,(62,66,69,74),t+8,3.6,60,118,8);drum(t,t+12,b,104,'march')
# the band under the big moments
b=.5;t=A(1);band(.15,.5,('D','Bm'),78);kmarch(.15,t+4.1,.5,104)
t=A(4);band(t+.1,(8.9)/16,('D','G','A','D'),62)
t=A(9);band(t+7.3,7.7/16,('D','G','A','D'),70,TH,True)
t=A(13);roll(t+24.4,.6,.05,.3)
t=A(14);band(t+6.3,4.9/12,('D','G','A'),62)
t=A(15);band(t+7.25,7.85/16,('D','Bm','A','D'),86,TH,True);band(t+15.2,.49,('D','G','A'),84,AR,True);roll(t+20.2,.8,.1,.5)
t=A(16);roll(t+13.2,.85,.1,.7)
t=A(17);band(t+17.4,3.8/8,('D','A'),84,TH,True)
t=A(18);band(t+10.3,4.8/8,('G','A'),58)
t=A(20);band(t+16.7,5.2/12,('G','A','D'),72,AR)
T0=t+24.25;b=.46;band(T0,b,('D','G','A','DM'),100,TH,True);band(T0+16*b,b,('G','D','A'),76,AR,True);kmarch(T0,T0+28*b,b,118);crash(T0+28*b,118)
for tt,v,k in SN:KT.append((38 if not k else 40,tt,min(127,30+v*104)))
GHU.clear()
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
