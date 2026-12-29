import os;os.environ['PREV']='1'
from film import *
O=[]
def a(n,f):
    try:u=f()
    except Exception as e:
        import traceback;traceback.print_exc();u=np.zeros((H,W,3),np.uint8)
    u=cv2.resize(u,(640,360),interpolation=cv2.INTER_AREA);cv2.putText(u,n,(8,350),0,.6,(255,255,0),1);O.append(u)
S={'doors':lambda:doors(2,1,1),'sign':lambda:sign(3,2,[('छोटा',.26,250,.9,.45,0),('चार धाम',.67,250,.9,0,0)]),'sign0':lambda:sign(1,2,[('अअअअ',.26,240,.75,0,20),('चार धाम',.67,250,.9,0,0)]),'under0':lambda:under(3,2,1),'under8':lambda:under(8,4,0),
'city0':lambda:city(1,2,-2.2,.9),'city1':lambda:city(2,5,3,1.6,(-30,14,20,.35,-.94)),'pool':lambda:pool(3,2,.38,1),'pool2':lambda:pool(3,2,-.35,0),'work':lambda:work(1,1,.7,1),'work2':lambda:work(15,1,1,.6),
'sanct':lambda:sanct(1,1,1,0),'sanct2':lambda:sanct(4,1,.3,1),'town':lambda:town(1,1,(1,)*5),'town2':lambda:town(3,1,(0,0,0,.3,1)),'beach':lambda:beach(2,1),'linga2':lambda:linga2(3,1),'corr':lambda:corr(4,1),'pots':lambda:pots(3,1),
'desk':lambda:desk(3,1,[('1917',.52,190,1)]),'kalash':lambda:kalash(3,1),'bull':lambda:bull(4,1,1),'ked':lambda:terr('t_ked',2,1,snow=.6),'badri':lambda:terr('t_badri',2,1),'gang':lambda:terr('t_gang',3.5,1),'him':lambda:him(2,3,0,names=.1,road=1,t0=1),'himn':lambda:him(3,3,1,road=.6)}
sel=sys.argv[1:] or S
for n in sel:a(n,S[n])
while len(O)%4:O.append(np.zeros_like(O[0]))
cv2.imwrite('ts.jpg',np.vstack([np.hstack(O[i:i+4]) for i in range(0,len(O),4)])[...,::-1])
