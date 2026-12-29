"""Original score for 'Char Dham': written here note by note, played with FluidR3 GM (MIT)."""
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
# theme: D E F# A B, pilgrim's call
TH=((62,0,1.5),(66,1.5,.5),(69,2,1.5),(71,3.5,.5),(69,4,1),(66,5,.5),(64,5.5,.5),(62,6,2),(64,8,1.5),(66,9.5,.5),(69,10,1),(74,11,1),(73,12,.5),(71,12.5,.5),(69,13,3))
TD=((62,0,1.5),(65,1.5,.5),(69,2,1.5),(70,3.5,.5),(69,4,1),(65,5,.5),(63,5.5,.5),(62,6,2))
def mel(st,pr,t,b,v,T_=TH,o=0,upto=99,vib=1.04):
    for p,x,d in T_:
        if x<upto:n(st,pr,p+12*o,t+x*b,d*b*vib,v*(1.06 if x%4==0 else 1))
C=dict(D=(50,57,62,66),G=(43,50,55,59,62),Em=(40,52,55,59,64),A=(45,52,57,61,64),Bm=(47,54,59,62),Dm=(50,57,62,65),Bb=(46,53,58,62),Gm=(43,50,55,58,62),Eb=(39,51,55,58,63),C=(48,55,60,64),F=(41,53,57,60,65))
def pad(seq,t,L,v,ins=SLO,low=True):
    for i,c in enumerate(seq):
        ch('str',ins,C[c],t+i*L,L*1.06,v)
        if low:n('low',CB,min(C[c])-12 if min(C[c])>=43 else min(C[c]),t+i*L,L*1.04,v*.95)
def arp(seq,t,L,v,ins=HRP,b=.25,o=12,pat=(0,1,2,3,2,1)):
    k=0
    for i,c in enumerate(seq):
        x=0
        while x<L-.02:n('solo',ins,C[c][pat[k%len(pat)]%len(C[c])]+o,t+i*L+x,b*3.5,v*(1.1 if k%6==0 else .85));k+=1;x+=b
def ost(seq,t,L,v,b=.25,pr=CEL):
    for i,c in enumerate(seq):
        x=0;k=0;r=C[c][0];q=(0,12,7,12,0,12,8 if c in('Dm','Gm') else 9,7)
        while x<L-.02:n('ost',pr,r+q[k%8],t+i*L+x,b*1.1,v*(1.15 if k%4==0 else .78));k+=1;x+=b
def drum(t0,t1,b,v,p=((0,38,1),(1.5,45,.55),(2,43,.8),(3,45,.5),(3.5,45,.45))):
    t=t0
    while t<t1-.05:
        for x,k,a in p:
            if t+x*b<t1-.03:n('perc',TAI,k,t+x*b,1,v*a);n('perc',TOM,k,t+x*b,.8,v*a*.5)
        t+=4*b
