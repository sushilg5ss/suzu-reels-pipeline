"""Original score for 'Chautha Yug': written note by note here, played with FluidR3 GM (MIT licence)."""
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
def theme(st,pr,t,b,v,tr=0,oct=0):       # the 'Chautha Yug' motif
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
A=lambda k,o=0:T[k]+o
# ---- A hook
n('low',CB,26,A('feet'),10,58);n('low',CEL,38,A('feet',1.5),8.5,46)
sw('str',TRM,(50,57,58),A('kw0'),L['kw0']+.3,28,62)
n('solo',PAN,74,A('kw0',.2),.7,64);n('solo',PAN,78,A('kw0',.9),.7,66);n('solo',PAN,81,A('kw0',1.6),1.4,70)
hit(A('army0'),92);sw('brass',HRN,(50,57,62),A('army0',.3),3.7,44,96);sw('choir',CHA,(50,57,62,65),A('army0',.6),3.4,34,92)
for i in range(12): n('perc',TAI,43,A('army0',2.3)+i*.13,.4,40+i*6)
hit(A('army0',2.1),112)
n('solo',CEL,57,A('gs0',.1),1.2,72);n('solo',CEL,53,A('gs0',1.3),1.5,66)
sw('str',TRM,(50,53,57,62),A('palmA'),L['palmA'],24,92,8);sw('low',CB,(26,38),A('palmA'),L['palmA'],30,84)
for i in range(16): n('perc',TIM,38,A('palmB')-1.6+i*.1,.3,18+i*5)
hit(A('palmB'),127);ch('choir',CHA,(50,57,62,65,69),A('palmB'),1.5,104)
hit(A('title'),127);theme('brass',HRN,A('title'),.42,112);theme('brass',TBN,A('title'),.42,92,oct=-1);theme('str',STR,A('title'),.42,96,oct=1)
ch('choir',CHA,(50,57,62,65),A('title'),3.2,110);ch('choir',CHA,(50,57,62,69),A('title',3.3),2.2,96);n('bell',BEL,50,A('title'),6,120);n('bell',BEL,62,A('title'),6,84)
drums(A('title',.42),A('title',3.4),.42,88,2);hit(A('title',3.36),100)
# ---- B narrator
n('low',CB,26,A('host1'),8.6,40);n('low',CHO,38,A('host1',.4),8,36);ch('str',SLO,(50,57),A('host1',1),7.5,30)
for t,p,d in((.3,74,1.3),(1.5,72,.4),(1.9,70,1.6),(5.3,69,.6),(5.9,70,.5),(6.4,69,1.9)): n('solo',SHK,p,A('host1',t),d,40)
# ---- C kingdom, D major colour
t=A('kingdom');ch('str',SLO,(50,57,62,66),t,3.1,62);ch('str',SLO,(55,59,62,67),t+3,3.1,66);n('low',CB,38,t,3,60);n('low',CB,31,t+3,3,60)
for i,p in enumerate((62,66,69,74,78,81,78,74)): n('solo',HRP,p,t+i*.18,1.5,56);n('solo',HRP,p+(5 if i%2 else 0),t+3+i*.18,1.5,54)
for x,p,d in((.6,81,.9),(1.5,83,.35),(1.85,81,.35),(2.2,78,.9),(3.2,76,.4),(3.6,78,.4),(4,81,1.7)): n('solo',PAN,p,t+x,d,66)
t=A('swords');hit(t+.4,92,False)
b=.5
for k in range(14): n('perc',TOM,43 if k%4 else 38,t+.5+k*b,.5,54 if k%2 else 72)
ch('str',STR,(50,57,62,66),t+.4,3.4,60);ch('str',STR,(47,54,62,66),t+3.8,3.8,64);ch('brass',HRN,(57,62,66),t+3.8,3.6,58);n('low',CB,38,t+.4,3.4,60);n('low',CB,35,t+3.8,3.8,62)
t=A('mother')
for k,p in enumerate((62,69,66,69,64,69,66,69,62,69,66,69,64,71,67,71,62,69,66,69,64,69,62)): n('solo',PIZ,p,t+.2+k*.3,.3,52)
for x,p,d in((3.6,81,.3),(3.9,83,.3),(6.3,78,.3),(6.6,81,.9)): n('solo',PAN,p,t+x,d,50)
ch('str',SLO,(50,57,62),t,7,34)
t=A('jeal');n('low',CB,26,t,5.4,70);ch('str',TRM,(50,51),t,5.4,40);sw('str',TRM,(62,63),t+2.4,3,20,66);n('solo',SHN,63,t+.2,1.1,36);n('solo',SHN,62,t+1.3,.9,30);hit(t+5.05,74,False)
# ---- D elephant
t=A('riders');n('low',CB,26,t,6.2,72);n('low',TUB,26,t+.2,2.5,46);n('low',TUB,27,t+3,2.8,48);ch('choir',CHO,(50,53),t,3,50);ch('choir',CHO,(50,54),t+3,3.1,52)
for x in(.2,1.7,3.2,4.7): n('perc',TAI,38,t+x,1.5,62)
t=A('bow');n('low',CB,26,t,3.9,44);ch('str',TRM,(50,57),t,3.8,26);ch('choir',CHO,(50,57,62),t+3.9,3,54);n('solo',PAN,74,t+4.0,.7,44);n('bell',BEL,62,t+4.6,4,40)
t=A('throw');r=t+2.25                     # a hush, then everything
for i in range(20): n('perc',TIM,38,t+.75+i*.075,.2,10+i*5)
sw('str',TRM,(50,57,62,69),t+.7,1.55,16,100,6)
hit(r,127);ch('choir',CHA,(50,57,62,66,69),r,3,116);ch('brass',HRN,(50,57,62,66),r,2.8,112);ch('brass',TBN,(38,45,50),r,2.8,104)
themeD('str',STR,r+.1,.52,104,1);themeD('brass',HRN,r+.1,.52,96,0);drums(r+.52,A('elefly',1),.52,92,2);ch('choir',CHA,(47,55,62,67),r+3,2.6,92)
t=A('elefly');ch('str',STR,(55,59,62,67,74),t,2.2,76);ch('str',STR,(57,61,64,69,76),t+2.1,2.2,70);ch('choir',CHA,(62,67,71),t,2.2,70);ch('choir',CHA,(61,64,69),t+2.1,2.1,62);n('low',CB,31,t,2.2,66);n('low',CB,33,t+2.1,2.2,64)
# ---- E injustice
t=A('witness');n('low',CB,26,t,8,62);ch('str',TRM,(50,53,56),t+.2,4,34);ch('str',TRM,(50,53,57),t+4.2,4,32)
for x,p,d in((.1,62,1.5),(1.6,61,.7),(2.3,62,1.5),(4,65,1.1),(5.1,64,.6),(5.7,62,.6),(6.3,61,1.7)): n('solo',CEL,p,t+x,d,72)
n('bell',HRP,86,t+2.65,2,50)
t=A('court');n('low',CEL,38,t,7.3,42);ch('str',SLO,(53,57,62),t,3.6,38);ch('str',SLO,(51,55,62),t+3.7,3.7,40)
for x,p,d in((3.05,69,.7),(3.6,65,.6),(6.3,63,1)): n('solo',CEL,p,t+x,d,54)
t=A('gs1')
for x,p in((.1,74),(.7,69),(1.3,70),(1.9,69),(2.6,65),(3.2,62)): n('solo',HRP,p,t+x,2,48)
n('low',CB,26,t,4,40)
t=A('gopen');ch('str',TRM,(62,63),t,4.6,30)
for k in range(9): n('perc',PIZ,38,t+.1+k*.5,.2,58);
hit(t+4.75,127)
# ---- F Shiva
t=A('storm')
for x,p,d in((2.0,62,1.8),(3.9,65,.5),(4.4,64,1.6)): n('solo',SHK,p,t+x,d,44)
t=A('shiva');sw('choir',CHA,(38,45,50,57),t,4.6,34,108,8);sw('low',CB,(26,33),t,4.6,40,96);n('bell',BEL,38,t+.1,6,96);n('bell',BEL,38,t+2.6,6,96)
sw('brass',HRN,(38,45,50),t+1.6,3,30,104);hit(t+4.6,124);ch('choir',CHA,(50,57,62,63,69),t+4.6,3.4,118);ch('str',STR,(50,57,62,69,74),t+4.6,3.3,96);ch('brass',TBN,(38,45,50),t+4.6,3,104)
t=A('trA');x=0;g=.5                        # damaru speeds up, drums only
while x<2.35: n('perc',TOM,60 if int(x*9)%2 else 55,t+x,.2,56+x*22);n('perc',TAI,43,t+x,.3,40+x*22);x+=g;g=max(.075,g*.86)
hit(t+2.42,127);ch('choir',CHA,(50,57,62,65,69),t+2.42,2.6,122);drums(t+2.42,A('trB',3.8),.4,104,1);theme('brass',HRN,t+2.6,.42,110);theme('brass',TBN,t+2.6,.42,96,oct=-1)
ch('choir',CHA,(46,53,58,65),t+5,2,104);ch('choir',CHA,(48,55,60,67),t+7,1.9,108);ch('str',STR,(58,65,70,74),t+5,2,80);ch('str',STR,(60,67,72,76),t+7,1.9,84)
t=A('boulder');b=(L['boulder']+L['garland'])/16
for k,(c,bs) in enumerate((((50,57,62,66),38),((55,59,62,67),31),((47,54,59,62),35),((57,61,64,69),33))): ch('str',SLO,c,t+k*4*b,4.15*b,70);n('low',CB,bs,t+k*4*b,4*b,62);ch('choir',CHO,c[1:],t+k*4*b,4*b,42);[n('solo',HRP,c[j%4]+12,t+(k*4+j*.5)*b,1.4,46) for j in range(8)]
themeD('solo',PAN,t+.1,b,72,1);themeD('str',STR,A('garland'),b*.8,64,1)
# ---- G Kansa
t=A('throne');n('low',TUB,26,t,2.6,84);n('low',CB,26,t,7.6,84);ch('brass',TBN,(38,39),t+.1,2,64);ch('brass',TBN,(38,44),t+3.1,2,68);ch('choir',CHA,(38,39,45),t,7.4,58)
for x in(.05,3.0): n('perc',TAI,36,t+x,2,100);n('perc',TAI,36,t+x+.35,2,72)
sw('str',TRM,(50,51,56),t+3,2.8,24,92);hit(t+5.0,112);sw('brass',BRS,(38,44,50),t+5.0,2.4,50,104)
t=A('army');b=.4;ost(t,t+5.6,b,38,92);drums(t,t+4.8,b,104,1)
ch('brass',HRN,(50,57),t+.4,.35,108);ch('brass',HRN,(51,58),t+1.6,.35,110);ch('brass',HRN,(53,60),t+2.8,.35,112);ch('brass',TBN,(38,45),t+.4,1,96);ch('brass',TBN,(39,46),t+1.6,1,98);ch('brass',TBN,(41,48),t+2.8,1.8,100)
sw('choir',CHA,(50,57,62),t+4,2,40,100);hit(t+5.95,127);ch('choir',CHA,(50,57,62,69),t+6,.7,112)
n('low',CB,26,A('armyB'),3,40);t=A('frA');n('low',CB,26,t,9.7,52);ch('str',TRM,(50,57),t,5.5,26);ch('choir',CHO,(50,51),t+5.4,4.4,46);n('solo',SHN,69,t+5.6,1.2,30);n('solo',SHN,63,t+7.4,2,32)
for x in(5.5,6.9,8.3): n('perc',TAI,36,t+x,2,64)
# ---- H twenty-two days
b=(A('lapse')-A('push'))/60
t=A('aerial');ost(t,t+3.5,.4,38,80);drums(t,t+3.45,.4,92,0);sw('brass',HRN,(50,57,62),t,3.5,50,104)
t=A('kwalk');ch('str',SLO,(50,57,62,66),t,5.5,48);ch('choir',CHO,(62,66,69),t,5.4,44)
for x,p,d in((.3,74,.55),(.85,76,.25),(1.1,78,.8),(1.9,81,.9),(2.8,83,.3),(3.1,81,.3),(3.4,78,.5),(3.9,76,.35),(4.25,74,1.2)): n('solo',PAN,p,t+x,d,84);n('solo',FLU,p,t+x,d,46)
for i,p in enumerate((62,69,74,78,81,86)): n('solo',HRP,p,t+.1+i*.09,2,52)
t=A('roar')
for i in range(26): n('perc',TIM,38,t+i*.08,.2,12+i*1.6)
hit(t+2.55,127);hit(t+3.05,112);hit(t+3.4,116)
t=A('push');ost(t,A('lapse'),b,38,96,4);drums(t,A('lapse',-.3),b,112,1)
for k in range(15):                        # low brass walk
    r=(38,38,39,38,41,41,39,38,43,43,41,39,38,36,38)[k];ch('brass',TBN,(r,r+7),t+k*4*b,1.6*b,100);n('low',CB,r-12,t+k*4*b,3.6*b,96)
    if k%2: ch('brass',BRS,(r+12,r+19),t+(k*4+2.5)*b,.8*b,98)
