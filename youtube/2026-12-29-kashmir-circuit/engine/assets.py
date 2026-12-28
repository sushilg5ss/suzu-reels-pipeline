import numpy as np,cv2,json
from scipy.ndimage import gaussian_filter
g=json.load(open("geo/val.json"));h=np.fromfile("geo/val_h.f32",np.float32).reshape(g["hh"],g["hw"])
a=cv2.resize(gaussian_filter(h[500:1700,150:2280],7),(3840,2164),interpolation=cv2.INTER_CUBIC)[:2160]
gy,gx=np.gradient(a);sl=np.hypot(gx,gy)+1e-3;L=np.zeros_like(a)
for st,w,k in((200,1.5,.55),(1000,2.4,1.0)):
    d=np.abs((a/st+.5)%1-.5)*st/sl;L=np.maximum(L,np.clip(w-d,0,1)*k)
L[sl<.05]=0;L=cv2.resize(L.astype(np.float32),(1920,1080),interpolation=cv2.INTER_AREA)
y,x=np.mgrid[0:1080,0:1920].astype(np.float32);v=np.clip(1-((x-960)/1500)**2-((y-520)/900)**2,0,1)
B=np.array([44,24,7.])+(np.array([92,58,20.])-np.array([44,24,7.]))*v[...,None]+L[...,None]*np.array([92,70,34.])*.5+np.random.default_rng(1).normal(0,1.2,(1080,1920,1))
cv2.imwrite("hf/assets/img/bg.jpg",np.clip(B,0,255).astype(np.uint8),[1,93])
t=np.fromfile("geo/val_t.bgr",np.uint8).reshape(g["th"],g["tw"],3);t=cv2.resize(t,(1560,1547),interpolation=cv2.INTER_AREA).astype(np.float32)
hs=cv2.resize(h,(1560,1547),interpolation=cv2.INTER_AREA);gy,gx=np.gradient(hs);s=np.clip(1+(-gx*.75-gy*.75)/80,.35,1.9)[...,None]
m=t*1.5*s;m=m*1.15-m.mean(2,keepdims=True)*.15;sn=np.clip((hs-3700)/500,0,1)[...,None]*.75;m=m*(1-sn)+np.array([250,240,232.])*np.clip(s,.6,1.05)*sn
cv2.imwrite("hf/assets/img/region.jpg",np.clip(m,0,255).astype(np.uint8),[1,92])
P=json.load(open("photos.json"));import glob
for k,f in P.items():
    p=glob.glob(f"ep/img/{f}.*")+glob.glob(f"ep/com/{f}.jpg")
    if not p:print("MISSING",k,f);continue
    i=cv2.imread(p[0]);r=1500/max(i.shape[:2]);cv2.imwrite(f"hf/assets/img/{k}.jpg",cv2.resize(i,None,fx=min(1,r),fy=min(1,r),interpolation=cv2.INTER_AREA),[1,90])
