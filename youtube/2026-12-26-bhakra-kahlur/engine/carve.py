"""valley below today's lake surface is not in satellite height data: shape it from the distance to the shore (estimate, labelled in the film)"""
import json,numpy as np,cv2
g=json.load(open("geo/bil.json"));h=np.fromfile("geo/bil_h.f32",np.float32).reshape(g["hh"],g["hw"]);px=g["wm"]/g["hw"]
m=((h>476)&(h<486)).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((5,5)))
n,l,s,_=cv2.connectedComponentsWithStats(m);k=1+s[1:,4].argmax();L=(l==k).astype(np.uint8);L=cv2.morphologyEx(L,cv2.MORPH_CLOSE,np.ones((5,5)))
d=cv2.distanceTransform(L,cv2.DIST_L2,5)*px;x=np.where(L)[1]
lon=np.linspace(0,1,g["hw"])[None,:]              # 0 west (dam) .. 1 east (upstream)
dep=np.clip(np.interp(lon,[.08,.68,1],[125,25,4]),0,None)
c=h-dep*(1-np.exp(-d/170));c=np.where(L>0,cv2.GaussianBlur(c,(0,0),1.6),h).astype(np.float32);c.tofile("geo/old_h.f32")
g2=dict(g);json.dump(g2,open("geo/old.json","w"))
t=np.fromfile("geo/bil_t.bgr",np.uint8).reshape(g["th"],g["tw"],3).copy();M=cv2.dilate(cv2.resize(L*255,(g["tw"],g["th"])),np.ones((9,9)));a=cv2.GaussianBlur(M,(0,0),4)[...,None]/255.
rng=np.random.default_rng(3);nz=cv2.resize(rng.normal(0,1,(g["th"]//24,g["tw"]//24)).astype(np.float32),(g["tw"],g["th"]),interpolation=cv2.INTER_CUBIC)[...,None]
fld=np.array([62,98,104],np.float32)+nz*np.array([9,13,11]);t=(t*(1-a)+np.clip(fld,20,170)*a).astype(np.uint8);t.tofile("geo/old_t.bgr");print("lake km2",L.sum()*px*px/1e6,c.min())