theme('brass',HRN,t+4*b,b*1.33,112);theme('str',STR,t+16*b,b*1.33,104,oct=1);theme('brass',HRN,t+16*b,b*1.33,108);theme('brass',HRN,t+32*b,b*1.33,112,tr=3);theme('str',STR,t+32*b,b*1.33,108,tr=3,oct=1);theme('brass',HRN,t+46*b,b,116);theme('str',STR,t+46*b,b,112,oct=1)
for k,c in enumerate(((50,57,62,65),(50,57,63,65),(53,57,60,65),(50,55,58,62),(51,55,58,63),(53,58,62,65),(50,57,62,69))): ch('choir',CHA,c,t+(4+k*8)*b,7.6*b,96+k*3)
for k in('clash','arm','rain'): hit(A(k),122)
hit(A('clash',2.6),116);hit(A('arm',4.3),122);hit(A('rain',3.7),116)
t=A('lapse');[hit(t+x,118-0*i) for i,x in enumerate((.15,1.1,2.05,2.95,3.9))];sw('str',TRM,(50,57,62,69,74),t,5.2,30,110,10);sw('choir',CHA,(50,57,62,65),t,5.2,30,112,10);sw('low',CB,(26,38),t,5.2,50,100)
t=A('feet2');hit(t+.05,124);hit(t+1.4,127)
t=A('ksA');ch('str',SLO,(50,57,62,66),t+.2,4.6,34);ch('choir',CHO,(62,66,69),t+.4,4.4,34)
for x,p,d in((.1,81,.5),(.6,78,.7),(3.9,76,.35),(4.25,78,.9)): n('solo',PAN,p,t+x,d,58)
t=A('ksB');ch('str',TRM,(50,57,63),t,5.2,30);n('low',CB,26,t,5.2,54);n('perc',TAI,36,t,2,60);n('perc',TAI,36,t+2.0,2,64)
# ---- I the secret
t=A('luna')
for x,p in((.05,50),(.25,57),(.45,62),(2.6,50),(2.8,57),(3.0,63),(5.2,50),(5.4,57),(5.6,62),(6.9,69)): n('solo',SIT,p,t+x,2,52)
ch('str',SLO,(50,57,62),t,7.8,34);n('low',CB,26,t,7.8,44);sw('str',TRM,(69,70),t+6,1.9,14,70)
t=A('down')
for k in range(24): p=74-k;n('str',TRM,p,t+k*.22,.5,74);n('low',CEL,p-24,t+k*.22,.5,70)
sw('choir',CHA,(38,45,46),t,5.4,40,96,8);n('low',TUB,26,t+4.9,2,84);n('perc',TAI,36,t+4.9,3,110);n('bell',BEL,38,t+4.95,6,80)
t=A('upp');hit(t+.35,112)
sc=(38,40,41,43,45,46,48,50,52,53,55,57,58,60,62,64,65,67,69,70,72,74,76,77,79,81)
for k,p in enumerate(sc): n('str',STR,p,t+.5+k*.215,.45,62+k*2);n('str',STR,p+12,t+.5+k*.215,.45,52+k*2);n('ost',HRP,p+12,t+.5+k*.215,.6,50+k*2)
sw('choir',CHA,(50,57,62,69),t+1,5.2,40,122,10);sw('brass',HRN,(50,57,62),t+1.6,4.4,40,116,8);drums(t+.6,t+5.6,.43,96,1);hit(t+6.1,120);ch('choir',CHO,(74,78,81),t+6.15,1.9,70);n('bell',BEL,74,t+6.15,5,70)
# ---- J move against move
b=.375;t=A('creat');ost(t,A('freeze'),b,38,88);drums(t,A('freeze',-.1),b,104,1);hit(t+1.5,118);hit(A('sparrow',2.0),118);hit(A('roost',1.15),122);hit(A('roost',2.65),112)
theme('brass',HRN,A('sparrow',.2),b,108);theme('str',STR,A('sparrow',.2),b,102,oct=1);theme('brass',HRN,A('roost',1.2),b,112);theme('str',STR,A('roost',1.2),b,106,oct=1)
for k,x in enumerate((A('sparrow'),A('sparrow',3),A('roost'),A('roost',3))): ch('choir',CHA,((50,57,62,65),(53,58,62,65),(51,55,58,63),(50,57,62,69))[k],x,2.8,98)
t=A('eye');ch('choir',CHO,(62,69,74),t+1.6,4.6,46);sw('choir',CHA,(74,78,81),t+2.4,3.8,16,74);ch('str',SLO,(50,57,62,66),t+2.6,3.8,40);n('bell',BEL,74,t+2.8,6,56);n('low',CB,26,t+2.6,3.8,60)
t=A('recog');ch('str',SLO,(47,54,59,62),t,3.3,38);ch('str',SLO,(43,50,55,59),t+3.3,3.4,40)
for x,p,d in((.2,66,.9),(1.1,64,.5),(4.9,62,.5),(5.4,66,1.1)): n('solo',CEL,p,t+x,d,56)
# ---- K the boon
t=A('surr');ch('choir',CHO,(45,52,57,61),t,4.7,46);ch('str',SLO,(45,52,57,64),t,4.7,40);n('low',CB,33,t,4.7,46);n('perc',TAI,36,t+3.6,3,66)
t=A('bless');ch('str',SLO,(50,57,62,66),t,3,46);ch('str',SLO,(47,54,59,62),t+3,3,50);ch('str',SLO,(43,50,55,59),t+6,1.6,56);ch('str',SLO,(45,52,57,61),t+7.6,1.7,64);n('low',CB,26,t,3,44);n('low',CB,35,t+3,3,46);n('low',CB,31,t+6,1.6,50);n('low',CB,33,t+7.6,1.7,54)
for x,p,d in((.1,78,.9),(5.4,81,.5)): n('solo',PAN,p,t+x,d,48)
sw('choir',CHA,(57,61,64,69),t+7.4,1.9,20,84)
t=A('bells');b=.44
for i,(x,p) in enumerate(((.02,50),(.02,62),(.9,57),(1.5,66),(2.75,50),(2.75,62),(2.75,69),(3.1,57),(3.6,74),(4.2,62),(4.7,69),(5.3,50),(5.3,66),(5.9,74),(6.4,62))): n('bell',BEL,p,t+x,5,112 if i<2 or 4<=i<7 else 92)
ch('str',SLO,(50,57,62,66),t,2.4,62);hit(t+2.75,120);ch('choir',CHA,(50,57,62,66,69,74),t+2.75,2.4,120);ch('brass',HRN,(50,57,62,66),t+2.75,2.4,104);ch('str',STR,(62,66,69,74,78),t+2.75,2.4,100);ch('choir',CHA,(55,59,62,67,71),t+5.05,2.3,112);ch('brass',HRN,(43,50,55,59),t+5.05,2.3,98);ch('str',STR,(62,67,71,74,79),t+5.05,2.3,96);themeD('brass',BRS,t+2.8,b,84)
n('low',CB,26,t,2.4,64);n('low',CB,26,t+2.75,2.4,96);n('low',CB,31,t+5.05,2.3,92)
# ---- L today
t=A('farmer');ch('str',SLO,(50,57,62,66),t,3,52);ch('str',SLO,(47,54,59,62),t+3,3.1,52);n('low',CB,38,t,3,46);n('low',CB,35,t+3,3,46)
for x,p,d in((.8,78,.7),(5.4,81,.6)): n('solo',PAN,p,t+x,d,54)
t=A('host2');ch('str',SLO,(43,50,55,59),t,4.2,36);ch('str',SLO,(45,52,57,61),t+4.2,4.3,38);n('low',CB,31,t,4.2,38);n('low',CB,33,t+4.2,4.3,38)
for k,p in enumerate((62,66,69,74)*4): n('solo',HRP,p+(1 if k>7 and p==62 else 0),t+.2+k*.5,1.6,32)
t=A('end');themeD('brass',HRN,t,.4,88);themeD('str',STR,t,.4,92,1);ch('choir',CHA,(50,57,62,66),t,3.1,96);hit(t,116);ch('str',SLO,(50,57,62,66,74),t+3.1,2.8,84);ch('choir',CHA,(50,57,62,66,74),t+3.1,2.7,88);n('bell',BEL,50,t,6,104);n('bell',BEL,62,t+3.2,4,92);hit(t+3.2,108);n('low',CB,26,t+3.1,2.8,84)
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
