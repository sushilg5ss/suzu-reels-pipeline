from core import *;import terra as TR,time
P={'badri':(79.4937,30.7447),'dwar':(68.9674,22.2376),'puri':(85.8179,19.8049),'rame':(79.3174,9.2881),'ked':(79.0669,30.7352),'gang':(78.9398,30.9947),'yam':(78.46,31.014)}
TR.LOOK['ind']=dict(sun=(300,30),sr=(1.0,1.15,1.35),am=(.42,.34,.27),fg=(.10,.055,.03),fd=1.2e-8,s0=(.05,.02,.008),s1=(.16,.08,.035),night=0)
TR.LOOK['indn']=dict(sun=(300,30),sr=(.42,.33,.24),am=(.13,.085,.055),fg=(.05,.025,.012),fd=1.2e-8,s0=(.02,.008,.0035),s1=(.06,.03,.014),night=0)
O=[]
for look,cam,geo,ex in(('ind',(79.5,20.5,2600e3,3300e3,0,48),'ind',14),('indn',(80,17,1500e3,1100e3,0,40),'ind',14),('gold',(79.4937,30.7447,9000,3800,330,45),'badri',1.25),('winter',(79.0669,30.7352,7500,3000,10,45),'ked',1.25),('gold',(79.0,30.94,16000,6500,75,45),'gang',1.25),('day',(79.317,9.288,9000,3600,40,45),'rame',1.25),('gold',(68.967,22.238,7000,2600,70,45),'dwar',1.25),('night',(79.2,30.8,60000,26000,20,45),'him',1.4)):
    s=TR.Scene(geo,look,ex=ex,det=0 if geo=='ind' else .55,pts=[P[k] for k in('badri','dwar','puri','rame')] if geo=='ind' else ());c=s.orbit(cam[0],cam[1],cam[2],cam[3],cam[4]);
    q=s.proc(W,H);t=time.time();f,p=TR.frame(q,(*c,cam[5],0,1,0,1,0),W,H,len(s.pts));t1=time.time();f,p=TR.frame(q,(*c,cam[5],0,1,0,1,0),W,H,len(s.pts));print(geo,look,round(t1-t,1),round(time.time()-t1,2));q.kill();O.append(cv2.resize(f,(960,540),interpolation=cv2.INTER_AREA))
cv2.imwrite('tm.jpg',np.vstack([np.hstack(O[i:i+2]) for i in range(0,8,2)]))
