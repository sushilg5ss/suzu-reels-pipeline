"""Score for the reel: same motif as the film, faster, cut to the reel's own edit."""
import sys
sr_=open('../build/score.py').read();exec(sr_[:sr_.index('# ---- A hook')])
R=sr_[sr_.index('TPS=960'):sr_.index("if __name__")]
B=.4
# hook
hit(.62,96);n('low',CB,26,0,8,72);sw('str',TRM,(50,57,58),.2,2.0,34,80);ost(A('feet',.6),A('kw'),B,38,62)
t=A('kw');hit(t,84,False)
for x,p,d in((.05,74,.5),(.55,78,.4),(.95,81,1.2)): n('solo',PAN,p,t+x,d,84);n('solo',FLU,p,t+x,d,50)
ch('str',SLO,(50,57,62,66),t,2.2,46)
t=A('army0');hit(t,122);ost(t,t+3.6,B,38,84);drums(t,t+3.5,B,92,0);sw('brass',HRN,(50,57,62),t+.2,3.4,56,108);ch('choir',CHA,(50,57,62,65),t,3.5,92)
t=A('gs');n('low',CB,26,t,2.5,60);n('solo',CEL,57,t+.05,1.1,78);n('solo',CEL,53,t+1.15,1.4,72);ch('str',TRM,(50,53),t,2.5,30)
t=A('palm');sw('str',TRM,(50,53,57,62),t,2.2,34,106,8);sw('choir',CHA,(50,57,62,65),t+.4,1.85,30,112)
for i in range(18): n('perc',TIM,38,t+.75+i*.085,.3,20+i*5)
t=A('title');hit(t,127);ch('choir',CHA,(50,57,62,65,69),t,1.95,120);theme('brass',HRN,t,.25,120);theme('str',STR,t,.25,108,oct=1);ch('brass',TBN,(38,45,50),t,1.9,112);n('bell',BEL,50,t,5,120);n('bell',BEL,62,t,5,90);drums(t+B,t+1.95,B,98,1)
# strength
t=A('swords');ost(t,t+3.7,B,38,82);drums(t,t+3.6,B,92,0);ch('str',STR,(50,57,62,66),t,1.8,66);ch('brass',HRN,(57,62,66),t+1.8,1.8,74);hit(t+.45,100,False)

for i in range(10): n('perc',TIM,38,A('throw')+i*.075,.2,20+i*9)
r=A('throw',.8);hit(r,127);themeD('str',STR,r+.05,.38,110,1);themeD('brass',HRN,r+.05,.38,104);ch('choir',CHA,(50,57,62,66,69),r,3.0,118);ch('brass',TBN,(38,45,50),r,2.8,106);drums(r+B,A('witness',-.05),B,96,2)
# injustice
t=A('witness');n('low',CB,26,t,3.7,66);ch('str',TRM,(50,53,56),t+.1,3.5,38)
for x,p,d in((.05,62,1.1),(1.2,61,.6),(1.85,65,1.0),(2.9,62,.8)): n('solo',CEL,p,t+x,d,80)
t=A('gopen');sw('str',TRM,(62,63),t,4.4,26,70,8)
for k in range(11): n('perc',PIZ,38,t+.05+k*.4,.2,60);n('perc',TAI,36,t+.05+k*.4,.6,34+k*3) if k%2==0 else None
hit(t+4.5,127)
t=A('storm');n('solo',SHK,62,t+.2,1.4,56);n('low',CB,26,t,1.7,34)
# Mahadev, the vow of stone
t=A('shiva');sw('choir',CHA,(38,45,50,57),t,3.2,50,112,8);hit(t+1.1,118);n('bell',BEL,38,t,6,104);sw('brass',HRN,(38,45,50),t+1.1,2.1,60,108)
t=A('trans');x=0;g=.32
while x<1.45: n('perc',TOM,60 if int(x*9)%2 else 55,t+x,.2,66+x*34);x+=g;g=max(.075,g*.84)
h=t+1.52;hit(h,127);ch('choir',CHA,(50,57,62,65,69),h,1.6,122);theme('brass',HRN,h,.27,116);theme('brass',TBN,h,.27,100,oct=-1);drums(h,A('down'),B,104,1)
t=A('down')
for k in range(17): p=74-k;n('str',TRM,p,t+k*.15,.4,80);n('low',CEL,p-24,t+k*.15,.4,78)
sw('choir',CHA,(38,45,46),t,2.6,50,100,6);n('low',TUB,26,t,2.4,80);hit(t,104)
t=A('upp');sc=(38,41,45,48,50,53,57,60,62,65,69,72,74,77,81)
for k,p in enumerate(sc): n('str',STR,p,t+k*.17,.4,66+k*3);n('str',STR,p+12,t+k*.17,.4,56+k*3);n('ost',HRP,p+12,t+k*.17,.6,60+k*3)
sw('choir',CHA,(50,57,62,69),t,2.6,50,122,8);sw('brass',HRN,(50,57,62),t,2.6,50,116,8);drums(t,t+2.6,B,96,1)
# Kansa
t=A('throne');hit(t,118);n('low',TUB,26,t,3.1,92);n('low',CB,26,t,3.2,90);ch('brass',TBN,(38,39),t,1.4,76);ch('brass',TBN,(38,44),t+1.45,1.7,84);ch('choir',CHA,(38,39,45),t,3.1,62);hit(t+1.45,104)
# the war: army to the fight
t=A('army');ost(t,A('roar'),B,38,98);drums(t,A('roar',-.05),B,108,1)
for x,c in((.0,(50,57)),(.8,(51,58)),(1.6,(53,60)),(2.4,(55,62))): ch('brass',HRN,c,t+x,.5,112);ch('brass',TBN,tuple(p-12 for p in c),t+x,.7,102)
for x in(0,1.6,2.85): hit(t+x,120)
t=A('roar')
for i in range(26): n('perc',TIM,38,t+i*.08,.2,16+i*3)
hit(t+2.15,127);ch('str',TRM,(50,51),t,2.4,40)
t=A('push');e=A('eye');bb=(e-t)/36;ost(t,e-.1,bb,38,100);drums(t,e-.15,bb,114,1)
for k in range(9):
    r=(38,41,39,38,43,41,46,45,45)[k];ch('brass',TBN,(r,r+7),t+k*4*bb,1.7*bb,104);n('low',CB,r-12,t+k*4*bb,3.6*bb,100);ch('brass',BRS,(r+12,r+19),t+(k*4+2.5)*bb,.8*bb,100)
