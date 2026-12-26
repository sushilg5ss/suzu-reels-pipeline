import cv2,numpy as np
W,H=1080,1920;rng=np.random.default_rng(4)
def cover(im,w,h,fx=.5,fy=.5,z=1.0):
    s=max(w/im.shape[1],h/im.shape[0])*z;q=cv2.resize(im,None,fx=s,fy=s,interpolation=cv2.INTER_LANCZOS4);x=int((q.shape[1]-w)*fx);y=int((q.shape[0]-h)*fy);return q[y:y+h,x:x+w]
def paste(bg,p,x,y):
    h,w=p.shape[:2];X0,Y0=max(0,x),max(0,y);X1,Y1=min(W,x+w),min(H,y+h);q=p[Y0-y:Y1-y,X0-x:X1-x];a=q[...,3:]/255.;bg[Y0:Y1,X0:X1]=bg[Y0:Y1,X0:X1]*(1-a)+q[...,:3]*a
dam=cv2.imread("ep/img/b-gs-g-7.jpg");town=cv2.imread("th/town.jpg");tem=cv2.imread("th/temple.png",-1);yl=830;x=np.arange(W);wl=yl+9*np.sin(x/95.)+6*np.sin(x/41.+1)+3*np.sin(x/17.)
A=np.zeros((H,W,3),np.float32);A[:900]=cover(dam[60:900,180:1190],W,900,.5,.5);A=np.clip((A-118)*1.18+112,0,255)
U=np.zeros((H,W,3),np.float32);U[yl-60:]=cover(town[330:],W,H-yl+60,.42,.6,1.0);l=U.mean(2,keepdims=True);U=(U*.45+l*.55)*np.array([1.05,.92,.42])+np.array([64,40,2]);U*=1.12-.45*np.clip((np.arange(H)-yl)/(H-yl),0,1)[:,None,None]
t=cv2.resize(tem,None,fx=1.18,fy=1.18,interpolation=cv2.INTER_CUBIC);tx,ty=(W-t.shape[1])//2,330;B=U.copy();paste(A,t,tx,ty);q=t.astype(np.float32);l=q[...,:3].mean(2,keepdims=True);q[...,:3]=(q[...,:3]*.5+l*.5)*np.array([1.15,1.02,.5])+np.array([46,30,0]);paste(B,q,tx,ty)
S=np.zeros((H,W),np.float32)
for i in range(7): x0=rng.uniform(0,W);w=rng.uniform(30,90);cv2.fillPoly(S,[np.array([[x0,yl],[x0+w,yl],[x0+w*2.6-260,H],[x0-260,H]],int)],float(rng.uniform(10,26)))
B+=cv2.GaussianBlur(S,(0,0),16)[...,None]*np.array([1,.95,.6]);m=cv2.GaussianBlur((np.arange(H)[:,None]>wl[None]).astype(np.float32),(0,0),1.2)[...,None];O=A*(1-m)+B*m;ln=np.exp(-((np.arange(H)[:,None]-wl[None])/6.)**2)[...,None];O=O*(1-ln*.85)+np.array([255,252,240])*ln*.85
cv2.imwrite("reels/artv/cov1.jpg",np.clip(O,0,255).astype(np.uint8),[1,94])
