"""Original score for "6 Ashadh": nine-note hill tune on bansuri, drones, anklets, dhol. Written here; GM parts played with FluidR3 (MIT)."""
import mido,subprocess,numpy as np,random
from tl import AT,DUR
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

NINE=(69,71,74,71,69,67,64,67,62)          # the tune that must not be played on the peak
def tune(t,b=.62,v=.5,o=1,upto=9,last=2.6,to=BAN):
    d=(1.4,.7,1.5,.7,.7,1.4,1,1,last);x=0;q=[]
    for p,k in list(zip(NINE,d))[:upto]:q.append((p,x,k));x+=k
    ban(t,b,v,q,o,99,to);return t+x*b
def note(i,t,d=2.2,v=.6,o=1):ban(t,1,v,((NINE[i-1],0,d),),o)
def cold(t,d,v=22,ps=(62,63,69)):sw('str',TRM,ps,t,d,v*.4,v,4)
def low(t,d,v=48,p=26):n('low',CB,p,t,d,v)
def sting(t,v=112):hit(t,v,26);ch('str',TRM,(74,75,80,81),t,1.5,v*.62);ch('brass',TBN,(38,44,50),t,1.3,v*.6)
def ank(t,g=.55):GHU.append((t,g));GHU.append((t+.07,g*.6))
a=AT
# hook
t=0;dr(0,.0);dr(1,.35);low(.2,10,46);note(1,.35,3.0,.55);cold(1.5,4,16);t=a['ridge'];tune(t+.15,.40,.40,1,7);low(t,4.6,50);cold(t+1.5,3.0,24,(62,63))
t=a['eyes0'];dr(t,.3);dr(t+1.8,.02);sw('str',TRM,(74,75),t+.6,1.35,14,74,6);sting(t+1.95,120);low(t+2,2.4,60)
t=a['oxen0'];dr(t,.5);pad(('Gm','D'),t,1.45,30);n('perc',TAI,38,t,2,70);n('perc',TAI,38,t+1.45,2,60);t=a['play0'];n('perc',TAI,38,t,2,74);n('perc',TAI,38,t+1.35,2,80);cold(t,2.7,34,(62,69,70));t=a['run0'];hit(t,96);ost(t,t+2.7,.17,66,(38,39));sw('str',TRM,(62,63,69),t,2.7,26,86,6)
t=a['turn'];dr(t,.4);hit(t+.02,70);low(t,6.3,54);ch('str',TRM,(50,57),t+.4,5.6,20);ch('choir',CHO,(62,63),t+2.4,3.6,30);note(9,t+5.1,1.0,.25)
t=a['title'];lift(t-1.2,1.85,70);hit(t+.62,127);ch('choir',CHA,(50,57,62,69),t+.62,4.2,92);ch('brass',HRN,(38,50,57),t+.62,2.6,86);ch('str',STR,(50,57,62,65),t+.62,4.4,70);dr(t,.9);gb(t+.62,38,104,8);tune(t+1.7,.46,.58,1,9,2);n('perc',TAI,36,t+2.7,3,92);n('perc',TAI,36,t+4.6,3,70)
# village
t=a['land'];dr(t,.8);pad(('D','G','C','D'),t+.3,2.6,32);ban(t+.4,.58,.40,((69,0,1.5),(71,1.5,.5),(74,2,2),(71,4,1),(69,5,1),(67,6,2),(69,8,3)),1);drum(t+5,t+16.6,.62,34,'slow',.3)
t=a['ma'];ban(t,.55,.30,((67,0,1),(69,1,1),(71,2,2),(69,4,2)),1,to=SAR) if 0 else None;t=a['king1'];pad(('Gm','D'),t,1.95,32);n('perc',TAI,38,t,2,66)
t=a['lip1'];dr(t,.6);tune(t+.2,.56,.50,1,9,1.6);t=a['rain'];low(t,3.2,48);cold(t,3.1,18,(57,62));t=a['patra'];dr(t,.6);pad(('Gm','D','Gm'),t,2.1,28);n('perc',TAI,36,t+3.7,3,88);gb(t+3.75,50,80);ch('choir',CHO,(50,57,62),t+3.75,2.6,46)
t=a['sob1'];pad(('G','D'),t,2.35,36);ban(t+.3,.45,.38,((71,0,1),(74,1,2),(71,3,1),(69,4,1),(67,5,1),(69,6,2.5)),1)
t=a['way'];dr(t,.4);low(t,11.2,52);cold(t+2.9,4.6,30,(62,63));ch('choir',CHO,(62,63),t+4.6,3,30);t=a['khait'];hit(t+.42,104);gb(t+.45,38,92,7);ch('choir',CHA,(50,56,62),t+.45,2.8,66)
# omen
t=a['thr'];dr(t,.5);pz(t,t+2.4,.33,38);t=a['goat1'];n('perc',TAI,45,t+.05,1,60);dr(t,.0);low(t+1.2,5,50);cold(t+2.2,3.3,34);t=a['mdial'];dr(t,.25);ch('str',SLO,(50,57,62),t+.1,3.4,24);ch('str',SLO,(50,55,58),t+3.6,3.6,26);sar(t+.4,.6,.22,((62,0,3),(65,3,2),(64,5,1),(62,6,4)),0)
t=a['leave'];dr(t,.6);ban(t+.2,.40,.44,((74,0,1),(76,1,1),(79,2,1.5),(76,3.5,.5),(74,4,1),(71,5,1),(69,6,1),(71,7,3)),1);pz(t+.1,t+5.0,.31,46,(50,50,55,52));drum(t+.1,t+5,.62,40,'slow',.35)
# nine notes
t=a['for'];dr(t,.4);low(t,5.2,44);pad(('Gm','D'),t+.3,2.4,24);t=a['mead'];dr(t,.3);cold(t+3,6,16,(69,74));low(t+2,7.2,36);t=a['mead2'];dr(t,.0);cold(t+2.2,3.3,24,(74,75));low(t+2.4,3.2,40)
t=a['play1'];note(1,t+.35,2.6,.66);low(t+2.9,3,34);t=a['fall'];note(5,t+.15,2.2,.66);low(t+2.6,3.4,40);cold(t+3,3,24);t=a['lip2'];[note(k,t+x,1.0,.62+.05*i) for i,(k,x) in enumerate(((6,.35),(7,1.45),(8,2.55)))];sw('str',TRM,(62,63,69),t,4.4,10,54,8);sw('perc',TIM,(38,),t+1,3.4,10,60,12)
t=a['nine1'];note(9,t+1.95,2.2,.75);n('perc',TAI,36,t+1.95,3,100);low(t,4,54);cold(t+.2,3.6,40,(62,63,68));t=a['eyes1'];sw('str',TRM,(74,75,81),t-.4,1.95,10,70,6);sting(t+1.55,124);low(t+1.6,4,60);ch('choir',CHO,(62,63,69),t+2.2,3.2,42)
# aachari
t=a['sis'];dr(t,.6);om(t+.2,6.8,.34,(38,45));ch('choir',CHO,(62,65,69),t+.3,3.6,40);ch('choir',CHO,(62,63,69),t+3.8,3.6,44);n('perc',TAI,36,t,3,80);n('perc',TAI,36,t+3.7,3,70);tune(t+.6,.8,.22,2,6);t=a['circ'];low(t,3.7,56);ch('str',TRM,(50,51,57),t,3.6,36);t=a['name'];hit(t+1.7,112);gb(t+1.72,38,96,7);ch('choir',CHA,(50,51,57,62),t+1.72,2.3,72)
t=a['talk'];dr(t,.12);low(t,6.9,34);cold(t+4,2.8,18);t=a['hand1'];sting(t+.02,96);ost(t+.3,t+8.0,.24,44,(38,39));cold(t+.3,7.6,44,(62,63,69));t=a['bre'];dr(t,.0);low(t,5.9,58);sw('str',TRM,(74,75,80),t,5.8,8,58,8);t=a['call'];sw('perc',TIM,(38,),t,3,20,112,20);sw('str',TRM,(50,57,62,69),t,3,30,112,8);sw('choir',CHA,(50,57,62),t+.6,2.4,30,108,6)
t=a['bell'];hit(t+.02,127);gb(t+.3,62,120,8);ch('brass',HRN,(50,57,62),t,2.6,104);ch('choir',CHA,(50,57,62,69),t,3.6,104);ch('str',STR,(50,57,62,69),t,3.6,92);dr(t,1.);conch(t+.9,2.8,.6,62);damru(t+.3,1.6,.45);drum(t,t+4.6,.42,96,'war');t=a['back'];hit(t,84);low(t,2.9,50);dr(t+1,.3)
# promise
t=a['p1'];dr(t,.14);low(t,12,36);cold(t+3.4,2.0,16);cold(t+8.6,3.2,26,(62,63));t=a['run'];hit(t,96);ost(t,t+3.7,.18,62,(38,39,38,41));drum(t,t+3.7,.40,76,'war');dr(t+3.6,.2);low(t+3.7,3,56);n('perc',TAI,36,t+3.95,3,96);cold(t+3.8,2.8,34);note(9,t+5.6,1.1,.3)
# countdown
t=a['hea'];dr(t,.5);pad(('G','D','Gm','D','Gm'),t,2.1,26);sar(t+2.6,.7,.26,((67,0,2),(65,2,1),(62,3,3),(60,6,1),(62,7,4)),0)
for k,v,p in(('n5',98,38),('n3',106,39),('n1',116,40)):t=a[k];hit(t+.08,v);gb(t+.08,p,98,6);low(t,2.7,60);dr(t,.0);cold(t+.3,2.4,30,(p+24,p+25))
t=a['pri'];low(t,10,40);cold(t,3.1,14,(74,75));t=a['door'];cold(t+1.4,2.9,32,(62,63,69));n('perc',TAI,36,t+1.7,3,88);t=a['pri2'];note(9,t+1.6,1.3,.28);cold(t,2.8,18)
t=a['thw'];pad(('Gm',),t,3.3,34);n('perc',TAI,38,t+1.55,2,84);t=a['brn'];tune(t+.1,.26,.26,1,8);sw('str',TRM,(62,63),t,2.4,16,54,5);t=a['pil'];low(t,6.3,42);dr(t,.1);note(1,t+2.3,1.5,.35);t=a['pil2'];sting(t+.1,102)
t=a['sha'];low(t,7,52);sw('str',TRM,(62,63),t+1,6,8,48,8);ch('choir',CHO,(62,63),t+3.6,3.4,34);t=a['fee'];low(t,7.2,44)
for i in range(9):ank(t+(.55,1.0,1.45,1.9,2.35,2.8,3.25,3.7,4.15)[i],.95+.12*i)
sw('str',TRM,(74,75),t+1.4,3.6,8,66,7);hit(t+4.62,108);cold(t+5,2.1,40)
# the day
t=a['pla'];dr(t,.8);t1=a['dru']+.62;b=.50;drum(t,t1,b,92,'war',.55);k=0
for i in range(int((t1-t)/(b*2))):
    x=t+i*b*2
    for d_,v in((0,1),(.75,.6),(1,.85),(1.5,.7)):n('perc',117,45 if d_ else 38,x+d_*b,.5,96*v)
