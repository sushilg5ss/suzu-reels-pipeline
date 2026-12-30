"""Original score for the Naga sadhu film: raga Malkauns, tanpura, bansuri, chant, damru, conch. Written here; GM parts played with FluidR3 (MIT)."""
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

C=dict(D=(38,50,55,62),Gm=(43,55,58,62,67),Bb=(46,53,58,62,65),Cs=(48,55,60,65),F=(41,53,60,65),DM=(38,50,57,62,66),Dm=(38,50,57,62,65),C=(36,48,55,60,64),G=(43,55,59,62,67))
def pad(seq,t,L,v,ins=SLO,low=True):
    for i,c in enumerate(seq):
        ch('str',ins,C[c][1:],t+i*L,L*1.07,v)
        if low:n('low',CB,C[c][0] if C[c][0]>=36 else C[c][0]+12,t+i*L,L*1.05,v*.95)
# raga Malkauns: D F G Bb C
TH=((62,0,1.5),(65,1.5,.5),(67,2,1),(70,3,1),(67,4,1),(65,5,.5),(67,5.5,1.5),(65,7,.5),(62,7.5,.5),(60,8,1),(62,9,3))
LAM=((74,0,2),(72,2,.5),(70,2.5,1.5),(67,4,1),(70,5,.5),(67,5.5,.5),(65,6,2),(67,8,.5),(65,8.5,.5),(62,9,3))
BAN,SAR,CON,DAM,OM,GHU=[],[],[],[],[],[]
def ban(t,b,v=.5,T_=TH,o=1,upto=99,to=BAN):to.append(([(p+12*o,t+x*b,min(d,upto-x)*b) for p,x,d in T_ if x<upto],v))
def sar(t,b,v=.5,T_=LAM,o=-1,upto=99):ban(t,b,v,T_,o,upto,SAR)
def conch(t,d=2.6,v=.6,p=62):CON.append((t,d,v,p))
def damru(t,d,v=.5,r0=5,r1=11):DAM.append((t,d,v,r0,r1))
def om(t,d,v=.5,ps=(38,50,55)):OM.append((t,d,v,ps))
def mel(st,pr,t,b,v,T_=TH,o=0,upto=99):
    for p,x,d in T_:
        if x<upto:n(st,pr,p+12*o,t+x*b,d*b*1.04,v*(1.06 if x%4==0 else 1))
RIFF=(0,12,0,15,17,12,10,12);RIFP=(0,12,15,12,17,15,12,10)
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
def lift(t,d,v=90):sw('str',TRM,(50,55,62,67),t,d,18,v,8);sw('low',CB,(38,),t,d,26,v,8);sw('perc',TIM,(38,),t+d*.35,d*.65,18,v,max(6,int(d*4)))
def epic(T0,b,seq,v=94,per=3,m=True):
    for i,c in enumerate(seq):ch('choir',CHA,C[c][1:],T0+i*per*b,per*b*1.03,v);ch('brass',HRN,C[c][1:4],T0+i*per*b,per*b,v*.72);ch('low',CB,(C[c][0],),T0+i*per*b,per*b,v*.9);ch('str',STR,C[c][1:],T0+i*per*b,per*b*1.02,v*.7)
    if m:mel('brass',HRN,T0,b,v);mel('str',STR,T0,b,v,o=1);mel('brass',TBN,T0,b,v*.8,o=-1)
