"""Original score for the Vaishno Devi film: raga Pahadi and Bhairav; tanpura, bansuri, santoor, chant, bells, conch. Written here; GM parts played with FluidR3 (MIT)."""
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
TH=((69,0,1),(71,1,.5),(69,1.5,.5),(66,2,1),(64,3,1),(66,4,.5),(69,4.5,1.5),(71,6,.5),(69,6.5,.5),(66,7,1),(64,8,.5),(62,8.5,3.5))
LAM=((62,0,1.5),(63,1.5,.5),(66,2,1.5),(67,3.5,.5),(69,4,2),(67,6,.5),(66,6.5,1),(63,7.5,1),(62,9,3))
AR=((74,0,1),(76,1,.5),(78,1.5,1.5),(76,3,1),(74,4,1),(71,5,1),(69,6,2),(66,8,.5),(69,8.5,.5),(74,9,3))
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
    while t+k*b<t1-.05:r=roots[(k//(bar*2))%len(roots)];n('ost',pr,r+rf[k%8],t+k*b,b*1.1,v*(1.2 if k%8==0 else 1 if k%4==0 else .74));k+=1
def pz(t,t1,b,v,roots=(50,50,55,48),g=.35):
    k=0
    while t+k*b<t1-.05:
        r=roots[(k//8)%len(roots)]
        if k%8 in(0,3,4,6,7):n('ost',PIZ,r+RIFP[k%8],t+k*b,.3,v*(1.15 if k%8==0 else .85))
        if k%4==2:GHU.append((t+k*b,g))
        k+=1
def drum(t0,t1,b,v,p='slow',g=.0,cres=None):
    """b = quarter note"""
    P_=dict(slow=((0,36,1),(1.5,43,.45),(2,41,.6),(3.5,43,.4)),walk=((0,36,1),(1,45,.42),(1.5,45,.35),(2,38,.8),(2.75,45,.35),(3,45,.5),(3.5,47,.3)),war=((0,36,1),(.5,41,.55),(.75,41,.5),(1,38,.85),(1.5,43,.5),(1.75,43,.45),(2,36,1),(2.5,41,.6),(3,38,.9),(3.25,43,.5),(3.5,45,.65),(3.75,45,.6)),pulse=((0,36,1),(2,36,.7)))[p];t=t0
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
# 1 hook
t=A(1);dr(0,.4);hit(.25,118);gb(.3,62,92,7);om(.2,5.0,.5);myst(.4,t+5.2,24);san(t+.4,.46,50,LAM,1,9);drum(t+2.8,t+5.3,.52,60,'pulse')
dr(t+5.4,.6);pad(('Bm','G'),t+5.4,2.05,36);ban(t+5.8,.40,.36,AR,-1,10);lift(t+8.2,2.2,96);hit(t+10.5,116);epic(t+10.5,.42,('Ds','G'),78,3,False);gb(t+10.5,50,96,8);om(t+10.5,3.0,.5)
dr(t+13.2,.25);myst(t+13.3,t+20.4,24);san(t+13.8,.50,40,LAM,1);n('perc',TAI,36,t+13.3,2,72);n('perc',TAI,36,t+17.0,2,72)
dr(t+20.6,.6);pz(t+20.6,t+26.1,.27,50);drum(t+20.6,t+26.1,.54,48,'walk',.3);pad(('G','A','Bm'),t+20.6,1.85,34)
dr(t+26.2,.1);hit(t+26.3,104);sw('str',TRM,(50,51,57),t+26.4,2.2,22,86,7);lift(t+28.3,3.4,120);sw('choir',CHA,(50,57,62,66),t+28.8,3.4,26,108,8);drum(t+29.6,t+32.4,.36,96,'war',0,40);hit(t+32.35,126);gb(t+32.4,50,112,8);epic(t+32.4,.3,('DM',),100,4,False)
# 0 title
t=ST[0];hit(t+.1,124);epic(t+.1,.29,('D','G','A','DM'),104);bells(t+.1,4,100,.8);conch(t+.1,2.8,.4,69);drum(t+.1,t+3.4,.29,92,'war');dr(t+.1,.9)
# 2 when
t=A(2);road(t);walk(t+1.6,t+18.2,50,.54);ban(t+3.0,.48,.42,TH,0);[hit(t+x,70) for x in(7.9,10.9)];n('perc',TAI,36,t+13.3,3,92)
dr(t+18.2,.2);hit(t+18.5,96);myst(t+18.5,t+23.0,28,38,(50,51,57));sar(t+19.2,.40,.40,LAM,-1,9);dr(t+23.1,.6);walk(t+23.1,t+32.0,46,.52,('Bm','G','Em','A'));hit(t+29.0,82);lift(t+32.6,3.2,92);hit(t+35.9,100);myst(t+36.0,t+37.3,30)
# 3 tip and tease
t=A(3);dr(t,.6);walk(t+.1,t+8.5,52,.50);ban(t+.4,.42,.38,AR,-1);dr(t+8.6,.3);myst(t+8.7,t+17.3,24);sar(t+9.0,.62,.50,LAM,-1);san(t+14.6,.34,42,LAM,1,7);lift(t+16.6,2.6,112);hit(t+19.0,116);gb(t+19.0,50,96)
# 4 inside: Bhairav, drops, low drone
t=A(4);dr(t,.5);om(t+3.0,6.0,.38);myst(t+.2,t+15.2,22);hit(t+1.7,80);sar(t+3.4,.66,.46,LAM,-1);n('perc',TAI,33,t+9.4,4,80);n('perc',TAI,33,t+10.6,4,70);san(t+11.8,.34,34,LAM,1,9)
dr(t+15.4,.4);pad(('Ds','G','Bm','A'),t+15.6,2.5,32);san(t+16.0,.42,46,AR,0);ban(t+20.4,.50,.44,TH,0,11);gb(t+18.1,62,74);myst(t+25.8,t+28.9,22,38,(62,63))
# 5 roof, paw, darshan
t=A(5);dr(t,.3);myst(t+.1,t+7.4,24);sar(t+.4,.60,.44,LAM,-1);om(t+2.6,5.0,.42);hit(t+4.2,84);myst(t+7.6,t+13.5,26,38,(50,51,57));hit(t+10.2,102);n('perc',TAI,33,t+11.2,3,84);dr(t+13.6,.6)
sw('choir',CHA,(50,57,62,66),t+13.8,3.0,18,80,7);sw('str',SLO,(50,57,62,66),t+13.8,3.0,20,76,6)
for i,x in enumerate((17.0,18.05,18.85)):hit(t+x,76+i*8);gb(t+x,(62,66,69)[i],100,7);ch('choir',CHA,C[('D','G','DM')[i]][1:],t+x,1.1 if i<2 else 3.2,78+i*6);ch('str',STR,C[('D','G','DM')[i]][1:],t+x,1.1 if i<2 else 3.2,64+i*6)
conch(t+18.9,2.6,.30);pad(('G','A','D'),t+21.6,1.35,38);ban(t+20.6,.42,.50,AR,-1,11);dr(t+25.6,.6);walk(t+25.6,t+33.6,46,.52,('Bm','G','A','D'))
# 6 how old
t=A(6);dr(t,.4);myst(t+.1,t+4.3,26);sar(t+.4,.42,.42,LAM,-1,9);dr(t+4.4,.6);ost(t+4.6,t+15.6,.26,52,(38,43,47,45),pr=CEL);drum(t+4.6,t+15.6,.52,44,'slow',.2);sw('str',TRM,(50,57,62),t+5.0,3.2,18,80,6);hit(t+8.2,116);epic(t+8.2,.45,('D','G'),72,4,False);pad(('Bm','G','A'),t+11.8,1.3,34)
dr(t+15.8,.7);pad(('D','G','Em','A'),t+15.8,2.1,36);ban(t+16.4,.52,.46,TH,0,12);hit(t+20.95,82);gb(t+20.95,62,84);sar(t+24.4,.44,.42,LAM,-1,9);om(t+24.4,4.8,.42);hit(t+24.6,84);conch(t+25.4,2.4,.28)
dr(t+29.6,.4);myst(t+29.7,t+35.8,22);san(t+30.0,.46,48,LAM,1);hit(t+32.8,108);n('perc',TAI,33,t+34.6,3,72);lift(t+34.8,1.4,86);hit(t+36.1,104);epic(t+36.9,.40,('G','A','DM'),74,3,False);bells(t+37.8,3,90,.35)
# 7 Shridhar
t=A(7);road(t);dr(t,.7);walk(t+1.6,t+8.4,46,.54);ban(t+2.6,.44,.44,TH,0);dr(t+8.6,.4);myst(t+8.7,t+12.4,18,38,(57,62,66));san(t+9.0,.40,42,TH,0,8);bells(t+12.6,3,76,.6);san(t+13.0,.34,50,AR,0);pad(('D','G'),t+13.0,2.4,30)
myst(t+18.2,t+22.0,22,38,(50,53,57));sar(t+18.4,.42,.36,LAM,-1,8);dr(t+22.2,.8);sw('choir',CHO,(57,62,66,69),t+22.2,1.6,24,70,5);hit(t+23.6,84);pad(('D','A'),t+23.7,1.35,44);ban(t+23.8,.30,.50,AR,-1,9);[GHU.append((t+23.7+i*.27,.4)) for i in range(10)]
dr(t+26.6,.1);hit(t+26.7,112);myst(t+26.8,t+31.0,30,38,(50,51,56));drum(t+26.8,t+31.0,.44,72,'pulse');ch('brass',TBN,(38,45,51),t+28.9,2.0,66);hit(t+31.1,90);lift(t+31.4,2.8,98);hit(t+34.2,110);epic(t+34.2,.36,('D','G','A'),78,3,True);bells(t+34.2,3,84,.5);dr(t+34.2,.8)
# 8 the stops
t=A(8);dr(t,.8);walk(t+.1,t+12.0,56,.50);ban(t+.6,.42,.46,TH,0);san(t+6.2,.42,42,AR,0,11);n('perc',TAI,40,t+10.0,2,92);lift(t+12.2,1.4,92);hit(t+13.75,122);epic(t+13.75,.40,('G','DM'),84,4,False);bells(t+14.7,3,80,.6)
walk(t+17.2,t+26.0,48,.54,('D','Bm','G','A'));n('perc',TAI,40,t+17.6,2,88);ban(t+18.0,.50,.44,AR,-1);gb(t+23.0,66,82);gb(t+23.4,69,78);dr(t+26.2,.6);n('perc',TAI,40,t+26.5,2,90);pad(('Em','A'),t+26.4,1.55,36);dr(t+29.5,.3);myst(t+29.6,t+40.2,22);san(t+30.2,.46,38,LAM,1);hit(t+33.4,88);om(t+33.4,5.0,.36);sar(t+35.4,.40,.34,LAM,-1,11)
# 9 the strike
t=A(9);road(t);walk(t+1.7,t+10.9,56,.48);san(t+3.4,.40,42,AR,0);dr(t+11.1,.1);hit(t+11.2,108);drum(t+11.2,t+17.9,.40,96,'war',0,50);ost(t+11.2,t+17.9,.20,64,(38,39,38,36),rf=(0,12,0,13,12,7,1,0));sw('str',TRM,(50,51,57,62),t+13.4,4.6,24,112,10);sw('choir',CHA,(50,57,62,63),t+14.4,3.7,24,112,9);ch('brass',TBN,(38,45,50),t+13.4,1.2,84);conch(t+15.8,2.2,.5)
dr(t+18.2,0);hit(t+18.27,127);hit(t+18.33,120);gb(t+18.3,38,120,9);ch('brass',TBN,(26,38,45),t+18.3,2.4,110);dr(t+19.6,.4);myst(t+19.6,t+24.8,26);n('perc',TAI,33,t+19.8,3,96);lift(t+21.6,1.9,80);hit(t+23.65,112)
# 10 forgiveness
t=A(10);dr(t,.5);om(t+.1,5.0,.34);n('low',CB,26,t+.1,6,42);sar(t+.3,.50,.46,((62,0,2),(64,2,1),(66,3,2),(69,5,2),(66,7,3)),-1);sw('str',SLO,(50,57,62,66),t+3.6,3.0,20,66,6);bells(t+4.9,3,78,.7);pad(('G','D','Bm','A'),t+6.8,1.5,40);ban(t+7.2,.42,.52,AR,-1);dr(t+12.4,.8);walk(t+12.6,t+17.3,44,.54,('D','G'));lift(t+17.4,3.0,92);hit(t+20.4,106);epic(t+20.4,.36,('DM',),84,5,False)
# 11 the way today
t=A(11);road(t);walk(t+1.0,t+23.6,60,.48,('D','G','Bm','A'));ban(t+2.0,.44,.48,TH,0);san(t+8.2,.40,46,AR,0);ban(t+13.6,.44,.42,AR,-1);san(t+19.0,.36,40,TH,0);[n('perc',TAI,40,t+x,2,88) for x in(1.2,4.3,10.6,18.0)];walk(t+23.8,t+28.4,48,.50);dr(t+28.6,.6);lift(t+29.0,2.9,100);hit(t+32.0,118);epic(t+32.0,.34,('G','DM'),80,4,False);walk(t+34.8,t+40.2,56,.46);[n('bell',GLK,(86,83,81,78,74)[i],t+38.6+i*.2,1.5,54) for i in range(5)]
# 12 helicopter
t=A(12);road(t);walk(t+.6,t+11.6,54,.50);san(t+1.4,.42,44,AR,0);lift(t+11.8,2.8,104);hit(t+14.7,120);drum(t+14.7,t+19.0,.42,92,'war',.3);epic(t+14.7,.42,('D','G','A'),86,3);hit(t+19.1,82);pz(t+19.2,t+26.0,.27,56);drum(t+19.2,t+26.0,.54,54,'walk',.35);pad(('Bm','G','A','D'),t+19.2,1.7,34);[hit(t+x,78) for x in(22.0,24.1)];dr(t+26.1,.4);hit(t+26.2,96);myst(t+26.3,t+28.9,26);walk(t+29.0,t+32.0,44,.50,('G','A'))
# 13 booking
t=A(13);dr(t,.6);pz(t+.1,t+9.2,.27,52);drum(t+.1,t+9.2,.54,48,'walk',.3);pad(('D','G','Bm','A'),t+.1,2.3,32);hit(t+8.0,104);dr(t+9.3,.2);myst(t+9.3,t+13.0,28,38,(50,51,57));n('perc',TAI,33,t+9.4,3,84);dr(t+13.2,.7);walk(t+13.4,t+26.4,58,.48);ban(t+14.6,.42,.42,TH,0);san(t+20.2,.38,40,AR,0);n('perc',TAI,40,t+26.8,2,88);walk(t+26.7,t+31.6,50,.48,('G','A','D'));ban(t+27.0,.36,.42,AR,-1)
# 14 trains, card, clocks
t=A(14);road(t);walk(t+.8,t+14.0,60,.46,('D','Bm','G','A'));san(t+1.6,.40,46,TH,0);ban(t+7.0,.40,.44,AR,-1);dr(t+14.3,.5);hit(t+15.0,84);pz(t+14.4,t+30.2,.25,50);drum(t+14.4,t+30.2,.50,46,'walk',.25);pad(('G','D','Em','A'),t+14.4,2.0,32);[hit(t+x,78) for x in(17.0,23.9,27.0)];pad(('G','DM'),t+30.4,1.4,44);bells(t+30.5,3,76,.5)
# 15 cold
t=A(15);dr(t,.3);myst(t+.1,t+8.2,24,38,(62,69));san(t+.4,.52,40,LAM,1);hit(t+4.2,96);hit(t+9.4,92);myst(t+8.4,t+13.6,30,38,(50,51,57));drum(t+8.4,t+18.7,.50,54,'pulse');sar(t+13.8,.42,.36,LAM,-1,11);dr(t+19.0,.6);walk(t+19.0,t+31.8,54,.50);ban(t+20.0,.44,.42,TH,0);[n('perc',TAI,40,t+x,2,80) for x in(19.4,24.2,25.6,27.2)];hit(t+28.6,86);san(t+27.4,.34,42,AR,0,10)
# 16 answers
t=A(16);road(t);walk(t+.8,t+32.4,58,.46,('D','G','A','D'));san(t+1.0,.38,44,AR,0);ban(t+6.0,.42,.40,TH,0);san(t+12.6,.38,42,TH,0);ban(t+18.6,.40,.40,AR,-1);san(t+24.2,.36,42,AR,0);[n('perc',TAI,40,t+x,2,86) for x in(3.8,12.4,18.7,24.2,26.9)];hit(t+28.9,90)
# 17 little known
t=A(17);dr(t,.5);myst(t+.1,t+4.0,24);sar(t+.3,.42,.44,LAM,-1,9);walk(t+4.2,t+15.0,48,.54,('D','G','Bm','A'));ban(t+5.0,.50,.46,TH,0);[bells(t+x,2,80,.4) for x in(8.6,12.2)];dr(t+15.3,.2);hit(t+15.4,90);myst(t+15.4,t+20.1,28);san(t+15.8,.40,40,LAM,1,11);hit(t+20.4,112);dr(t+20.5,.6);pz(t+20.6,t+31.2,.27,50);drum(t+20.6,t+31.2,.54,44,'walk',.2);pad(('G','Em','A','Bm'),t+20.6,2.6,34);hit(t+29.2,80);sw('str',TRM,(50,57,62,66),t+30.8,2.0,20,110,8);drum(t+31.2,t+32.6,.34,90,'war',0,50);hit(t+32.6,122);epic(t+32.6,.40,('D','G'),84,3,False);sar(t+34.9,.34,.40,LAM,-1,9);pad(('Bm','G'),t+35.0,1.4,40)
# 18 the king
t=A(18);dr(t,.5);hit(t+.1,86);sar(t+.3,.56,.52,LAM,-1);pad(('Dm','Bb','Gm','Dm'),t+2.9,2.1,34);damru(t+7.6,1.2,.24);ch('brass',TBN,(38,45,50),t+9.2,1.4,56);myst(t+11.2,t+18.4,24,38,(50,53,57));drum(t+11.8,t+17.8,.36,62,'war',0,30);san(t+14.8,.36,36,LAM,1,9)
dr(t+18.5,.8);sw('choir',CHA,(50,57,62,66),t+18.4,1.0,40,84,3);hit(t+19.0,92);pad(('G','D'),t+18.9,1.0,44);walk(t+20.6,t+26.2,46,.54,('G','A','D'));san(t+21.0,.40,46,TH,0);bells(t+22.8,3,66,.5);dr(t+26.4,.5);n('low',CB,38,t+26.4,6,44);ban(t+26.8,.60,.58,TH,0);pad(('D','G','Bm','A'),t+26.6,2.0,36);sw('str',STR,(57,62,66,69),t+30.4,2.2,30,64,5);pad(('G','D'),t+34.8,1.9,40);bells(t+36.4,3,80,.6);om(t+35.4,3.2,.30)
# 19 end
t=A(19);dr(t,.8);hit(t+.1,96);epic(t+.1,.42,('D','G'),66,4,False);walk(t+4.0,t+17.2,54,.48);ban(t+4.6,.42,.46,AR,-1);san(t+10.8,.38,44,TH,0);lift(t+17.6,4.8,112);sw('choir',CHA,(50,57,62,66),t+18.6,4.0,24,104,8);ost(t+17.4,t+22.4,.24,54,(38,43,45,47))
T0=t+22.65;b=.42;hit(T0,124);epic(T0,b,('D','G','A','DM'),100);drum(T0,T0+12*b,b,92,'war',.4);conch(T0,3.0,.45,69);bells(T0,4,108,.84);T1=T0+12*b;hit(T1,110);epic(T1,b*1.2,('Bm','G','D','A','D'),62,3,False);mel('str',STR,T1,b*1.2,58,AR,0);ban(T1+.2,b*1.2,.44,TH,0);ost(T1,T1+7.0,.25,48,(47,43,38,45));drum(T1,T1+7.0,.50,56,'walk',.3);dr(T1,.8)
ch('str',STR,C['DM'][1:],T1+7.4,DUR-T1-8.2,58);ch('choir',CHA,C['DM'][1:],T1+7.4,DUR-T1-8.2,54);gb(T1+7.4,50,80,8);san(T1+7.6,.52,40,AR,0,11);dr(DUR-2,.6);dr(DUR,0)
TPS=960
def render(st,ev):
    pr=sorted({e[0] for e in ev});cm={p:(i if i<9 else i+1) for i,p in enumerate(pr)};assert len(pr)<16;tr=mido.MidiTrack();mf=mido.MidiFile(ticks_per_beat=480);mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000,time=0))
    ms=[(0,0,mido.Message('program_change',channel=c,program=p)) for p,c in cm.items()]+[(0,1,mido.Message('control_change',channel=c,control=91,value=0)) for c in cm.values()]
    for p,k,t,d,v in ev:ms.append((int(t*TPS),3,mido.Message('note_on',channel=cm[p],note=int(k),velocity=v)));ms.append((int((t+max(.05,d))*TPS),2,mido.Message('note_off',channel=cm[p],note=int(k))))
    ms.sort(key=lambda x:(x[0],x[1]));last=0
    for a,_,m in ms:tr.append(m.copy(time=a-last));last=a
    tr.append(mido.MetaMessage('end_of_track',time=TPS*4));mf.save(f'mu/{st}.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.35','-r','48000','-O','float','-T','wav','-F',f'mu/{st}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'mu/{st}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)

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
    sf.write('mu/rit.wav',o,SR,subtype='FLOAT')
if __name__=='__main__':
    import soundfile as sf
    syn();print('synth ok',flush=True)
    for st,ev in STEMS.items():render(st,ev);y,sr=sf.read(f'mu/{st}.wav',dtype='float32');print(st,len(ev),round(len(y)/sr,1),'rms',round(float(np.sqrt((y**2).mean())),4),flush=True)
    for st in('tan','ban','sar','om','rit'):y,_=sf.read(f'mu/{st}.wav',dtype='float32');print(st,'rms',round(float(np.sqrt((y**2).mean())),4),'pk',round(float(np.abs(y).max()),2))