FT=((69,0,1),(71,1,1),(74,2,1),(76,3,.5),(74,3.5,.5),(71,4,1),(74,5,1),(71,6,.5),(69,6.5,.5),(67,7,1),(69,8,3))
ban(t+.3,b*.9,.46,FT,1);ban(t+7.0,b*.9,.46,FT,1);ban(t+13.0,b*.9,.42,FT,1,8);pad(('D','G','D','C','D'),t,2.7,36);pad(('G','D'),t+13.5,2.6,30);t=a['plo2'];cold(t+.8,2.0,20,(62,63));t=a['blk'];low(t,2.6,56);cold(t,3.2,40,(62,63,69));dr(t,.6)
t=a['dru'];dr(t+.6,.6);dr(t+.64,.0);low(t+1.6,3,30);t=a['ris'];low(t,6.4,56);sw('str',TRM,(62,63,68),t+.6,5.7,8,74,9);sw('choir',CHO,(62,63,68,69),t+1.6,4.7,14,72,7);sw('perc',TIM,(38,),t+3.2,3.1,8,70,16);n('perc',TAI,36,t+2.0,3,66)
t=a['tim'];dr(t,.0);low(t+.02,6,30);t=a['ank'];hit(t,92);low(t,5,60);cold(t,4.6,44,(50,51,57));sting(t+3.5,104);t=a['blk2'];drum(t,t+2.7,.9,80,'pulse');cold(t,2.7,46);t=a['whi'];sw('perc',TIM,(38,),t,1.2,40,118,10);hit(t+1.2,127);ch('choir',CHA,(50,51,57,62),t+1.2,3.9,104);ch('brass',TBN,(38,44,50),t+1.2,3.4,104);drum(t+1.2,t+5.2,.40,104,'war');sw('str',TRM,(62,63,68,74),t+1.2,4,60,108,8)
t=a['snk'];hit(t,96);om(t+.2,7.2,.5,(38,45));low(t,7.8,60);dr(t,.5);sar(t+.6,.72,.56,((74,0,2),(72,2,1),(69,3,2),(67,5,1),(65,6,1),(62,7,4)),0);ch('str',SLO,(50,53,57),t+.4,3.6,46);ch('str',SLO,(46,53,58),t+4.0,3.7,46);ch('choir',CHO,(62,65,69),t+3,4.6,46)
t=a['emp'];dr(t,.2);dr(t+2,.05);low(t+1.2,7,26);note(9,t+7.6,2.0,.30)
# the god
t=a['alo'];dr(t,.4);sar(t+.3,.78,.44,LAM,-1,11);pad(('Gm','D','Bb','D'),t+.2,2.4,26);n('perc',TAI,36,t+7.7,3,78);t=a['lmp'];low(t,4.7,40);cold(t+.4,2.2,20,(69,74));n('solo',HRP,74,t+2.2,3,46);n('solo',HRP,69,t+2.7,3,42);ch('choir',CHO,(62,69,74),t+2.2,2.6,48)
t=a['kng'];pad(('Bb','C'),t,2.3,38);n('perc',TAI,38,t,2,76);t=a['shr'];ch('choir',CHA,(50,57,62,66),t+.2,4,76);ch('str',STR,(50,57,62,66),t+.2,4,68);gb(t+.3,62,94,7);dr(t,1.);om(t+.2,4,.34);conch(t+.5,2.6,.34)
t=a['dan'];b=.42;drum(t,t+8.1,b,104,'war',.7);k=0
while k*b*2<7.8:
    for d_,v in((0,1),(.5,.5),(.75,.6),(1,.85),(1.5,.7),(1.75,.6)):n('perc',117,45 if d_ else 38,t+(k*2+d_)*b,.5,100*v)
    k+=1
