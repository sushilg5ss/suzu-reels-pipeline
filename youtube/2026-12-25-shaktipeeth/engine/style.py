"""night-gold relief texture for the whole subcontinent, no borders"""
import numpy as np,cv2,json
g=json.load(open("geo/sub.json"));h=np.fromfile("geo/sub_h.f32",np.float32).reshape(g["hh"],g["hw"]);t=np.fromfile("geo/sub_t.bgr",np.uint8).reshape(g["th"],g["tw"],3)
# land from picture+height: sea = dark blue tile or height<=0
hs=cv2.GaussianBlur(h,(0,0),1.0);land=(h>0.5).astype(np.uint8)
hsv=t.astype(np.int32);blue=((hsv[...,0]>hsv[...,2]+18)&(hsv[...,2]<60)).astype(np.uint8);sea=((h<=4)&(blue>0))|(h<=-3)
land=1-sea.astype(np.uint8);land=cv2.morphologyEx(land,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
n,lab,st,_=cv2.connectedComponentsWithStats(1-land);big=np.isin(lab,[i for i in range(1,n) if st[i,4]>4000]);land=(~big).astype(np.uint8)
n,lab,st,_=cv2.connectedComponentsWithStats(land);land=np.isin(lab,[i for i in range(1,n) if st[i,4]>14]).astype(np.uint8)
L=cv2.GaussianBlur(land.astype(np.float32),(0,0),.9)
stops=[(0,(46,38,24)),(150,(54,50,34)),(500,(52,62,58)),(1200,(50,76,98)),(2500,(66,96,132)),(4000,(104,118,140)),(5200,(150,152,158)),(6500,(226,222,216)),(8000,(250,246,240))]
x=np.array([s[0] for s in stops],np.float32);C=np.stack([np.interp(np.clip(h,0,8000),x,[s[1][k] for s in stops]) for k in range(3)],2)
sat=cv2.GaussianBlur(t,(0,0),1.2).astype(np.float32);lum=sat.mean(2,keepdims=True);det=np.clip(lum/ (cv2.GaussianBlur(lum,(0,0),40)[...,None]+8),.6,1.5);C=C*(.86+.14*det)
d=cv2.distanceTransform(land,cv2.DIST_L2,5);ds=cv2.distanceTransform(1-land,cv2.DIST_L2,5)
sea_=np.zeros_like(C);sea_[:]=(40,20,8);sea_+=np.array([48,30,8])*np.exp(-ds/26)[...,None]
rng=np.random.default_rng(3);nz=cv2.resize(rng.random((90,86)).astype(np.float32),(g["hw"],g["hh"]),interpolation=cv2.INTER_CUBIC)[...,None];sea_*=.93+.14*nz
O=C*L[...,None]+sea_*(1-L[...,None]);coast=np.exp(-((d-1.0)/1.5)**2)*land+np.exp(-(ds/1.6)**2)*(1-land);O+=np.array([60,150,215])*coast[...,None]*.42
O=np.clip(O,0,255).astype(np.uint8);O=cv2.resize(O,None,fx=2,fy=2,interpolation=cv2.INTER_CUBIC);
import math
b=g["b"];m=lambda q:math.asinh(math.tan(math.radians(q)));TW,TH=O.shape[1],O.shape[0];RV=np.zeros((TH,TW),np.uint8)
for f in json.load(open("geo/rivers.json"))["features"]:
    G=f["geometry"];r=f["properties"].get("scalerank",9)
    if not G: continue
    for ln in (G["coordinates"] if G["type"]=="MultiLineString" else [G["coordinates"]]):
        p=np.array([[(x-b[0])/(b[2]-b[0])*TW,(m(b[3])-m(min(80,max(-80,y))))/(m(b[3])-m(b[1]))*TH] for x,y,*_ in ln])
        if p[:,0].max()<0 or p[:,0].min()>TW or p[:,1].max()<0 or p[:,1].min()>TH: continue
        cv2.polylines(RV,[np.int32(p*8)],False,int(255-14*min(r,10)),4 if r<=3 else 3 if r<=6 else 2,cv2.LINE_AA,3)
lm=cv2.resize(land,(TW,TH),interpolation=cv2.INTER_NEAREST);RV=RV*lm
gl=cv2.GaussianBlur(RV,(0,0),6);O=cv2.add(O,cv2.merge([cv2.convertScaleAbs(gl,alpha=.55),cv2.convertScaleAbs(gl,alpha=.30),cv2.convertScaleAbs(gl,alpha=.05)]));a=cv2.merge([cv2.convertScaleAbs(RV,alpha=.75)]*3);O=cv2.add(cv2.multiply(O,255-a,scale=1/255),cv2.multiply(np.full_like(O,(196,140,60)),a,scale=1/255))
O.tofile("geo/map_t.bgr")
H=np.where(land>0,np.maximum(h,2),0);H=np.where(H>300,cv2.GaussianBlur(H.astype(np.float32),(0,0),1.7),cv2.GaussianBlur(H.astype(np.float32),(0,0),1.6)).astype(np.float32);H.tofile("geo/map_h.f32")
g.update(tw=O.shape[1],th=O.shape[0]);json.dump(g,open("geo/map.json","w"));cv2.imwrite("/tmp/map.jpg",cv2.resize(O,(1100,int(1100*O.shape[0]/O.shape[1])),interpolation=cv2.INTER_AREA));print(O.shape)