# ---------------- 1 hook
t=A(1);n('low',CB,26,t-.5,10,52);ch('str',SLO,(50,57,62),t-.3,9.6,30);
for x,p in((.3,74),(1.3,69),(2.4,66)):n('bell',GLK,p+12,t+x,3,46);n('solo',HRP,p,t+x,3,44)
for i,x in enumerate((3.4,5.5,6.7,7.6,8.5)):n('perc',TAI,43,t+x,1,58+i*7);ch('str',PIZ,(50+(0,0,4,7,12)[i],62+(0,0,4,7,12)[i]),t+x,.4,70);n('bell',GLK,74+(0,2,4,7,12)[i],t+x,2,52)
ch('str',SLO,(46,53,58,62),t+9.2,4.6,36);n('low',CB,34,t+9.2,4.6,44)
for i,x in enumerate((14.05,14.5,14.95)):n('perc',TAI,36,t+x,3,86+i*10);n('perc',TIM,38-i,t+x,2,80+i*8);n('bell',BEL,50-i*2,t+x,4,56);n('str',TRM,62-i*3,t+x,1.6,54)
sw('str',TRM,(50,53,57),t+16,2.7,26,74);sw('low',CB,(26,38),t+16,2.7,40,86);hit(t+18.68,106);ch('choir',CHA,(50,57,62,69),t+18.7,3.9,78);ch('brass',HRN,(50,57,62),t+18.7,3.4,66)
ch('str',TRM,(51,57,63),t+22.8,11.5,26);n('low',CB,27,t+22.8,11.6,50)
for x,p,d in((23.6,75,1.2),(25.0,74,.7),(25.8,70,1.8),(28.0,69,.9),(29.1,70,1.6)):n('solo',SHK,p,t+x,d,44)
for k in range(10):n('solo',GLK,86-k*2+(k%3),t+27.6+k*.17,1.5,34)
sw('str',TRM,(50,56,62),t+31.4,2.8,24,92,8);sw('perc',TIM,(38,),t+31.6,2.6,24,104,12)
# ---------------- 0 title
t=ST[0]+.35;hit(t,124);mel('brass',HRN,t,.27,104);mel('str',STR,t,.27,98,o=1);mel('brass',TBN,t,.27,80,o=-1);ch('choir',CHA,(50,57,62,66),t,2.2,104);ch('choir',CHA,(45,57,61,64,69),t+2.16,2.4,104);ch('low',CB,(26,38),t,2.1,88);ch('low',CB,(33,45),t+2.16,2.4,88);n('bell',BEL,50,t,6,110);n('bell',BEL,62,t+2.16,5,86);drum(t,t+4.1,.27,92);hit(t+3.5,100)
# ---------------- 2
t=A(2);pad(('D','G','Em','A'),t-.2,3.9,34);arp(('D','G','Em','A'),t,3.85,38);mel('solo',FLU,t+4.8,.62,46,o=1,upto=8)
t+=15.45;hit(t+.1,84);ost(('Bm','G','D','A'),t,3.3,52,.275);n('bell',GLK,86,A(2,18.8),3,54);n('perc',TAI,40,A(2,18.8),2,76);n('low',CB,27,A(2,23.2),5.4,60);ch('str',TRM,(51,58,63),A(2,23.2),5.3,34);n('perc',TAI,36,A(2,23.25),3,80);n('perc',TAI,36,A(2,28.65),3,84);ch('str',TRM,(50,56,62),A(2,28.6),2.4,42)
# ---------------- 3
t=A(3);ost(('D','D','G','A','D'),t-.2,2.35,56,.235)
for i,(x,p) in enumerate(((2.4,62),(4.1,66),(5.7,69),(7.8,74))):n('perc',TAI,38,t+x,2,88+i*6);ch('brass',HRN,(p,p-12),t+x,1.5,72+i*6);n('bell',BEL,p,t+x,4,70);ch('str',STR,(p,p+7),t+x,1.5,64)
hit(t+9.75,112);ch('choir',CHA,(50,57,62,66,69),t+9.75,2.2,94)
pad(('Bm','G','D','A'),t+11.6,1.75,36);mel('solo',FLU,t+11.9,.42,52,o=1);n('solo',SIT,50,t+11.7,3,46);n('solo',SIT,57,t+15,3,44)
ost(('D','G','A'),t+18.45,1.95,60,.245);drum(t+18.45,t+24.2,.49,52,((0,38,1),(1,45,.4),(2,43,.7),(2.5,45,.4),(3,45,.5)));mel('str',STR,t+18.45,.36,62,o=1)
pad(('Bm',),t+24.2,2.9,40)
for i,(x,c) in enumerate(((27.05,'G'),(29.1,'A'),(31.0,'Bm'),(32.6,'D'))):x=(27.05,)+tuple();
from parts import wt
XX=[27.05,wt(3,'रामेश्वरम',1)-.12,wt(3,'द्वारका',1)-.12,wt(3,'पुरी',1)-.12,D[3]+.5]
for i,c in enumerate(('G','A','Bm','D')):hit(t+XX[i],70+i*9);ch('choir',CHA,C[c],t+XX[i],XX[i+1]-XX[i],62+i*8);ch('str',STR,C[c],t+XX[i],XX[i+1]-XX[i],60+i*8);n('bell',BEL,(55,57,59,62)[i],t+XX[i],3,66)
# ---------------- 4 curiosity
t=A(4)
def pz(seq,t,L,v,b=.3):
    for i,c in enumerate(seq):
        x=0;k=0
        while x<L-.02:n('ost',PIZ,C[c][(0,2,1,3,2,1)[k%6]%len(C[c])]+(12 if k%3 else 0),t+i*L+x,.3,v*(1.15 if k%3==0 else .8));(n('ost',MAR,C[c][(0,2,1,3)[k%4]%len(C[c])]+12,t+i*L+x,.3,v*.55) if k%2 else 0);k+=1;x+=b