TAN=[]   # (time, level) drone automation
def dr(t,l):TAN.append((t,l))
def gb(t,p=50,v=74,d=6):n('bell',BEL,p,t,d,v)
def road(t):hit(t+.1,112);conch(t+.15,2.2,.34,57);gb(t+.12,50,90);damru(t+.9,1.3,.34)
from parts import wt
# ---------------- 1 hook
t=A(1);dr(0,.5);hit(.3,122);om(.2,5.2,.6);conch(t+1.9,3.0,.72,62);drum(t+3.1,t+9.2,.52,88,'walk',.3,50);ost(t+3.1,t+9.3,.26,60);mel('brass',HRN,t+3.1,.52,58,upto=12)
hit(t+9.36,112);dr(t+9.3,.8);om(t+9.4,2.2,.5);sw('str',TRM,(50,55,58,62),t+11.2,2.3,24,112,8);sw('choir',CHA,(50,55,62,67),t+11.4,2.1,24,104,7);sw('perc',TIM,(38,),t+11.4,2.1,24,112,14)
dr(t+13.45,.8);dr(t+13.55,.0);dr(t+15.2,.12);n('solo',HRP,74,t+14.6,3,40);n('solo',HRP,70,t+15.7,3,38);n('solo',HRP,67,t+16.7,3,38);lift(t+17.1,2.4,86);hit(t+19.55,98);dr(t+19.6,.6)
ch('str',TRM,(50,55),t+19.7,6.6,24);n('low',CB,26,t+19.7,10.5,52);ban(t+20.3,.62,.42,LAM,0,7);om(t+26.6,3.9,.5);lift(t+29.0,3.2,112);drum(t+30.4,t+32.4,.36,96,'war')
# ---------------- 0 title
t=ST[0];hit(t+.12,126);epic(t+.12,.28,('D','Bb','Cs','DM'),104);gb(t+.12,50,112,8);conch(t+.1,2.8,.4,69);drum(t+.12,t+3.3,.28,92,'war');hit(t+3.36,92);dr(t+.1,.9)
# ---------------- 2 the rope
t=A(2);dr(t,.7);pz(t+.1,t+9.4,.29,54);drum(t+.1,t+9.4,.58,42,'slow',.2);n('perc',TAI,40,t+3.7,2,74);pad(('D','Gm'),t+5.5,2.0,32);ban(t+9.7,.44,.40,TH,1,9);pad(('Bb','Gm'),t+9.6,1.9,34)
dr(t+13.2,.5);ch('str',TRM,(50,55,58),t+13.3,3.0,26);n('low',CB,38,t+13.3,3.0,46);hit(t+16.45,92);dr(t+16.4,.8);ost(t+17.4,t+23.6,.27,56,(38,43,46,48));drum(t+17.4,t+23.6,.54,54,'walk',.25);pad(('D','Gm','Bb'),t+17.4,2.1,34)
gb(t+23.7,62,60);ban(t+23.9,.60,.52,LAM,0);pad(('Gm','Bb','Cs','D'),t+23.7,1.9,40);gb(t+29.2,57,56)
lift(t+31.2,2.9,78);pz(t+34.2,t+37.9,.28,50);hit(t+36.75,84);drum(t+36.75,t+40.6,.46,62,'walk',.25);hit(t+38.1,106);sw('choir',CHA,(50,55,62),t+38.1,2.4,40,92)
# ---------------- 3 dead to the world
t=A(3);dr(t,.6);pz(t+.1,t+6.9,.30,50);n('perc',TAI,36,t+7.15,3,96);dr(t+7.2,.35);sar(t+7.4,.42,.34,LAM,-1,6);dr(t+10.2,.7);om(t+10.2,5.8,.36);pad(('D','Bb','Gm','Cs'),t+10.2,2.0,38);hit(t+14.9,84);drum(t+16.3,t+22.0,.55,48,'slow',.15);pad(('D','Gm'),t+18.4,1.9,38)
k=0;x=t+22.1;g=.34
while x<t+24.2:n('perc',TAI,36+(k%3)*3,x,1,60+k*3);n('perc',TOM,38,x,.8,44+k*3);x+=g;g=max(.085,g*.87);k+=1
hit(t+24.25,100);dr(t+24.4,.28);n('low',CB,26,t+24.5,7,40);dr(t+29.4,.10);dr(t+31.8,.10);om(t+32.2,5.0,.30,(38,50));sar(t+32.4,.45,.50,LAM,-1,11.5);dr(t+34,.4)
sw('str',SLO,(46,58,62,65),t+37.0,2.0,24,66,5);sw('str',SLO,(48,60,64,67),t+38.9,1.2,56,78,4);ch('str',STR,C['DM'][1:],t+40.1,1.9,74);ch('choir',CHA,C['DM'][1:],t+40.1,1.9,70);ban(t+37.8,.42,.55,((62,0,2),(65,2,1),(67,3,1),(69,4,1.4),(74,5.4,4)),0);gb(t+40.1,62,76)
dr(t+42,.8);n('perc',TAI,36,t+42.1,3,84);ch('str',TRM,(50,55,58),t+42.0,5.2,26);n('low',CB,26,t+42,10,50);om(t+45.8,6.4,.44);ban(t+47.4,.55,.36,LAM,0,8)
pz(t+52.2,t+56.6,.27,58);drum(t+52.2,t+56.6,.54,48,'walk',.3)
for i,x in enumerate((56.7,58.9,60.9,63.0)):hit(t+x,92+i*8);ch('choir',CHA,C[('D','Bb','Cs','D')[i]][1:],t+x,1.9 if i<3 else 2.6,64+i*10);gb(t+x,(50,53,55,62)[i],78);damru(t+x+1.05,.7,.30,8,12)
ost(t+56.7,t+65.6,.27,54,(38,46,48,38));drum(t+56.7,t+65.6,.54,60,'walk',.25)
# ---------------- 4 ashram
t=A(4);dr(t,.7);road(t);pz(t+1.6,t+7.8,.28,52);drum(t+1.6,t+7.8,.56,46,'slow',.2);sw('choir',CHO,(50,55,62),t+5.4,2.4,24,74);hit(t+8.0,118);dr(t+7.9,.2);dr(t+9.1,.6)
pad(('Gm','Bb'),t+9.2,1.9,34);pz(t+13.1,t+16.3,.28,56);sw('str',TRM,(50,56,62),t+14.6,1.7,24,86,6);dr(t+16.2,.6);dr(t+16.35,.0);hit(t+16.78,122);ch('brass',TBN,(38,50,55),t+16.8,1.0,86);gb(t+16.8,62,80);dr(t+17.6,.6)
pz(t+17.9,t+36.6,.28,58,(50,50,55,48,46,46,48,50));drum(t+17.9,t+36.6,.56,56,'walk',.35);ban(t+19.6,.40,.40,TH,1);pad(('D','Gm','Bb','Cs'),t+22.4,1.55,34)
for i,x in enumerate((28.45,30.65,32.85)):hit(t+x,76+i*4);n('bell',GLK,(74,77,79)[i],t+x,2,50)
dr(t+36.7,.8);pad(('Gm','Bb','D','Cs','D'),t+36.7,2.35,36);ban(t+38.2,.52,.42,LAM,0);om(t+41.0,4.8,.30);sar(t+46.1,.42,.30,TH,0,7)
dr(t+49,.9);hit(t+49.0,72);om(t+49.2,6,.42);ch('str',TRM,(50,55,58),t+50.0,5.6,28);n('low',CB,26,t+49.0,6.6,54);n('solo',HRP,74,t+51.6,3,40);n('solo',HRP,70,t+53.6,3,40);n('solo',HRP,62,t+54.5,3,46)
# ---------------- 5 ramta panch
t=A(5);road(t);drum(t+1.8,t+16.0,.52,66,'walk',.42);ost(t+3.8,t+16.0,.26,52,(38,38,43,46));mel('solo',SHK,t+4.0,.46,48,TH,1,9) if 0 else ban(t+4.0,.46,.50,TH,1);ban(t+10.4,.44,.44,LAM,0,11);pad(('D','Gm','Bb','Cs'),t+5.0,2.7,34);damru(t+6.4,1.0,.3)
pz(t+16.4,t+25.2,.28,52);n('perc',TAI,38,t+19.9,2,80);n('perc',TAI,38,t+22.8,2,86);sw('str',TRM,(50,55,62),t+22.8,2.4,20,64);gb(t+24.2,57,66);om(t+25.4,3.8,.36);dr(t+25.3,.9)
lift(t+27.9,1.6,84);hit(t+29.5,114);epic(t+29.5,.42,('D','Cs'),84,4,False);drum(t+29.5,t+32.6,.42,86,'war',.4);conch(t+29.6,2.4,.42)
# ---------------- 6 1757
t=A(6);dr(t,.6);n('low',CB,26,t+.2,4.5,56);ch('str',TRM,(50,53,56),t+.3,2.8,30);n('perc',TAI,36,t+2.4,3,84);drum(t+3.2,t+6.5,.50,64,'pulse');hit(t+5.0,116);ch('brass',TBN,(38,45,50),t+5.0,1.4,88)
drum(t+6.5,t+11.9,.42,96,'war',0,52);ost(t+6.5,t+16.3,.21,66,(38,39,38,36));sw('str',TRM,(50,56,62),t+9.8,2.1,28,92);hit(t+11.95,116);epic(t+11.95,.36,('Dm','Bb','Gm'),88,4,False);mel('brass',TBN,t+12,.36,92,TH,-1);drum(t+11.95,t+16.3,.42,104,'war');conch(t+12.1,2.6,.5)
hit(t+16.5,96);dr(t+16.4,.35);n('low',CB,26,t+16.5,11,46);sar(t+17.0,.62,.58,LAM,-1);om(t+20,6,.30,(38,50));sar(t+24.2,.42,.34,LAM,-1,7)
pad(('Bb','C'),t+27.6,.95,44);ch('str',STR,C['DM'][1:],t+29.5,1.7,72);ch('choir',CHA,C['DM'][1:],t+29.5,1.8,74);gb(t+29.5,62,86);ban(t+28.0,.36,.44,((67,0,1),(70,1,1),(72,2,1),(74,3,1),(78,4,1.2),(74,5.2,3)),0)
dr(t+31,.6);pz(t+30.9,t+38.8,.29,50);drum(t+30.9,t+38.8,.58,46,'slow',.1);pad(('Gm','Bb','Cs','D'),t+30.9,2.0,32);hit(t+39.0,104);ch('brass',TBN,(38,45,50),t+39.0,1.2,72);ch('str',TRM,(50,55,58),t+39.5,4.6,30);n('low',CB,26,t+39,5.2,56);om(t+44.2,4.6,.40);ban(t+44.4,.42,.42,LAM,0,11)
# ---------------- 7 Girnar
t=A(7);road(t);dr(t,.8);ost(t+1.4,t+9.6,.27,52,(38,43,46,48));drum(t+1.4,t+9.6,.54,54,'walk',.3);ban(t+4.8,.42,.48,TH,1);pad(('D','Bb','Cs','D'),t+4.8,1.25,38)
pz(t+9.8,t+18.6,.28,50);n('perc',TAI,38,t+14.6,2,76);n('perc',TAI,40,t+15.4,2,80);n('perc',TAI,41,t+16.5,2,84);drum(t+18.8,t+25.0,.44,102,'war',.45,56);om(t+18.8,6.2,.42);conch(t+21.6,2.4,.5);sw('choir',CHA,(50,55,62,67),t+22.0,3.0,40,100);hit(t+24.95,112);gb(t+25,50,90,8)
dr(t+25.0,.30);n('low',CB,26,t+25.2,8,44);ch('str',TRM,(62,63),t+27.0,4.4,16);ch('choir',CHO,(69,74),t+28.2,3.2,28);n('solo',GLK,86,t+29.9,3,36);n('solo',GLK,82,t+30.7,3,34);dr(t+31.4,.02);dr(t+33.6,.02);dr(t+34.2,.7)
pad(('Gm','D'),t+34.3,1.5,34);ban(t+34.4,.36,.36,LAM,0,7);om(t+37.2,4.8,.44);sar(t+37.6,.40,.30,TH,-1,10)
# ---------------- 8 Himalaya
t=A(8);road(t);dr(t,.8);ost(t+2.3,t+10.6,.24,56,(38,46,43,48));drum(t+2.3,t+10.6,.48,66,'walk',.25);pad(('D','Bb','Gm','Cs'),t+2.3,1.05,44)
for i,x in enumerate((2.4,3.9,5.0)):n('bell',GLK,(74,77,79)[i],t+x,3,56)
hit(t+6.5,112);ch('choir',CHA,C['D'][1:],t+6.5,2.2,86);epic(t+6.5,.5,('Bb','Cs'),66,4,False);dr(t+10.8,.35);ban(t+11.0,.62,.46,LAM,0);n('low',CB,26,t+10.8,8.8,46);ch('str',TRM,(50,55),t+13.5,6,20);sar(t+16.2,.5,.26,TH,-1,6)
dr(t+19.8,.6);pz(t+19.8,t+27.9,.28,46);n('perc',TAI,38,t+20.4,2,78);n('perc',TAI,41,t+24.2,2,84);n('bell',GLK,81,t+24.3,2,50);ch('str',SLO,(50,55,58),t+26.0,2.0,34)
dr(t+28,.2);n('low',CB,26,t+28.1,3.4,52);ch('str',TRM,(62,63),t+28.2,1.9,20);hit(t+30.0,94);dr(t+31.6,.7);pad(('Bb','Gm','D'),t+31.7,1.75,40);ban(t+31.9,.44,.44,TH,0)
om(t+36.9,4.0,.46);dr(t+38.8,.9);n('bell',BEL,62,t+39.2,6,52);ch('str',SLO,(50,55,62),t+40.6,5.6,28);sar(t+41,.5,.28,LAM,-1,11);om(t+46.2,5,.38);n('solo',HRP,74,t+47.9,3,38);n('solo',HRP,67,t+49.4,3,40)
# ---------------- 9 the return
t=A(9);dr(t,.7)
for i,x in enumerate((1.4,2.7,4.1)):n('perc',TAI,38+i,t+x,2,74+i*6);n('bell',GLK,(74,77,79)[i],t+x,2,50)
ost(t+.2,t+9.4,.25,58,(38,46,43,48));drum(t+1.0,t+9.4,.50,88,'walk',.3,38);sw('str',TRM,(50,55,62,67),t+5.2,4.2,20,92,10);hit(t+9.5,96);dr(t+9.4,.5);pz(t+9.9,t+13.6,.28,54);gb(t+11.6,62,56);dr(t+13.7,.5);dr(t+13.8,0)
hit(t+14.15,106);[n('bell',GLK,p,t+14.15+i*.11,1.5,64) for i,p in enumerate((86,89,91))];dr(t+15,.6);pz(t+15.4,t+24.6,.27,62);drum(t+15.4,t+24.6,.54,54,'walk',.4);ban(t+16.2,.38,.38,TH,1)
ost(t+24.8,t+32.0,.25,56,(38,43,46,48));drum(t+24.8,t+32.0,.50,72,'walk',.2,44);hit(t+27.85,98);lift(t+30.0,2.0,92)
hit(t+32.0,118);epic(t+32.0,.46,('D','Bb','Cs','D'),88);drum(t+32.0,t+42.6,.46,92,'war',.45);conch(t+32.1,2.6,.46);epic(t+37.6,.46,('Gm','Bb','Cs'),80,3.5,False);damru(t+36.7,1.4,.34)
dr(t+43,.8);om(t+43.0,6.6,.40);sar(t+43.2,.42,.44,LAM,-1,8);sw('str',STR,C['Bb'][1:],t+46.1,1.2,40,66,3);ch('str',STR,C['C'][1:],t+47.3,1.0,72);ch('str',STR,C['DM'][1:],t+48.3,1.4,80);ch('choir',CHA,C['DM'][1:],t+48.3,1.5,76)
# ---------------- 10 the answer
t=A(10);dr(t,.8);hit(t+.1,90);ost(t+.1,t+9.4,.26,58,(38,46,43,48));drum(t+1.4,t+9.4,.52,64,'walk',.3)
for i,x in enumerate((1.5,3.35,4.6,5.9,7.1)):hit(t+x,80+i*6);gb(t+x,(50,50,53,55,58)[i],70);ch('choir',CHA,C[('D','D','Bb','Cs','Gm')[i]][1:],t+x,1.3,56+i*5)
dr(t+9.6,.5);ch('str',TRM,(50,55,58),t+9.7,5.4,26);n('low',CB,38,t+9.7,5.4,48);ban(t+10.2,.5,.34,LAM,0,8);dr(t+14.9,.4);dr(t+15.1,0);hit(t+15.5,124);ch('brass',HRN,(50,55,62),t+15.5,1.0,96);dr(t+16.5,.7)
ost(t+16.6,t+23.9,.25,62,(38,43,46,48));drum(t+16.6,t+23.9,.50,74,'walk',.35);n('perc',TAI,36,t+18.6,3,100);gb(t+20.4,62,70);pad(('D','Bb','Gm','Cs'),t+16.6,1.85,40);sw('str',TRM,(50,55,62),t+24.1,1.9,24,76);hit(t+26.0,102);epic(t+26.0,.3,('DM',),74,5,False)
pad(('Gm','D'),t+27.7,1.75,38);pz(t+27.8,t+31.1,.28,50)
for i,x in enumerate((31.25,32.15,33.25)):gb(t+x,(62,65,67)[i],92);n('perc',TAI,38,t+x,2,86+i*6);ch('str',STR,C[('Bb','C','DM')[i]][1:],t+x,1.0,58+i*8)
pad(('Gm','Bb','D'),t+34.5,2.0,38);ban(t+34.8,.46,.46,TH,0);om(t+38.6,2.2,.3)
# ---------------- 11 end
t=A(11);dr(t,.9);om(t+.1,5,.42);n('low',CB,26,t+.1,6.8,50);n('perc',TAI,36,t+4.95,3,86);dr(t+7.0,.3);sar(t+7.5,.46,.54,LAM,-1,9);n('low',CB,38,t+7.4,4.6,40)
lift(t+12.2,2.8,84);conch(t+12.3,2.4,.34);hit(t+15.1,96);dr(t+15.1,.6);pad(('Gm','Bb','Cs','D'),t+16.5,1.85,40);ban(t+16.8,.44,.44,TH,1,10);ost(t+22.0,t+29.2,.26,54,(38,46,48,38));drum(t+22.0,t+29.2,.52,66,'walk',.3,40);lift(t+27.4,2.1,104)
T0=t+29.55;b=.40;hit(T0,124);epic(T0,b,('D','Bb','Cs','DM'),100);drum(T0,T0+12*b,b,96,'war',.4);conch(T0,3.0,.5);gb(T0,50,108,8);T1=T0+12*b;hit(T1,114);epic(T1,b*1.25,('Bb','Cs','D','Bb','Cs'),66,3,False);mel('str',STR,T1,b*1.25,60,TH,1);ost(T1,T1+7.4,.25,52,(38,46,48,38));drum(T1,T1+7.4,.50,60,'walk',.3);ban(T1+.2,b*1.25,.40,TH,1);dr(T1,.9)
ch('str',STR,C['DM'][1:],T1+7.5,3,62);ch('choir',CHA,C['DM'][1:],T1+7.5,3,60);gb(T1+7.5,50,80,8);dr(DUR-2,.6);dr(DUR,0)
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
    S={p:pluck(p,5.5) for p in(43,50,38)};o=np.zeros((NS,2),f4);t=0;tx,ty=zip(*sorted(TAN));lev=lambda t:float(np.interp(t,tx,ty))
    while t<DUR:
        for x,p,a,pn in((0,43,.8,-.25),(.95,50,.75,.2),(1.75,50,.7,.3),(2.5,38,1,-.1)):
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