ban(t+.2,b*.9,.5,FT,1);ban(t+4.2,b*.9,.5,FT,1,9);ch('choir',CHA,(50,57,62),t+4,4,54);hit(t,104)
t=a['q1'];dr(t,.1);low(t,12,46);cold(t,3,26,(62,63));t=a['q2'];cold(t,4.2,28,(57,58,62));n('perc',TAI,36,t+3.4,3,84);t=a['q3'];cold(t+.6,3,18);dr(t+4,.0)
# today
t=a['khn'];dr(t,.6);pad(('D','G','D','Gm'),t,2.6,28);ban(t+.4,.62,.34,((69,0,2),(71,2,1),(74,3,3),(71,6,1),(69,7,3)),1);t=a['now'];dr(t,.2);low(t,7.4,46);cold(t+3,4.3,34,(62,63));note(1,t+4.7,1.8,.26);t=a['end'];dr(t,.0);low(t,7.2,30);cold(t+.6,3.4,16);n('perc',TAI,36,t+4.3,3,60)
t=a['blk9'];note(9,t+.35,2.4,.60);t=a['card'];dr(t-.2,.0);dr(t+.6,.7);hit(t+.05,86);tune(t+.8,.62,.46,1,9,3);pad(('D','G','Gm','D'),t+.8,2.8,34);dr(DUR-1.5,.5);dr(DUR,0)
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