pz(('D','Em'),t-.2,2.1,58);sw('str',TRM,(50,57,62,66),t+1.6,7.1,18,88,10);sw('low',CB,(26,38),t+1.6,7.1,26,80,8);hit(t+8.8,112);ch('choir',CHA,(50,57,62,66,74),t+8.8,2.4,88);pz(('G','A'),t+11.1,1.75,54)
pz(('Dm','Bb','Gm','A'),t+14.7,2.12,58);n('perc',TAI,36,t+24.3,3,112);ch('brass',TBN,(38,45,50),t+24.3,1.2,84);pz(('Dm','A'),t+25.4,2.0,54);pad(('Bm','G','Em','A'),t+29.3,2.2,34);arp(('Bm','G','Em','A'),t+29.3,2.2,34,GLK,.275,24);ch('choir',CHO,(59,62,66),t+29.4,8.4,40);n('bell',BEL,62,t+34.3,5,60)
# ---------------- 5 Badrinath
t=A(5);hit(t+.05,86);ch('choir',CHA,(50,57,62,66),t,3.2,70);mel('solo',PAN,t+.1,.5,52,o=1,upto=6);pad(('Bm','G'),t+3.1,2.15,38);ch('str',TRM,(47,54,59),t+7.4,4.2,30);sw('choir',CHA,(47,54,59,62),t+10.6,4.2,24,96,8);sw('str',TRM,(54,59,62,66),t+10.6,4.2,24,84,8);n('bell',BEL,50,t+14.8,6,100);hit(t+14.8,98);ch('choir',CHA,(50,57,62,66,69),t+14.8,3,92);ch('str',STR,(50,57,62,66,69),t+14.8,3,74)
pad(('G','D','Em','A'),t+17.8,1.95,38);arp(('G','D','Em','A'),t+17.8,1.95,36);pz(('Bm','G'),t+25.5,2.0,52);sw('str',TRM,(45,52,57),t+29.5,4.1,20,72);hit(t+33.65,108);ost(('D','G','D'),t+33.65,2.0,60,.25);mel('solo',FLU,t+33.8,.36,60,o=1);mel('solo',SIT,t+33.8,.36,42);drum(t+33.65,t+39.8,.5,50);ch('choir',CHA,(50,57,62,66),t+37.4,2.8,70)
# ---------------- 6 Dwarka
t=A(6);hit(t+.05,88);pad(('D','G'),t,2.3,46);mel('solo',FLU,t+.1,.40,58,o=1,upto=11);sw('str',TRM,(50,53,57,62),t+5.6,3.9,30,122,12);sw('brass',HRN,(50,53,57),t+6.2,3.3,34,118,9);sw('perc',TIM,(38,),t+5.6,3.9,30,120,22);sw('choir',CHA,(50,53,57,62,65),t+6.4,3.1,40,118,8);sw('low',CB,(26,38),t+5.6,3.9,40,116,10);hit(t+9.55,127)
n('low',CB,26,t+10.2,20.6,50);ch('str',SLO,(50,57,62,64),t+10.4,6.4,28);ch('str',SLO,(48,55,60,62),t+16.8,4.7,28);ch('str',SLO,(46,53,58,60),t+21.5,4.6,28);ch('str',SLO,(45,52,57,62),t+26,5,28)
for k,(x,p) in enumerate(((10.8,74),(12.4,81),(13.9,76),(15.6,69),(17.3,79),(18.9,72),(20.3,84),(21.6,74),(23.6,77),(25.4,70),(27.2,81),(29.2,76))):n('bell',VIB,p,t+x,4,50);n('solo',HRP,p-12,t+x,3,34)
ch('choir',CHO,(62,69),t+17,8,30);pad(('G','D'),t+31.2,2.0,42);mel('solo',FLU,t+31.3,.36,50,o=1,upto=8)
# ---------------- 7 Puri
t=A(7);hit(t+.05,88);pad(('D','A'),t,1.8,46);mel('solo',PAN,t+.1,.34,54,o=1,upto=8);n('bell',BEL,57,t+3.5,4,64);pad(('Bm','Em'),t+3.5,1.8,36);n('low',CB,27,t+7.2,17.2,40)
ch('str',TRM,(50,57,62),t+7.4,5.8,22);ch('str',SLO,(46,53,58,62),t+13.2,3.0,44);n('bell',GLK,82,t+13.3,3,46);n('perc',TAI,40,t+13.25,2,70);sw('str',TRM,(50,56,62),t+16.2,5.9,20,66,8)
hit(t+24.72,124);ch('choir',CHA,(50,57,62,69),t+24.75,2.2,96);ch('str',TRM,(50,56,62,65),t+26.9,2.8,44)
pad(('G','D','Em','A','D'),t+29.7,1.95,48);mel('str',STR,t+29.8,.40,56,o=1);mel('solo',FLU,t+34.2,.36,50,o=1,upto=11);ch('choir',CHA,(50,57,62,66),t+37.2,2,60)
# ---------------- 8 the night
t=A(8);n('perc',TAI,36,t+.1,3,90);n('low',CB,26,t,10.2,56);ch('str',TRM,(50,53,57),t,3.2,40);ch('str',SLO,(46,53,58),t+3.2,4.6,34);hit(t+7.85,96);ch('str',TRM,(45,51,57),t+10.2,5.4,30);n('low',CB,27,t+10.2,7.6,56);n('solo',SHK,69,t+11,2,40);n('solo',SHK,70,t+13.6,1.6,40)
for i,x in enumerate((15.7,16.15,16.6,17.05,17.55)):n('perc',TAI,38-i,t+x,3,78+i*8);n('perc',TIM,38-i,t+x,2,70+i*8);n('low',CB,31-i,t+x,1.2,70)
n('low',CB,25,t+18.2,18,40);ch('str',TRM,(49,55),t+21.9,5.8,18);sw('choir',CHO,(49,56,61,64),t+23.6,4.4,18,78,8);n('bell',BEL,49,t+27.85,6,84);ch('choir',CHA,(49,56,61,64),t+27.85,2.3,66);ch('choir',CHO,(61,),t+30.4,5.6,24)
pad(('Bm','G'),t+36.2,2.2,40);n('bell',BEL,62,t+37.2,5,62);ch('choir',CHO,(59,62,66),t+36.4,4,40)
# ---------------- 9 Rameswaram
t=A(9);hit(t+.05,90);pad(('D','G'),t,3.1,48);mel('solo',FLU,t+.1,.42,58,o=1,upto=14);drum(t,t+6,.5,44);pad(('Bm','G'),t+6.2,2.45,40);mel('solo',PAN,t+6.4,.42,48,o=1,T_=TH,upto=8)
hit(t+11.15,104);ost(('D','A'),t+11.15,1.8,74,.15);mel('brass',HRN,t+11.2,.235,92,upto=14);mel('str',STR,t+11.2,.235,84,o=1,upto=14);drum(t+11.15,t+14.6,.3,84)
pad(('G','D','A'),t+14.8,1.75,42);mel('solo',FLU,t+16.2,.40,54,o=1,upto=9);pad(('Em','Bm','G','A'),t+20,1.75,44);mel('str',STR,t+20.2,.42,52,o=0);n('bell',BEL,57,t+27.05,5,88);n('bell',BEL,62,t+27.6,5,76);hit(t+27.05,90);ch('choir',CHA,(50,57,62,66),t+27.05,2.1,80)
ost(('D','G','Bm','A','D'),t+29.2,1.86,64,.233);drum(t+29.2,t+38.2,.465,60);mel('str',STR,t+29.3,.56,64,o=1);ch('choir',CHA,(50,57,62,66),t+34.7,3.6,72)
# ---------------- 10
t=A(10);pad(('D','G','A'),t,2.5,42);arp(('D','G','A'),t,2.5,40)
from parts import W4
Xs=W4(10,'रामेश्वरम','बदरीनाथ','पुरी','द्वारका')
for i,x in enumerate(Xs):n('bell',BEL,(62,66,69,74)[i],t+x-.05,3,76);ch('str',SLO,C[('D','Bm','G','A')[i]],t+x-.05,1.9,50);n('solo',HRP,(74,78,81,86)[i],t+x,2,56)
pad(('D','G'),t+14.2,2.0,46);drum(t+14.2,t+18.2,.5,38);pz(('Bm','G','Em','A','Bm','G'),t+18.5,1.92,50);pad(('Em','Bm','A'),t+30.1,2.9,36);mel('solo',CLA,t+30.4,.55,40,upto=9)
# ---------------- 11 Kedarnath
t=A(11);ch('str',TRM,(50,57,62),t,3.2,40);n('perc',TAI,36,t+.1,3,80);pz(('D','G','A'),t+3.3,2.0,52);hit(t+9.3,92);pad(('D','A','Bm'),t+9.3,1.95,50);ch('choir',CHA,(50,57,62,66),t+9.3,5.6,60);mel('brass',HRN,t+9.4,.36,62,upto=14)
ch('str',TRM,(50,53,57),t+15.1,4.6,38);n('solo',CEL,53,t+15.6,1.6,56);n('solo',CEL,50,t+17.3,2.2,56);n('low',CB,26,t+15,4.7,60)
hit(t+19.75,118);ost(('Dm','Bb','Gm','Dm'),t+19.75,1.7,82,.142);drum(t+19.75,t+26.5,.284,94,((0,38,1),(.5,45,.5),(1,43,.8),(1.5,45,.55),(2,38,1),(2.5,45,.7),(3,43,.85),(3.5,47,.8)));mel('brass',TBN,t+19.8,.30,92,TD);mel('brass',HRN,t+22.3,.30,96,TD);ch('choir',CHA,(50,53,57,62),t+19.8,3.4,88);ch('choir',CHA,(46,53,58,62),t+23.2,3.3,92);hit(t+23.45,116);hit(t+26.45,104)
pad(('G','D'),t+26.8,1.0,48);pad(('Bm','G','Em','D'),t+28.8,2.3,38);mel('solo',FLU,t+29,.52,48,o=1);n('bell',BEL,50,t+33.1,6,64);ch('choir',CHO,(62,66,69),t+33,5,42)
# ---------------- 12 rivers
t=A(12);arp(('D','G','D','A','D','G','Em','A'),t-.2,2.15,50,HRP,.18);pad(('D','G','D','A'),t-.2,4.3,40);mel('solo',FLU,t+.6,.56,54,o=1);hit(t+5.05,80);ch('str',SLO,(47,54,59,62),t+11,6.4,36);sw('choir',CHO,(59,62,66),t+12.5,4.8,20,62)
pad(('G','D','Em','A','G','D','A','D'),t+17.6,2.05,42);arp(('G','D','Em','A','G','D','A','D'),t+17.6,2.05,42,GTR,.2,0);mel('solo',PAN,t+17.8,.46,46,o=1);mel('solo',FLU,t+26.2,.42,44,o=1,upto=11)
# ---------------- 13 history
t=A(13);ch('str',TRM,(50,56,62),t,2,46);n('perc',TAI,36,t+.05,3,84);n('low',CB,26,t,2,60);pz(('Bm','G','Em'),t+2.1,1.93,50);pad(('G','Em','A'),t+7.9,2.6,36);mel('solo',CLA,t+8.1,.48,44,upto=14);n('solo',DUL,74,t+8.6,2,34);pad(('Bm','Em'),t+15.6,1.9,40);mel('solo',CEL,t+15.7,.42,52,o=-1,upto=8)
hit(t+19.9,127);ch('brass',TBN,(38,45,50,53),t+19.9,2.6,100);ch('low',CB,(26,38),t+19.9,3.2,90)
for k in range(16):n('perc',115+3 if False else TIM,38,t+21.0+k*.13,.3,34+k*4)
ost(('Dm','Bb','C','Dm','F','C'),t+23.1,1.42,64,.177);drum(t+23.1,t+31.6,.354,64);sw('str',STR,(50,57,62),t+27.6,4,30,86,6);hit(t+31.75,100);pad(('D','A'),t+31.7,2.5,50);mel('str',STR,t+31.8,.33,64,o=1,upto=14);sw('str',TRM,(50,56,62),t+36.7,2.9,30,104,8);sw('perc',TIM,(38,),t+37.2,2.4,30,110,12)
# ---------------- 14 reveal
t=A(14);hit(t+.05,108);ch('str',TRM,(50,57,62),t,3.0,58);hit(t+3.0,126);ch('choir',CHA,(50,57,62,66,69),t+3.0,1.2,100);ch('brass',HRN,(50,57,62,66),t+3.0,1.0,96);n('bell',BEL,62,t+3.0,5,104);pad(('G','D'),t+4.2,2.3,44);pad(('Bm','G','A'),t+8.7,1.7,38)
for k in range(22):n('solo',GLK,98-k+(k*5)%7,t+10.3+k*.10,1.6,36)
n('bell',BEL,62,t+13.0,4,78);ost(('D','G','A','D','Bm','G','A'),t+13.9,1.66,66,.2075);drum(t+13.9,t+25.4,.415,58);sw('str',STR,(50,57,62,66),t+15.4,2.7,40,96);hit(t+18.15,118);ch('choir',CHA,(50,57,62,66,69),t+18.15,2.4,94);mel('brass',HRN,t+18.2,.33,84,upto=14);n('bell',GLK,86,t+21.8,2,60);n('bell',GLK,81,t+23.8,2,60);hit(t+26.9,110);ch('str',STR,C['G']+(67,),t+25.5,1.4,76);ch('str',STR,C['D']+(69,74),t+26.9,2.4,90);ch('choir',CHA,C['D'],t+26.9,2.4,92)
# ---------------- 15 compare
t=A(15);pz(('D','G','A','D','Bm','G'),t-.2,2.13,56);hit(t+8.8,92);pz(('G','D','Em','A','D','G'),t+12.7,1.85,54);n('bell',GLK,81,t+16.0,2,54)
ost(('D','D','G','G','A','D','G'),t+23.7,1.88,58,.157,MAR);drum(t+27.7,t+36.6,.47,46,((0,43,1),(.5,45,.5),(1,43,.7),(1.5,45,.5),(2,43,1),(2.5,45,.5),(3,43,.7),(3.5,45,.5)));mel('solo',CLA,t+24.2,.47,46,o=1);hit(t+28.9,84);hit(t+30.0,88)
pad(('G','D','A'),t+36.9,1.7,44)
for i in range(4):n('bell',BEL,(62,66,69,74)[i],t+37.2+.75*i,3,64)
# ---------------- 16
t=A(16);pad(('D','G','A'),t-.2,2.0,42);pz(('D','G','Em','A','D','G','A'),t+3.5,2.05,48)
for x,p in((3.75,62),(9.85,66),(13.15,69)):n('perc',TAI,40,t+x,2,86);n('bell',BEL,p,t+x,4,72)
ch('str',SLO,(47,54,59,62),t+18.1,3.5,40);ch('str',SLO,(45,51,57,60),t+21.6,3.4,44);n('low',CB,35,t+18.1,3.5,50);n('low',CB,33,t+21.6,3.4,54);n('solo',CEL,59,t+19.4,2,50);n('solo',CEL,57,t+22.4,2.4,54);pad(('Em','A','D'),t+25,2.4,40)
# ---------------- 17 the thread
t=A(17);pad(('Bm','G','D','A'),t,1.38,42);mel('solo',FLU,t+2.2,.40,48,o=1,upto=8);arp(('D','G','A','D'),t+5.6,2.2,48,HRP,.183);pad(('D','G','A','D'),t+5.6,2.2,44)
ost(('D','G','Bm','A','D'),t+14.5,2.06,62,.2575);drum(t+14.5,t+24.7,.515,56);mel('str',STR,t+14.6,.60,66,o=1);sw('choir',CHA,(50,57,62,66),t+20,4.6,30,88)
for i,x in enumerate((24.9,27.55,28.9)):hit(t+x,72+i*10);ch('str',STR,C[('G','Em','A')[i]],t+x,(2.6,1.35,2.7)[i],58+i*8)
sw('str',TRM,(57,61,64,69),t+29.6,2.1,40,104,8);sw('perc',TIM,(33,),t+29.6,2.1,30,108,12)
T0=t+31.75;b=.365;hit(T0,120);mel('brass',HRN,T0,b,96);mel('str',STR,T0,b,98,o=1);mel('brass',TBN,T0,b,78,o=-1);ch('choir',CHA,(50,57,62,66),T0,4*b,96);ch('choir',CHA,(47,54,59,62,66),T0+4*b,4*b,98);ch('choir',CHA,(43,55,59,62,67),T0+8*b,4*b,102);ch('choir',CHA,(45,57,61,64,69),T0+12*b,4*b,106);ch('low',CB,(26,38),T0,4*b,84);ch('low',CB,(35,47),T0+4*b,4*b,84);ch('low',CB,(31,43),T0+8*b,4*b,88);ch('low',CB,(33,45),T0+12*b,4*b,90);drum(T0,T0+16*b,b,96);n('bell',BEL,50,T0,6,104);T1=T0+16*b;hit(T1,122);ch('choir',CHA,(50,57,62,66,69,74),T1,2.2,108);ch('str',STR,(50,57,62,66,69,74),T1,2.2,96);n('bell',BEL,62,T1,6,100)
# ---------------- 18
t=A(18);pad(('G','D'),t+.2,1.95,40)
from parts import wt as _w
for i,x in enumerate((_w(18,'1,'),_w(18,'2,'),_w(18,'3,'),_w(18,'चारों'))):n('bell',BEL,(62,66,69,74)[i],t+x,4,84);n('perc',TAI,40,t+x,2,78+i*8);ch('str',SLO,C[('G','A','Bm','D')[i]],t+x,2.2,54+i*4)
pad(('G','D','Em','A'),t+9,1.78,44);arp(('G','D','Em','A'),t+9,1.78,38);ost(('D','G','Bm','A'),t+16,1.95,56,.244);drum(t+16,t+23.7,.488,44);mel('solo',FLU,t+16.2,.48,50,o=1);pad(('G','A'),t+23.9,1.6,46);sw('str',TRM,(57,61,64),t+25.6,1.6,30,80)
T0=t+27.1;b=.44;hit(T0,110);mel('str',STR,T0,b,84,o=1);mel('brass',HRN,T0,b,76);ch('choir',CHA,(50,57,62,66),T0,4*b,78);ch('choir',CHA,(47,54,59,62),T0+4*b,4*b,78);ch('choir',CHA,(43,55,59,62),T0+8*b,4*b,80);ch('choir',CHA,(45,57,61,64),T0+12*b,4*b,84);pad(('D','Bm','G','A'),T0,4*b,56);drum(T0,T0+16*b,b,56);T1=T0+16*b;pad(('D','G','D'),T1,2.7,48);arp(('D','G','D'),T1,2.7,42);mel('solo',FLU,T1+.2,.46,48,o=1,upto=8);n('bell',BEL,50,T1,6,80);ch('choir',CHO,(62,66,69),T1,7.5,44)
TPS=960
def render(st,ev):
    pr=sorted({e[0] for e in ev});cm={p:(i if i<9 else i+1) for i,p in enumerate(pr)};assert len(pr)<16;tr=mido.MidiTrack();mf=mido.MidiFile(ticks_per_beat=480);mf.tracks.append(tr);tr.append(mido.MetaMessage('set_tempo',tempo=500000,time=0))
    ms=[(0,0,mido.Message('program_change',channel=c,program=p)) for p,c in cm.items()]+[(0,1,mido.Message('control_change',channel=c,control=91,value=0)) for c in cm.values()]
    for p,k,t,d,v in ev:ms.append((int(t*TPS),3,mido.Message('note_on',channel=cm[p],note=int(k),velocity=v)));ms.append((int((t+max(.05,d))*TPS),2,mido.Message('note_off',channel=cm[p],note=int(k))))
    ms.sort(key=lambda x:(x[0],x[1]));last=0
    for a,_,m in ms:tr.append(m.copy(time=a-last));last=a
    tr.append(mido.MetaMessage('end_of_track',time=TPS*4));mf.save(f'mu/{st}.mid');subprocess.run(['fluidsynth','-ni','-q','-R','0','-C','0','-g','.35','-r','48000','-O','float','-T','wav','-F',f'mu/{st}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'mu/{st}.mid'],check=True,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
if __name__=='__main__':
    import soundfile as sf,os;os.makedirs('mu',exist_ok=True)
    for st,ev in STEMS.items():render(st,ev);y,sr=sf.read(f'mu/{st}.wav',dtype='float32');print(st,len(ev),round(len(y)/sr,1),'rms',round(float(np.sqrt((y**2).mean())),4),flush=True)
