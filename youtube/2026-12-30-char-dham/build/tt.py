from core import *;import time
b=Blen('lamps');P4=[(-1.05,0),(-.35,.03),(.35,-.02),(1.05,.02)];O=[]
for k,t,on in((.3,0,(1,1,1,1)),(1.3,2,(1,1,1,1)),(3.1,4,(1,0,0,0)),(1.0,4,(1,.6,.2,0))):
    a=time.time();r,z,T=b.at(k,{'amb':1,**{f'l{i}':on[i]*(1+.05*math.sin(t*11+i)) for i in range(4)}});c=time.time()
    for i,q in enumerate(P4):
        for j in range(5):
            w=(q[0]+.131*math.cos(2*math.pi*j/5),q[1]+.131*math.sin(2*math.pi*j/5),.545);v=proj(T,w);flame(r,v[0],v[1],v[3]*.075,t+j,i*5+j,on[i]);glow(r,v[0],v[1]-v[3]*.03,v[3]*.26,(1,.5,.18),.035*on[i])
    r=bloom(r,1.2,.4);o=finish(tone(r,1.6),7);Snow(260,3).draw(o,t,.8);O.append(o);print(c-a,time.time()-c)
cv2.imwrite('tt.jpg',np.vstack([np.hstack(O[:2]),np.hstack(O[2:])])[::2,::2,::-1])
cv2.imwrite('tt1.jpg',O[1][...,::-1])
