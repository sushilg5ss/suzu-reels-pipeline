import cv2,numpy as np
ST={}
def nametag(f,key='',x1=.62,y0=.33,y1=.90):   # blank the unreadable letters on the black name plate; keeps the last shape through a missed frame
    H,W=f.shape[:2];q=f.astype(np.int16);m=(((q[...,2]-q[...,0])<17)&(q.max(2)<170)).astype(np.uint8)*255;m[:int(H*y0)]=0;m[int(H*y1):]=0;m[:,int(W*x1):]=0
    m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((9,13),np.uint8));m=cv2.morphologyEx(m,cv2.MORPH_OPEN,np.ones((9,13),np.uint8))
    n,l,s,c=cv2.connectedComponentsWithStats(m);best=None
    for i in range(1,n):
        x,y,w,h,a=s[i]
        if not(26<w<230 and 10<h<100): continue
        r=cv2.minAreaRect(np.argwhere(l==i)[:,::-1].astype(np.float32));A,B=max(r[1])+1,min(r[1])+1
        if not 1.2<A/B<6 or a/(A*B)<.62: continue
        if np.percentile(f[l==i].max(1),25)>75: continue
        if best is None or a>best[1]: best=(r,a)
    if best is None: return 0
    r=best[0];k=np.zeros((H,W),np.uint8);cv2.fillConvexPoly(k,cv2.boxPoints((r[0],(max(4,r[1][0]-5),max(4,r[1][1]-5)),r[2])).astype(np.int32),255)
    inn=k>0;dk=np.percentile(f[inn],20,0);sm=(cv2.GaussianBlur(k,(0,0),1.1)/255.)[...,None];f[:]=(f*(1-sm)+dk*sm).astype(np.uint8);return 1
def armpatch(f,box):    # paint out the coloured sleeve badge
    H,W=f.shape[:2];x0,y0,x1,y1=[int(v) for v in (box[0]*W,box[1]*H,box[2]*W,box[3]*H)];r=f[y0:y1,x0:x1]
    lab=cv2.cvtColor(r,cv2.COLOR_BGR2LAB).astype(int);med=np.median(lab.reshape(-1,3),0)
    m=((lab[...,1]>150)*255).astype(np.uint8);m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,np.ones((15,15),np.uint8));n,l,s,c=cv2.connectedComponentsWithStats(m)
    if n<2: return 0
    i=1+np.argmax(s[1:,4]);
    if s[i,4]<40: return 0
    x,y,w,h=s[i,:4];k=np.zeros_like(m);cv2.ellipse(k,(int(x+w/2),int(y+h/2)),(int(w*.62+9),int(h*.62+9)),0,0,360,255,-1);r[:]=cv2.inpaint(r,k,7,cv2.INPAINT_TELEA);return 1
