from core import *;import time
O=[]
for n,a,b in(('p_shank',(.5,.55,.95,-.1,0,0),(.5,.45,.62,.12,.02,.25)),('badri_0',(.5,.5,.95,-.12,0,0),(.5,.42,.7,.12,0,.2)),('p_golden',(.5,.3,.8,-.1,0,0),(.5,.62,.6,.1,0,.2))):
    t=time.time();p=Pho(n);t1=time.time();O+=[gam(p.at(*a)),gam(p.at(*b))];print(n,t1-t,time.time()-t1)
cv2.imwrite('tp.jpg',np.vstack([np.hstack(O[i:i+2]) for i in range(0,6,2)])[::2,::2,::-1])
