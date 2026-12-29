import math,io,urllib.request,numpy as np,time
from PIL import Image,ImageFilter
from concurrent.futures import ThreadPoolExecutor
Z=6;L0,L1,B0,B1=63.5,95.5,4.5,36.5
n=2**Z
X=lambda lo:(lo+180)/360*n
Y=lambda la:(1-math.asinh(math.tan(math.radians(la)))/math.pi)/2*n
x0,x1,y0,y1=X(L0),X(L1),Y(B1),Y(B0)
def g(t):
    x,y=t
    for k in range(5):
        try:return t,np.array(Image.open(io.BytesIO(urllib.request.urlopen(f"https://s3.amazonaws.com/elevation-tiles-prod/terrarium/{Z}/{x}/{y}.png",timeout=30).read())).convert('RGB')).astype(np.float32)
        except Exception as e:er=e;time.sleep(1.5)
    raise er
T=[(x,y) for x in range(int(x0),int(x1)+1) for y in range(int(y0),int(y1)+1)]
A=np.zeros(((int(y1)-int(y0)+1)*256,(int(x1)-int(x0)+1)*256),np.float32)
with ThreadPoolExecutor(8) as ex:
    for (x,y),a in ex.map(g,T):
        A[(y-int(y0))*256:(y-int(y0)+1)*256,(x-int(x0))*256:(x-int(x0)+1)*256]=a[...,0]*256+a[...,1]+a[...,2]/256-32768
c=lambda v,o:int(round((v-int(o))*256))
H=A[c(y0,y0):c(y1,y0),c(x0,x0):c(x1,x0)]
np.save('H.npy',H)
im=Image.fromarray(H).resize((H.shape[1]*2,H.shape[0]*2),Image.BICUBIC);h=np.array(im)
land=h>0.5
e=np.where(land,h,h*.12);gy,gx=np.gradient(e);k=1/900.
nx,ny=-gx*k*9,-gy*k*9;nz=np.ones_like(nx);m=np.sqrt(nx*nx+ny*ny+1)
s=(nx*-.62+ny*-.55+nz*.56)/m;s=np.clip(s/.56,.15,2.1)
t=np.clip(h/5200,0,1)[...,None]
low,mid,hi=np.array([92,62,24.]),np.array([176,112,40.]),np.array([240,236,232.])
col=np.where(t<.35,low+(mid-low)*(t/.35),mid+(hi-mid)*np.clip((t-.35)/.4,0,1))
sea=np.array([6,22,44.])+np.array([8,30,46.])*np.clip(1+h/3500,0,1)[...,None]
o=np.where(land[...,None],col*s[...,None]*.95,sea*(.7+.3*s[...,None]))
o=Image.fromarray(np.clip(o,0,255).astype(np.uint8))
M=Image.fromarray((land*255).astype(np.uint8));gl=np.array(M.filter(ImageFilter.GaussianBlur(14))).astype(float)/255
o=np.array(o).astype(float);o+=(~land)[...,None]*gl[...,None]*np.array([30,110,150.])
Image.fromarray(np.clip(o,0,255).astype(np.uint8)).save('map.jpg',quality=93)
W,Hh=o.shape[1],o.shape[0];print(W,Hh)
P={'Badrinath':(30.7447,79.4937),'Dwarka':(22.2376,68.9674),'Puri':(19.8049,85.8179),'Rameswaram':(9.2881,79.3174),'Kedarnath':(30.7352,79.0669),'Gangotri':(30.9947,78.9398),'Yamunotri':(31.0140,78.4600)}
for a,(la,lo) in P.items():print(a,round((X(lo)-x0)/(x1-x0)*100,2),round((Y(la)-y0)/(y1-y0)*100,2))