theme('brass',HRN,t,bb*.72,114);theme('str',STR,t+12*bb,bb*1.05,108,oct=1);theme('brass',HRN,t+12*bb,bb*1.05,114);theme('brass',HRN,t+24*bb,bb*1.05,118,tr=3);theme('str',STR,t+24*bb,bb*1.05,112,tr=3,oct=1)
for k,c in enumerate(((50,57,62,65),(51,58,63,67),(53,58,62,65),(55,60,63,67),(57,61,64,69))): ch('choir',CHA,c,t+k*(e-t)/5,(e-t)/5,102+k*4)
for k in('push','clash','arm','rain','creat','sparrow'): hit(A(k),122)
hit(A('creat',.75),118);hit(A('roost',.2),127)
for i in range(14): n('perc',TIM,38,e-1.15+i*.08,.2,40+i*6)
# time stops
hit(e,110);n('bell',BEL,74,e+.02,6,80);ch('choir',CHO,(62,69,74),e+.5,2.8,50);sw('choir',CHA,(74,78,81),e+1.2,2.1,20,66);n('low',CB,26,e+.6,2.6,50)
t=A('recog');ch('str',SLO,(47,54,59,62),t,1.8,46);ch('str',SLO,(43,50,55,59),t+1.8,1.9,54);n('solo',CEL,66,t+.05,.9,60);n('solo',CEL,62,t+3.0,.7,58);sw('str',TRM,(57,61,64),t+2.6,1.2,20,96,6)
# call
t=A('end');hit(t,127);themeD('brass',HRN,t,.4,112);themeD('str',STR,t,.4,110,1);themeD('brass',TBN,t,.4,92,-1);ch('choir',CHA,(50,57,62,66,69),t,3.1,118);ch('choir',CHA,(55,59,62,67,71),t+3.2,1.6,106);ch('choir',CHA,(50,57,62,66,74),t+4.8,2.0,114)
drums(t+B,t+4.7,B,92,1);n('bell',BEL,50,t,6,116);n('bell',BEL,62,t+4.8,4,104);hit(t+4.8,118);n('low',CB,26,t,3.1,84);n('low',CB,31,t+3.2,1.5,80);n('low',CB,26,t+4.8,2,90)
exec(R)
import soundfile as sf
for st,ev in STEMS.items():
    render(st,ev);y,sr=sf.read(f'mu_{st}.wav',dtype='float32');print(st,len(ev),round(len(y)/sr,1),round(float(np.sqrt((y**2).mean())),3))
