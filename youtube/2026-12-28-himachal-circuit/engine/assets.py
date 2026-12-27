"""backgrounds and photos for the animated scenes"""
import numpy as np,cv2,json,math
from scipy.ndimage import gaussian_filter
G="geo";g=json.load(open(f"{G}/hc.json"));h=np.fromfile(f"{G}/hc_h.f32",np.float32).reshape(g["hh"],g["hw"])
# contour paper: real contour lines of Himachal, light on deodar green
a=cv2.resize(gaussian_filter(h[200:1550,300:2200],7),(1920*2,1364*2),interpolation=cv2.INTER_CUBIC)[300:2460]
gy,gx=np.gradient(a);sl=np.hypot(gx,gy)+1e-3;L=np.zeros_like(a)
for st,w,k in((220,1.5,.55),(1100,2.4,1.0)):
    d=np.abs((a/st+.5)%1-.5)*st/sl;L=np.maximum(L,np.clip(w-d,0,1)*k)
L[sl<.05]=0;L=cv2.resize(L.astype(np.float32),(1920,1080),interpolation=cv2.INTER_AREA)
y,x=np.mgrid[0:1080,0:1920].astype(np.float32);v=np.clip(1-((x-960)/1500)**2-((y-520)/900)**2,0,1)
B=np.zeros((1080,1920,3),np.float32);c0=np.array([26,33,7],float);c1=np.array([66,82,20],float)
B=c0+(c1-c0)*v[...,None]+L[...,None]*np.array([70,86,34])*.55;B+=np.random.default_rng(1).normal(0,1.2,(1080,1920,1))
cv2.imwrite("hf/assets/img/bg.jpg",np.clip(B,0,255).astype(np.uint8),[1,93])
# top view of the region with hill shading
t=np.fromfile(f"{G}/hc_t.bgr",np.uint8).reshape(g["th"],g["tw"],3);t=cv2.resize(t,(1560,1268),interpolation=cv2.INTER_AREA).astype(np.float32)
hs=cv2.resize(h,(1560,1268),interpolation=cv2.INTER_AREA);gy,gx=np.gradient(hs);s=np.clip(1+(-gx*.75-gy*.75)/110,.35,1.9)[...,None]
m=t*1.55*s;gr=m.mean(2,keepdims=True);m=(m*1.2-gr*.2);cv2.imwrite("hf/assets/img/region.jpg",np.clip(m,0,255).astype(np.uint8),[1,92])
# India from satellite
q=json.load(open("/home/claude/sati/geo/map.json"));T=np.memmap("/home/claude/sati/geo/map_t.bgr",np.uint8,"r",shape=(q["th"],q["tw"],3));mm=lambda p:math.asinh(math.tan(math.radians(p)))
b=q["b"];X=lambda o:(o-b[0])/(b[2]-b[0])*q["tw"];Y=lambda p:(mm(b[3])-mm(p))/(mm(b[3])-mm(b[1]))*q["th"]
lo,hi,la,lb=60.0,96.0,36.0,6.0;im=np.array(T[int(Y(la)):int(Y(lb)),int(X(lo)):int(X(hi))]);print(im.shape);H=json.load(open("/home/claude/sati/geo/map.json"))
im=cv2.resize(im,(3000,int(3000*im.shape[0]/im.shape[1])),interpolation=cv2.INTER_AREA).astype(np.float32)*1.25;gr=im.mean(2,keepdims=True);im=im*1.15-gr*.15
cv2.imwrite("hf/assets/img/india.jpg",np.clip(im,0,255).astype(np.uint8),[1,90]);json.dump({"w":3000,"h":im.shape[0],"lo":lo,"hi":hi,"la":la,"lb":lb},open("hf/india.json","w"));print(im.shape)
import sys
P=json.load(open("photos.json"));import glob
for k,f in P.items():
    p=[z for e in("",) for z in glob.glob(f"ep/img/{f}.*")+glob.glob(f"ep/com/{f}.jpg")]
    if not p: print("MISSING",k,f);continue
    i=cv2.imread(p[0]);r=1500/max(i.shape[:2]);i=cv2.resize(i,None,fx=min(1,r),fy=min(1,r),interpolation=cv2.INTER_AREA);cv2.imwrite(f"hf/assets/img/{k}.jpg",i,[1,90])
