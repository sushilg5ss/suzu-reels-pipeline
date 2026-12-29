import json,numpy as np,cv2
g=json.load(open('geo/ind.json'));h=np.fromfile('geo/ind_h.f32',np.float32).reshape(g['hh'],g['hw'])
h2=cv2.resize(h,(g['hw']//2,g['hh']//2),interpolation=cv2.INTER_AREA);H,W=h2.shape;land=(h2>0.5).astype(np.uint8)
# keep tiny sea noise out
n,l,st,_=cv2.connectedComponentsWithStats(land,8);land=np.isin(l,[i for i in range(1,n) if st[i,4]>22]).astype(np.uint8);inv=1-land;n,l,st,_=cv2.connectedComponentsWithStats(inv,8);land[np.isin(l,[i for i in range(1,n) if st[i,4]<400])]=1
e=np.where(land>0,np.maximum(h2,1),0).astype(np.float32);e=cv2.GaussianBlur(e,(0,0),1.6);e=np.where(e>0,(e/8800)**.80*8800*.62,0).astype(np.float32);e.tofile('geo/ind2_h.f32')
X=np.linspace(0,1,W);Y=np.linspace(0,1,H);t=np.clip(h2/6000,0,1)
st_=[(0,(58,44,30)),(.03,(74,56,36)),(.08,(104,76,46)),(.16,(142,100,58)),(.30,(176,128,80)),(.50,(176,142,106)),(.75,(182,160,140)),(.90,(222,216,212)),(1,(250,250,252))]
c=np.stack([np.interp(t,[a for a,_ in st_],[b[k] for _,b in st_]) for k in range(3)],-1).astype(np.float32)
r=np.random.default_rng(1);nz=cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),2)*5+cv2.GaussianBlur(r.normal(0,1,(H,W)).astype(np.float32),(0,0),14)*40;c+=nz[...,None]*np.array([1,.8,.5])
lf=land.astype(np.float32);co=cv2.GaussianBlur(lf,(0,0),5);co2=cv2.GaussianBlur(lf,(0,0),26);dep=np.clip(1+cv2.GaussianBlur(np.minimum(h2,0),(0,0),3)/3800,0,1)
sea=np.array([5,17,36.])+np.array([5,20,34.])*dep[...,None]+np.array([26,84,104.])*(co**1.2)[...,None]*1.3+np.array([4,30,44.])*co2[...,None]
o=np.where(lf[...,None]>0,c,sea);edge=np.minimum(np.minimum(X[None],1-X[None]),np.minimum(Y[:,None],1-Y[:,None]));k=np.clip(edge/.09,0,1)[...,None];k=k*k*(3-2*k);bg=np.array([5,17,36.]);o=o*k+bg*(1-k)
o=np.clip(o,0,255).astype(np.uint8);o=cv2.resize(o,(W*2,H*2),interpolation=cv2.INTER_CUBIC);o[...,::-1].tofile('geo/ind2_t.bgr');json.dump(dict(b=g['b'],hw=W,hh=H,tw=W*2,th=H*2,wm=g['wm'],hm=g['wm']*H/W),open('geo/ind2.json','w'));cv2.imwrite('geo/ind2.jpg',cv2.resize(o[...,::-1],None,fx=.25,fy=.25))
